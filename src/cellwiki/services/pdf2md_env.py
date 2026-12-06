# =============================================================================
# 受管 PDF2MD 环境管理器与三级路径自动发现
# =============================================================================
# - 收编的静态脚本位于 src/cellwiki/converters/pdf2md_bundle/；开发态直接引用源码树，
#   PyInstaller 冻结态按内容指纹原子释放至 <config_dir>/converters/pdf2md/<fp>/。
# - 受管 venv 与模型缓存隔离在 <config_dir>/venvs/pdf2md 与 <config_dir>/models/pdf2md。
# - 三级自动发现：用户手动覆盖（custom） > 受管环境（managed）/内置脚本（bundled） > 未安装。
# - 主进程永不 import docling/torch/figpanel/cv2/fitz，所有重型探测与安装都在子进程完成。
# =============================================================================

"""Managed pdf2md virtual environment, bundled script extraction, and path discovery."""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import sys
import threading
import time
from collections import deque
from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Literal

from cellwiki.domain.jobs import (
    PDF2MD_SETUP_STAGES,
    BackgroundJob,
    BackgroundJobProgress,
)
from cellwiki.domain.settings import Pdf2MdConverterSettings
from cellwiki.services.pdf2md_worker import _terminate_process_tree

ProgressCallback = Callable[[BackgroundJobProgress], None]
CommandRunner = Callable[
    [list[str], dict[str, str], threading.Event],
    tuple[int, str],
]

ENV_META_FILENAME = "cellwiki_pdf2md_meta.json"
HF_MIRROR_URL = "https://hf-mirror.com"
PYTORCH_CPU_INDEX_URL = "https://download.pytorch.org/whl/cpu"
PDF2MD_CORE_PACKAGES: tuple[str, ...] = (
    "docling",
    "pymupdf",
    "Pillow",
    "requests",
    "numpy",
    "PyYAML",
    "figpanel",
    "opencv-python-headless",
)

_VERIFY_SNIPPET = (
    "import docling, figpanel, fitz, PIL, yaml, numpy, requests; print('OK')"
)
_PRE_DOWNLOAD_SNIPPET = """
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

pipeline_opts = PdfPipelineOptions(
    do_ocr=False,
    do_table_structure=True,
    generate_picture_images=False,
)
DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_opts)
    }
)

import figpanel
try:
    figpanel.detect("__nonexistent__.png")
except Exception:
    pass
print("MODELS_OK")
""".strip()


class Pdf2MdSetupCancelledError(RuntimeError):
    """Raised internally when a pdf2md environment installation is cancelled."""


class Pdf2MdSetupError(RuntimeError):
    """Raised when a pdf2md environment installation step fails."""


@dataclass(frozen=True, slots=True)
class ResolvedPdf2MdPaths:
    """Three-tier resolution result for pdf2md executable, scripts, and isolated env."""

    python_path: str
    pipeline_path: str
    retry_path: str
    python_source: Literal["custom", "managed", "none"]
    pipeline_source: Literal["custom", "bundled", "none"]
    retry_source: Literal["custom", "bundled", "inferred", "none"]
    extra_env: dict[str, str] = field(default_factory=dict)


def managed_venv_dir(config_dir: Path) -> Path:
    """Return `~/.cellwiki/venvs/pdf2md`."""
    return Path(config_dir).expanduser().resolve() / "venvs" / "pdf2md"


def managed_python_executable(config_dir: Path) -> Path:
    """Return expected python executable path inside the managed pdf2md venv."""
    venv_dir = managed_venv_dir(config_dir)
    if sys.platform == "win32":
        return venv_dir / "Scripts" / "python.exe"
    return venv_dir / "bin" / "python"


def managed_models_dir(config_dir: Path) -> Path:
    """Return `~/.cellwiki/models/pdf2md`."""
    return Path(config_dir).expanduser().resolve() / "models" / "pdf2md"


def _bundled_source_root() -> Path | None:
    """Locate bundled pdf2md scripts in the package tree or frozen `_MEIPASS`."""
    candidates: list[Path] = []
    if getattr(sys, "frozen", False):
        meipass = getattr(sys, "_MEIPASS", None)
        if isinstance(meipass, str) and meipass:
            candidates.append(Path(meipass) / "cellwiki" / "converters" / "pdf2md_bundle")
    pkg_dir = Path(__file__).resolve().parents[1] / "converters" / "pdf2md_bundle"
    candidates.append(pkg_dir)

    for candidate in candidates:
        if (candidate / "examples" / "pipeline.py").is_file() and (
            candidate / "references" / "figure_rules.md"
        ).is_file():
            return candidate
    return None


