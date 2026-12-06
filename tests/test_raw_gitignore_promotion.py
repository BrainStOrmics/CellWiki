"""Tests for raw/ binary .gitignore rules and promote_attachment staging alignment."""

from __future__ import annotations

import hashlib
import io
import json
import subprocess
from pathlib import Path

from cellwiki.agent.executor import (
    clear_attachment_scope,
    set_attachment_resolver,
    set_attachment_scope,
    set_promotion_handler,
)
from cellwiki.agent.source_tools import build_source_tools
from cellwiki.services.attachment_store import AttachmentFileStore
from cellwiki.services.promotion import promote_to_raw, stageable_raw_paths
from cellwiki.services.workspace import WORKSPACE_IGNORE_CONTENT, ensure_workspace

EXPECTED_RAW_IGNORE_RULES = (
    "raw/**/*.pdf",
    "raw/**/*.png",
    "raw/**/*.jpg",
    "raw/**/*.jpeg",
    "raw/**/*.webp",
    "raw/**/*.tiff",
    "raw/**/images/",
)


def _git_output(root: Path, *args: str) -> str:
    completed = subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    return completed.stdout


def test_new_workspace_gitignore_includes_raw_binary_rules_and_preserves_existing(
    tmp_path: Path,
) -> None:
    fresh = tmp_path / "fresh_ws"
    ensure_workspace(fresh)

    gitignore = (fresh / ".gitignore").read_text(encoding="utf-8")
    for rule in EXPECTED_RAW_IGNORE_RULES:
        assert rule in WORKSPACE_IGNORE_CONTENT
        assert rule in gitignore

    # Verify git actually ignores binary assets and tracks text/metadata under raw/
    source_dir = fresh / "raw" / "paper_2026"
    images_dir = source_dir / "images"
    images_dir.mkdir(parents=True)

    ignored_files = [
        source_dir / "paper.pdf",
        source_dir / "fig1.png",
        source_dir / "fig2.jpg",
        source_dir / "fig3.jpeg",
        source_dir / "fig4.webp",
        source_dir / "fig5.tiff",
        images_dir / "panel_a.png",
        images_dir / "notes.txt",
    ]
    tracked_files = [
        source_dir / "meta.json",
        source_dir / "paper_complete.md",
        source_dir / "paper.extracted.txt",
        source_dir / "markers.csv",
    ]
    for path in ignored_files:
        path.write_bytes(b"binary")
    for path in tracked_files:
        path.write_text("text\n", encoding="utf-8")

    for path in ignored_files:
        rel = path.relative_to(fresh).as_posix()
        check = subprocess.run(
            ["git", "-C", str(fresh), "check-ignore", rel],
            capture_output=True,
            text=True,
        )
        assert check.returncode == 0, f"expected {rel} to be gitignored"

    for path in tracked_files:
        rel = path.relative_to(fresh).as_posix()
        check = subprocess.run(
            ["git", "-C", str(fresh), "check-ignore", rel],
            capture_output=True,
            text=True,
        )
        assert check.returncode == 1, f"expected {rel} NOT to be gitignored"

    # Existing .gitignore must never be overwritten
    existing = tmp_path / "existing_ws"
    existing.mkdir()
    custom_content = "# user-managed\ncustom_secret.txt\n"
    (existing / ".gitignore").write_text(custom_content, encoding="utf-8")
    ensure_workspace(existing)
    assert (existing / ".gitignore").read_text(encoding="utf-8") == custom_content


def test_promote_to_raw_records_source_pdf_sha256_and_converter(tmp_path: Path) -> None:
    root = tmp_path
    ensure_workspace(root)
    store = AttachmentFileStore(root)

    pdf_bytes = b"%PDF-1.4\nfake-pdf-payload\n"
    pdf_att = store.store_upload(
        "thread_1",
        original_name="atlas.pdf",
        media_type="application/pdf",
        stream=io.BytesIO(pdf_bytes),
    )
    pdf_path = store.path_for("thread_1", pdf_att.attachment_id)
    assert pdf_path is not None
    sidecar = pdf_path.with_name(pdf_path.name + ".extracted.txt")
    sidecar.write_text("CD4 and FOXP3 markers.", encoding="utf-8")

    record = promote_to_raw(root, attachment_path=pdf_path, source_id="atlas_2026")
    meta = json.loads((root / "raw" / "atlas_2026" / "meta.json").read_text(encoding="utf-8"))
    expected_sha = hashlib.sha256(pdf_bytes).hexdigest()

    assert meta["source_pdf_sha256"] == expected_sha
    assert meta["converter"] == "pdfplumber"
    assert meta["content_hash"] == f"sha256:{expected_sha}"
    assert record["metadata"]["source_pdf_sha256"] == expected_sha
    assert record["metadata"]["converter"] == "pdfplumber"

    # Non-PDF attachment sets source_pdf_sha256=None and converter="plain-text"
    md_att = store.store_upload(
        "thread_1",
        original_name="notes.md",
        media_type="text/markdown",
        stream=io.BytesIO(b"# Notes\n\nCD8A\n"),
    )
    md_path = store.path_for("thread_1", md_att.attachment_id)
    assert md_path is not None
    md_record = promote_to_raw(root, attachment_path=md_path, source_id="notes_2026")
    md_meta = json.loads(
        (root / "raw" / "notes_2026" / "meta.json").read_text(encoding="utf-8")
    )
    assert md_meta["source_pdf_sha256"] is None
    assert md_meta["converter"] == "plain-text"
    assert md_record["metadata"]["converter"] == "plain-text"


