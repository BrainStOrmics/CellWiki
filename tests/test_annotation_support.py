"""Local v3 multi-omics annotation contracts and evidence gates; no provider required."""

import json
import sqlite3
import subprocess
import socket
import threading
import time
from pathlib import Path
from shutil import copyfile

import pytest
import httpx
import uvicorn
from fastapi.testclient import TestClient

from cellwiki.api.app import create_app
from cellwiki.domain.annotation import AnnotationRequest
from cellwiki.services.annotation_support import AnnotationSupportService, AnnotationUnavailable
from cellwiki.services.runtime_store import RuntimeStore

ROOT = Path(__file__).resolve().parents[1]
PATH = "/api/v1/annotation-support"


def git(root: Path, *arguments: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *arguments], text=True).strip()


def page(
    identity: str = "cd4_cell",
    *,
    rna_core: str = "[CD4, IL7R]",
    rna_line: str = "+CD4[r1], +IL7R[r1], -FOXP3[r2]",
    protein_line: str = "+CD4[r2], +CD127[r2], -CD25[r2]",
    ref1_weight: float = 40.7,
    ref2_weight: float = 20.0,
    extra_context: str = "",
) -> str:
    return (
        "---\n"
        f"id: {identity}\n"
        "type: cell_identity\n"
        "granularity: cell_type\n"
        "title: CD4 cell\n"
        "aliases: [CD4 T]\n"
        "cl_id: null\n"
        "parent: t_cell\n"
        "core_signature:\n"
        f"  rna: {{ pos: {rna_core}, neg: [FOXP3] }}\n"
        "  protein: { pos: [CD4, CD127], neg: [CD25] }\n"
        "---\n"
        "# CD4 cell\n\n"
        "> Helper CD4+ T cell subset.\n\n"
        "## Contexts\n\n"
        "### Homo sapiens · blood (normal)\n"
        f"- **RNA** (`scRNA`): {rna_line}\n"
        f"- **Protein** (`CITE-seq`): {protein_line}\n"
        f"{extra_context}\n"
        "## Distinguishing\n\n"
        "- **vs [[cd4_treg]]**: -FOXP3[r2].\n\n"
        "## References\n\n"
        f"- [r1] Author, A. (2021). Test paper. Science, 1(1), 1-10. 10.1234/test | year: 2021 | if: 44.7 | weight: {ref1_weight}\n"
        f"- [r2] https://www.proteinatlas.org/ENSG00000010610-CD4 | year: na | if: na | weight: {ref2_weight}\n"
    )


def payload(**changes) -> dict:
    result = {
        "request_id": "cluster-1",
        "species": "Homo sapiens",
        "tissue": "blood",
        "cluster": {"id": "cluster:1"},
        "top_markers": ["CD4", "IL7R"],
    }
    result.update(changes)
    return result


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    git(tmp_path, "init")
    git(tmp_path, "config", "user.email", "test@example.invalid")
    git(tmp_path, "config", "user.name", "Test")
    (tmp_path / "wiki/cell_identities").mkdir(parents=True)
    (tmp_path / "wiki/cell_identities/cd4_cell.md").write_text(page(), encoding="utf-8")
    (tmp_path / ".gitignore").write_text("data/runtime/\n", encoding="utf-8")
    copyfile(ROOT / "schema.md", tmp_path / "schema.md")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-m", "fixture")
    return tmp_path


def query(root: Path, **changes):
    return AnnotationSupportService(root).query(AnnotationRequest.model_validate(payload(**changes)))


def runtime_row(root: Path, *, run_status: str = "succeeded", verdict: str | None = None, maintenance: str = "ok"):
    store = RuntimeStore(root)
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            (
                "r1",
                "t1",
                run_status,
                json.dumps({"status": run_status, "snapshot_commit": git(root, "rev-parse", "HEAD")}),
                "2026-10-12",
            ),
        )
        if verdict:
            connection.execute(
                "INSERT INTO pending_diffs (diff_id,run_id,thread_id,status,payload,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
                (
                    "diff_r1_1",
                    "r1",
                    "t1",
                    verdict,
                    json.dumps({"data": {"maintenance": {"status": maintenance}}}),
                    "2026-10-12",
                    "2026-10-12",
                ),
            )
    return store


