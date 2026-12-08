"""Unit and fake-subprocess integration tests for BackgroundJobManager and Pdf2MdWorker."""

from __future__ import annotations

import hashlib
import json
import os
import sqlite3
import sys
import textwrap
import threading
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from cellwiki.domain.jobs import (
    BackgroundJob,
    BackgroundJobKind,
    BackgroundJobProgress,
    BackgroundJobStatus,
    PDF2MD_STAGES,
)
from cellwiki.services.background_jobs import (
    BackgroundJobManager,
    JobNotFoundError,
    Pdf2MdNotConfiguredError,
    ensure_background_jobs_schema,
)
from cellwiki.services.pdf2md_worker import (
    Pdf2MdConfig,
    Pdf2MdWorker,
    TEMP_VLM_CONFIG_NAME,
    conversion_dir_for,
)


def _create_dummy_pdf(workspace: Path, source_id: str, filename: str = "paper.pdf") -> Path:
    raw_dir = workspace / "raw" / source_id
    raw_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = raw_dir / filename
    pdf_path.write_bytes(b"%PDF-1.4\n%fake-pdf-content-for-" + source_id.encode("utf-8") + b"\n%%EOF\n")
    (raw_dir / "meta.json").write_text(
        json.dumps(
            {
                "source_id": source_id,
                "original_name": filename,
                "doi": "10.1000/test.doi",
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    return pdf_path


def _write_script(path: Path, body: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(body).lstrip(), encoding="utf-8")
    return path


def _wait_for_terminal(
    manager: BackgroundJobManager,
    job_id: str,
    *,
    timeout: float = 15.0,
) -> BackgroundJob:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        job = manager.get_job(job_id)
        if job.status in {
            BackgroundJobStatus.SUCCEEDED,
            BackgroundJobStatus.PARTIAL_FAILED,
            BackgroundJobStatus.FAILED,
            BackgroundJobStatus.CANCELLED,
        }:
            return job
        time.sleep(0.03)
    raise TimeoutError(f"Job {job_id} did not reach a terminal status within {timeout}s")


def test_job_domain_contracts_are_strict_and_immutable() -> None:
    progress = BackgroundJobProgress(
        stage="extract",
        stage_index=7,
        stage_total=8,
        panels_done=3,
        panels_total=5,
        failed_panels=["Figure1_PanelB.png"],
        percent=80,
    )
    job = BackgroundJob(
        kind=BackgroundJobKind.PDF2MD,
        source_id="paper_1",
        stage="extract",
        progress=progress,
    )
    assert job.status == BackgroundJobStatus.QUEUED
    assert job.kind == BackgroundJobKind.PDF2MD
    assert len(PDF2MD_STAGES) == 8

    with pytest.raises(Exception):
        BackgroundJobProgress(stage="parse", unexpected_field=1)  # type: ignore[call-arg]

    roundtripped = BackgroundJob.model_validate_json(job.model_dump_json())
    assert roundtripped == job


def test_eight_stage_manifest_polling_and_atomic_publish(tmp_path: Path) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "tang_2025", "tang_2025.pdf")

    scripts_dir = tmp_path / "pdf2md_fake"
    pipeline_script = _write_script(
        scripts_dir / "examples" / "pipeline.py",
        """
        import argparse, hashlib, json, os, time
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        p.add_argument("--overwrite", action="store_true")
        args = p.parse_args()

        out = Path(args.output)
        (out / "panels").mkdir(parents=True, exist_ok=True)
        (out / "images").mkdir(parents=True, exist_ok=True)
        (out / "panels" / "Figure1_PanelA.png").write_bytes(b"PNGDATA_A")
        (out / "images" / "Figure2_full.png").write_bytes(b"PNGDATA_FULL")
        (out / "images" / "unused_pic.png").write_bytes(b"UNUSED")

        sha = hashlib.sha256(Path(args.pdf).read_bytes()).hexdigest()
        manifest_path = out / "run_manifest.json"
        manifest = {
            "manifest_version": 1,
            "pdf": {"path": args.pdf, "sha256": sha},
            "stages": {},
            "artifacts": {
                "paper_name": Path(args.pdf).stem,
                "figures": [
                    {
                        "docling_index": 0,
                        "picture_index": 0,
                        "figure_number": 1,
                        "panels": [
                            {"label": "A", "path": "panels/Figure1_PanelA.png"},
                            {"label": "B", "path": "panels/Figure1_PanelB.png"},
                        ],
                        "full_image": None,
                    }
                ],
            },
            "panels": {},
            "usage": {"vlm": {"requests": 4, "prompt_tokens": 1200, "completion_tokens": 300}},
        }

        def save():
            tmp = out / ".run_manifest.json.tmp"
            tmp.write_text(json.dumps(manifest), encoding="utf-8")
            os.replace(tmp, manifest_path)

        stages = ["parse", "filter", "panels", "descriptions", "tables", "prepare", "extract", "assemble"]
        for stage in stages:
            manifest["stages"][stage] = {"status": "running"}
            save()
            if stage == "extract":
                time.sleep(0.08)
                manifest["panels"]["Figure1_PanelA.png"] = {"status": "completed"}
                save()
                time.sleep(0.08)
                manifest["panels"]["Figure1_PanelB.png"] = {"status": "completed"}
                save()
            else:
                time.sleep(0.04)
            manifest["stages"][stage] = {"status": "completed"}
            save()

        md_name = f"{Path(args.pdf).stem}_complete.md"
        md_content = (
            "# Title\\n\\n"
            "![Figure 1 Panel A](panels/Figure1_PanelA.png)\\n\\n"
            "![Figure 2](images/Figure2_full.png)\\n\\n"
            "## References\\n1. Test ref.\\n"
        )
        (out / md_name).write_text(md_content, encoding="utf-8")
        (out / "panels_data.json").write_text(
            json.dumps({
                "Figure1_PanelA.png": [{"fig_type": "dotplot", "data_type": "num_table", "content": "a,b\\n1,2"}],
                "Figure1_PanelB.png": [{"fig_type": "umap", "data_type": "description", "content": "clusters"}],
            }),
            encoding="utf-8",
        )
        (out / "quality_report.json").write_text(
            json.dumps({
                "ok": True,
                "errors": [],
                "warnings": [],
                "metrics": {"markdown_bytes": len(md_content), "panels": 2},
            }),
            encoding="utf-8",
        )
        manifest["artifacts"]["assembled_markdown"] = md_name
        manifest["artifacts"]["quality_report"] = "quality_report.json"
        save()
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        filter_size_kb=30,
        timeout_seconds=30,
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {
        "model": "qwen-vl-max",
        "api_base": "https://example.invalid/v1",
        "api_key": "sk-secret-test-key-12345",
    }

    events: list[dict[str, Any]] = []
    terminal_jobs: list[BackgroundJob] = []

    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        unsub_events = manager.subscribe(events.append)
        unsub_term = manager.on_terminal(terminal_jobs.append)

        job = manager.submit_pdf2md("tang_2025", pdf_path=pdf_path, thread_id="t1", run_id="r1")
        final = _wait_for_terminal(manager, job.job_id)

        unsub_events()
        unsub_term()

    assert final.status == BackgroundJobStatus.SUCCEEDED
    assert len(terminal_jobs) == 1
    assert terminal_jobs[0].job_id == job.job_id

    observed_stages = [e["stage"] for e in events]
    assert "queued" in observed_stages
    assert "extract" in observed_stages
    assert "publishing" in observed_stages
    assert any(e["progress"]["panels_done"] >= 1 for e in events)
    observed_percents = [int(e["progress"]["percent"]) for e in events]
    assert observed_percents == sorted(observed_percents), observed_percents
    assert observed_percents[-1] == 100

    # Published markdown & referenced images only (unused_pic.png not copied)
    published_md = workspace / "raw" / "tang_2025" / "tang_2025_complete.md"
    assert published_md.is_file()
    md_text = published_md.read_text(encoding="utf-8")
    assert "](images/Figure1_PanelA.png)" in md_text
    assert "](images/Figure2_full.png)" in md_text
    assert (workspace / "raw" / "tang_2025" / "images" / "Figure1_PanelA.png").is_file()
    assert (workspace / "raw" / "tang_2025" / "images" / "Figure2_full.png").is_file()
    assert not (workspace / "raw" / "tang_2025" / "images" / "unused_pic.png").exists()

    # meta.json preserves existing DOI and records pdf2md metadata
    meta = json.loads((workspace / "raw" / "tang_2025" / "meta.json").read_text(encoding="utf-8"))
    assert meta["doi"] == "10.1000/test.doi"
    assert meta["converter"] == "pdf2md"
    assert meta["quality_status"] == "passed"
    assert meta["failed_panels"] == []
    assert meta["markdown_file"] == "tang_2025_complete.md"
    assert meta["source_pdf_sha256"] == hashlib.sha256(pdf_path.read_bytes()).hexdigest()

    # Source registry updated without git commit
    source_rec = json.loads(
        (workspace / "data" / "runtime" / "sources" / "tang_2025.json").read_text(encoding="utf-8")
    )
    assert source_rec["parser_name"] == "pdf2md"
    assert source_rec["metadata"]["quality_status"] == "passed"
    assert source_rec["metadata"]["git_status"] == "uncommitted_converted_source"

    # Secret must never be persisted in SQLite
    db_bytes = (workspace / "data" / "runtime" / "cellwiki.db").read_bytes()
    assert b"sk-secret-test-key-12345" not in db_bytes


def test_temp_vlm_config_0600_cleanup_fallback_and_stale_sweep(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "cfg_test", "cfg_test.pdf")
    scripts_dir = tmp_path / "pdf2md_cfg"
    observed_file = tmp_path / "observed_cfg.json"

    pipeline_script = _write_script(
        scripts_dir / "examples" / "pipeline.py",
        f"""
        import argparse, json, os, stat, sys
        from pathlib import Path
        import yaml

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        args = p.parse_args()

        cfg_path = Path(args.config)
        data = yaml.safe_load(cfg_path.read_text(encoding="utf-8"))
        mode = stat.S_IMODE(os.stat(cfg_path).st_mode)
        Path({str(observed_file)!r}).write_text(
            json.dumps({{"cfg_name": cfg_path.name, "mode": mode, "data": data}}),
            encoding="utf-8",
        )
        # Crash intentionally with secret echoed to verify finally cleanup + redaction
        print("fatal boom with key " + data["vlm"]["api_key"], flush=True)
        sys.exit(2)
        """,
    )

    # Track os.open mode to verify 0600 even on Windows
    open_modes: list[tuple[str, int]] = []
    real_os_open = os.open

    def _spy_open(path: Any, flags: int, mode: int = 0o777) -> int:
        if str(path).endswith(TEMP_VLM_CONFIG_NAME):
            open_modes.append((str(path), mode))
        return real_os_open(path, flags, mode)

    monkeypatch.setattr(os, "open", _spy_open)

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        offline=True,
        enable_thinking=False,
        timeout_seconds=20,
        poll_interval_seconds=0.05,
    )
    worker = Pdf2MdWorker(
        config,
        vlm_config={
            "model": "qwen-vl-plus",
            "api_base": "https://vlm.example.invalid/v1/",
            "api_key": "sk-top-secret-9999",
        },
    )
    result = worker.run(workspace, "cfg_test", pdf_path)

    assert result.status == BackgroundJobStatus.FAILED
    assert result.error_message is not None
    assert "sk-top-secret-9999" not in result.error_message
    assert "[REDACTED]" in result.error_message

    # Temp file was created with 0o600 and deleted in finally even on failure
    assert len(open_modes) == 1
    assert open_modes[0][1] == 0o600
    conv_dir = conversion_dir_for(workspace, "cfg_test")
    assert not (conv_dir / TEMP_VLM_CONFIG_NAME).exists()

    observed = json.loads(observed_file.read_text(encoding="utf-8"))
    assert observed["cfg_name"] == TEMP_VLM_CONFIG_NAME
    assert observed["data"]["vlm"]["model"] == "qwen-vl-plus"
    assert observed["data"]["vlm"]["api_base"] == "https://vlm.example.invalid/v1"
    assert observed["data"]["vlm"]["enable_thinking"] is False
    assert observed["data"]["runtime"]["offline"] is True
    if os.name != "nt":
        assert observed["mode"] == 0o600

    # Test fallback to sibling config.yaml when vlm_config is None
    sibling_cfg = scripts_dir / "config.yaml"
    sibling_cfg.write_text(
        "vlm:\n  model: fallback-vl\n  api_base: https://fallback.invalid/v1\n  api_key: fb-key\nruntime:\n  offline: false\n",
        encoding="utf-8",
    )
    observed_file.unlink()
    fallback_worker = Pdf2MdWorker(config, vlm_config=None)
    fallback_worker.run(workspace, "cfg_test", pdf_path)
    observed_fb = json.loads(observed_file.read_text(encoding="utf-8"))
    assert observed_fb["cfg_name"] == "config.yaml"
    assert observed_fb["data"]["vlm"]["model"] == "fallback-vl"

    # Test stale .vlm_config.tmp.yaml cleanup on BackgroundJobManager startup
    stale_file = conversion_dir_for(workspace, "old_source") / TEMP_VLM_CONFIG_NAME
    stale_file.parent.mkdir(parents=True, exist_ok=True)
    stale_file.write_text("vlm: {}", encoding="utf-8")
    with BackgroundJobManager(workspace, auto_recover=False):
        assert not stale_file.exists()


def test_automatic_one_time_retry_failures_recovery_to_succeeded(tmp_path: Path) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "retry_ok", "retry_ok.pdf")
    scripts_dir = tmp_path / "pdf2md_retry"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        """
        import argparse, hashlib, json, sys
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        args = p.parse_args()

        out = Path(args.output)
        (out / "panels").mkdir(parents=True, exist_ok=True)
        (out / "panels" / "Figure1_PanelA.png").write_bytes(b"PNG_A")
        (out / "panels" / "Figure1_PanelB.png").write_bytes(b"PNG_B")

        sha = hashlib.sha256(Path(args.pdf).read_bytes()).hexdigest()
        md_name = f"{Path(args.pdf).stem}_complete.md"
        (out / md_name).write_text(
            "# Paper\\n![Figure 1 Panel A](panels/Figure1_PanelA.png)\\n"
            "![Figure 1 Panel B](panels/Figure1_PanelB.png)\\n",
            encoding="utf-8",
        )
        (out / "panels_data.json").write_text(
            json.dumps({
                "Figure1_PanelA.png": [{"fig_type": "bar", "data_type": "description", "content": "ok"}],
                "Figure1_PanelB.png": [{"fig_type": "error", "data_type": "description", "content": "429 timeout"}],
            }),
            encoding="utf-8",
        )
        (out / "quality_report.json").write_text(
            json.dumps({
                "ok": False,
                "errors": ["Panels with error entries: ['Figure1_PanelB.png']"],
                "warnings": [],
                "metrics": {"panels": 2},
            }),
            encoding="utf-8",
        )
        (out / "run_manifest.json").write_text(
            json.dumps({
                "manifest_version": 1,
                "pdf": {"path": args.pdf, "sha256": sha},
                "stages": {
                    "parse": {"status": "completed"},
                    "filter": {"status": "completed"},
                    "panels": {"status": "completed"},
                    "descriptions": {"status": "completed"},
                    "tables": {"status": "completed"},
                    "prepare": {"status": "completed"},
                    "extract": {"status": "failed", "error": "1 panel(s) failed"},
                    "assemble": {"status": "failed", "error": "Panels with error entries"},
                },
                "artifacts": {
                    "paper_name": Path(args.pdf).stem,
                    "assembled_markdown": md_name,
                    "quality_report": "quality_report.json",
                    "figures": [{
                        "figure_number": 1,
                        "panels": [
                            {"label": "A", "path": "panels/Figure1_PanelA.png"},
                            {"label": "B", "path": "panels/Figure1_PanelB.png"},
                        ],
                    }],
                },
                "panels": {
                    "Figure1_PanelA.png": {"status": "completed"},
                    "Figure1_PanelB.png": {"status": "failed", "error": "429 timeout"},
                },
            }),
            encoding="utf-8",
        )
        sys.exit(1)
        """,
    )

    retry_script = _write_script(
        scripts_dir / "retry_failures.py",
        """
        import argparse, json
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("conv_dir")
        p.add_argument("--config", required=True)
        args = p.parse_args()

        conv = Path(args.conv_dir)
        assert Path(args.config).is_file()
        count_file = conv / "retry_calls.txt"
        prev = int(count_file.read_text()) if count_file.exists() else 0
        count_file.write_text(str(prev + 1), encoding="utf-8")

        panels_data = json.loads((conv / "panels_data.json").read_text(encoding="utf-8"))
        panels_data["Figure1_PanelB.png"] = [{"fig_type": "umap", "data_type": "description", "content": "recovered"}]
        (conv / "panels_data.json").write_text(json.dumps(panels_data), encoding="utf-8")

        manifest = json.loads((conv / "run_manifest.json").read_text(encoding="utf-8"))
        manifest["panels"]["Figure1_PanelB.png"] = {"status": "completed"}
        manifest["stages"]["extract"] = {"status": "completed"}
        manifest["stages"]["assemble"] = {"status": "completed"}
        (conv / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")

        (conv / "quality_report.json").write_text(
            json.dumps({"ok": True, "errors": [], "warnings": [], "metrics": {"panels": 2}}),
            encoding="utf-8",
        )
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        retry_path=str(retry_script),
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    events: list[dict[str, Any]] = []
    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        manager.subscribe(events.append)
        job = manager.submit_pdf2md("retry_ok", pdf_path=pdf_path)
        final = _wait_for_terminal(manager, job.job_id)

    assert final.status == BackgroundJobStatus.SUCCEEDED
    assert final.result["retry_attempted"] is True
    assert final.result["quality_status"] == "passed"
    assert any(e["stage"] == "retrying_panels" for e in events)
    assert (conversion_dir_for(workspace, "retry_ok") / "retry_calls.txt").read_text() == "1"
    assert (workspace / "raw" / "retry_ok" / "retry_ok_complete.md").is_file()


def test_partial_failed_does_not_publish_until_explicit_publish_partial(tmp_path: Path) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "partial_src", "partial_src.pdf")
    scripts_dir = tmp_path / "pdf2md_partial"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        """
        import argparse, hashlib, json, sys
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        args = p.parse_args()

        out = Path(args.output)
        (out / "panels").mkdir(parents=True, exist_ok=True)
        (out / "panels" / "Figure1_PanelA.png").write_bytes(b"PNG_A")
        (out / "panels" / "Figure1_PanelB.png").write_bytes(b"PNG_B")

        sha = hashlib.sha256(Path(args.pdf).read_bytes()).hexdigest()
        md_name = f"{Path(args.pdf).stem}_complete.md"
        (out / md_name).write_text(
            "# Partial Paper\\nMain body text.\\n"
            "![Figure 1 Panel A](panels/Figure1_PanelA.png)\\n"
            "![Figure 1 Panel B](panels/Figure1_PanelB.png)\\n",
            encoding="utf-8",
        )
        (out / "panels_data.json").write_text(
            json.dumps({
                "Figure1_PanelA.png": [{"fig_type": "dotplot", "data_type": "description", "content": "good"}],
                "Figure1_PanelB.png": [{"fig_type": "error", "data_type": "description", "content": "persistent error"}],
            }),
            encoding="utf-8",
        )
        (out / "quality_report.json").write_text(
            json.dumps({
                "ok": False,
                "errors": ["Panels with error entries: ['Figure1_PanelB.png']"],
                "warnings": [],
                "metrics": {"panels": 2},
            }),
            encoding="utf-8",
        )
        (out / "run_manifest.json").write_text(
            json.dumps({
                "manifest_version": 1,
                "pdf": {"path": args.pdf, "sha256": sha},
                "stages": {
                    "parse": {"status": "completed"},
                    "filter": {"status": "completed"},
                    "panels": {"status": "completed"},
                    "descriptions": {"status": "completed"},
                    "tables": {"status": "completed"},
                    "prepare": {"status": "completed"},
                    "extract": {"status": "failed", "error": "1 panel(s) failed"},
                    "assemble": {"status": "failed"},
                },
                "artifacts": {"paper_name": Path(args.pdf).stem, "assembled_markdown": md_name},
                "panels": {
                    "Figure1_PanelA.png": {"status": "completed"},
                    "Figure1_PanelB.png": {"status": "failed"},
                },
            }),
            encoding="utf-8",
        )
        sys.exit(1)
        """,
    )

    retry_script = _write_script(
        scripts_dir / "retry_failures.py",
        """
        import argparse, sys
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("conv_dir")
        p.add_argument("--config", required=True)
        args = p.parse_args()

        conv = Path(args.conv_dir)
        count_file = conv / "retry_calls.txt"
        prev = int(count_file.read_text()) if count_file.exists() else 0
        count_file.write_text(str(prev + 1), encoding="utf-8")
        sys.exit(1)
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        retry_path=str(retry_script),
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    terminal_statuses: list[BackgroundJobStatus] = []
    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        manager.on_terminal(lambda j: terminal_statuses.append(j.status))

        job = manager.submit_pdf2md("partial_src", pdf_path=pdf_path)
        partial = _wait_for_terminal(manager, job.job_id)

        assert partial.status == BackgroundJobStatus.PARTIAL_FAILED
        assert partial.result["failed_panels"] == ["Figure1_PanelB.png"]
        assert partial.result["retry_attempted"] is True
        # Automatic retry ran strictly once
        assert (conversion_dir_for(workspace, "partial_src") / "retry_calls.txt").read_text() == "1"
        # Not yet published into raw/<source_id>/
        assert not (workspace / "raw" / "partial_src" / "partial_src_complete.md").exists()

        # Now explicitly publish partial
        published_job = manager.publish_partial(job.job_id)
        assert published_job.status == BackgroundJobStatus.SUCCEEDED
        assert published_job.stage == "published_partial"
        assert published_job.result["quality_status"] == "partial"
        assert published_job.result["failed_panels"] == ["Figure1_PanelB.png"]

    assert terminal_statuses == [BackgroundJobStatus.PARTIAL_FAILED, BackgroundJobStatus.SUCCEEDED]
    assert (workspace / "raw" / "partial_src" / "partial_src_complete.md").is_file()
    meta = json.loads((workspace / "raw" / "partial_src" / "meta.json").read_text(encoding="utf-8"))
    assert meta["quality_status"] == "partial"
    assert meta["failed_panels"] == ["Figure1_PanelB.png"]
    assert meta["converter"] == "pdf2md"


def test_fatal_oom_error_gives_actionable_message_without_retry(tmp_path: Path) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "oom_src", "oom_src.pdf")
    scripts_dir = tmp_path / "pdf2md_oom"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        """
        import argparse, sys
        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        args = p.parse_args()
        print("terminate called after throwing std::bad_alloc", flush=True)
        sys.exit(137)
        """,
    )
    retry_script = _write_script(
        scripts_dir / "retry_failures.py",
        """
        import sys
        raise AssertionError("retry_failures.py must not be invoked on fatal OOM")
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        retry_path=str(retry_script),
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        job = manager.submit_pdf2md("oom_src", pdf_path=pdf_path)
        final = _wait_for_terminal(manager, job.job_id)

    assert final.status == BackgroundJobStatus.FAILED
    assert final.error_message is not None
    assert "memory" in final.error_message.lower()
    assert final.result["retry_attempted"] is False


def test_concurrency_one_queues_two_pdf2md_jobs_while_downloads_run_in_parallel(
    tmp_path: Path,
) -> None:
    workspace = tmp_path / "ws"
    pdf_a = _create_dummy_pdf(workspace, "paper_a", "paper_a.pdf")
    pdf_b = _create_dummy_pdf(workspace, "paper_b", "paper_b.pdf")

    timeline_log = tmp_path / "timeline.jsonl"
    active_lock_file = tmp_path / "active_worker.txt"
    scripts_dir = tmp_path / "pdf2md_serial"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        f"""
        import argparse, hashlib, json, time
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        args = p.parse_args()

        out = Path(args.output)
        stem = Path(args.pdf).stem
        lock_file = Path({str(active_lock_file)!r})
        log_file = Path({str(timeline_log)!r})

        # Fail loudly if two pdf2md subprocesses overlap
        if lock_file.exists():
            raise RuntimeError(f"CONCURRENCY VIOLATION: {{lock_file.read_text()}} still active when {{stem}} started")
        lock_file.write_text(stem, encoding="utf-8")
        try:
            with log_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({{"event": "start", "stem": stem, "t": time.monotonic()}}) + "\\n")
            time.sleep(0.35)
            sha = hashlib.sha256(Path(args.pdf).read_bytes()).hexdigest()
            md_name = f"{{stem}}_complete.md"
            (out / md_name).write_text(f"# {{stem}}\\nContent.\\n", encoding="utf-8")
            (out / "quality_report.json").write_text(
                json.dumps({{"ok": True, "errors": [], "warnings": [], "metrics": {{}}}}),
                encoding="utf-8",
            )
            (out / "run_manifest.json").write_text(
                json.dumps({{
                    "manifest_version": 1,
                    "pdf": {{"path": args.pdf, "sha256": sha}},
                    "stages": {{"parse": {{"status": "completed"}}, "assemble": {{"status": "completed"}}}},
                    "artifacts": {{"paper_name": stem, "assembled_markdown": md_name}},
                    "panels": {{}},
                }}),
                encoding="utf-8",
            )
            with log_file.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps({{"event": "end", "stem": stem, "t": time.monotonic()}}) + "\\n")
        finally:
            lock_file.unlink(missing_ok=True)
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    download_finished_while_pdf_active = False

    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        job_a = manager.submit_pdf2md("paper_a", pdf_path=pdf_a)
        job_b = manager.submit_pdf2md("paper_b", pdf_path=pdf_b)

        # Wait until job_a starts running, verify job_b is still queued
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if manager.get_job(job_a.job_id).status == BackgroundJobStatus.RUNNING:
                break
            time.sleep(0.02)
        assert manager.get_job(job_b.job_id).status == BackgroundJobStatus.QUEUED

        # Light download job must NOT wait behind pdf2md queue
        dl_job = manager.submit_download(
            runner=lambda params, prog, cancel: {"status": "downloaded", "source_id": "dl_src"},
            params={"doi": "10.1000/fast"},
        )
        dl_final = _wait_for_terminal(manager, dl_job.job_id, timeout=5.0)
        assert dl_final.status == BackgroundJobStatus.SUCCEEDED
        assert dl_final.source_id == "dl_src"
        if manager.get_job(job_b.job_id).status != BackgroundJobStatus.SUCCEEDED:
            download_finished_while_pdf_active = True

        final_a = _wait_for_terminal(manager, job_a.job_id)
        final_b = _wait_for_terminal(manager, job_b.job_id)

    assert final_a.status == BackgroundJobStatus.SUCCEEDED
    assert final_b.status == BackgroundJobStatus.SUCCEEDED
    assert download_finished_while_pdf_active

    records = [json.loads(line) for line in timeline_log.read_text(encoding="utf-8").splitlines()]
    assert [r["event"] for r in records] == ["start", "end", "start", "end"]
    assert records[0]["stem"] == "paper_a"
    assert records[1]["stem"] == "paper_a"
    assert records[2]["stem"] == "paper_b"
    assert records[3]["stem"] == "paper_b"
    assert records[2]["t"] >= records[1]["t"]


def test_restart_recovery_from_run_manifest_resumes_valid_and_fails_invalid(
    tmp_path: Path,
) -> None:
    workspace = tmp_path / "ws"
    pdf_valid = _create_dummy_pdf(workspace, "resume_src", "resume_src.pdf")
    _create_dummy_pdf(workspace, "corrupt_src", "corrupt_src.pdf")

    # Prepare a valid run_manifest.json for resume_src
    conv_valid = conversion_dir_for(workspace, "resume_src")
    conv_valid.mkdir(parents=True, exist_ok=True)
    valid_manifest = conv_valid / "run_manifest.json"
    valid_manifest.write_text(
        json.dumps(
            {
                "manifest_version": 1,
                "pdf": {
                    "path": str(pdf_valid),
                    "sha256": hashlib.sha256(pdf_valid.read_bytes()).hexdigest(),
                },
                "stages": {
                    "parse": {"status": "completed"},
                    "filter": {"status": "completed"},
                    "extract": {"status": "running"},
                },
                "artifacts": {"paper_name": "resume_src"},
                "panels": {"Figure1_PanelA.png": {"status": "completed"}},
            }
        ),
        encoding="utf-8",
    )

    # Seed orphaned running rows directly into cellwiki.db (simulating crash)
    db_path = workspace / "data" / "runtime" / "cellwiki.db"
    db_path.parent.mkdir(parents=True, exist_ok=True)
    now = datetime.now(UTC).isoformat()
    conn = sqlite3.connect(db_path)
    try:
        ensure_background_jobs_schema(conn)
        conn.execute(
            """
            INSERT INTO background_jobs (
                job_id, kind, status, source_id, stage, progress_json,
                manifest_path, result_json, resume, params_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "job_orphan_valid",
                BackgroundJobKind.PDF2MD.value,
                BackgroundJobStatus.RUNNING.value,
                "resume_src",
                "extract",
                "{}",
                str(valid_manifest),
                "{}",
                0,
                json.dumps({"pdf_path": str(pdf_valid)}),
                now,
                now,
            ),
        )
        conn.execute(
            """
            INSERT INTO background_jobs (
                job_id, kind, status, source_id, stage, progress_json,
                manifest_path, result_json, resume, params_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "job_orphan_missing",
                BackgroundJobKind.PDF2MD.value,
                BackgroundJobStatus.RUNNING.value,
                "corrupt_src",
                "parse",
                "{}",
                str(conversion_dir_for(workspace, "corrupt_src") / "run_manifest.json"),
                "{}",
                0,
                "{}",
                now,
                now,
            ),
        )
        conn.execute(
            """
            INSERT INTO background_jobs (
                job_id, kind, status, source_id, stage, progress_json,
                manifest_path, result_json, resume, params_json, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                "job_orphan_dl",
                BackgroundJobKind.LITERATURE_DOWNLOAD.value,
                BackgroundJobStatus.RUNNING.value,
                None,
                "downloading",
                "{}",
                None,
                "{}",
                0,
                "{}",
                now,
                now,
            ),
        )
        conn.commit()
    finally:
        conn.close()

    # Step 1: Verify recovery state transition without dispatching
    with BackgroundJobManager(workspace, auto_recover=True, dispatch_recovered=False) as manager:
        job_valid = manager.get_job("job_orphan_valid")
        job_missing = manager.get_job("job_orphan_missing")
        job_dl = manager.get_job("job_orphan_dl")

        assert job_valid.status == BackgroundJobStatus.QUEUED
        assert job_valid.resume is True
        assert job_missing.status == BackgroundJobStatus.FAILED
        assert job_missing.error_message == "interrupted by server restart"
        assert job_dl.status == BackgroundJobStatus.FAILED
        assert job_dl.error_message == "interrupted by server restart"

    # Step 2: Reset job_orphan_valid back to running and restart with a fake pipeline verifying --resume
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            "UPDATE background_jobs SET status = 'running', resume = 0 WHERE job_id = 'job_orphan_valid'"
        )
        conn.commit()
    finally:
        conn.close()

    resume_flag_file = tmp_path / "saw_resume.txt"
    scripts_dir = tmp_path / "pdf2md_resume"
    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        f"""
        import argparse, json
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        args = p.parse_args()

        Path({str(resume_flag_file)!r}).write_text(str(args.resume), encoding="utf-8")
        out = Path(args.output)
        md_name = f"{{Path(args.pdf).stem}}_complete.md"
        (out / md_name).write_text("# Resumed Paper\\nBody.\\n", encoding="utf-8")
        (out / "quality_report.json").write_text(
            json.dumps({{"ok": True, "errors": [], "warnings": [], "metrics": {{}}}}),
            encoding="utf-8",
        )
        manifest = json.loads((out / "run_manifest.json").read_text(encoding="utf-8"))
        manifest["stages"]["extract"] = {{"status": "completed"}}
        manifest["stages"]["assemble"] = {{"status": "completed"}}
        manifest["artifacts"]["assembled_markdown"] = md_name
        (out / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        resumed = _wait_for_terminal(manager, "job_orphan_valid")

    assert resumed.status == BackgroundJobStatus.SUCCEEDED
    assert resumed.resume is True
    assert resume_flag_file.read_text(encoding="utf-8") == "True"
    assert (workspace / "raw" / "resume_src" / "resume_src_complete.md").is_file()


def test_subprocess_cancellation_preserves_manifest_and_cleans_temp_config(
    tmp_path: Path,
) -> None:
    workspace = tmp_path / "ws"
    pdf_slow = _create_dummy_pdf(workspace, "slow_src", "slow_src.pdf")
    pdf_queued = _create_dummy_pdf(workspace, "queued_src", "queued_src.pdf")
    scripts_dir = tmp_path / "pdf2md_cancel"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        """
        import argparse, hashlib, json, time
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--resume", action="store_true")
        args = p.parse_args()

        out = Path(args.output)
        sha = hashlib.sha256(Path(args.pdf).read_bytes()).hexdigest()
        if args.resume:
            md_name = f"{Path(args.pdf).stem}_complete.md"
            (out / md_name).write_text("# Resumed after cancel\\nBody.\\n", encoding="utf-8")
            (out / "quality_report.json").write_text(
                json.dumps({"ok": True, "errors": [], "warnings": [], "metrics": {}}),
                encoding="utf-8",
            )
            manifest = json.loads((out / "run_manifest.json").read_text(encoding="utf-8"))
            manifest["stages"]["assemble"] = {"status": "completed"}
            manifest["artifacts"]["assembled_markdown"] = md_name
            (out / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            raise SystemExit(0)

        (out / "run_manifest.json").write_text(
            json.dumps({
                "manifest_version": 1,
                "pdf": {"path": args.pdf, "sha256": sha},
                "stages": {"parse": {"status": "completed"}, "extract": {"status": "running"}},
                "artifacts": {"paper_name": Path(args.pdf).stem},
                "panels": {},
            }),
            encoding="utf-8",
        )
        time.sleep(60)
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        timeout_seconds=60,
        poll_interval_seconds=0.03,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}

    terminal_ids: list[tuple[str, BackgroundJobStatus]] = []
    with BackgroundJobManager(workspace, pdf2md_config=config, vlm_config=vlm_cfg) as manager:
        manager.on_terminal(lambda j: terminal_ids.append((j.job_id, j.status)))

        job_slow = manager.submit_pdf2md("slow_src", pdf_path=pdf_slow)
        job_queued = manager.submit_pdf2md("queued_src", pdf_path=pdf_queued)

        conv_slow = conversion_dir_for(workspace, "slow_src")
        manifest_slow = conv_slow / "run_manifest.json"
        deadline = time.monotonic() + 5.0
        while time.monotonic() < deadline:
            if manifest_slow.is_file():
                break
            time.sleep(0.02)
        assert manifest_slow.is_file()

        # Cancel queued job first (immediate)
        cancelled_queued = manager.cancel_job(job_queued.job_id)
        assert cancelled_queued.status == BackgroundJobStatus.CANCELLED

        # Cancel running subprocess
        t0 = time.monotonic()
        cancelled_slow = manager.cancel_job(job_slow.job_id, wait_timeout=5.0)
        elapsed = time.monotonic() - t0
        assert elapsed < 5.0
        assert cancelled_slow.status == BackgroundJobStatus.CANCELLED

        # Temp config cleaned, checkpoint preserved
        assert not (conv_slow / TEMP_VLM_CONFIG_NAME).exists()
        assert manifest_slow.is_file()

        # Retry cancelled job -> automatically resumes with --resume and succeeds
        retried = manager.retry_job(job_slow.job_id)
        assert retried.status == BackgroundJobStatus.QUEUED
        assert retried.resume is True
        finished = _wait_for_terminal(manager, job_slow.job_id)
        assert finished.status == BackgroundJobStatus.SUCCEEDED

    assert (job_queued.job_id, BackgroundJobStatus.CANCELLED) in terminal_ids
    assert (job_slow.job_id, BackgroundJobStatus.CANCELLED) in terminal_ids
    assert (job_slow.job_id, BackgroundJobStatus.SUCCEEDED) in terminal_ids


def test_list_get_and_error_guards(tmp_path: Path) -> None:
    workspace = tmp_path / "ws"
    pdf_path = _create_dummy_pdf(workspace, "guard_src", "guard_src.pdf")

    with BackgroundJobManager(workspace) as manager:
        with pytest.raises(Pdf2MdNotConfiguredError):
            manager.submit_pdf2md("guard_src", pdf_path=pdf_path)

        with pytest.raises(JobNotFoundError):
            manager.get_job("job_does_not_exist")

        done = threading.Event()

        def _fast_download(
            params: dict[str, Any],
            progress: Any,
            cancel: threading.Event,
        ) -> dict[str, Any]:
            done.set()
            return {"status": "downloaded", "source_id": "guard_src"}

        dl = manager.submit_download(
            runner=_fast_download,
            source_id="guard_src",
            run_id="run_123",
        )
        final = _wait_for_terminal(manager, dl.job_id)
        assert final.status == BackgroundJobStatus.SUCCEEDED
        assert done.is_set()

        listed = manager.list_jobs(source_id="guard_src", run_id="run_123")
        assert len(listed) == 1
        assert listed[0].job_id == dl.job_id

        with pytest.raises(ValueError):
            manager.publish_partial(dl.job_id)
        with pytest.raises(ValueError):
            manager.retry_job(dl.job_id)
        with pytest.raises(ValueError):
            manager.cancel_job(dl.job_id)


def test_parse_manifest_progress_tracks_descriptions_progress() -> None:
    """P3 回归：descriptions 阶段应根据已落盘 descriptions 数量平滑递增进度而非停在 38% 0/N。"""
    from cellwiki.services.pdf2md_worker import parse_manifest_progress

    manifest = {
        "stages": {
            "parse": {"status": "completed"},
            "filter": {"status": "completed"},
            "panels": {"status": "completed"},
            "descriptions": {"status": "running"},
        },
        "artifacts": {
            "figure_panels": {
                "0": [{"label": f"P{i}", "path": f"panels/p{i}.png"} for i in range(4)],
            },
            "descriptions": {
                "p0.png": "desc 0",
                "p1.png": "desc 1",
            },
        },
        "panels": {},
    }
    progress = parse_manifest_progress(manifest)
    assert progress.stage == "descriptions"
    assert progress.panels_done == 2
    assert progress.panels_total == 4
    assert progress.percent == 44
    assert progress.message == "descriptions (2/4 panels)"


def test_pdf2md_retry_progress_is_monotonically_non_decreasing(tmp_path: Path) -> None:
    """P2 回归：retrying_panels 期间重读 manifest 不得导致进度从 92% 跌回 88%。"""
    workspace = tmp_path / "ws_retry_mono"
    pdf_path = _create_dummy_pdf(workspace, "retry_mono", "retry_mono.pdf")
    scripts_dir = tmp_path / "pdf2md_retry_mono"

    pipeline_script = _write_script(
        scripts_dir / "pipeline.py",
        """
        import argparse, json, sys
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("pdf")
        p.add_argument("--output", "-o", required=True)
        p.add_argument("--filter-size", type=int, default=30)
        p.add_argument("--config", required=True)
        p.add_argument("--overwrite", action="store_true")
        args = p.parse_args()

        out = Path(args.output)
        out.mkdir(parents=True, exist_ok=True)
        md_name = f"{Path(args.pdf).stem}_complete.md"
        (out / md_name).write_text("# Partial Paper\\nBody text.\\n", encoding="utf-8")
        manifest = {
            "manifest_version": 1,
            "stages": {
                "parse": {"status": "completed"},
                "filter": {"status": "completed"},
                "panels": {"status": "completed"},
                "descriptions": {"status": "completed"},
                "tables": {"status": "completed"},
                "prepare": {"status": "completed"},
                "extract": {"status": "failed"},
            },
            "artifacts": {"assembled_markdown": md_name},
            "panels": {
                "Fig1_A.png": {"status": "completed"},
                "Fig1_B.png": {"status": "failed"},
            },
        }
        (out / "run_manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        (out / "quality_report.json").write_text(
            json.dumps({"ok": False, "errors": ["Panels with error entries: ['Fig1_B.png']"]}),
            encoding="utf-8",
        )
        sys.exit(1)
        """,
    )
    retry_script = _write_script(
        scripts_dir / "retry_failures.py",
        """
        import argparse, json, sys, time
        from pathlib import Path

        p = argparse.ArgumentParser()
        p.add_argument("conv_dir")
        p.add_argument("--config", required=True)
        args = p.parse_args()

        out = Path(args.conv_dir)
        manifest_path = out / "run_manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        manifest["stages"]["extract"] = {"status": "running"}
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        time.sleep(0.1)
        manifest["stages"]["extract"] = {"status": "failed"}
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        sys.exit(1)
        """,
    )

    config = Pdf2MdConfig(
        python_path=sys.executable,
        pipeline_path=str(pipeline_script),
        retry_path=str(retry_script),
        poll_interval_seconds=0.02,
    )
    vlm_cfg = {"model": "vl", "api_base": "https://api.invalid/v1", "api_key": "k-1234"}
    worker = Pdf2MdWorker(config, vlm_config=vlm_cfg)
    observed: list[tuple[str, int]] = []
    result = worker.run(
        workspace,
        "retry_mono",
        pdf_path,
        progress_callback=lambda prog: observed.append((prog.stage, prog.percent)),
    )
    assert result.status == BackgroundJobStatus.PARTIAL_FAILED
    percents = [pct for _, pct in observed]
    assert percents == sorted(percents), f"progress regressed during retry: {observed}"
    assert result.progress.percent >= max(percents)


def test_vlm_client_default_max_size_2048_and_max_tokens_stepdown(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """回归：encode_image 默认放宽至 2048px 保住 500 DPI 清晰度，且 16384 max_tokens 在旧模型 400 时自动降档。"""
    import base64
    import importlib.util
    import io
    from PIL import Image

    vlm_path = (
        Path(__file__).resolve().parents[1]
        / "src"
        / "cellwiki"
        / "converters"
        / "pdf2md_bundle"
        / "examples"
        / "vlm_client.py"
    )
    spec = importlib.util.spec_from_file_location("cellwiki_test_vlm_client", vlm_path)
    assert spec is not None and spec.loader is not None
    vlm_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vlm_mod)

    monkeypatch.delenv("PDF2MD_VLM_MAX_IMAGE_SIZE", raising=False)
    monkeypatch.delenv("PDF2MD_VLM_EXTRACT_MAX_TOKENS", raising=False)

    # 1508x741 should NOT be downscaled at default 2048 cap
    med_path = tmp_path / "med.png"
    Image.new("RGB", (1508, 741), (255, 255, 255)).save(med_path)
    med_out = Image.open(io.BytesIO(base64.b64decode(vlm_mod.encode_image(med_path))))
    assert med_out.size == (1508, 741)

    # 3000x1500 should scale proportionally to 2048x1024
    big_path = tmp_path / "big.png"
    Image.new("RGB", (3000, 1500), (255, 255, 255)).save(big_path)
    big_out = Image.open(io.BytesIO(base64.b64decode(vlm_mod.encode_image(big_path))))
    assert big_out.size == (2048, 1024)

    # Env override works
    monkeypatch.setenv("PDF2MD_VLM_MAX_IMAGE_SIZE", "1200")
    env_out = Image.open(io.BytesIO(base64.b64decode(vlm_mod.encode_image(med_path))))
    assert max(env_out.size) == 1200
    monkeypatch.delenv("PDF2MD_VLM_MAX_IMAGE_SIZE", raising=False)

    # HTTP 400 on max_tokens=16384 steps down cleanly: 16384 -> 8192 -> 4096
    seen_max_tokens: list[int] = []

    class _FakeResp:
        def __init__(self, status_code: int, payload: dict[str, Any] | None = None, text: str = "") -> None:
            self.status_code = status_code
            self._payload = payload or {}
            self.text = text

        def json(self) -> dict[str, Any]:
            return self._payload

    class _FakeSession:
        def post(self, _url: str, *, headers: dict[str, str], json: dict[str, Any], timeout: int) -> _FakeResp:
            mt = int(json["max_tokens"])
            seen_max_tokens.append(mt)
            if mt > 4096:
                return _FakeResp(400, text="Invalid parameter: max_tokens must be <= 4096")
            return _FakeResp(
                200,
                payload={
                    "choices": [
                        {
                            "finish_reason": "stop",
                            "message": {
                                "content": '[{"fig_type": "dot plot", "data_type": "num_table", "content": "a,b\\n1,2"}]'
                            },
                        }
                    ],
                    "usage": {"prompt_tokens": 10, "completion_tokens": 20, "total_tokens": 30},
                },
            )

    client = vlm_mod.VLMClient(
        model="legacy-vl",
        api_base="https://api.invalid/v1",
        api_key="test-key",
        session=_FakeSession(),
        max_attempts=1,
        sleep=lambda _s: None,
    )
    rows = client.analyze_json_array(med_path, "extract")
    assert seen_max_tokens == [16384, 8192, 4096]
    assert rows[0]["fig_type"] == "dot plot"

    # Empty content with finish_reason=length surfaces actionable truncation error
    class _TruncatedSession:
        def post(self, _url: str, *, headers: dict[str, str], json: dict[str, Any], timeout: int) -> _FakeResp:
            return _FakeResp(
                200,
                payload={
                    "choices": [{"finish_reason": "length", "message": {"content": ""}}],
                    "usage": {"prompt_tokens": 10, "completion_tokens": 4000, "total_tokens": 4010},
                },
            )

    trunc_client = vlm_mod.VLMClient(
        model="reasoning-vl",
        api_base="https://api.invalid/v1",
        api_key="test-key",
        session=_TruncatedSession(),
        max_attempts=1,
        sleep=lambda _s: None,
    )
    with pytest.raises(vlm_mod.VLMError, match="finish_reason=length"):
        trunc_client.analyze_image(med_path, "describe", max_tokens=4000)


def test_pipeline_uses_lightweight_docling_and_fitz_500dpi_crop(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """回归：pipeline 应关闭 Docling 图片缓存、选用 PyPdfium 后端并由 PyMuPDF 逐图 500 DPI 局部裁剪。"""
    import importlib.util
    import types

    examples_dir = (
        Path(__file__).resolve().parents[1]
        / "src"
        / "cellwiki"
        / "converters"
        / "pdf2md_bundle"
        / "examples"
    )
    saved_calls: list[dict[str, Any]] = []

    class _FakeRect:
        def __init__(self, x0: float, y0: float, x1: float, y1: float) -> None:
            self.x0, self.y0, self.x1, self.y1 = x0, y0, x1, y1
            self.width = max(0.0, x1 - x0)
            self.height = max(0.0, y1 - y0)
            self.is_empty = self.width <= 0 or self.height <= 0

        def __and__(self, other: _FakeRect) -> _FakeRect:
            return _FakeRect(
                max(self.x0, other.x0),
                max(self.y0, other.y0),
                min(self.x1, other.x1),
                min(self.y1, other.y1),
            )

    class _FakePix:
        def save(self, path: str) -> None:
            Path(path).write_bytes(b"\x89PNG\r\n\x1a\n")

    class _FakePage:
        rect = _FakeRect(0.0, 0.0, 600.0, 800.0)

        def get_pixmap(self, *, dpi: int, clip: _FakeRect, alpha: bool) -> _FakePix:
            saved_calls.append(
                {
                    "dpi": dpi,
                    "clip": (clip.x0, clip.y0, clip.x1, clip.y1),
                    "alpha": alpha,
                }
            )
            return _FakePix()

    class _FakeDoc:
        def __len__(self) -> int:
            return 2

        def __getitem__(self, idx: int) -> _FakePage:
            assert idx == 1
            return _FakePage()

        def close(self) -> None:
            pass

    fake_fitz = types.ModuleType("fitz")
    fake_fitz.Rect = _FakeRect  # type: ignore[attr-defined]
    fake_fitz.open = lambda _path: _FakeDoc()  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "fitz", fake_fitz)

    # Stub numpy if unavailable in test venv
    if "numpy" not in sys.modules and importlib.util.find_spec("numpy") is None:
        monkeypatch.setitem(sys.modules, "numpy", types.ModuleType("numpy"))

    spec = importlib.util.spec_from_file_location("cellwiki_test_pipeline", examples_dir / "pipeline.py")
    assert spec is not None and spec.loader is not None
    pipe_mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pipe_mod)

    class _FakeBBox:
        def __init__(self, left: float, top: float, right: float, bottom: float) -> None:
            self.l, self.t, self.r, self.b = left, top, right, bottom

        def to_top_left_origin(self, *, page_height: float) -> _FakeBBox:
            assert page_height == 800.0
            return _FakeBBox(self.l, page_height - self.t, self.r, page_height - self.b)

    class _FakeProv:
        page_no = 2
        bbox = _FakeBBox(50.0, 700.0, 550.0, 300.0)

    class _FakePic:
        prov = [_FakeProv()]

    class _FakeDoclingDoc:
        pictures = [_FakePic()]

    monkeypatch.delenv("PDF2MD_PICTURE_DPI", raising=False)
    out_dir = tmp_path / "conv_out"
    pictures = pipe_mod.extract_picture_images_with_fitz(
        tmp_path / "paper.pdf",
        _FakeDoclingDoc(),
        out_dir,
    )
    assert len(pictures) == 1
    assert pictures[0]["index"] == 0
    assert (out_dir / pictures[0]["path"]).is_file()
    assert saved_calls == [
        {"dpi": 500, "clip": (49.0, 99.0, 551.0, 501.0), "alpha": False}
    ]

    # Verify build_docling_converter configures lightweight options + PyPdfium backend
    captured_fmt: dict[str, Any] = {}

    class _FakeBackend:
        pass

    class _FakeOpts:
        def __init__(self, **kwargs: Any) -> None:
            self.kwargs = kwargs

    class _FakeConverter:
        def __init__(self, *, format_options: dict[Any, Any]) -> None:
            captured_fmt.update(format_options)

    fake_docling = types.ModuleType("docling")
    fake_dm = types.ModuleType("docling.datamodel")
    fake_bm = types.ModuleType("docling.datamodel.base_models")
    fake_bm.InputFormat = types.SimpleNamespace(PDF="pdf")  # type: ignore[attr-defined]
    fake_po = types.ModuleType("docling.datamodel.pipeline_options")
    fake_po.PdfPipelineOptions = _FakeOpts  # type: ignore[attr-defined]
    fake_po.TableFormerMode = types.SimpleNamespace(FAST="fast")  # type: ignore[attr-defined]
    fake_po.TableStructureOptions = lambda **kw: kw  # type: ignore[attr-defined]
    fake_dc = types.ModuleType("docling.document_converter")
    fake_dc.DocumentConverter = _FakeConverter  # type: ignore[attr-defined]
    fake_dc.PdfFormatOption = lambda **kw: kw  # type: ignore[attr-defined]
    fake_be_pkg = types.ModuleType("docling.backend")
    fake_be = types.ModuleType("docling.backend.pypdfium2_backend")
    fake_be.PyPdfiumDocumentBackend = _FakeBackend  # type: ignore[attr-defined]

    for mod_name, mod_obj in (
        ("docling", fake_docling),
        ("docling.datamodel", fake_dm),
        ("docling.datamodel.base_models", fake_bm),
        ("docling.datamodel.pipeline_options", fake_po),
        ("docling.document_converter", fake_dc),
        ("docling.backend", fake_be_pkg),
        ("docling.backend.pypdfium2_backend", fake_be),
    ):
        monkeypatch.setitem(sys.modules, mod_name, mod_obj)

    monkeypatch.delenv("PDF2MD_DOCLING_BACKEND", raising=False)
    pipe_mod.build_docling_converter()
    pdf_opt = captured_fmt["pdf"]
    assert pdf_opt["backend"] is _FakeBackend
    opts_kw = pdf_opt["pipeline_options"].kwargs
    assert opts_kw["generate_picture_images"] is False
    assert opts_kw["generate_page_images"] is False
    assert opts_kw["images_scale"] == 1.0
    assert opts_kw["do_table_structure"] is True