def _bundle_fingerprint(bundle_root: Path) -> str:
    digest = hashlib.sha256()
    for rel in sorted(p.relative_to(bundle_root).as_posix() for p in bundle_root.rglob("*") if p.is_file()):
        if "__pycache__" in rel:
            continue
        digest.update(rel.encode("utf-8"))
        digest.update(b"\x00")
        digest.update((bundle_root / rel).read_bytes())
        digest.update(b"\x00")
    return digest.hexdigest()[:12]


def ensure_bundled_scripts(config_dir: Path) -> Path | None:
    """Return a stable directory containing `examples/pipeline.py` and `references/figure_rules.md`.

    - Source/dev installs point directly into `src/cellwiki/converters/pdf2md_bundle` so script
      edits apply immediately.
    - Frozen PyInstaller runs atomically extract the bundle into
      `<config_dir>/converters/pdf2md/<fingerprint>/` so subprocesses never depend on `_MEIPASS`.
    """
    source_root = _bundled_source_root()
    if source_root is None:
        return None
    if not getattr(sys, "frozen", False):
        return source_root

    fingerprint = _bundle_fingerprint(source_root)
    target_dir = (
        Path(config_dir).expanduser().resolve()
        / "converters"
        / "pdf2md"
        / fingerprint
    )
    marker = target_dir / ".bundle_complete"
    if (
        marker.is_file()
        and (target_dir / "examples" / "pipeline.py").is_file()
        and (target_dir / "references" / "figure_rules.md").is_file()
    ):
        return target_dir

    target_dir.parent.mkdir(parents=True, exist_ok=True)
    staging = target_dir.parent / f".staging_{fingerprint}_{os.getpid()}"
    if staging.exists():
        shutil.rmtree(staging, ignore_errors=True)
    try:
        shutil.copytree(
            source_root,
            staging,
            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
        )
        (staging / ".bundle_complete").write_text(fingerprint, encoding="utf-8")
        if target_dir.exists():
            shutil.rmtree(target_dir, ignore_errors=True)
        staging.replace(target_dir)
    finally:
        if staging.exists():
            shutil.rmtree(staging, ignore_errors=True)
    return target_dir


def find_uv_binary() -> str | None:
    """Locate a `uv` executable via CELLWIKI_UV_BIN, sidecar sibling, PATH, or standard user dirs."""
    env_uv = os.getenv("CELLWIKI_UV_BIN", "").strip()
    if env_uv:
        candidate = Path(env_uv).expanduser()
        if candidate.is_file():
            return str(candidate.resolve())

    exe_name = "uv.exe" if sys.platform == "win32" else "uv"
    sibling = Path(sys.executable).resolve().parent / exe_name
    if sibling.is_file():
        return str(sibling)

    which_uv = shutil.which("uv")
    if which_uv:
        resolved = Path(which_uv).expanduser().resolve()
        if resolved.is_file():
            return str(resolved)

    home = Path.home()
    for candidate in (
        home / ".local" / "bin" / exe_name,
        home / ".cargo" / "bin" / exe_name,
    ):
        if candidate.is_file():
            return str(candidate.resolve())
    return None


def _dir_size_bytes(path: Path) -> int:
    if not path.exists():
        return 0
    total = 0
    try:
        for root_str, _dirs, files in os.walk(path):
            root_path = Path(root_str)
            for name in files:
                try:
                    total += (root_path / name).lstat().st_size
                except OSError:
                    continue
    except OSError:
        return total
    return total


def _isolated_model_env(
    config_dir: Path,
    *,
    use_hf_mirror: bool,
    base_env: Mapping[str, str] | None = None,
) -> dict[str, str]:
    models_root = managed_models_dir(config_dir)
    env_map: dict[str, str] = {
        "HF_HOME": str(models_root / "huggingface"),
        "TORCH_HOME": str(models_root / "torch"),
        "YOLO_CONFIG_DIR": str(models_root / "ultralytics"),
        "HF_HUB_DISABLE_SYMLINKS_WARNING": "1",
    }
    existing = os.environ if base_env is None else base_env
    if use_hf_mirror and not str(existing.get("HF_ENDPOINT", "")).strip():
        env_map["HF_ENDPOINT"] = HF_MIRROR_URL
    return env_map