def test_grounded_matching_and_stability(workspace):
    before = git(workspace, "status", "--porcelain")
    result = query(workspace)
    assert result == query(workspace)
    assert result.status == "matched"
    assert result.knowledge_version == git(workspace, "rev-parse", "HEAD")
    assert result.recommendation.support_score is None
    assert result.recommendation.support_level == "strong"
    assert result.recommendation.supporting_markers == ["CD4", "IL7R"]
    assert any(item.weight == 40.7 and item.doi == "10.1234/test" and item.title == "Test paper" for item in result.evidence)
    assert {item.evidence_id for item in result.evidence} == set(result.recommendation.evidence_ids)
    for evidence in result.evidence:
        line = int(evidence.locator.split(":L")[1])
        assert "[r" in (workspace / evidence.page_path).read_text().splitlines()[line - 1]
    assert git(workspace, "status", "--porcelain") == before
    assert not (workspace / "data/runtime/cellwiki.db").exists()


def test_multi_omics_modality_filtering_and_weight_ranking(workspace):
    # Protein modality matches CD127 (absent from RNA)
    prot = query(workspace, modality="protein", top_markers=["CD4", "CD127"])
    assert prot.status == "matched"
    assert prot.recommendation.supporting_markers == ["CD127", "CD4"]
    assert all(ev.modality == "protein" for ev in prot.evidence)

    # Higher reference weight breaks ties cleanly
    (workspace / "wiki/cell_identities/high_weight_cd4.md").write_text(
        page("high_weight_cd4", ref1_weight=60.0), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "add higher weight candidate")
    ranked = query(workspace, modality="rna")
    assert ranked.status == "matched"
    assert ranked.recommendation.candidate_id == "high_weight_cd4"


def test_single_hop_inherits_expands_secondary_context(workspace):
    extra = (
        "\n### Homo sapiens · lung (LUAD)\n"
        "- **RNA** (`scRNA`): *inherits blood (normal)* + +CXCR6[r1]\n"
    )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(extra_context=extra), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "add inherited lung context")
    result = query(
        workspace,
        tissue="lung",
        disease="LUAD",
        top_markers=["CD4", "CXCR6"],
    )
    assert result.status == "matched"
    assert result.recommendation.context_match.tissue == "matched"
    assert result.recommendation.context_match.disease == "matched"
    assert result.recommendation.supporting_markers == ["CD4", "CXCR6"]


@pytest.mark.parametrize("changes", [
    {"top_markers": []}, {"max_candidates": 0}, {"max_candidates": True},
    {"request_id": " "}, {"species": " "}, {"top_markers": [" "]},
    {"top_markers": ["CD4"] * 51}, {"low_or_absent_markers": ["FOXP3"] * 31},
    {"low_or_absent_markers": ["cd4"]}, {"top_markers": [1]},
    {"cluster": {"id": "x", "n_cells": 0}},
    {"cluster": {"id": "x", "current_confidence": 1.1}},
    {"cluster": {"id": "x", "fraction_in_dataset": -0.1}},
    {"author_cell_type": "forbidden"}, {"cluster": {"id": "x", "patient_id": "forbidden"}},
])
def test_bad_requests(workspace, changes):
    with TestClient(create_app(workspace, annotation_token="evidence")) as client:
        response = client.post(PATH, json=payload(**changes), headers={"Authorization": "Bearer evidence"})
    assert response.status_code == 400
    assert response.json()["error"]["code"] == "INVALID_REQUEST"


def test_deduplication_and_current_annotation_does_not_anchor(workspace):
    assert query(workspace, top_markers=["CD4", "cd4", "IL7R"]).recommendation.supporting_markers == ["cd4", "IL7R"]
    result = query(workspace, cluster={"id": "x", "current_cell_type": "B cell", "current_confidence": 0.99})
    assert result.recommendation.candidate_id == "cd4_cell"


