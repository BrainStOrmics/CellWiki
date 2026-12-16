"""Tests for named KB registry and seamless zero-restart KB switching."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from cellwiki import product_cli
from cellwiki.api.app import create_app
from cellwiki.services.kb_registry import (
    KnowledgeBaseNotFoundError,
    active_database,
    list_databases,
    register_database,
    resolve_database_workspace,
    set_active_database,
    unregister_database,
)
from cellwiki.services.workspace import seed_workspace_knowledge


def _make_v3_kb(root: Path, *, extra_page_id: str, extra_marker: str, cl_id: str = "CL:0000128") -> None:
    seed_workspace_knowledge(root)
    page = root / "wiki" / "cell_identities" / f"{extra_page_id}.md"
    page.write_text(
        f"""---
id: {extra_page_id}
type: cell_identity
granularity: cell_type
title: "Custom {extra_page_id}"
cl_id: {cl_id}
parent: neuron
core_signature:
  rna:
    pos: [{extra_marker}]
---

# Custom {extra_page_id}

> Test cell identity page unique to {root.name}.

## Contexts

### Mus musculus · Brain (Normal)

- **RNA** (`10x scRNA-seq`): +{extra_marker}[r1].

## Distinguishing

- Distinguished by +{extra_marker}[r1].

## References

- [r1] Doe, J., et al. (2025). Test atlas. Nature, 600, 1-10. | year: 2025 | if: 50.5 | weight: 50.5

## Notes

