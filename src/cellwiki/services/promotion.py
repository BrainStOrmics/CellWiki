# =============================================================================
# 附件提升为正式源（promotion）
# =============================================================================
# 用户同意后，把线程临时附件提升为 raw/<source_id>/ 正式源：复制原件与
# 提取文本、写 meta.json、登记 data/runtime/sources/<source_id>.json
# （stored_path 指向 raw/ 内的文件），再交给调用方做 git add/commit 与
# 运行时附件副本清理。该流程在 git 治理内运行：提交进入当前
# run，run 结束时统一汇聚为 pending diff 供用户审批。
# =============================================================================

"""Promote a thread attachment into the raw/ formal source area."""

from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from cellwiki.services.attachment_store import sanitize_file_name

SOURCE_ID_PARTS = 20  # src_ + 20 hex
_SOURCE_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
_STAGEABLE_TEXT_SUFFIXES = frozenset({".json", ".md", ".txt", ".csv", ".tsv"})
_IGNORED_BINARY_SUFFIXES = frozenset(
    {".pdf", ".png", ".jpg", ".jpeg", ".webp", ".tiff", ".tif", ".bmp", ".gif"}
)


def new_source_id() -> str:
    """Generate a source id matching the existing src_<20hex> registry shape."""
    digest = hashlib.sha256(uuid.uuid4().hex.encode("utf-8")).hexdigest()
    return f"src_{digest[:SOURCE_ID_PARTS]}"


def _slugify_source_id(raw: str) -> str:
    cleaned = re.sub(r"[^a-z0-9_-]+", "_", raw.strip().lower())
    cleaned = re.sub(r"_+", "_", cleaned).strip("_-")
    if cleaned.endswith("_complete") and len(cleaned) > len("_complete"):
        cleaned = cleaned[: -len("_complete")].rstrip("_-")
    return cleaned[:56].rstrip("_-")


def _resolve_source_id(
    root: Path,
    *,
    requested: str | None,
    display_name: str,
) -> str:
    raw_dir = root / "raw"
    registry_dir = root / "data" / "runtime" / "sources"
    if requested is not None and requested.strip():
        candidate = _slugify_source_id(requested)
        if not candidate or not _SOURCE_ID_RE.fullmatch(candidate):
            raise ValueError(
                f"invalid source_id {requested!r}: use ASCII letters, digits, '_' or '-'"
            )
        base = candidate
    else:
        stem_slug = _slugify_source_id(Path(display_name).stem)
        base = stem_slug if stem_slug and _SOURCE_ID_RE.fullmatch(stem_slug) else new_source_id()
    resolved = base
    suffix = 2
    while (raw_dir / resolved).exists() or (registry_dir / f"{resolved}.json").exists():
        tag = f"_{suffix}"
        resolved = f"{base[: 64 - len(tag)].rstrip('_-')}{tag}"
        suffix += 1
    return resolved