def test_no_match(workspace):
    result = query(workspace, top_markers=["ZZZ"])
    assert result.status == "no_match"
    assert result.recommendation is None and not result.evidence


@pytest.mark.parametrize("changes", [
    {"top_markers": ["CD4", "FOXP3"]},
    {"top_markers": ["CD4"], "low_or_absent_markers": ["IL7R"]},
    {"tissue": "brain"}, {"species": "Mus musculus"},
])
def test_ambiguity_contradictions_context(workspace, changes):
    result = query(workspace, **changes)
    assert result.status == "ambiguous" and result.recommendation is None
    assert result.alternative_candidates
    if "low_or_absent_markers" in changes:
        assert result.alternative_candidates[0].contradictory_markers == ["IL7R"]
    if "tissue" in changes:
        assert result.alternative_candidates[0].context_match.tissue == "cross_context"
        assert result.warnings


def test_ties_detected_before_limit(workspace):
    (workspace / "wiki/cell_identities/another.md").write_text(page("another"), encoding="utf-8")
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "tie")
    result = query(workspace, max_candidates=1)
    assert result.status == "ambiguous"
    assert result.alternative_candidates[0].candidate_id == "another"


def test_worktree_and_index_are_not_knowledge(workspace):
    original = query(workspace)
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text("broken", encoding="utf-8")
    git(workspace, "add", "wiki")
    (workspace / "wiki/cell_identities/untracked.md").write_text("broken", encoding="utf-8")
    (workspace / "schema.md").write_text("broken", encoding="utf-8")
    assert query(workspace) == original


def test_low_weight_preprint_only_is_weak_ambiguous(workspace):
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(ref1_weight=1.0, ref2_weight=1.0), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "preprint weight only")
    result = query(workspace)
    assert result.status == "ambiguous"
    assert result.alternative_candidates[0].support_level == "weak"


@pytest.mark.parametrize("status", ["queued", "running", "unfinished", "waiting_confirmation", "cancelling", "retrying"])
def test_active_run_blocks(workspace, status):
    runtime_row(workspace, run_status=status)
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


@pytest.mark.parametrize("verdict,maintenance", [("pending", "ok"), ("accepted", "failed"), ("rejected", "failed")])
def test_pending_and_maintenance_block(workspace, verdict, maintenance):
    runtime_row(workspace, verdict=verdict, maintenance=maintenance)
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


@pytest.mark.parametrize("verdict", ["accepted", "rejected"])
def test_resolved_and_maintained_allows(workspace, verdict):
    runtime_row(workspace, verdict=verdict)
    assert query(workspace).status == "matched"


def test_failed_unapproved_commit_blocks(workspace):
    runtime_row(workspace, run_status="failed")
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4]", rna_line="+CD4[r1], -FOXP3[r2]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "unapproved")
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_database_writer_blocks_capture(workspace):
    store = runtime_row(workspace)
    with sqlite3.connect(store.path) as connection:
        connection.execute("BEGIN IMMEDIATE")
        with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
            query(workspace)


def alembic_only_database(workspace: Path) -> Path:
    database = workspace / "data/runtime/cellwiki.db"
    database.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database) as connection:
        connection.execute(
            "CREATE TABLE agent_runs (run_id TEXT PRIMARY KEY, thread_id TEXT NOT NULL, "
            "status TEXT NOT NULL, payload TEXT NOT NULL, updated_at TEXT NOT NULL)"
        )
        connection.execute(
            "CREATE TABLE agent_events (run_id TEXT NOT NULL, sequence INTEGER NOT NULL, "
            "event_id TEXT NOT NULL UNIQUE, payload TEXT NOT NULL, "
            "PRIMARY KEY(run_id, sequence))"
        )
    return database


def test_alembic_only_runtime_database_does_not_block(workspace):
    alembic_only_database(workspace)
    assert query(workspace).status == "matched"