def test_promote_attachment_stages_only_non_ignored_text_files_under_gitignore(
    tmp_path: Path,
) -> None:
    root = tmp_path
    ensure_workspace(root)
    thread_id = "thread_pdf_ignore"
    store = AttachmentFileStore(root)

    # 1. PDF with extracted sidecar: .pdf is gitignored, meta.json + .extracted.txt committed
    pdf_bytes = b"%PDF-1.4\n\x00binary-pdf-body"
    att = store.store_upload(
        thread_id,
        original_name="cell_atlas.pdf",
        media_type="application/pdf",
        stream=io.BytesIO(pdf_bytes),
    )
    pdf_path = store.path_for(thread_id, att.attachment_id)
    assert pdf_path is not None
    sidecar = pdf_path.with_name(pdf_path.name + ".extracted.txt")
    sidecar.write_text("Single-cell transcriptomics of Tregs.", encoding="utf-8")

    # Also test a PDF with NO extracted sidecar (only .pdf + meta.json)
    att_no_sidecar = store.store_upload(
        thread_id,
        original_name="scanned_only.pdf",
        media_type="application/pdf",
        stream=io.BytesIO(b"%PDF-1.4\nscanned"),
    )

    set_attachment_resolver(lambda aid: store.path_for(thread_id, aid))
    set_attachment_scope(
        lambda aid: store.path_for(thread_id, aid),
        root,
        store._thread_dir(thread_id),
        10_000,
    )
    promoted: list[tuple[str, str, str]] = []
    set_promotion_handler(lambda t, a, s: promoted.append((t, a, s)))
    try:
        tools = {t.name: t for t in build_source_tools(root)}

        res1 = json.loads(
            tools["promote_attachment"].invoke(
                {"attachment_id": att.attachment_id, "source_id": "cell_atlas"}
            )
        )
        assert res1["ok"] is True
        assert res1["git_error"] is None
        assert res1["staged_files"] == [
            "raw/cell_atlas/cell_atlas.extracted.txt",
            "raw/cell_atlas/meta.json",
        ]
        # Original PDF stays on disk locally, but is NOT tracked in git
        assert (root / "raw" / "cell_atlas" / "cell_atlas.pdf").is_file()
        tracked = _git_output(root, "ls-files", "raw/cell_atlas").splitlines()
        assert sorted(tracked) == [
            "raw/cell_atlas/cell_atlas.extracted.txt",
            "raw/cell_atlas/meta.json",
        ]

        # Promote scanned PDF (no sidecar): still commits meta.json cleanly without git error
        res2 = json.loads(
            tools["promote_attachment"].invoke(
                {"attachment_id": att_no_sidecar.attachment_id, "source_id": "scanned_only"}
            )
        )
        assert res2["ok"] is True
        assert res2["git_error"] is None
        assert res2["staged_files"] == ["raw/scanned_only/meta.json"]
        tracked2 = _git_output(root, "ls-files", "raw/scanned_only").splitlines()
        assert tracked2 == ["raw/scanned_only/meta.json"]
        assert (root / "raw" / "scanned_only" / "scanned_only.pdf").is_file()
    finally:
        clear_attachment_scope()

    # Verify stageable_raw_paths includes *.md and *.csv while skipping images/ and binaries
    src_dir = root / "raw" / "cell_atlas"
    (src_dir / "cell_atlas_complete.md").write_text("# Full Paper\n", encoding="utf-8")
    (src_dir / "table1.csv").write_text("gene,score\nFOXP3,1.0\n", encoding="utf-8")
    (src_dir / "images").mkdir(exist_ok=True)
    (src_dir / "images" / "fig1.png").write_bytes(b"png")
    (src_dir / "images" / "caption.txt").write_text("ignored dir\n", encoding="utf-8")
    (src_dir / "thumb.webp").write_bytes(b"webp")

    stageable = stageable_raw_paths(root, "cell_atlas")
    assert stageable == [
        "raw/cell_atlas/cell_atlas.extracted.txt",
        "raw/cell_atlas/cell_atlas_complete.md",
        "raw/cell_atlas/meta.json",
        "raw/cell_atlas/table1.csv",
    ]