- Fixture page.
""",
        encoding="utf-8",
    )
    subprocess.run(["git", "-C", str(root), "add", "--all"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(root), "commit", "-m", f"seed {root.name}"], check=True, capture_output=True)


def test_kb_registry_lifecycle_and_resolution(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    reg_file = tmp_path / "databases.json"
    monkeypatch.setenv("CELLWIKI_KB_REGISTRY", str(reg_file))
    monkeypatch.delenv("CELLWIKI_KB", raising=False)

    kb_a = tmp_path / "CellWiki-woAB"
    kb_b = tmp_path / "CellWiki-wAB"
    _make_v3_kb(kb_a, extra_page_id="unique_alpha", extra_marker="ALPHA1")
    _make_v3_kb(kb_b, extra_page_id="unique_beta", extra_marker="BETA1")

    res_a = register_database("CellWiki-woAB", kb_a, description="Without Allen Brain", set_active=True)
    assert res_a["is_active"] is True
    assert res_a["total_pages"] >= 40

    res_b = register_database("CellWiki-wAB", kb_b, description="With Allen Brain")
    assert res_b["is_active"] is False

    listing = list_databases(current_workspace=kb_a)
    assert listing["active"] == "CellWiki-woAB"
    assert [d["name"] for d in listing["databases"]] == ["CellWiki-wAB", "CellWiki-woAB"]

    assert resolve_database_workspace() == kb_a.resolve()
    assert resolve_database_workspace(kb="CellWiki-wAB") == kb_b.resolve()

    set_active_database("CellWiki-wAB")
    assert active_database() is not None and active_database().name == "CellWiki-wAB"  # type: ignore[union-attr]
    assert resolve_database_workspace() == kb_b.resolve()

    monkeypatch.setenv("CELLWIKI_KB", "CellWiki-woAB")
    assert resolve_database_workspace() == kb_a.resolve()

    assert unregister_database("CellWiki-wAB") is True
    with pytest.raises(KnowledgeBaseNotFoundError):
        resolve_database_workspace(kb="NonExistent")


def test_cli_kb_register_list_use_and_current(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    reg_file = tmp_path / "databases.json"
    monkeypatch.setenv("CELLWIKI_KB_REGISTRY", str(reg_file))
    monkeypatch.delenv("CELLWIKI_KB", raising=False)

    kb_a = tmp_path / "kb_a"
    kb_b = tmp_path / "kb_b"
    _make_v3_kb(kb_a, extra_page_id="cli_alpha", extra_marker="CLIA1")
    _make_v3_kb(kb_b, extra_page_id="cli_beta", extra_marker="CLIB1")

    product_cli.main(["kb", "register", "woAB", str(kb_a), "--use"])
    capsys.readouterr()
    product_cli.main(["kb", "register", "wAB", str(kb_b)])
    capsys.readouterr()

    product_cli.main(["kb", "use", "wAB"])
    switched = json.loads(capsys.readouterr().out)
    assert switched["name"] == "wAB"
    assert switched["is_active"] is True

    product_cli.main(["kb", "current"])
    cur = json.loads(capsys.readouterr().out)
    assert cur["name"] == "wAB"

    product_cli.main(["kb", "list"])
    listed = json.loads(capsys.readouterr().out)
    assert listed["active"] == "wAB"
    assert len(listed["databases"]) == 2


def test_api_zero_restart_switch_and_per_request_annotation_header(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    reg_file = tmp_path / "databases.json"
    monkeypatch.setenv("CELLWIKI_KB_REGISTRY", str(reg_file))
    monkeypatch.delenv("CELLWIKI_KB", raising=False)

    kb_a = tmp_path / "CellWiki-woAB"
    kb_b = tmp_path / "CellWiki-wAB"
    _make_v3_kb(kb_a, extra_page_id="alpha_only_cell", extra_marker="ZALPHA99")
    _make_v3_kb(kb_b, extra_page_id="beta_only_cell", extra_marker="ZBETA99")

    register_database("CellWiki-woAB", kb_a, set_active=True)
    register_database("CellWiki-wAB", kb_b)

    app = create_app(kb_a, annotation_token="secret-tok")
    client = TestClient(app)

    # Initial workspace is CellWiki-woAB
    tree_a = {item["page_id"] for item in client.get("/api/projects/cellwiki/tree").json()}
    assert "alpha_only_cell" in tree_a
    assert "beta_only_cell" not in tree_a

    # Per-request X-CellWiki-KB header queries CellWiki-wAB WITHOUT switching live workspace!
    ann_b = client.post(
        "/api/v1/annotation-support",
        headers={"Authorization": "Bearer secret-tok", "X-CellWiki-KB": "CellWiki-wAB"},
        json={
            "request_id": "req-b",
            "species": "Mus musculus",
            "tissue": "Brain",
            "modality": "rna",
            "cluster": {"id": "C1"},
            "top_markers": ["ZBETA99"],
        },
    )
    assert ann_b.status_code == 200
    body_b = ann_b.json()
    matched_ids = [
        x["candidate_id"]
        for x in ([body_b["recommendation"]] if body_b.get("recommendation") else []) + body_b.get("alternative_candidates", [])
    ]
    assert "beta_only_cell" in matched_ids

    # Unknown X-CellWiki-KB returns 404 KB_NOT_FOUND
    ann_bad = client.post(
        "/api/v1/annotation-support",
        headers={"Authorization": "Bearer secret-tok", "X-CellWiki-KB": "DoesNotExist"},
        json={
            "request_id": "req-bad",
            "species": "Mus musculus",
            "tissue": "Brain",
            "modality": "rna",
            "cluster": {"id": "C1"},
            "top_markers": ["ZBETA99"],
        },
    )
    assert ann_bad.status_code == 404
    assert ann_bad.json()["error"]["code"] == "KB_NOT_FOUND"

    # Zero-restart hot-switch via POST /api/kbs/switch
    sw = client.post("/api/kbs/switch", json={"name": "CellWiki-wAB"})
    assert sw.status_code == 200
    sw_body = sw.json()
    assert sw_body["status"] == "switched"
    assert sw_body["requires_restart"] is False
    assert sw_body["active"] == "CellWiki-wAB"
    assert sw_body["path"] == str(kb_b.resolve())

    # Immediately reflected in /api/workspace, /api/projects/cellwiki/tree, and default /api/v1/annotation-support!
    assert client.get("/api/workspace").json()["path"] == str(kb_b.resolve())
    tree_b = {item["page_id"] for item in client.get("/api/projects/cellwiki/tree").json()}
    assert "beta_only_cell" in tree_b
    assert "alpha_only_cell" not in tree_b

    ann_after = client.post(
        "/api/v1/annotation-support",
        headers={"Authorization": "Bearer secret-tok"},
        json={
            "request_id": "req-after",
            "species": "Mus musculus",
            "tissue": "Brain",
            "modality": "rna",
            "cluster": {"id": "C2"},
            "top_markers": ["ZBETA99"],
        },
    )
    assert ann_after.status_code == 200
    after_ids = [
        x["candidate_id"]
        for x in ([ann_after.json()["recommendation"]] if ann_after.json().get("recommendation") else [])
        + ann_after.json().get("alternative_candidates", [])
    ]
    assert "beta_only_cell" in after_ids