def test_alembic_only_runtime_database_still_blocks_unapproved_leftovers(workspace):
    database = alembic_only_database(workspace)
    with sqlite3.connect(database) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            (
                "r1",
                "t1",
                "failed",
                json.dumps({"status": "failed", "snapshot_commit": git(workspace, "rev-parse", "HEAD")}),
                "2026-10-12",
            ),
        )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4]", rna_line="+CD4[r1], -FOXP3[r2]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "unapproved")
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_auth_is_separate_and_does_not_initialize_runtime(workspace, monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("Annotation must not construct AgentRuntimeManager")
    monkeypatch.setattr("cellwiki.api.app.AgentRuntimeManager", forbidden)
    with TestClient(create_app(workspace, local_token="desktop", annotation_token="evidence")) as client:
        assert client.post(PATH, json=payload()).status_code == 401
        assert client.post(PATH, json=payload(), headers={"Authorization": "Bearer desktop"}).status_code == 401
        assert client.post(PATH, json=payload(), headers={"Authorization": "Bearer evidence"}).status_code == 200
        assert client.post("/api/agent/threads", headers={"Authorization": "Bearer evidence"}).status_code == 401
        assert client.post(PATH + "/", json=payload(), headers={"Authorization": "Bearer evidence"}).status_code == 200


def test_disabled_and_malformed(workspace):
    with TestClient(create_app(workspace, annotation_token="")) as client:
        body = client.post(PATH, json=payload()).json()
        assert body["error"]["code"] == "SERVICE_DISABLED"
        assert body["error"]["retryable"] is False
    with TestClient(create_app(workspace, annotation_token="evidence")) as client:
        headers = {"Authorization": "Bearer evidence"}
        assert client.post(PATH, content="{", headers=headers).status_code == 400
        assert client.post(PATH, content="x" * 64001, headers=headers).status_code == 400


def test_unavailable_is_not_no_match(tmp_path):
    with TestClient(create_app(tmp_path, annotation_token="evidence")) as client:
        response = client.post(PATH, json=payload(), headers={"Authorization": "Bearer evidence"})
    assert response.status_code == 503
    assert response.json()["error"]["code"] == "KNOWLEDGE_UNAVAILABLE"
    assert str(tmp_path) not in response.text


def test_only_grounded_markers_are_returned(workspace):
    text = page(
        rna_core="[CD4, IL7R, UNBOUND]",
        rna_line="+CD4[r1], -FOXP3[r2]",
    )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(text, encoding="utf-8")
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "partial evidence")
    result = query(workspace, modality="rna", top_markers=["CD4", "IL7R", "UNBOUND"])
    assert result.recommendation.supporting_markers == ["CD4"]
    assert all("IL7R" not in item.claim and "UNBOUND" not in item.claim for item in result.evidence)