def _sha256(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def _display_name(path: Path) -> str:
    """Strip the attachment prefix (att_xxxx__) from the stored file name."""
    name = path.name
    marker = "__"
    if marker in name:
        return name.split(marker, 1)[1]
    return name


def stageable_raw_paths(project_root: Path, source_id: str) -> list[str]:
    """Return sorted workspace-relative text/metadata files under raw/<source_id>/.

    Excludes binary media, `images/` subdirectories, and any path git ignores so
    `git add -- <paths>` never fails when raw binaries are gitignored.
    """
    root = Path(project_root).resolve()
    dest_dir = root / "raw" / source_id
    if not dest_dir.is_dir():
        return []

    candidates: list[str] = []
    for path in dest_dir.rglob("*"):
        if not path.is_file() or path.is_symlink():
            continue
        rel_in_source = path.relative_to(dest_dir)
        if any(part.lower() == "images" for part in rel_in_source.parts[:-1]):
            continue
        suffix = path.suffix.lower()
        if suffix in _IGNORED_BINARY_SUFFIXES:
            continue
        if path.name != "meta.json" and suffix not in _STAGEABLE_TEXT_SUFFIXES:
            continue
        candidates.append(path.relative_to(root).as_posix())

    candidates.sort()
    if candidates and (root / ".git").exists():
        try:
            completed = subprocess.run(
                ["git", "check-ignore", "-z", "--", *candidates],
                cwd=str(root),
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=15,
            )
            if completed.returncode == 0 and completed.stdout:
                ignored = {
                    item.replace("\\", "/")
                    for item in completed.stdout.split("\x00")
                    if item
                }
                candidates = [item for item in candidates if item not in ignored]
        except (OSError, subprocess.SubprocessError):
            pass
    return candidates


def promote_to_raw(
    project_root: Path,
    *,
    attachment_path: Path,
    source_type: str = "paper",
    source_id: str | None = None,
    converter: str | None = None,
) -> dict[str, Any]:
    """Copy an attachment (plus extracted text) into raw/<source_id>/ and register it.

    Returns the registered source record; does not delete runtime files or commit.
    """
    root = Path(project_root).resolve()
    attachment_path = attachment_path.resolve()
    raw_dir = root / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)

    display_name = _display_name(attachment_path)
    resolved_source_id = _resolve_source_id(
        root, requested=source_id, display_name=display_name
    )
    dest_dir = raw_dir / resolved_source_id
    dest_dir.mkdir(parents=True, exist_ok=True)
    source_id = resolved_source_id

    safe_name = sanitize_file_name(display_name) or attachment_path.name
    stored = dest_dir / safe_name
    shutil.copy2(attachment_path, stored)

    sidecar = attachment_path.with_name(attachment_path.name + ".extracted.txt")
    sidecar_name: str | None = None
    if sidecar.is_file():
        sidecar_name = f"{Path(safe_name).stem}.extracted.txt"
        shutil.copy2(sidecar, dest_dir / sidecar_name)

    stored_bytes = stored.read_bytes()
    stored_sha256_hex = hashlib.sha256(stored_bytes).hexdigest()
    content_hash = f"sha256:{stored_sha256_hex}"
    is_pdf = stored.suffix.lower() == ".pdf"
    source_pdf_sha256 = stored_sha256_hex if is_pdf else None
    resolved_converter = (
        converter if converter is not None else ("pdfplumber" if is_pdf else "plain-text")
    )

    created_at = datetime.now(UTC).isoformat()
    meta: dict[str, Any] = {
        "source_id": source_id,
        "original_name": safe_name,
        "extracted_file": sidecar_name,
        "content_hash": content_hash,
        "source_pdf_sha256": source_pdf_sha256,
        "converter": resolved_converter,
        "promoted_at": created_at,
    }
    (dest_dir / "meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    parser = "pdf" if is_pdf else "plain-text"
    text_hash: str | None = None
    if sidecar_name:
        sidecar_path = dest_dir / sidecar_name
        if sidecar_path.is_file():
            text_hash = _sha256(sidecar_path.read_bytes())
    record: dict[str, Any] = {
        "source_id": source_id,
        "source_type": source_type,
        "original_name": safe_name,
        "stored_path": str(stored),
        "content_hash": content_hash,
        "text_hash": text_hash,
        "status": "registered",
        "parser_name": parser,
        "metadata": {
            "file_name": safe_name,
            "extracted_file": sidecar_name,
            "source_pdf_sha256": source_pdf_sha256,
            "converter": resolved_converter,
            "promoted_from": attachment_path.name,
            "promoted_at": created_at,
        },
        "created_at": created_at,
    }
    registry_dir = root / "data" / "runtime" / "sources"
    registry_dir.mkdir(parents=True, exist_ok=True)
    (registry_dir / f"{source_id}.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return record


__all__ = ["promote_to_raw", "new_source_id", "stageable_raw_paths"]