def resolve_pdf2md_paths(
    cfg: Pdf2MdConverterSettings,
    *,
    config_dir: Path,
) -> ResolvedPdf2MdPaths:
    """Resolve effective python/pipeline/retry paths across custom -> managed/bundled -> none."""
    raw_python = cfg.python_path.strip()
    raw_pipeline = cfg.pipeline_path.strip()
    raw_retry = cfg.retry_path.strip()

    if raw_python:
        python_path = raw_python
        python_source: Literal["custom", "managed", "none"] = "custom"
    else:
        managed_py = managed_python_executable(config_dir)
        if managed_py.is_file():
            python_path = str(managed_py.resolve())
            python_source = "managed"
        else:
            python_path = ""
            python_source = "none"

    bundle_dir = ensure_bundled_scripts(config_dir)
    if raw_pipeline:
        pipeline_path = raw_pipeline
        pipeline_source: Literal["custom", "bundled", "none"] = "custom"
    elif bundle_dir is not None and (bundle_dir / "examples" / "pipeline.py").is_file():
        pipeline_path = str((bundle_dir / "examples" / "pipeline.py").resolve())
        pipeline_source = "bundled"
    else:
        pipeline_path = ""
        pipeline_source = "none"

    if raw_retry:
        retry_path = raw_retry
        retry_source: Literal["custom", "bundled", "inferred", "none"] = "custom"
    elif pipeline_path:
        sibling_retry = Path(pipeline_path).expanduser().parent / "retry_failures.py"
        if pipeline_source == "bundled" and sibling_retry.is_file():
            retry_path = str(sibling_retry.resolve())
            retry_source = "bundled"
        else:
            retry_path = str(sibling_retry)
            retry_source = "inferred"
    else:
        retry_path = ""
        retry_source = "none"

    extra_env: dict[str, str] = {}
    if python_source == "managed":
        extra_env = _isolated_model_env(
            config_dir,
            use_hf_mirror=bool(cfg.use_hf_mirror),
        )

    return ResolvedPdf2MdPaths(
        python_path=python_path,
        pipeline_path=pipeline_path,
        retry_path=retry_path,
        python_source=python_source,
        pipeline_source=pipeline_source,
        retry_source=retry_source,
        extra_env=extra_env,
    )


def _default_subprocess_runner(
    cmd: list[str],
    env_overrides: dict[str, str],
    cancel_event: threading.Event,
) -> tuple[int, str]:
    merged_env = {**os.environ, **env_overrides}
    popen_kwargs: dict[str, Any] = {
        "stdout": subprocess.PIPE,
        "stderr": subprocess.STDOUT,
        "text": True,
        "encoding": "utf-8",
        "errors": "replace",
        "env": merged_env,
    }
    if sys.platform == "win32":
        popen_kwargs["creationflags"] = subprocess.CREATE_NEW_PROCESS_GROUP
    else:
        popen_kwargs["start_new_session"] = True

    proc = subprocess.Popen(cmd, **popen_kwargs)
    output_lines: deque[str] = deque(maxlen=150)

    def _drain() -> None:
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

    reader = threading.Thread(target=_drain, name="pdf2md-env-drain", daemon=True)
    reader.start()

    try:
        while proc.poll() is None:
            if cancel_event.is_set():
                _terminate_process_tree(proc)
                raise Pdf2MdSetupCancelledError("PDF2MD environment installation cancelled")
            time.sleep(0.1)
    finally:
        if proc.poll() is None:
            _terminate_process_tree(proc)
        reader.join(timeout=2.0)

    return int(proc.returncode if proc.returncode is not None else 1), "\n".join(output_lines)


def _progress(
    stage: str,
    stage_index: int,
    message: str,
    percent: int,
) -> BackgroundJobProgress:
    return BackgroundJobProgress(
        stage=stage,
        stage_index=stage_index,
        stage_total=len(PDF2MD_SETUP_STAGES),
        message=message,
        percent=percent,
    )