def test_failed_run_preserves_previously_accepted_unit(workspace):
    store = runtime_row(workspace, run_status="failed", verdict="accepted")
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4]", rna_line="+CD4[r1], -FOXP3[r2]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "approved unit")
    approved = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "UPDATE pending_diffs SET payload=?",
            (json.dumps({"head_commit": approved, "data": {"maintenance": {"status": "ok"}}}),),
        )
    assert query(workspace, modality="rna").recommendation.supporting_markers == ["CD4"]
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(page(), encoding="utf-8")
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "unapproved tail")
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_older_failed_run_leftover_cannot_be_hidden_by_later_success(workspace):
    store = RuntimeStore(workspace)
    base = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            ("r_failed", "t1", "failed", json.dumps({"status": "failed", "snapshot_commit": base}), "2026-10-12"),
        )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4]", rna_line="+CD4[r1], -FOXP3[r2]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "failed run leftover")
    leftover = git(workspace, "rev-parse", "HEAD")
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(page(), encoding="utf-8")
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "later approved change")
    approved = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            ("r_ok", "t1", "succeeded", json.dumps({"status": "succeeded", "snapshot_commit": leftover}), "2026-10-13"),
        )
        connection.execute(
            "INSERT INTO pending_diffs (diff_id,run_id,thread_id,status,payload,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            (
                "diff_r_ok_1",
                "r_ok",
                "t1",
                "accepted",
                json.dumps({"snapshot_commit": leftover, "head_commit": approved, "data": {"maintenance": {"status": "ok"}}}),
                "2026-10-13",
                "2026-10-13",
            ),
        )
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_older_failed_run_tail_after_accepted_unit_blocks(workspace):
    store = RuntimeStore(workspace)
    base = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            ("r_failed", "t1", "failed", json.dumps({"status": "failed", "snapshot_commit": base}), "2026-10-12"),
        )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4]", rna_line="+CD4[r1], -FOXP3[r2]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "reviewed unit")
    reviewed = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO pending_diffs (diff_id,run_id,thread_id,status,payload,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            (
                "diff_r_failed_1",
                "r_failed",
                "t1",
                "accepted",
                json.dumps({"snapshot_commit": base, "head_commit": reviewed, "data": {"maintenance": {"status": "ok"}}}),
                "2026-10-12",
                "2026-10-12",
            ),
        )
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(
        page(rna_core="[CD4, IL7R, GPR183]"), encoding="utf-8"
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "unpublished tail")
    tail = git(workspace, "rev-parse", "HEAD")
    (workspace / "wiki/cell_identities/cd4_cell.md").write_text(page(), encoding="utf-8")
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "later approved change")
    approved = git(workspace, "rev-parse", "HEAD")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_runs (run_id,thread_id,status,payload,updated_at) VALUES (?,?,?,?,?)",
            ("r_ok", "t1", "succeeded", json.dumps({"status": "succeeded", "snapshot_commit": tail}), "2026-10-13"),
        )
        connection.execute(
            "INSERT INTO pending_diffs (diff_id,run_id,thread_id,status,payload,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            (
                "diff_r_ok_1",
                "r_ok",
                "t1",
                "accepted",
                json.dumps({"snapshot_commit": tail, "head_commit": approved, "data": {"maintenance": {"status": "ok"}}}),
                "2026-10-13",
                "2026-10-13",
            ),
        )
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_older_failed_maintenance_cannot_be_hidden(workspace):
    store = runtime_row(workspace, verdict="accepted", maintenance="failed")
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO pending_diffs (diff_id,run_id,thread_id,status,payload,created_at,updated_at) VALUES (?,?,?,?,?,?,?)",
            ("diff_r1_2", "r1", "t1", "accepted", json.dumps({"data": {"maintenance": {"status": "ok"}}}), "2026-10-13", "2026-10-13"),
        )
    with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
        query(workspace)


def test_runtime_maintenance_guard_blocks(workspace):
    from cellwiki.services.agent_runtime import AgentRuntimeManager

    runtime = object.__new__(AgentRuntimeManager)
    runtime._maintenance_lock = threading.RLock()
    ready = threading.Event()
    release = threading.Event()

    def maintain():
        with runtime._maintenance_lock:
            ready.set()
            release.wait(10)

    worker = threading.Thread(target=maintain)
    worker.start()
    assert ready.wait(5)
    try:
        with pytest.raises(AnnotationUnavailable, match="KNOWLEDGE_BUSY"):
            with runtime.annotation_read_guard():
                pytest.fail("maintenance must block capture")
    finally:
        release.set()
        worker.join(5)


def test_real_http_smoke(workspace):
    before = git(workspace, "status", "--porcelain")
    listener = socket.socket()
    listener.bind(("127.0.0.1", 0))
    port = listener.getsockname()[1]
    server = uvicorn.Server(
        uvicorn.Config(
            create_app(workspace, local_token="desktop", annotation_token="evidence"),
            log_level="error",
        )
    )
    worker = threading.Thread(target=server.run, kwargs={"sockets": [listener]}, daemon=True)
    worker.start()
    try:
        deadline = time.monotonic() + 10
        while not server.started and worker.is_alive() and time.monotonic() < deadline:
            time.sleep(0.02)
        assert server.started
        with httpx.Client(base_url=f"http://127.0.0.1:{port}", timeout=20) as client:
            assert client.post(PATH, json=payload()).status_code == 401
            response = client.post(PATH, json=payload(), headers={"Authorization": "Bearer evidence"})
            assert response.status_code == 200
            assert response.json()["recommendation"]["candidate_id"] == "cd4_cell"
            assert response.json()["knowledge_version"] == git(workspace, "rev-parse", "HEAD")
        assert git(workspace, "status", "--porcelain") == before
    finally:
        server.should_exit = True
        worker.join(10)
        listener.close()
    assert not worker.is_alive()


