from __future__ import annotations

import json
import subprocess
from pathlib import Path

from cellwiki.domain.annotation import AnnotationRequest
from cellwiki.services.annotation_support import AnnotationSupportService
from cellwiki.services.quality import inspect_projection
from cellwiki.services.workspace import seed_workspace_knowledge


def test_seed_workspace_passes_zero_l0_and_zero_l1(tmp_path: Path):
    ws = tmp_path / "seeded_kb"
    written = seed_workspace_knowledge(ws)
    assert len(written) >= 39

    all_wiki = sorted(
        p.relative_to(ws).as_posix() for p in (ws / "wiki").rglob("*.md") if p.is_file()
    )
    assert len(all_wiki) == 39
    report = inspect_projection(ws, changed_paths=all_wiki)
    assert report["error_count"] == 0, report["issues"]
    assert report["warning_count"] == 0, report["issues"]

    tree = (ws / "lineage_tree.md").read_text(encoding="utf-8")
    assert "Total cell identities: 23" in tree
    assert "## Unresolved Parents" not in tree
    assert "`immune_cell`" in tree and "`cd4_treg`" in tree and "`schwann_cell`" in tree

    fidx = json.loads((ws / "feature_index.json").read_text(encoding="utf-8"))
    assert fidx["page_count"] == 23
    assert "FOXP3" in fidx["features"]
    assert "S100B" in fidx["features"]

    # UX-03: seed Markdown 文件统一使用 LF，避免 Windows 改 1 行出现全文件 diff
    for rel in all_wiki:
        assert b"\r\n" not in (ws / rel).read_bytes(), f"CRLF found in {rel}"


def test_seed_workspace_annotation_support_queries(tmp_path: Path):
    ws = tmp_path / "seeded_query"
    seed_workspace_knowledge(ws)
    subprocess.run(["git", "-C", str(ws), "add", "--all"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(ws), "commit", "-m", "seed"], check=True, capture_output=True)

    svc = AnnotationSupportService(ws)
    for expected, markers in [
        ("cd4_treg", ["FOXP3", "CD25", "CTLA4"]),
        ("macrophage", ["CD68", "C1QA", "CD206"]),
        ("schwann_cell", ["S100B", "SOX10", "MPZ"]),
        ("plasma_cell", ["MZB1", "CD138", "XBP1"]),
        ("mast_cell", ["TPSAB1", "CPA3", "CD117"]),
    ]:
        res = svc.query(
            AnnotationRequest(
                request_id=f"seed-{expected}",
                cluster={"id": expected},
                species="Human",
                tissue="Multi-tissue Reference",
                top_markers=markers,
            )
        )
        assert res.status == "matched", f"{expected}: {res}"
        assert res.recommendation is not None
        assert res.recommendation.candidate_id == expected
