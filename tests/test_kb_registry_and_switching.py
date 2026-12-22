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


def test_api_kb_switch_rebinds_settings_store_and_blocks_waiting_job(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import json

    from cellwiki.domain.runs import AgentRun, AgentRunStatus
    from cellwiki.services.agent_runtime import AgentRuntimeManager
    from cellwiki.services.settings_store import SettingsStore

    reg_file = tmp_path / "databases.json"
    cfg_dir = tmp_path / "cfg"
    monkeypatch.setenv("CELLWIKI_KB_REGISTRY", str(reg_file))
    monkeypatch.delenv("CELLWIKI_KB", raising=False)

    kb_a = tmp_path / "kb_a"
    kb_b = tmp_path / "kb_b"
    _make_v3_kb(kb_a, extra_page_id="cell_a", extra_marker="MARKA")
    _make_v3_kb(kb_b, extra_page_id="cell_b", extra_marker="MARKB")
    (kb_b / ".cellwiki").mkdir(parents=True, exist_ok=True)
    (kb_b / ".cellwiki" / "settings.json").write_text(
        json.dumps({"autoAcceptPendingDiffs": True}),
        encoding="utf-8",
    )
    register_database("kb_a", kb_a, set_active=True)
    register_database("kb_b", kb_b)

    app = create_app(kb_a, config_dir=cfg_dir)
    with TestClient(app) as client:
        assert client.get("/api/settings").json()["auto_accept_pending_diffs"] is False
        sw = client.post("/api/kbs/switch", json={"name": "kb_b"})
        assert sw.status_code == 200
        assert client.get("/api/settings").json()["auto_accept_pending_diffs"] is True
        assert SettingsStore(config_dir=cfg_dir).read_state().last_workspace == str(kb_b.resolve())

    # Active WAITING_JOB and WAITING_CONFIRMATION runs must both block hot-switch with 409
    for blocking_status in (AgentRunStatus.WAITING_JOB, AgentRunStatus.WAITING_CONFIRMATION):
        rt = AgentRuntimeManager(kb_a)
        try:
            rt.store.create_run(
                AgentRun(
                    run_id=f"run_{blocking_status.value}",
                    thread_id=f"thread_{blocking_status.value}",
                    input_message="convert",
                    status=blocking_status,
                )
            )
            blocked_app = create_app(kb_a, config_dir=cfg_dir, agent_runtime=rt)
            with TestClient(blocked_app) as client:
                resp = client.post("/api/kbs/switch", json={"name": "kb_b"})
                assert resp.status_code == 409
        finally:
            rt.close()
            # Clean up runtime DB between iterations so the next status is tested independently.
            for db_file in (kb_a / "data" / "runtime").glob("cellwiki.db*"):
                db_file.unlink(missing_ok=True)


def test_kb_registry_follows_config_dir_and_syncs_state_on_use(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    from cellwiki.services.kb_registry import registry_path
    from cellwiki.services.settings_store import SettingsStore

    cfg_dir = tmp_path / "isolated_cfg"
    monkeypatch.delenv("CELLWIKI_KB_REGISTRY", raising=False)
    monkeypatch.setenv("CELLWIKI_CONFIG_DIR", str(cfg_dir))
    monkeypatch.delenv("CELLWIKI_KB", raising=False)
    monkeypatch.delenv("PROJECT_ROOT", raising=False)

    assert registry_path() == (cfg_dir / "databases.json").resolve()

    kb_a = tmp_path / "kb_alpha"
    kb_b = tmp_path / "中文知识库 01"
    _make_v3_kb(kb_a, extra_page_id="cell_alpha", extra_marker="MA1")
    _make_v3_kb(kb_b, extra_page_id="cell_beta", extra_marker="MB1")

    register_database("kb_alpha", kb_a, set_active=True)
    assert SettingsStore(config_dir=cfg_dir).read_state().last_workspace == str(kb_a.resolve())

    # Switching via /api/kbs/switch with non-ASCII path + register derives a valid unique slug
    app = create_app(kb_a, config_dir=cfg_dir)
    with TestClient(app) as client:
        sw = client.post(
            "/api/kbs/switch",
            json={"path": str(kb_b), "create_if_missing": True, "auto_register": True},
        )
        assert sw.status_code == 200
        body = sw.json()
        assert body["status"] == "switched"
        assert body["active"] is not None
        assert SettingsStore(config_dir=cfg_dir).read_state().last_workspace == str(kb_b.resolve())

        listed = client.get("/api/kbs").json()
        assert Path(listed["registry_path"]) == (cfg_dir / "databases.json").resolve()
        assert any(Path(d["path"]) == kb_b.resolve() and d["is_current"] for d in listed["databases"])

        # Removing from list deletes registry entry only, keeping files on disk
        rm = client.delete(f"/api/kbs/{body['active']}")
        assert rm.status_code == 200
        assert kb_b.is_dir()

    # Booting create_app() with no project_root opens the synced lastWorkspace
    client2 = TestClient(create_app(config_dir=cfg_dir))
    assert client2.get("/api/workspace").json()["path"] == str(kb_b.resolve())