def test_specificity_tie_breaker_prefers_unique_subtype_marker(workspace):
    # cd8_temra and cd8_nk share GZMB (df=2); cd8_tex has unique CXCL13 (df=1)
    (workspace / "wiki/cell_identities/cd8_temra.md").write_text(
        page("cd8_temra", rna_core="[GZMB, CD8A]", rna_line="+GZMB[r1], +CD8A[r1]"),
        encoding="utf-8",
    )
    (workspace / "wiki/cell_identities/nk_like.md").write_text(
        page("nk_like", rna_core="[GZMB, NKG7]", rna_line="+GZMB[r1], +NKG7[r1]"),
        encoding="utf-8",
    )
    (workspace / "wiki/cell_identities/cd8_tex.md").write_text(
        page("cd8_tex", rna_core="[CXCL13, CD8A]", rna_line="+CXCL13[r1], +CD8A[r1]"),
        encoding="utf-8",
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "add subtypes with shared vs unique markers")

    # Querying [CD8A, CXCL13, GZMB]: both cd8_tex (CD8A+CXCL13) and cd8_temra (CD8A+GZMB)
    # match 2 markers at identical weight=40.7, but CXCL13 (df=1) beats GZMB (df=2)!
    res = query(workspace, modality="rna", top_markers=["CD8A", "CXCL13", "GZMB"])
    assert res.status == "matched"
    assert res.recommendation.candidate_id == "cd8_tex"


def test_hierarchical_condition_and_feature_synonyms(workspace):
    (workspace / "wiki/cell_identities/treg_pdac.md").write_text(
        """---
id: treg_pdac
title: Regulatory T cell
type: cell_identity
granularity: cell_type
cl_id: CL:0000815
parent: cd4_t_cell
aliases: [Treg]
core_signature:
  rna:
    pos: [FOXP3, IL2RA, PDCD1]
schema_version: 3
---

# Regulatory T cell

## Contexts

### Human · Pancreas (PDAC / high-NI)
- **RNA**: +FOXP3[r1], +IL2RA[r1], +PDCD1[r1]

## References
- [r1] Chen, A. (2025). PDAC PNI. Cancer Cell. 10.1016/test | year: 2025 | if: 48.8 | weight: 48.3
""",
        encoding="utf-8",
    )
    git(workspace, "add", "wiki/cell_identities/treg_pdac.md")
    git(workspace, "commit", "-m", "add treg pdac")

    service = AnnotationSupportService(workspace)
    result = service.query(
        AnnotationRequest(
            request_id="req-syn-hier",
            cluster={"id": "c1"},
            species="Human",
            tissue="Pancreas",
            disease="PDAC",
            top_markers=["FOXP3", "CD25", "PD-1"],
        )
    )
    assert result.status == "matched"
    assert result.recommendation is not None
    assert result.recommendation.candidate_id == "treg_pdac"
    assert result.recommendation.context_match.disease == "matched"
    assert set(result.recommendation.supporting_markers) == {"FOXP3", "CD25", "PD-1"}
    assert len(result.evidence) >= 3


def test_trailing_line_ref_grounds_preceding_signed_markers(workspace):
    (workspace / "wiki/cell_identities/tex_shorthand.md").write_text(
        """---
id: tex_shorthand
type: cell_identity
granularity: cell_state
title: Exhausted CD8+ T Cell
cl_id: CL:0001063
parent: cd8_t_cell
core_signature:
  protein:
    pos: [CD8A, PDCD1, TIGIT]
---

# Exhausted CD8+ T Cell

## Contexts
### Human · Pancreas (PDAC)
- **Protein** (CITE-seq): +CD8A, +PDCD1, +TIGIT, lo:CD127[r1]

## References
- [r1] Author (2025). Title. Cancer Cell. | year: 2025 | if: 48.8 | weight: 48.3
""",
        encoding="utf-8",
    )
    git(workspace, "add", "wiki/cell_identities/tex_shorthand.md")
    git(workspace, "commit", "-m", "add shorthand protein line")

    service = AnnotationSupportService(workspace)
    result = service.query(
        AnnotationRequest(
            request_id="req-shorthand",
            cluster={"id": "c-short"},
            species="Human",
            tissue="Pancreas",
            disease="PDAC",
            top_markers=["CD8A", "PD-1", "TIGIT"],
        )
    )
    assert result.status == "matched"
    assert result.recommendation is not None
    assert result.recommendation.candidate_id == "tex_shorthand"
    assert set(result.recommendation.supporting_markers) == {"CD8A", "PD-1", "TIGIT"}