class Pdf2MdEnvironmentManager:
    """Inspect, install, verify, and uninstall the managed isolated pdf2md venv."""

    def __init__(
        self,
        config_dir: Path,
        *,
        runner: CommandRunner | None = None,
        uv_finder: Callable[[], str | None] | None = None,
    ) -> None:
        self.config_dir = Path(config_dir).expanduser().resolve()
        self._runner = runner or _default_subprocess_runner
        self._uv_finder = uv_finder or find_uv_binary

    @property
    def venv_dir(self) -> Path:
        return managed_venv_dir(self.config_dir)

    @property
    def python_path(self) -> Path:
        return managed_python_executable(self.config_dir)

    @property
    def models_dir(self) -> Path:
        return managed_models_dir(self.config_dir)

    @property
    def meta_path(self) -> Path:
        return self.venv_dir / ENV_META_FILENAME

    def _read_meta(self) -> dict[str, Any]:
        if not self.meta_path.is_file():
            return {}
        try:
            raw = json.loads(self.meta_path.read_text(encoding="utf-8"))
            return raw if isinstance(raw, dict) else {}
        except (OSError, json.JSONDecodeError, ValueError):
            return {}

    def status(
        self,
        cfg: Pdf2MdConverterSettings | None = None,
        *,
        active_setup_job: BackgroundJob | None = None,
    ) -> dict[str, Any]:
        effective_cfg = cfg or Pdf2MdConverterSettings()
        resolved = resolve_pdf2md_paths(effective_cfg, config_dir=self.config_dir)
        uv_path = self._uv_finder()
        venv_exists = self.venv_dir.is_dir()
        py_exists = self.python_path.is_file()
        meta = self._read_meta()

        error: str | None = None
        state: Literal["not_installed", "installing", "ready", "broken"]
        if active_setup_job is not None:
            state = "installing"
        elif py_exists and bool(meta.get("verified", True)):
            state = "ready"
        elif venv_exists and not py_exists:
            state = "broken"
            error = "Managed pdf2md venv directory exists without a Python executable; reinstall to repair."
        elif py_exists and not bool(meta.get("verified", True)):
            state = "broken"
            error = "Managed pdf2md venv failed verification; reinstall to repair."
        else:
            state = "not_installed"

        disk_bytes = _dir_size_bytes(self.venv_dir) + _dir_size_bytes(self.models_dir)
        bundle_dir = ensure_bundled_scripts(self.config_dir)
        bundled_pipeline = (
            str((bundle_dir / "examples" / "pipeline.py").resolve())
            if bundle_dir is not None
            else ""
        )

        return {
            "state": state,
            "managed_venv_dir": str(self.venv_dir),
            "managed_python_path": str(self.python_path),
            "managed_models_dir": str(self.models_dir),
            "bundled_pipeline_path": bundled_pipeline,
            "uv_available": uv_path is not None,
            "uv_path": uv_path,
            "disk_usage_bytes": disk_bytes,
            "device": meta.get("device"),
            "use_hf_mirror": bool(meta.get("use_hf_mirror", effective_cfg.use_hf_mirror)),
            "models_downloaded": bool(meta.get("models_downloaded", False)),
            "active_job_id": active_setup_job.job_id if active_setup_job is not None else None,
            "error": error,
            "resolved": {
                "python_path": resolved.python_path,
                "pipeline_path": resolved.pipeline_path,
                "retry_path": resolved.retry_path,
                "python_source": resolved.python_source,
                "pipeline_source": resolved.pipeline_source,
                "retry_source": resolved.retry_source,
            },
        }

    def install(
        self,
        *,
        use_hf_mirror: bool = False,
        device: Literal["cpu", "cuda"] = "cpu",
        pre_download_models: bool = True,
        progress_callback: ProgressCallback | None = None,
        cancel_event: threading.Event | None = None,
    ) -> dict[str, Any]:
        cancel = cancel_event or threading.Event()
        emit = progress_callback or (lambda _p: None)

        def _check_cancel() -> None:
            if cancel.is_set():
                raise Pdf2MdSetupCancelledError("PDF2MD environment installation cancelled")

        def _run_step(cmd: list[str], env_overrides: dict[str, str], label: str) -> None:
            rc, tail = self._runner(cmd, env_overrides, cancel)
            if cancel.is_set():
                raise Pdf2MdSetupCancelledError("PDF2MD environment installation cancelled")
            if rc != 0:
                lines = [ln.strip() for ln in tail.splitlines() if ln.strip()]
                snippet = " | ".join(lines[-4:]) if lines else f"exit code {rc}"
                raise Pdf2MdSetupError(f"{label} failed (exit {rc}): {snippet}")

        _check_cancel()
        emit(_progress("check_uv", 1, "Checking uv executable", 5))
        uv_path = self._uv_finder()
        if not uv_path:
            raise Pdf2MdSetupError(
                "uv executable was not found. Install uv or use the packaged desktop installer."
            )

        _check_cancel()
        emit(_progress("create_venv", 2, "Creating isolated Python 3.12 environment", 20))
        self.venv_dir.parent.mkdir(parents=True, exist_ok=True)
        _run_step(
            [uv_path, "venv", str(self.venv_dir), "--python", "3.12", "--clear"],
            {},
            "Creating managed pdf2md venv",
        )

        venv_py = str(self.python_path)
        _check_cancel()
        emit(
            _progress(
                "install_deps",
                3,
                f"Installing pdf2md dependencies ({device.upper()})",
                45,
            )
        )
        if device == "cpu":
            _run_step(
                [
                    uv_path,
                    "pip",
                    "install",
                    "--python",
                    venv_py,
                    "--index-url",
                    PYTORCH_CPU_INDEX_URL,
                    "torch",
                    "torchvision",
                ],
                {},
                "Installing CPU PyTorch",
            )
            _check_cancel()

        _run_step(
            [uv_path, "pip", "install", "--python", venv_py, *PDF2MD_CORE_PACKAGES],
            {},
            "Installing Docling & figure extraction dependencies",
        )

        model_env = _isolated_model_env(self.config_dir, use_hf_mirror=use_hf_mirror)
        models_downloaded = False
        if pre_download_models:
            _check_cancel()
            self.models_dir.mkdir(parents=True, exist_ok=True)
            emit(_progress("download_models", 4, "Downloading Docling & figpanel models", 75))
            _run_step(
                [venv_py, "-c", _PRE_DOWNLOAD_SNIPPET],
                model_env,
                "Pre-downloading pdf2md models",
            )
            models_downloaded = True
        else:
            emit(_progress("download_models", 4, "Skipping model pre-download", 75))

        _check_cancel()
        emit(_progress("verify", 5, "Verifying managed pdf2md imports", 92))
        _run_step(
            [venv_py, "-c", _VERIFY_SNIPPET],
            model_env,
            "Verifying pdf2md environment imports",
        )

        self.venv_dir.mkdir(parents=True, exist_ok=True)
        meta_payload = {
            "installed_at": datetime.now(UTC).isoformat(),
            "device": device,
            "use_hf_mirror": bool(use_hf_mirror),
            "models_downloaded": models_downloaded,
            "verified": True,
        }
        self.meta_path.write_text(
            json.dumps(meta_payload, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        emit(_progress("verify", 5, "PDF2MD environment ready", 100))
        return self.status()

    def uninstall(self) -> dict[str, Any]:
        before_bytes = _dir_size_bytes(self.venv_dir) + _dir_size_bytes(self.models_dir)
        for target in (self.venv_dir, self.models_dir):
            if target.exists():
                shutil.rmtree(target)
        after_bytes = _dir_size_bytes(self.venv_dir) + _dir_size_bytes(self.models_dir)
        return {
            "uninstalled": True,
            "freed_bytes": max(0, before_bytes - after_bytes),
            "status": self.status(),
        }


__all__ = [
    "ENV_META_FILENAME",
    "HF_MIRROR_URL",
    "PDF2MD_CORE_PACKAGES",
    "PYTORCH_CPU_INDEX_URL",
    "Pdf2MdEnvironmentManager",
    "Pdf2MdSetupCancelledError",
    "Pdf2MdSetupError",
    "ResolvedPdf2MdPaths",
    "ensure_bundled_scripts",
    "find_uv_binary",
    "managed_models_dir",
    "managed_python_executable",
    "managed_venv_dir",
    "resolve_pdf2md_paths",
]
