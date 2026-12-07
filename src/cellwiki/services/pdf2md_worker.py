# =============================================================================
# 外部 pdf2md Worker —— 子进程调度、进度监听、局部失败补救与原子发布
# =============================================================================
# 以纯依赖注入方式调度外部独立 pdf2md 环境的 pipeline.py 与 retry_failures.py：
# - 中间产物统一隔离在 <workspace>/data/runtime/conversions/<source_id>/；
# - 按需生成 0600 临时 .vlm_config.tmp.yaml 并在 finally 中强制删除；
# - 周期轮询 run_manifest.json 推送 8 阶段与 panel 进度；
# - 遇到仅 panel 失败时自动执行 1 次 retry_failures.py 补救；
# - 质检通过后原子发布文本与引用图片到 raw/<source_id>/ 并更新元数据，不执行 git commit。
# =============================================================================

"""External pdf2md subprocess worker with progress polling, retry, and atomic publishing."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
from collections import deque
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import yaml

from cellwiki.domain.jobs import (
    BackgroundJobProgress,
    BackgroundJobStatus,
    PDF2MD_STAGES,
)

TEMP_VLM_CONFIG_NAME = ".vlm_config.tmp.yaml"
_SOURCE_ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_IMAGE_LINK_RE = re.compile(r"(!\[[^\]]*\]\()([^)]+)(\))")
_URI_SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")

_PANEL_ERROR_PREFIXES = (
    "panels with error entries:",
    "panels without extraction results:",
)

_OOM_SIGNATURES = (
    "std::bad_alloc",
    "bad_alloc",
    "memoryerror",
    "out of memory",
    "cannot allocate memory",
    "killed",
)

ProgressCallback = Callable[[BackgroundJobProgress], None]


@dataclass(frozen=True, slots=True)
class Pdf2MdConfig:
    """Pure dependency-injected configuration for the external pdf2md worker."""

    python_path: str
    pipeline_path: str
    retry_path: str | None = None
    filter_size_kb: int = 30
    offline: bool = False
    timeout_seconds: int = 1800
    poll_interval_seconds: float = 1.5
    enable_thinking: bool | None = None
    extra_env: dict[str, str] = field(default_factory=dict)

    def resolved_pipeline_path(self) -> Path:
        return Path(self.pipeline_path).expanduser().resolve()

    def resolved_retry_path(self) -> Path:
        if self.retry_path and self.retry_path.strip():
            return Path(self.retry_path).expanduser().resolve()
        return self.resolved_pipeline_path().parent / "retry_failures.py"

    def resolved_fallback_config_path(self) -> Path | None:
        pipeline = self.resolved_pipeline_path()
        for candidate in (pipeline.parent / "config.yaml", pipeline.parent.parent / "config.yaml"):
            if candidate.is_file():
                return candidate
        return None


@dataclass(slots=True)
class Pdf2MdRunResult:
    """Outcome of a single pdf2md worker execution."""

    status: BackgroundJobStatus
    source_id: str
    conversion_dir: str
    manifest_path: str
    progress: BackgroundJobProgress
    result: dict[str, Any] = field(default_factory=dict)
    error_message: str | None = None


@dataclass(slots=True)
class _SubprocessOutcome:
    returncode: int | None
    output_tail: str
    timed_out: bool = False
    cancelled: bool = False


def validate_source_id(source_id: str) -> str:
    """Ensure source_id is a safe single path component."""
    cleaned = source_id.strip()
    if not cleaned or "/" in cleaned or "\\" in cleaned or ".." in cleaned:
        raise ValueError(f"invalid source_id: {source_id!r}")
    if not _SOURCE_ID_RE.fullmatch(cleaned):
        raise ValueError(f"invalid source_id: {source_id!r}")
    return cleaned


def conversion_dir_for(workspace: Path, source_id: str) -> Path:
    """Return the isolated intermediate working directory for a source conversion."""
    safe_id = validate_source_id(source_id)
    root = Path(workspace).resolve()
    base = (root / "data" / "runtime" / "conversions").resolve()
    target = (base / safe_id).resolve()
    if target.parent != base:
        raise ValueError(f"source_id escapes conversions directory: {source_id!r}")
    return target


def raw_dir_for(workspace: Path, source_id: str) -> Path:
    """Return the formal raw/<source_id>/ directory inside the workspace."""
    safe_id = validate_source_id(source_id)
    root = Path(workspace).resolve()
    base = (root / "raw").resolve()
    target = (base / safe_id).resolve()
    if target.parent != base:
        raise ValueError(f"source_id escapes raw directory: {source_id!r}")
    return target


def cleanup_stale_temp_configs(workspace: Path) -> int:
    """Remove leftover temporary VLM YAML config files from previous runs."""
    conversions_root = Path(workspace).resolve() / "data" / "runtime" / "conversions"
    if not conversions_root.is_dir():
        return 0
    removed = 0
    for candidate in conversions_root.rglob("*.tmp.yaml"):
        if candidate.is_file():
            try:
                candidate.unlink(missing_ok=True)
                removed += 1
            except OSError:
                continue
    return removed


def is_valid_run_manifest(manifest_path: Path) -> bool:
    """Return True if run_manifest.json exists and matches the expected v1 schema."""
    if not manifest_path.is_file():
        return False
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError):
        return False
    if not isinstance(data, dict):
        return False
    if data.get("manifest_version") != 1:
        return False
    if not isinstance(data.get("stages"), dict):
        return False
    pdf_info = data.get("pdf")
    if not isinstance(pdf_info, dict) or not pdf_info.get("sha256"):
        return False
    return True


def _read_json_safe(path: Path) -> dict[str, Any] | None:
    if not path.is_file():
        return None
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, ValueError):
        return None
    return raw if isinstance(raw, dict) else None


def _write_text_atomic(path: Path, text: str) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    temp_path = Path(temp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temp_path, path)
    finally:
        temp_path.unlink(missing_ok=True)


def _write_json_atomic(path: Path, data: Any) -> None:
    _write_text_atomic(path, json.dumps(data, ensure_ascii=False, indent=2))


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _sha256_prefixed(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def _write_temp_vlm_config(
    conv_dir: Path,
    vlm_config: dict[str, Any],
    *,
    default_offline: bool,
    default_enable_thinking: bool | None,
) -> Path:
    """Create a 0600 temporary YAML config for pipeline.py."""
    required = ("model", "api_base", "api_key")
    missing = [
        key
        for key in required
        if not isinstance(vlm_config.get(key), str) or not str(vlm_config.get(key)).strip()
    ]
    if missing:
        raise ValueError(f"vlm_config missing required keys: {', '.join(missing)}")

    vlm_section: dict[str, Any] = {
        "model": str(vlm_config["model"]).strip(),
        "api_base": str(vlm_config["api_base"]).strip().rstrip("/"),
        "api_key": str(vlm_config["api_key"]).strip(),
    }
    enable_thinking = vlm_config.get("enable_thinking", default_enable_thinking)
    if isinstance(enable_thinking, bool):
        vlm_section["enable_thinking"] = enable_thinking

    offline_raw = vlm_config.get("offline", default_offline)
    payload: dict[str, Any] = {
        "vlm": vlm_section,
        "runtime": {"offline": bool(offline_raw)},
    }

    conv_dir.mkdir(parents=True, exist_ok=True)
    tmp_path = conv_dir / TEMP_VLM_CONFIG_NAME
    serialized = yaml.safe_dump(payload, sort_keys=False, allow_unicode=True)

    flags = os.O_WRONLY | os.O_CREAT | os.O_TRUNC
    fd = os.open(str(tmp_path), flags, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(serialized)
            handle.flush()
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise
    if sys.platform != "win32":
        os.chmod(tmp_path, 0o600)
    return tmp_path


def parse_manifest_progress(manifest_data: dict[str, Any]) -> BackgroundJobProgress:
    """Extract an 8-stage BackgroundJobProgress snapshot from run_manifest.json."""
    stages_raw = manifest_data.get("stages")
    stages: dict[str, Any] = stages_raw if isinstance(stages_raw, dict) else {}
    artifacts_raw = manifest_data.get("artifacts")
    artifacts: dict[str, Any] = artifacts_raw if isinstance(artifacts_raw, dict) else {}
    panels_raw = manifest_data.get("panels")
    panels: dict[str, Any] = panels_raw if isinstance(panels_raw, dict) else {}

    stage_total = len(PDF2MD_STAGES)
    active_stage = "queued"
    active_index = 0
    completed_count = 0

    for idx, stage_name in enumerate(PDF2MD_STAGES, start=1):
        entry = stages.get(stage_name)
        status = entry.get("status") if isinstance(entry, dict) else None
        if status == "completed":
            completed_count += 1
            active_stage = stage_name
            active_index = idx

    for idx, stage_name in enumerate(PDF2MD_STAGES, start=1):
        entry = stages.get(stage_name)
        status = entry.get("status") if isinstance(entry, dict) else None
        if status == "running":
            active_stage = stage_name
            active_index = idx
            break
    else:
        for idx, stage_name in enumerate(PDF2MD_STAGES, start=1):
            entry = stages.get(stage_name)
            status = entry.get("status") if isinstance(entry, dict) else None
            if status == "failed":
                active_stage = stage_name
                active_index = idx
                break

    expected_panels = 0
    figures = artifacts.get("figures")
    if isinstance(figures, list):
        for fig in figures:
            if isinstance(fig, dict) and isinstance(fig.get("panels"), list):
                expected_panels += len(fig["panels"])
    elif isinstance(artifacts.get("figure_panels"), dict):
        for panel_list in artifacts["figure_panels"].values():
            if isinstance(panel_list, list):
                expected_panels += len(panel_list)

    panels_done = 0
    failed_panels: list[str] = []
    for panel_name, entry in panels.items():
        if not isinstance(entry, dict):
            continue
        status = entry.get("status")
        if status == "completed":
            panels_done += 1
        elif status == "failed":
            failed_panels.append(str(panel_name))
    failed_panels.sort()

    panels_total = max(expected_panels, len(panels))
    descriptions_raw = artifacts.get("descriptions")
    descriptions_done = len(descriptions_raw) if isinstance(descriptions_raw, dict) else 0
    descriptions_total = max(expected_panels, descriptions_done) if active_stage == "descriptions" else expected_panels

    if stages.get("assemble", {}).get("status") == "completed":
        # Cap pre-publish completion at 98% so publishing (99%) -> Completed (100%) stays monotonic.
        percent = 98
    else:
        stage_weight = 100.0 / stage_total
        base_percent = completed_count * stage_weight
        if active_stage == "descriptions" and descriptions_total > 0:
            desc_status = (stages.get("descriptions") or {}).get("status")
            if desc_status != "completed":
                fraction = min(1.0, descriptions_done / descriptions_total)
                base_percent += fraction * stage_weight
                if not panels:
                    panels_done = min(descriptions_done, descriptions_total)
                    panels_total = descriptions_total
        elif active_stage == "extract" and panels_total > 0:
            extract_status = (stages.get("extract") or {}).get("status")
            if extract_status != "completed":
                fraction = min(1.0, (panels_done + len(failed_panels)) / panels_total)
                base_percent += fraction * stage_weight
        percent = max(0, min(98, int(round(base_percent))))

    if active_stage == "descriptions" and panels_total > 0:
        message = f"descriptions ({panels_done}/{panels_total} panels)"
    elif active_stage == "extract" and panels_total > 0:
        message = f"extract ({panels_done}/{panels_total} panels)"
    else:
        message = active_stage

    return BackgroundJobProgress(
        stage=active_stage,
        stage_index=active_index,
        stage_total=stage_total,
        panels_done=panels_done,
        panels_total=panels_total,
        failed_panels=failed_panels,
        message=message,
        percent=percent,
    )


def _collect_failed_panels(
    conv_dir: Path,
    manifest_data: dict[str, Any] | None,
    quality_report: dict[str, Any] | None,
) -> list[str]:
    failed: set[str] = set()
    panels_data = _read_json_safe(conv_dir / "panels_data.json") or {}
    for name, entries in panels_data.items():
        if isinstance(entries, list) and any(
            isinstance(entry, dict) and entry.get("fig_type") == "error" for entry in entries
        ):
            failed.add(str(name))

    if manifest_data:
        panels = manifest_data.get("panels")
        if isinstance(panels, dict):
            for name, entry in panels.items():
                if isinstance(entry, dict) and entry.get("status") == "failed":
                    failed.add(str(name))
        artifacts = manifest_data.get("artifacts")
        if isinstance(artifacts, dict) and isinstance(artifacts.get("figures"), list):
            for fig in artifacts["figures"]:
                if not isinstance(fig, dict):
                    continue
                for panel in fig.get("panels", []):
                    if isinstance(panel, dict) and panel.get("path"):
                        panel_name = Path(str(panel["path"])).name
                        if panel_name not in panels_data:
                            failed.add(panel_name)

    if quality_report and isinstance(quality_report.get("errors"), list):
        for err in quality_report["errors"]:
            err_str = str(err)
            lowered = err_str.lower()
            if any(lowered.startswith(prefix) for prefix in _PANEL_ERROR_PREFIXES):
                for match in re.findall(r"['\"]([^'\"]+\.(?:png|jpg|jpeg|webp|tif|tiff))['\"]", err_str):
                    failed.add(match)

    return sorted(failed)


def _locate_assembled_markdown(
    conv_dir: Path,
    manifest_data: dict[str, Any] | None,
    pdf_stem: str | None = None,
) -> Path | None:
    if manifest_data:
        artifacts = manifest_data.get("artifacts")
        if isinstance(artifacts, dict):
            assembled = artifacts.get("assembled_markdown")
            if isinstance(assembled, str) and assembled.strip():
                candidate = conv_dir / assembled
                if candidate.is_file():
                    return candidate
            paper_name = artifacts.get("paper_name")
            if isinstance(paper_name, str) and paper_name.strip():
                candidate = conv_dir / f"{paper_name}_complete.md"
                if candidate.is_file():
                    return candidate
    if pdf_stem:
        candidate = conv_dir / f"{pdf_stem}_complete.md"
        if candidate.is_file():
            return candidate
    matches = sorted(conv_dir.glob("*_complete.md"))
    return matches[0] if matches else None


def _is_panel_only_failure(
    conv_dir: Path,
    manifest_data: dict[str, Any] | None,
    quality_report: dict[str, Any] | None,
    failed_panels: list[str],
) -> bool:
    if manifest_data:
        stages = manifest_data.get("stages")
        if isinstance(stages, dict):
            parse_status = (stages.get("parse") or {}).get("status")
            if parse_status != "completed":
                return False
            for early in ("filter", "panels", "descriptions", "tables", "prepare"):
                entry = stages.get(early)
                if isinstance(entry, dict) and entry.get("status") == "failed":
                    return False

    if quality_report is not None:
        if quality_report.get("ok") is True:
            return False
        errors = quality_report.get("errors")
        if not isinstance(errors, list) or not errors:
            return False
        all_panel_errors = all(
            any(str(err).strip().lower().startswith(prefix) for prefix in _PANEL_ERROR_PREFIXES)
            for err in errors
        )
        return all_panel_errors and (bool(failed_panels) or len(errors) > 0)

    if manifest_data:
        stages = manifest_data.get("stages")
        if isinstance(stages, dict):
            extract_status = (stages.get("extract") or {}).get("status")
            if extract_status == "failed" and failed_panels:
                return True
    return False


def _redact_secrets(text: str, secrets: list[str]) -> str:
    redacted = text
    for secret in secrets:
        if secret and len(secret) >= 4:
            redacted = redacted.replace(secret, "[REDACTED]")
    return redacted


def _classify_fatal_error(
    outcome: _SubprocessOutcome,
    manifest_data: dict[str, Any] | None,
    quality_report: dict[str, Any] | None,
    secrets: list[str],
) -> str:
    if outcome.timed_out:
        return (
            "PDF conversion timed out. Try increasing converters.pdf2md.timeoutSeconds "
            "or splitting the PDF into smaller files."
        )

    combined_lower = outcome.output_tail.lower()
    if (
        outcome.returncode in (-9, 137, 3221225725)
        or any(sig in combined_lower for sig in _OOM_SIGNATURES)
    ):
        return (
            "PDF conversion ran out of memory (single-pass Docling requires ~16GB RAM). "
            "Split the input PDF into smaller parts or fall back to plain-text extraction."
        )

    if manifest_data and isinstance(manifest_data.get("stages"), dict):
        stages = manifest_data["stages"]
        for stage_name in PDF2MD_STAGES:
            entry = stages.get(stage_name)
            if isinstance(entry, dict) and entry.get("status") == "failed":
                stage_err = entry.get("error")
                if stage_err:
                    return _redact_secrets(
                        f"pdf2md failed at stage '{stage_name}': {stage_err}",
                        secrets,
                    )[:1000]

    if quality_report and isinstance(quality_report.get("errors"), list) and quality_report["errors"]:
        joined = "; ".join(str(err) for err in quality_report["errors"])
        return _redact_secrets(f"pdf2md quality gate failed: {joined}", secrets)[:1000]

    tail_lines = [line.strip() for line in outcome.output_tail.splitlines() if line.strip()]
    snippet = " | ".join(tail_lines[-5:]) if tail_lines else f"exit code {outcome.returncode}"
    return _redact_secrets(f"pdf2md failed (exit {outcome.returncode}): {snippet}", secrets)[:1000]


def _terminate_process_tree(proc: subprocess.Popen[str]) -> None:
    """Terminate a subprocess and all its descendants cleanly on Windows and POSIX."""
    if proc.poll() is not None:
        return
    if sys.platform == "win32":
        try:
            subprocess.run(
                ["taskkill", "/PID", str(proc.pid), "/T", "/F"],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                timeout=10,
                check=False,
            )
        except Exception:
            pass
        if proc.poll() is None:
            try:
                proc.terminate()
                proc.wait(timeout=3)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
    else:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGTERM)
        except Exception:
            try:
                proc.terminate()
            except Exception:
                pass
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
            except Exception:
                try:
                    proc.kill()
                except Exception:
                    pass
    try:
        proc.wait(timeout=5)
    except Exception:
        pass


def _publish_conversion(
    workspace: Path,
    source_id: str,
    conv_dir: Path,
    *,
    quality_status: str,
    failed_panels: list[str],
) -> dict[str, Any]:
    """Atomically publish *_complete.md, referenced images/, meta.json, and source registry."""
    safe_id = validate_source_id(source_id)
    root = Path(workspace).resolve()
    conv_dir = Path(conv_dir).resolve()
    raw_dir = raw_dir_for(root, safe_id)
    raw_dir.mkdir(parents=True, exist_ok=True)

    manifest_data = _read_json_safe(conv_dir / "run_manifest.json")
    quality_report = _read_json_safe(conv_dir / "quality_report.json")
    md_source = _locate_assembled_markdown(conv_dir, manifest_data)
    if md_source is None or not md_source.is_file():
        raise FileNotFoundError(f"assembled markdown not found in {conv_dir}")

    markdown_text = md_source.read_text(encoding="utf-8")
    if not markdown_text.strip():
        raise ValueError(f"assembled markdown is empty: {md_source}")

    images_dest_dir = raw_dir / "images"
    copied_images: list[str] = []
    copied_dest_map: dict[Path, str] = {}
    used_names: dict[str, Path] = {}

    def _rewrite_link(match: re.Match[str]) -> str:
        prefix, raw_link, suffix = match.group(1), match.group(2), match.group(3)
        normalized = raw_link.strip().replace("\\", "/")
        if not normalized or _URI_SCHEME_RE.match(normalized):
            return match.group(0)

        src_candidate = (conv_dir / normalized).resolve()
        try:
            src_candidate.relative_to(conv_dir)
        except ValueError:
            return match.group(0)

        if not src_candidate.is_file():
            return match.group(0)

        if src_candidate in copied_dest_map:
            return f"{prefix}{copied_dest_map[src_candidate]}{suffix}"

        images_dest_dir.mkdir(parents=True, exist_ok=True)
        rel_name = src_candidate.name
        if rel_name in used_names and used_names[rel_name] != src_candidate:
            stem = src_candidate.stem
            ext = src_candidate.suffix
            idx = 2
            while f"{stem}_{idx}{ext}" in used_names:
                idx += 1
            rel_name = f"{stem}_{idx}{ext}"
        used_names[rel_name] = src_candidate

        dest_path = images_dest_dir / rel_name
        shutil.copy2(src_candidate, dest_path)
        new_rel_link = f"images/{rel_name}"
        copied_dest_map[src_candidate] = new_rel_link
        copied_images.append(new_rel_link)
        return f"{prefix}{new_rel_link}{suffix}"

    rewritten_markdown = _IMAGE_LINK_RE.sub(_rewrite_link, markdown_text)
    md_dest = raw_dir / md_source.name
    _write_text_atomic(md_dest, rewritten_markdown)

    now_iso = datetime.now(UTC).isoformat()

    meta_path = raw_dir / "meta.json"
    existing_meta = _read_json_safe(meta_path) or {}

    pdf_sha256: str | None = None
    if isinstance(existing_meta.get("source_pdf_sha256"), str) and existing_meta["source_pdf_sha256"].strip():
        pdf_sha256 = existing_meta["source_pdf_sha256"].strip()
    elif manifest_data and isinstance(manifest_data.get("pdf"), dict):
        manifest_sha = manifest_data["pdf"].get("sha256")
        if isinstance(manifest_sha, str) and manifest_sha.strip():
            pdf_sha256 = manifest_sha.strip()
    if pdf_sha256 is None:
        pdfs = sorted(raw_dir.glob("*.pdf"))
        if pdfs:
            pdf_sha256 = _sha256_file(pdfs[0])

    quality_summary: dict[str, Any] = {}
    if quality_report:
        quality_summary = {
            "ok": bool(quality_report.get("ok")),
            "errors": list(quality_report.get("errors", [])),
            "warnings": list(quality_report.get("warnings", [])),
            "metrics": dict(quality_report.get("metrics", {})),
        }

    meta: dict[str, Any] = dict(existing_meta)
    meta["source_id"] = safe_id
    meta["converter"] = "pdf2md"
    if pdf_sha256 is not None:
        meta["source_pdf_sha256"] = pdf_sha256
    meta["markdown_file"] = md_dest.name
    meta["quality_status"] = quality_status
    meta["failed_panels"] = list(failed_panels)
    if quality_summary:
        meta["quality_summary"] = quality_summary
    meta["converted_at"] = now_iso
    _write_json_atomic(meta_path, meta)

    registry_dir = root / "data" / "runtime" / "sources"
    registry_dir.mkdir(parents=True, exist_ok=True)
    source_record_path = registry_dir / f"{safe_id}.json"
    existing_record = _read_json_safe(source_record_path) or {}

    md_bytes = md_dest.read_bytes()
    text_hash = _sha256_prefixed(md_bytes)

    stored_path = existing_record.get("stored_path")
    if not isinstance(stored_path, str) or not stored_path.strip():
        pdfs = sorted(raw_dir.glob("*.pdf"))
        stored_path = str(pdfs[0]) if pdfs else str(md_dest)

    original_name = existing_record.get("original_name")
    if not isinstance(original_name, str) or not original_name.strip():
        original_name = str(meta.get("original_name") or Path(stored_path).name)

    content_hash = existing_record.get("content_hash")
    if not isinstance(content_hash, str) or not content_hash.strip():
        content_hash = f"sha256:{pdf_sha256}" if pdf_sha256 and not pdf_sha256.startswith("sha256:") else (
            pdf_sha256 or text_hash
        )

    existing_metadata = existing_record.get("metadata")
    metadata: dict[str, Any] = dict(existing_metadata) if isinstance(existing_metadata, dict) else {}
    metadata.update(
        {
            "markdown_file": md_dest.name,
            "markdown_path": str(md_dest),
            "converter": "pdf2md",
            "quality_status": quality_status,
            "failed_panels": list(failed_panels),
            "converted_at": now_iso,
            "images_count": len(copied_images),
            "git_status": "uncommitted_converted_source",
        }
    )

    record: dict[str, Any] = dict(existing_record)
    record.update(
        {
            "source_id": safe_id,
            "source_type": str(existing_record.get("source_type") or "paper"),
            "original_name": original_name,
            "stored_path": stored_path,
            "content_hash": content_hash,
            "text_hash": text_hash,
            "status": str(existing_record.get("status") or "registered"),
            "parser_name": "pdf2md",
            "metadata": metadata,
            "created_at": str(existing_record.get("created_at") or now_iso),
        }
    )
    _write_json_atomic(source_record_path, record)

    vlm_usage: dict[str, Any] = {}
    if manifest_data and isinstance(manifest_data.get("usage"), dict):
        vlm_raw = manifest_data["usage"].get("vlm")
        if isinstance(vlm_raw, dict):
            vlm_usage = dict(vlm_raw)

    return {
        "source_id": safe_id,
        "raw_dir": str(raw_dir),
        "markdown_file": md_dest.name,
        "markdown_path": str(md_dest),
        "meta_path": str(meta_path),
        "source_record_path": str(source_record_path),
        "images_copied": copied_images,
        "quality_status": quality_status,
        "failed_panels": list(failed_panels),
        "quality_report": quality_summary,
        "vlm_usage": vlm_usage,
    }


class Pdf2MdWorker:
    """Executes the external pdf2md pipeline in an isolated subprocess."""

    def __init__(
        self,
        config: Pdf2MdConfig,
        *,
        vlm_config: dict[str, Any] | None = None,
    ) -> None:
        self.config = config
        self.vlm_config = dict(vlm_config) if vlm_config is not None else None

    @staticmethod
    def cleanup_stale_temp_configs(workspace: Path) -> int:
        """Delete stale temporary VLM config files left behind by interrupted runs."""
        return cleanup_stale_temp_configs(workspace)

    @staticmethod
    def publish_partial(
        workspace: Path,
        source_id: str,
        conv_dir: Path | None = None,
    ) -> dict[str, Any]:
        """Explicitly publish a partial_failed conversion to raw/<source_id>/."""
        target_conv = Path(conv_dir).resolve() if conv_dir is not None else conversion_dir_for(workspace, source_id)
        if not target_conv.is_dir():
            raise FileNotFoundError(f"conversion directory not found: {target_conv}")
        manifest_data = _read_json_safe(target_conv / "run_manifest.json")
        quality_report = _read_json_safe(target_conv / "quality_report.json")
        failed_panels = _collect_failed_panels(target_conv, manifest_data, quality_report)
        return _publish_conversion(
            workspace,
            source_id,
            target_conv,
            quality_status="partial",
            failed_panels=failed_panels,
        )

    def run(
        self,
        workspace: Path,
        source_id: str,
        pdf_path: Path,
        *,
        resume: bool = False,
        filter_size_kb: int | None = None,
        vlm_config: dict[str, Any] | None = None,
        progress_callback: ProgressCallback | None = None,
        cancel_event: threading.Event | None = None,
    ) -> Pdf2MdRunResult:
        """Run pipeline.py (+ automatic 1-time panel retry if needed) and evaluate quality gate."""
        safe_id = validate_source_id(source_id)
        root = Path(workspace).resolve()
        resolved_pdf = Path(pdf_path).expanduser().resolve()
        conv_dir = conversion_dir_for(root, safe_id)
        conv_dir.mkdir(parents=True, exist_ok=True)
        manifest_path = conv_dir / "run_manifest.json"
        cancel = cancel_event or threading.Event()
        effective_vlm = vlm_config if vlm_config is not None else self.vlm_config
        secrets = [str(effective_vlm["api_key"])] if effective_vlm and effective_vlm.get("api_key") else []

        if not resolved_pdf.is_file():
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.FAILED,
                source_id=safe_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=BackgroundJobProgress(stage="failed", message="Input PDF not found"),
                error_message=f"Input PDF not found: {resolved_pdf}",
            )

        pipeline_path = self.config.resolved_pipeline_path()
        if not pipeline_path.is_file():
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.FAILED,
                source_id=safe_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=BackgroundJobProgress(stage="failed", message="pipeline.py not found"),
                error_message=f"pdf2md pipeline script not found: {pipeline_path}",
            )

        tmp_config_path: Path | None = None
        try:
            if effective_vlm is not None:
                tmp_config_path = _write_temp_vlm_config(
                    conv_dir,
                    effective_vlm,
                    default_offline=self.config.offline,
                    default_enable_thinking=self.config.enable_thinking,
                )
                effective_cfg_path = tmp_config_path
            else:
                fallback_cfg = self.config.resolved_fallback_config_path()
                if fallback_cfg is None:
                    return Pdf2MdRunResult(
                        status=BackgroundJobStatus.FAILED,
                        source_id=safe_id,
                        conversion_dir=str(conv_dir),
                        manifest_path=str(manifest_path),
                        progress=BackgroundJobProgress(stage="failed", message="Missing VLM config"),
                        error_message=(
                            "No VLM configuration available: configure vlmModel in CellWiki settings "
                            "or provide config.yaml alongside pdf2md."
                        ),
                    )
                effective_cfg_path = fallback_cfg

            effective_filter_kb = (
                self.config.filter_size_kb if filter_size_kb is None else int(filter_size_kb)
            )
            cmd = [
                self.config.python_path,
                str(pipeline_path),
                str(resolved_pdf),
                "--output",
                str(conv_dir),
                "--filter-size",
                str(effective_filter_kb),
                "--config",
                str(effective_cfg_path),
            ]
            if resume:
                cmd.append("--resume")

            deadline = time.monotonic() + max(1, int(self.config.timeout_seconds))
            last_progress_holder: list[BackgroundJobProgress] = [
                BackgroundJobProgress(stage="parse", stage_index=1, message="Starting pdf2md")
            ]

            outcome = self._run_subprocess_with_polling(
                cmd,
                conv_dir=conv_dir,
                manifest_path=manifest_path,
                deadline=deadline,
                cancel_event=cancel,
                progress_callback=progress_callback,
                last_progress_holder=last_progress_holder,
            )

            # Real pipeline.py refuses non-empty output dirs (e.g. containing .vlm_config.tmp.yaml)
            # unless --overwrite is passed when not resuming.
            if (
                not resume
                and not outcome.cancelled
                and not outcome.timed_out
                and outcome.returncode != 0
                and "output directory is not empty" in outcome.output_tail.lower()
            ):
                outcome = self._run_subprocess_with_polling(
                    [*cmd, "--overwrite"],
                    conv_dir=conv_dir,
                    manifest_path=manifest_path,
                    deadline=deadline,
                    cancel_event=cancel,
                    progress_callback=progress_callback,
                    last_progress_holder=last_progress_holder,
                )

            if outcome.cancelled:
                progress = self._latest_progress(manifest_path, last_progress_holder[0])
                return Pdf2MdRunResult(
                    status=BackgroundJobStatus.CANCELLED,
                    source_id=safe_id,
                    conversion_dir=str(conv_dir),
                    manifest_path=str(manifest_path),
                    progress=progress,
                    result={"conversion_dir": str(conv_dir)},
                )

            manifest_data = _read_json_safe(manifest_path)
            quality_report = _read_json_safe(conv_dir / "quality_report.json")
            failed_panels = _collect_failed_panels(conv_dir, manifest_data, quality_report)

            retry_attempted = False
            if (
                not outcome.timed_out
                and (outcome.returncode != 0 or (quality_report and not quality_report.get("ok")))
                and _is_panel_only_failure(conv_dir, manifest_data, quality_report, failed_panels)
                and time.monotonic() < deadline
            ):
                retry_attempted = True
                retry_floor = max(last_progress_holder[0].percent, 88)
                retry_progress = BackgroundJobProgress(
                    stage="retrying_panels",
                    stage_index=len(PDF2MD_STAGES),
                    stage_total=len(PDF2MD_STAGES),
                    panels_done=last_progress_holder[0].panels_done,
                    panels_total=last_progress_holder[0].panels_total,
                    failed_panels=list(failed_panels),
                    message=f"Retrying {len(failed_panels)} failed panel(s)",
                    percent=retry_floor,
                )
                last_progress_holder[0] = retry_progress
                if progress_callback is not None:
                    progress_callback(retry_progress)

                retry_outcome = self._run_panel_retry(
                    conv_dir=conv_dir,
                    pdf_path=resolved_pdf,
                    effective_cfg_path=effective_cfg_path,
                    effective_filter_kb=effective_filter_kb,
                    using_temp_config=tmp_config_path is not None,
                    manifest_path=manifest_path,
                    deadline=deadline,
                    cancel_event=cancel,
                    progress_callback=progress_callback,
                    last_progress_holder=last_progress_holder,
                    min_percent=retry_floor,
                )
                if retry_outcome.cancelled:
                    progress = self._latest_progress(manifest_path, last_progress_holder[0])
                    return Pdf2MdRunResult(
                        status=BackgroundJobStatus.CANCELLED,
                        source_id=safe_id,
                        conversion_dir=str(conv_dir),
                        manifest_path=str(manifest_path),
                        progress=progress,
                        result={"conversion_dir": str(conv_dir), "retry_attempted": True},
                    )
                if retry_outcome.timed_out:
                    outcome = retry_outcome

                manifest_data = _read_json_safe(manifest_path)
                quality_report = _read_json_safe(conv_dir / "quality_report.json")
                failed_panels = _collect_failed_panels(conv_dir, manifest_data, quality_report)

            final_progress = self._latest_progress(manifest_path, last_progress_holder[0])
            if final_progress.percent < last_progress_holder[0].percent:
                final_progress = final_progress.model_copy(
                    update={"percent": last_progress_holder[0].percent}
                )
            md_path = _locate_assembled_markdown(conv_dir, manifest_data, pdf_stem=resolved_pdf.stem)
            has_valid_markdown = bool(
                md_path is not None and md_path.is_file() and md_path.read_text(encoding="utf-8").strip()
            )

            # Quality Gate 1: Full pass -> publish atomically to raw/<source_id>/
            if (
                not outcome.timed_out
                and quality_report is not None
                and quality_report.get("ok") is True
                and has_valid_markdown
            ):
                publishing_progress = BackgroundJobProgress(
                    stage="publishing",
                    stage_index=len(PDF2MD_STAGES),
                    stage_total=len(PDF2MD_STAGES),
                    panels_done=final_progress.panels_done,
                    panels_total=final_progress.panels_total,
                    failed_panels=[],
                    message="Publishing converted markdown to raw/",
                    percent=min(99, max(99, final_progress.percent)),
                )
                if progress_callback is not None:
                    progress_callback(publishing_progress)

                published = _publish_conversion(
                    root,
                    safe_id,
                    conv_dir,
                    quality_status="passed",
                    failed_panels=[],
                )
                published["retry_attempted"] = retry_attempted
                done_progress = BackgroundJobProgress(
                    stage="assemble",
                    stage_index=len(PDF2MD_STAGES),
                    stage_total=len(PDF2MD_STAGES),
                    panels_done=final_progress.panels_done,
                    panels_total=final_progress.panels_total,
                    failed_panels=[],
                    message="Completed",
                    percent=100,
                )
                if progress_callback is not None:
                    progress_callback(done_progress)
                return Pdf2MdRunResult(
                    status=BackgroundJobStatus.SUCCEEDED,
                    source_id=safe_id,
                    conversion_dir=str(conv_dir),
                    manifest_path=str(manifest_path),
                    progress=done_progress,
                    result=published,
                )

            # Quality Gate 2: Panel-only failure with valid markdown -> partial_failed (do not publish)
            if (
                not outcome.timed_out
                and has_valid_markdown
                and _is_panel_only_failure(conv_dir, manifest_data, quality_report, failed_panels)
            ):
                partial_progress = BackgroundJobProgress(
                    stage="partial_failed",
                    stage_index=len(PDF2MD_STAGES),
                    stage_total=len(PDF2MD_STAGES),
                    panels_done=final_progress.panels_done,
                    panels_total=final_progress.panels_total,
                    failed_panels=list(failed_panels),
                    message=f"Partial failure: {len(failed_panels)} panel(s) failed",
                    percent=final_progress.percent,
                )
                vlm_usage = (
                    dict(manifest_data["usage"]["vlm"])
                    if manifest_data
                    and isinstance(manifest_data.get("usage"), dict)
                    and isinstance(manifest_data["usage"].get("vlm"), dict)
                    else {}
                )
                return Pdf2MdRunResult(
                    status=BackgroundJobStatus.PARTIAL_FAILED,
                    source_id=safe_id,
                    conversion_dir=str(conv_dir),
                    manifest_path=str(manifest_path),
                    progress=partial_progress,
                    result={
                        "source_id": safe_id,
                        "conversion_dir": str(conv_dir),
                        "markdown_path": str(md_path),
                        "quality_status": "partial_failed",
                        "failed_panels": list(failed_panels),
                        "quality_report": quality_report or {},
                        "retry_attempted": retry_attempted,
                        "vlm_usage": vlm_usage,
                    },
                    error_message=(
                        f"{len(failed_panels)} panel(s) failed after retry: "
                        f"{', '.join(failed_panels[:5])}"
                        + (" ..." if len(failed_panels) > 5 else "")
                    ),
                )

            # Quality Gate 3: Fatal error
            error_message = _classify_fatal_error(outcome, manifest_data, quality_report, secrets)
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.FAILED,
                source_id=safe_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=final_progress,
                result={
                    "source_id": safe_id,
                    "conversion_dir": str(conv_dir),
                    "quality_report": quality_report or {},
                    "failed_panels": list(failed_panels),
                    "retry_attempted": retry_attempted,
                },
                error_message=error_message,
            )
        except Exception as exc:
            msg = _redact_secrets(str(exc), secrets)
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.FAILED,
                source_id=safe_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=BackgroundJobProgress(stage="failed", message="Worker error"),
                error_message=msg[:1000],
            )
        finally:
            if tmp_config_path is not None:
                tmp_config_path.unlink(missing_ok=True)

    def _run_panel_retry(
        self,
        *,
        conv_dir: Path,
        pdf_path: Path,
        effective_cfg_path: Path,
        effective_filter_kb: int,
        using_temp_config: bool,
        manifest_path: Path,
        deadline: float,
        cancel_event: threading.Event,
        progress_callback: ProgressCallback | None,
        last_progress_holder: list[BackgroundJobProgress],
        min_percent: int = 88,
    ) -> _SubprocessOutcome:
        retry_path = self.config.resolved_retry_path()
        if retry_path.is_file():
            retry_cmd = [
                self.config.python_path,
                str(retry_path),
                str(conv_dir),
                "--config",
                str(effective_cfg_path),
            ]
            outcome = self._run_subprocess_with_polling(
                retry_cmd,
                conv_dir=conv_dir,
                manifest_path=manifest_path,
                deadline=deadline,
                cancel_event=cancel_event,
                progress_callback=progress_callback,
                last_progress_holder=last_progress_holder,
                stage_override="retrying_panels",
                min_percent=min_percent,
            )
            # Fallback if an external retry_failures.py version does not accept --config
            if (
                not outcome.cancelled
                and not outcome.timed_out
                and outcome.returncode == 2
                and "unrecognized arguments" in outcome.output_tail.lower()
                and "--config" in outcome.output_tail.lower()
            ):
                if using_temp_config:
                    fallback_cmd = [
                        self.config.python_path,
                        str(self.config.resolved_pipeline_path()),
                        str(pdf_path),
                        "--output",
                        str(conv_dir),
                        "--filter-size",
                        str(effective_filter_kb),
                        "--config",
                        str(effective_cfg_path),
                        "--resume",
                    ]
                else:
                    fallback_cmd = [
                        self.config.python_path,
                        str(retry_path),
                        str(conv_dir),
                    ]
                return self._run_subprocess_with_polling(
                    fallback_cmd,
                    conv_dir=conv_dir,
                    manifest_path=manifest_path,
                    deadline=deadline,
                    cancel_event=cancel_event,
                    progress_callback=progress_callback,
                    last_progress_holder=last_progress_holder,
                    stage_override="retrying_panels",
                    min_percent=min_percent,
                )
            return outcome

        # If retry_failures.py does not exist, fall back to pipeline.py --resume
        fallback_cmd = [
            self.config.python_path,
            str(self.config.resolved_pipeline_path()),
            str(pdf_path),
            "--output",
            str(conv_dir),
            "--filter-size",
            str(effective_filter_kb),
            "--config",
            str(effective_cfg_path),
            "--resume",
        ]
        return self._run_subprocess_with_polling(
            fallback_cmd,
            conv_dir=conv_dir,
            manifest_path=manifest_path,
            deadline=deadline,
            cancel_event=cancel_event,
            progress_callback=progress_callback,
            last_progress_holder=last_progress_holder,
            stage_override="retrying_panels",
            min_percent=min_percent,
        )

    def _run_subprocess_with_polling(
        self,
        cmd: list[str],
        *,
        conv_dir: Path,
        manifest_path: Path,
        deadline: float,
        cancel_event: threading.Event,
        progress_callback: ProgressCallback | None,
        last_progress_holder: list[BackgroundJobProgress],
        stage_override: str | None = None,
        min_percent: int = 0,
    ) -> _SubprocessOutcome:
        popen_kwargs: dict[str, Any] = {
            "cwd": str(conv_dir),
            "stdout": subprocess.PIPE,
            "stderr": subprocess.STDOUT,
            "text": True,
            "encoding": "utf-8",
            "errors": "replace",
        }
        if self.config.extra_env:
            popen_kwargs["env"] = {**os.environ, **self.config.extra_env}
        if sys.platform == "win32":
            popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
        else:
            popen_kwargs["start_new_session"] = True

        proc = subprocess.Popen(cmd, **popen_kwargs)
        output_lines: deque[str] = deque(maxlen=200)

        def _drain_stdout() -> None:
            assert proc.stdout is not None
            try:
                for line in proc.stdout:
                    output_lines.append(line.rstrip("\r\n"))
            except Exception:
                pass
            finally:
                try:
                    proc.stdout.close()
                except Exception:
                    pass

        reader = threading.Thread(target=_drain_stdout, name="pdf2md-stdout-drain", daemon=True)
        reader.start()

        poll_interval = max(0.02, float(self.config.poll_interval_seconds))
        next_poll = time.monotonic()
        last_emitted: BackgroundJobProgress | None = None
        high_water = max(int(min_percent), int(last_progress_holder[0].percent))
        timed_out = False
        cancelled = False

        def _normalize_progress(raw_manifest: dict[str, Any]) -> BackgroundJobProgress:
            nonlocal high_water
            parsed = parse_manifest_progress(raw_manifest)
            if stage_override == "retrying_panels" and parsed.stage != "assemble":
                retry_pct = high_water
                if parsed.panels_total > 0:
                    ratio = min(1.0, parsed.panels_done / parsed.panels_total)
                    retry_pct = max(high_water, min(95, 88 + int(round(ratio * 7))))
                retry_msg = (
                    f"Retrying panels ({parsed.panels_done}/{parsed.panels_total} done, "
                    f"{len(parsed.failed_panels)} remaining)"
                    if parsed.panels_total > 0
                    else "Retrying failed panels"
                )
                parsed = parsed.model_copy(
                    update={
                        "stage": "retrying_panels",
                        "stage_index": len(PDF2MD_STAGES),
                        "message": retry_msg,
                        "percent": retry_pct,
                    }
                )
            if parsed.percent < high_water:
                parsed = parsed.model_copy(update={"percent": high_water})
            high_water = max(high_water, parsed.percent)
            return parsed

        try:
            while True:
                if cancel_event.is_set():
                    cancelled = True
                    _terminate_process_tree(proc)
                    break

                now = time.monotonic()
                if now >= deadline:
                    timed_out = True
                    _terminate_process_tree(proc)
                    break

                if now >= next_poll:
                    manifest_data = _read_json_safe(manifest_path)
                    if manifest_data is not None:
                        progress = _normalize_progress(manifest_data)
                        last_progress_holder[0] = progress
                        if progress != last_emitted:
                            last_emitted = progress
                            if progress_callback is not None:
                                progress_callback(progress)
                    next_poll = now + poll_interval

                if proc.poll() is not None:
                    break

                sleep_slice = min(0.05, poll_interval, max(0.01, deadline - time.monotonic()))
                cancel_event.wait(timeout=sleep_slice)
        finally:
            if proc.poll() is None:
                _terminate_process_tree(proc)
            reader.join(timeout=2.0)

        # Final manifest read after process exits so last stage update is never missed
        if not cancelled:
            manifest_data = _read_json_safe(manifest_path)
            if manifest_data is not None:
                progress = _normalize_progress(manifest_data)
                last_progress_holder[0] = progress
                if progress != last_emitted and progress_callback is not None:
                    progress_callback(progress)

        return _SubprocessOutcome(
            returncode=proc.returncode,
            output_tail="\n".join(output_lines),
            timed_out=timed_out,
            cancelled=cancelled,
        )

    @staticmethod
    def _latest_progress(
        manifest_path: Path,
        fallback: BackgroundJobProgress,
    ) -> BackgroundJobProgress:
        manifest_data = _read_json_safe(manifest_path)
        if manifest_data is not None:
            return parse_manifest_progress(manifest_data)
        return fallback


__all__ = [
    "Pdf2MdConfig",
    "Pdf2MdRunResult",
    "Pdf2MdWorker",
    "ProgressCallback",
    "TEMP_VLM_CONFIG_NAME",
    "cleanup_stale_temp_configs",
    "conversion_dir_for",
    "is_valid_run_manifest",
    "parse_manifest_progress",
    "raw_dir_for",
    "validate_source_id",
]