def test_pan_tissue_and_same_tissue_outrank_foreign_verbose_page(workspace):
    (workspace / "wiki/cell_identities/liver_mac.md").write_text(
        """---
id: liver_mac
type: cell_identity
granularity: cell_state
title: Intrahepatic Macrophage
cl_id: CL:0000235
parent: immune_cell
core_signature:
  rna:
    pos: [LYZ, S100A8, S100A9]
---

# Intrahepatic Macrophage

## Contexts
### Human · Liver (normal)
- **RNA**: +LYZ[r1], +S100A8[r1], +S100A9[r1]

## References
- [r1] Liver Ref (2024). Title. Nature. | year: 2024 | if: 50.0 | weight: 50.0
""",
        encoding="utf-8",
    )
    (workspace / "wiki/cell_identities/bm_mono.md").write_text(
        """---
id: bm_mono
type: cell_identity
granularity: cell_type
title: Bone Marrow Monocyte
cl_id: CL:0000576
parent: immune_cell
core_signature:
  rna:
    pos: [CD14, LYZ]
---

# Bone Marrow Monocyte

## Contexts
### Human · Bone marrow (normal)
- **RNA**: +CD14[r1], +LYZ[r1]

## References
- [r1] BM Ref (2024). Title. Science. | year: 2024 | if: 44.0 | weight: 44.0
""",
        encoding="utf-8",
    )
    (workspace / "wiki/cell_identities/heart_single.md").write_text(
        """---
id: heart_single
type: cell_identity
granularity: cell_state
title: Cardiac AV Bundle Cell
cl_id: CL:0000746
parent: cardiomyocyte
core_signature:
  rna:
    pos: [KCND2]
---

# Cardiac AV Bundle Cell

## Contexts
### Human · Heart (normal)
- **RNA**: +KCND2[r1]

## References
- [r1] Heart Ref (2024). Title. Nature. | year: 2024 | if: 50.0 | weight: 50.0
""",
        encoding="utf-8",
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "add tissue ranking regression fixtures")
    res = AnnotationSupportService(workspace).query(
        AnnotationRequest(
            request_id="req-tissue-rank",
            cluster={"id": "c-mono"},
            species="Homo sapiens",
            tissue="Bone marrow",
            top_markers=["CD14", "LYZ", "S100A8", "S100A9", "KCND2"],
            max_candidates=3,
        )
    )
    assert res.status == "matched"
    assert res.recommendation.candidate_id == "bm_mono"
    ids = [res.recommendation.candidate_id] + [c.candidate_id for c in res.alternative_candidates]
    assert "heart_single" not in ids


