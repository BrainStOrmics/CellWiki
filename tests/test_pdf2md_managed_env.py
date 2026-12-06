"""Tests for bundled pdf2md scripts, managed uv venv, three-tier discovery, API, and CLI."""

from __future__ import annotations

import json
import sys
import threading
import time
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from cellwiki import product_cli
from cellwiki.api.app import create_app
from cellwiki.domain.jobs import BackgroundJobKind, BackgroundJobProgress, BackgroundJobStatus
from cellwiki.domain.settings import Pdf2MdConverterSettings
from cellwiki.services.pdf2md_env import (
    ENV_META_FILENAME,
    HF_MIRROR_URL,
    PYTORCH_CPU_INDEX_URL,
    Pdf2MdEnvironmentManager,
    ensure_bundled_scripts,
    managed_models_dir,
    managed_python_executable,
    managed_venv_dir,
    resolve_pdf2md_paths,
)


def _create_fake_venv_python(config_dir: Path) -> Path:
    py_path = managed_python_executable(config_dir)
    py_path.parent.mkdir(parents=True, exist_ok=True)
    py_path.write_text("#!/bin/sh\necho fake python\n", encoding="utf-8")
    py_path.chmod(0o755)
    return py_path


def test_bundled_scripts_exist_and_extract_when_frozen(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg_dir = tmp_path / "cellwiki_cfg"
    bundle_dir = ensure_bundled_scripts(cfg_dir)
    assert bundle_dir is not None
    assert (bundle_dir / "examples" / "pipeline.py").is_file()
    assert (bundle_dir / "examples" / "retry_failures.py").is_file()
    assert (bundle_dir / "examples" / "assemble_md.py").is_file()
    assert (bundle_dir / "examples" / "run_manifest.py").is_file()
    assert (bundle_dir / "examples" / "vlm_client.py").is_file()
    assert (bundle_dir / "references" / "figure_rules.md").is_file()
    assert not (bundle_dir / "config.yaml").exists()
    assert not (bundle_dir / "__init__.py").exists()

    # Simulate frozen PyInstaller _MEIPASS extraction into config_dir/converters/pdf2md/<fp>/
    fake_meipass = tmp_path / "meipass"
    frozen_bundle = fake_meipass / "cellwiki" / "converters" / "pdf2md_bundle"
    (frozen_bundle / "examples").mkdir(parents=True)
    (frozen_bundle / "references").mkdir(parents=True)
    (frozen_bundle / "examples" / "pipeline.py").write_text("print('frozen')\n", encoding="utf-8")
    (frozen_bundle / "examples" / "retry_failures.py").write_text("print('retry')\n", encoding="utf-8")
    (frozen_bundle / "references" / "figure_rules.md").write_text("# rules\n", encoding="utf-8")

    monkeypatch.setattr(sys, "frozen", True, raising=False)
    monkeypatch.setattr(sys, "_MEIPASS", str(fake_meipass), raising=False)

    extracted = ensure_bundled_scripts(cfg_dir)
    assert extracted is not None
    assert extracted != frozen_bundle
    assert cfg_dir in extracted.parents
    assert (extracted / "examples" / "pipeline.py").read_text(encoding="utf-8") == "print('frozen')\n"
    assert (extracted / "references" / "figure_rules.md").read_text(encoding="utf-8") == "# rules\n"


def test_three_tier_path_resolution_custom_managed_none(tmp_path: Path) -> None:
    cfg_dir = tmp_path / "home_cfg"

    # Tier 3 (none for python) + Tier 2 (bundled for pipeline/retry)
    res_none = resolve_pdf2md_paths(Pdf2MdConverterSettings(), config_dir=cfg_dir)
    assert res_none.python_path == ""
    assert res_none.python_source == "none"
    assert res_none.pipeline_source == "bundled"
    assert res_none.retry_source == "bundled"
    assert Path(res_none.pipeline_path).is_file()
    assert res_none.extra_env == {}

    # Tier 2 (managed venv) + use_hf_mirror=True isolates HF_HOME & sets HF_ENDPOINT
    managed_py = _create_fake_venv_python(cfg_dir)
    res_managed = resolve_pdf2md_paths(
        Pdf2MdConverterSettings(enabled=True, use_hf_mirror=True),
        config_dir=cfg_dir,
    )
    assert Path(res_managed.python_path).resolve() == managed_py.resolve()
    assert res_managed.python_source == "managed"
    assert res_managed.pipeline_source == "bundled"
    assert res_managed.extra_env["HF_HOME"].startswith(str(managed_models_dir(cfg_dir)))
    assert res_managed.extra_env["HF_ENDPOINT"] == HF_MIRROR_URL

    # Tier 1 (custom python override + empty pipeline uses bundled pipeline without managed env)
    custom_py = tmp_path / "conda_py"
    custom_py.write_text("#!/bin/sh\n", encoding="utf-8")
    res_custom = resolve_pdf2md_paths(
        Pdf2MdConverterSettings(enabled=True, python_path=str(custom_py)),
        config_dir=cfg_dir,
    )
    assert res_custom.python_path == str(custom_py)
    assert res_custom.python_source == "custom"
    assert res_custom.pipeline_source == "bundled"
    assert res_custom.extra_env == {}


def test_environment_manager_install_cpu_cuda_cancel_and_uninstall(tmp_path: Path) -> None:
    cfg_dir = tmp_path / "home_cfg"
    commands: list[tuple[list[str], dict[str, str]]] = []
    progress_events: list[BackgroundJobProgress] = []

    def fake_runner(
        cmd: list[str], env_overrides: dict[str, str], cancel: threading.Event
    ) -> tuple[int, str]:
        commands.append((list(cmd), dict(env_overrides)))
        if len(cmd) >= 2 and cmd[1] == "venv":
            _create_fake_venv_python(cfg_dir)
        return 0, "ok"

    mgr = Pdf2MdEnvironmentManager(
        cfg_dir,
        runner=fake_runner,
        uv_finder=lambda: "/usr/bin/uv",
    )
    initial = mgr.status()
    assert initial["state"] == "not_installed"
    assert initial["uv_available"] is True

    installed = mgr.install(
        use_hf_mirror=True,
        device="cpu",
        pre_download_models=True,
        progress_callback=progress_events.append,
    )
    assert installed["state"] == "ready"
    assert installed["device"] == "cpu"
    assert installed["models_downloaded"] is True
    assert installed["use_hf_mirror"] is True
    assert (managed_venv_dir(cfg_dir) / ENV_META_FILENAME).is_file()
    assert [e.stage for e in progress_events][-1] == "verify"

    # Verify CPU PyTorch index URL was enforced and HF_ENDPOINT mirror set on model download
    assert any(PYTORCH_CPU_INDEX_URL in cmd and "torch" in cmd for cmd, _ in commands)
    assert any(
        env.get("HF_ENDPOINT") == HF_MIRROR_URL
        and "HF_HOME" in env
        for _, env in commands
    )

    # CUDA install skips CPU PyTorch index URL
    commands.clear()
    cuda_status = mgr.install(device="cuda", pre_download_models=False)
    assert cuda_status["device"] == "cuda"
    assert cuda_status["models_downloaded"] is False
    assert not any(PYTORCH_CPU_INDEX_URL in cmd for cmd, _ in commands)

    # Uninstall frees managed venv & models
    models_file = managed_models_dir(cfg_dir) / "dummy.bin"
    models_file.parent.mkdir(parents=True, exist_ok=True)
    models_file.write_bytes(b"12345678")
    uninstalled = mgr.uninstall()
    assert uninstalled["uninstalled"] is True
    assert uninstalled["freed_bytes"] >= 8
    assert uninstalled["status"]["state"] == "not_installed"
    assert not managed_venv_dir(cfg_dir).exists()
    assert not managed_models_dir(cfg_dir).exists()


def test_converter_rest_api_install_conflict_and_uninstall(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    ws = tmp_path / "kb"
    ws.mkdir()
    cfg_dir = tmp_path / "cfg"
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(cfg_dir))

    start_gate = threading.Event()
    finish_gate = threading.Event()

    def slow_install(
        self: Pdf2MdEnvironmentManager,
        *,
        use_hf_mirror: bool = False,
        device: str = "cpu",
        pre_download_models: bool = True,
        progress_callback=None,
        cancel_event=None,
    ) -> dict:
        if progress_callback is not None:
            progress_callback(
                BackgroundJobProgress(
                    stage="install_deps",
                    stage_index=3,
                    stage_total=5,
                    message="Installing deps",
                    percent=45,
                )
            )
        start_gate.set()
        finish_gate.wait(timeout=5.0)
        _create_fake_venv_python(self.config_dir)
        return self.status()

    monkeypatch.setattr(Pdf2MdEnvironmentManager, "install", slow_install)

    app = create_app(ws, config_dir=cfg_dir)
    with TestClient(app) as client:
        status_before = client.get("/api/converters/pdf2md/status")
        assert status_before.status_code == 200
        assert status_before.json()["state"] == "not_installed"
        assert status_before.json()["resolved"]["pipeline_source"] == "bundled"

        resp = client.post(
            "/api/converters/pdf2md/install",
            json={"use_hf_mirror": True, "device": "cpu", "auto_enable": True},
        )
        assert resp.status_code == 202
        job = resp.json()
        assert job["kind"] == BackgroundJobKind.PDF2MD_SETUP.value
        job_id = job["job_id"]

        assert start_gate.wait(timeout=3.0)

        # Concurrent install & uninstall are blocked with 409 while setup runs
        dup = client.post("/api/converters/pdf2md/install", json={})
        assert dup.status_code == 409
        blocked_uninstall = client.post("/api/converters/pdf2md/uninstall")
        assert blocked_uninstall.status_code == 409

        installing_status = client.get("/api/converters/pdf2md/status")
        assert installing_status.status_code == 200
        assert installing_status.json()["state"] == "installing"
        assert installing_status.json()["active_job_id"] == job_id

        finish_gate.set()

        # Poll job until succeeded
        final_job = None
        for _ in range(40):
            polled = client.get(f"/api/jobs/{job_id}")
            assert polled.status_code == 200
            final_job = polled.json()
            if final_job["status"] == BackgroundJobStatus.SUCCEEDED.value:
                break
            time.sleep(0.05)
        assert final_job is not None
        assert final_job["status"] == BackgroundJobStatus.SUCCEEDED.value

        # auto_enable persisted converters.pdf2md.enabled=true and use_hf_mirror=true
        settings_res = client.get("/api/settings").json()
        assert settings_res["converters"]["pdf2md"]["enabled"] is True
        assert settings_res["converters"]["pdf2md"]["use_hf_mirror"] is True

        ready_status = client.get("/api/converters/pdf2md/status").json()
        assert ready_status["state"] == "ready"
        assert ready_status["resolved"]["python_source"] == "managed"

        # Uninstall cleans environment & resets auto-enabled flag when no custom python_path
        uninstalled = client.post("/api/converters/pdf2md/uninstall")
        assert uninstalled.status_code == 200
        assert uninstalled.json()["uninstalled"] is True
        settings_after = client.get("/api/settings").json()
        assert settings_after["converters"]["pdf2md"]["enabled"] is False


def test_product_cli_converter_commands(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    cfg_dir = tmp_path / "cli_cfg"
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(cfg_dir))

    def fake_install(
        self: Pdf2MdEnvironmentManager,
        *,
        use_hf_mirror: bool = False,
        device: str = "cpu",
        pre_download_models: bool = True,
        progress_callback=None,
        cancel_event=None,
    ) -> dict:
        _create_fake_venv_python(self.config_dir)
        return {
            **self.status(),
            "device": device,
            "use_hf_mirror": use_hf_mirror,
            "models_downloaded": pre_download_models,
        }

    monkeypatch.setattr(Pdf2MdEnvironmentManager, "install", fake_install)

    product_cli.main(["converter", "install", "--mirror", "--cuda", "--skip-models"])
    out_install = capsys.readouterr().out
    assert "CUDA" in out_install

    product_cli.main(["converter", "status", "--json"])
    status_json = json.loads(capsys.readouterr().out)
    assert status_json["resolved"]["python_source"] == "managed"

    product_cli.main(["converter", "uninstall"])
    out_uninstall = capsys.readouterr().out
    assert "Removed managed pdf2md environment" in out_uninstall