def test_multi_clause_line_grounds_untagged_signed_markers_to_nearest_ref(workspace):
    (workspace / "wiki/cell_identities/multi_clause.md").write_text(
        """---
id: multi_clause
type: cell_identity
granularity: cell_state
title: Early Plasmablast
cl_id: CL:0000980
parent: b_cell
core_signature:
  rna:
    pos: [XBP1, HLA-DRA, CD74]
---

# Early Plasmablast

## Contexts
### Human · Multi-tissue Reference (normal)
- **RNA**: shared — +XBP1, +HLA-DRA, +CD74 (MHC-II retained)[r1]; hi:CD34[r1]; -CD3E[r1]

## References
- [r1] Ref (2024). Title. Cell. | year: 2024 | if: 45.0 | weight: 45.0
""",
        encoding="utf-8",
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "add multi-clause ref fixture")
    res = AnnotationSupportService(workspace).query(
        AnnotationRequest(
            request_id="req-multi-clause",
            cluster={"id": "c-pb"},
            species="Homo sapiens",
            tissue="Bone marrow",
            top_markers=["XBP1", "HLA-DRA", "CD74"],
            max_candidates=3,
        )
    )
    cands = ([res.recommendation] if res.recommendation else []) + list(res.alternative_candidates or [])
    pb = next(c for c in cands if c.candidate_id == "multi_clause")
    assert set(pb.supporting_markers) == {"XBP1", "HLA-DRA", "CD74"}
    # Verify hi:CD34[r1] never backtracks into fake +CD3.
    res_cd3 = AnnotationSupportService(workspace).query(
        AnnotationRequest(request_id="req-no-cd3", cluster={"id": "c-t"}, species="Homo sapiens", tissue="Bone marrow", top_markers=["CD3", "CD3E"], max_candidates=3)
    )
    c_ids = [c.candidate_id for c in (([res_cd3.recommendation] if res_cd3.recommendation else []) + list(res_cd3.alternative_candidates or []))]
    assert "multi_clause" not in c_ids


def test_single_marker_cross_context_abstains_to_no_match(workspace):
    res = query(workspace, tissue="brain", top_markers=["CD4"])
    assert res.status == "no_match"
    assert res.recommendation is None and not res.alternative_candidates


def test_compiled_snapshot_cache_hits_invalidates_and_respects_busy(workspace, monkeypatch):
    from cellwiki.services import annotation_support as mod

    calls = 0
    orig_load = AnnotationSupportService._load_files_for_version

    def counting_load(self, version: str):
        nonlocal calls
        calls += 1
        return orig_load(self, version)

    monkeypatch.setattr(AnnotationSupportService, "_load_files_for_version", counting_load)
    mod._COMPILED_CACHE.clear()

    # 1. Two separate instances (simulating app.py per-request construction) share cache for same HEAD
    r1 = query(workspace)
    r2 = query(workspace)
    assert r1 == r2
    assert calls == 1

    # 2. New commit advancing HEAD invalidates cache immediately
    (workspace / "wiki/cell_identities/cache_new.md").write_text(
        page("cache_new", rna_core="[MS4A1, CD79A]", rna_line="+MS4A1[r1], +CD79A[r1]"),
        encoding="utf-8",
    )
    git(workspace, "add", "wiki")
    git(workspace, "commit", "-m", "advance HEAD for cache invalidation")
    r3 = query(workspace, top_markers=["MS4A1", "CD79A"])
    assert r3.recommendation and r3.recommendation.candidate_id == "cache_new"
    assert calls == 2

    # 3. pending_diffs still triggers KNOWLEDGE_BUSY even when HEAD is cached
    runtime_row(workspace, run_status="succeeded", verdict="pending")
    with pytest.raises(AnnotationUnavailable) as exc:
        query(workspace, top_markers=["MS4A1", "CD79A"])
    assert exc.value.code == "KNOWLEDGE_BUSY"


def test_single_marker_species_mismatch_abstains(workspace):
    """A 1-marker hit from a mismatched species must abstain rather than return weak noise."""
    result = query(workspace, species="Mus musculus", tissue="blood", top_markers=["CD4"])
    assert result.status == "no_match"
    assert result.recommendation is None
    assert result.alternative_candidates == []


def test_single_marker_weak_suppressed_only_on_long_query(workspace):
    """P5: 1-marker weak candidates survive short (<10) queries but are suppressed on long (>=10) lists."""
    short_w = query(workspace, tissue="blood", top_markers=["CD4"], low_or_absent_markers=["IL7R"])
    assert short_w.status == "ambiguous"
    assert short_w.alternative_candidates
    long_markers = ["CD4"] + [f"NOISE{i}" for i in range(9)]
    long_w = query(workspace, tissue="blood", top_markers=long_markers, low_or_absent_markers=["IL7R"])
    assert long_w.status == "no_match"
    assert long_w.recommendation is None
    assert long_w.alternative_candidates == []
