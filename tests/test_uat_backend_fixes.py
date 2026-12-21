"""Regression tests covering end-to-end UAT backend defects (P0, P1, P2)."""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any

import pytest
from fastapi.testclient import TestClient
from langchain_core.messages import AIMessage, AIMessageChunk

from cellwiki.api.app import create_app
from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.model_providers import ProviderModel
from cellwiki.domain.pending_diff import PendingDiffStatus
from cellwiki.domain.runs import (
    AgentEventType,
    AgentRun,
    AgentRunStatus,
    RunBudget,
    RunUsage,
)
from cellwiki.services.agent_runtime import (
    AgentRuntimeManager,
    RuntimeSignal,
    _signals_from_stream_item,
)
from cellwiki.services.git_executor import GitExecutor
from cellwiki.services.model_catalog import ModelCatalogService
from cellwiki.services.promotion import promote_to_raw
from cellwiki.services.quality import inspect_projection
from cellwiki.services.unit_naming import UnitNamingService
from cellwiki.services.workspace import ensure_workspace
from cellwiki.services.workspace_maintenance import (
    maintain_after_accept,
    maintain_after_lint,
    take_maintenance_warning,
)


def _init_repo(tmp_path: Path) -> Path:
    root = tmp_path / "ws"
    ensure_workspace(root)
    git = GitExecutor(root)
    git.run("add", "--", ".")
    git.run("commit", "-m", "init workspace")
    return root


def _wait_status(
    manager: AgentRuntimeManager,
    run_id: str,
    expected: set[AgentRunStatus],
    timeout: float = 30.0,
) -> AgentRun:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        run = manager.store.get_run(run_id)
        if run.status in expected:
            return run
        time.sleep(0.02)
    raise AssertionError(
        f"run {run_id} stayed in {manager.store.get_run(run_id).status}, expected {expected}"
    )


def test_p0_1_resume_elapsed_seconds_accumulates_linearly(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)

    class ShortAdapter:
        def execute(self, *, thread_id: str, message: str, context: WikiAgentContext):
            time.sleep(0.05)
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="part",
                model_call_id="c1",
            )

    manager = AgentRuntimeManager(root, adapter=ShortAdapter())
    try:
        run = AgentRun(
            run_id="run_elapsed_linear",
            thread_id="t_elapsed",
            status=AgentRunStatus.RUNNING,
            input_message="resume test",
            usage=RunUsage(elapsed_seconds=100.0),
        )
        manager.store.create_run(run)
        # Simulate three resumed segments using back-dated started_at (for wall-clock budget).
        for idx in range(3):
            current = manager.store.get_run(run.run_id)
            prior = current.usage.elapsed_seconds
            backdated = time.monotonic() - prior
            stream = [
                RuntimeSignal(
                    type=AgentEventType.MESSAGE_DELTA,
                    message=f"seg{idx}",
                    model_call_id=f"call_{idx}",
                )
            ]
            manager._consume_stream(
                run.run_id,
                "t_elapsed",
                stream,
                RunBudget(max_model_calls=20, max_runtime_seconds=7200),
                started_at=backdated,
                seen=set(),
            )
            after = manager.store.get_run(run.run_id).usage.elapsed_seconds
            # Must add only this tiny segment (< 2s), never double `prior` (~200s -> 400s -> 800s).
            assert after >= prior
            assert after - prior < 2.0
    finally:
        manager.close()


def test_p0_2_streamed_model_turn_plus_assembled_update_counts_once(
    tmp_path: Path,
) -> None:
    root = _init_repo(tmp_path)
    manager = AgentRuntimeManager(root)
    try:
        chunk_r = AIMessageChunk(
            content="",
            id="lc_run--turn1",
            additional_kwargs={"reasoning_content": "thinking"},
        )
        chunk_t = AIMessageChunk(
            content="",
            id="lc_run--turn1",
            tool_call_chunks=[
                {"name": "read_file", "args": '{"path":"index.md"}', "id": "tc_1", "index": 0}
            ],
            usage_metadata={"input_tokens": 100, "output_tokens": 20, "total_tokens": 120},
        )
        assembled = AIMessage(
            content="",
            id="resp_turn1",
            tool_calls=[{"name": "read_file", "args": {"path": "index.md"}, "id": "tc_1"}],
        )
        chunk_final = AIMessageChunk(
            content="done",
            id="lc_run--turn2",
            usage_metadata={"input_tokens": 130, "output_tokens": 10, "total_tokens": 140},
        )
        raw_items: list[Any] = [
            ("messages", (chunk_r, {})),
            ("messages", (chunk_t, {})),
            ("updates", {"model": {"messages": [assembled]}}),
            (
                "custom",
                {
                    "kind": "context_microcompact",
                    "pre_tokens": 100,
                    "post_tokens": 80,
                    "threshold": 90,
                    "replacements": [],
                },
            ),
            RuntimeSignal(
                type=AgentEventType.TOOL_COMPLETED,
                message="read_file ok",
                data={"tool_name": "read_file", "tool_call_id": "tc_1"},
            ),
            ("messages", (chunk_final, {})),
        ]
        # Verify assembled update signal carries assembled_from_update=True.
        upd_signals = _signals_from_stream_item(raw_items[2])
        assert upd_signals and all(s.assembled_from_update for s in upd_signals)

        steps_seen = [
            steps
            for _, _, steps in manager._iterate_bounded(
                raw_items,
                RunBudget(max_model_calls=10, max_runtime_seconds=7200),
                time.monotonic(),
            )
        ]
        assert steps_seen[-1] == 2
    finally:
        manager.close()


def test_p1_1_maintain_after_accept_skips_dirty_index_md(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    index_path = root / "index.md"
    index_path.write_text("# Index\n\n<!-- uncommitted agent edit -->\n", encoding="utf-8", newline="\n")

    outcome = maintain_after_accept(root, run_id="run_dirty_idx")
    assert "index.md" not in outcome.files_written
    warnings = take_maintenance_warning()
    assert "index.md" in warnings
    # The uncommitted edit must remain uncommitted in the working tree (not in HEAD).
    git = GitExecutor(root)
    assert "index.md" in git.run("status", "--porcelain")
    if outcome.commit_sha:
        committed_files = git.run("diff", "--name-only", f"{outcome.commit_sha}~1", outcome.commit_sha)
        assert "index.md" not in committed_files


def test_p1_2_audit_report_records_diff_id_and_real_page_count(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    out1 = maintain_after_lint(
        root,
        run_id="run_multi",
        diff_id="diff_run_multi_1",
        report={
            "status": "passed",
            "page_count": 12,
            "issue_count": 0,
            "error_count": 0,
            "warning_count": 0,
            "levels": {"L0": {"status": "passed"}},
        },
    )
    out2 = maintain_after_lint(
        root,
        run_id="run_multi",
        diff_id="diff_run_multi_2",
        report={
            "status": "passed_with_warnings",
            "page_count": 15,
            "issue_count": 2,
            "error_count": 0,
            "warning_count": 2,
            "levels": {"L0": {"status": "passed"}},
        },
    )
    out2_dup = maintain_after_lint(
        root,
        run_id="run_multi",
        diff_id="diff_run_multi_2",
        report={"status": "passed", "page_count": 15},
    )
    assert not out1.skipped
    assert not out2.skipped
    assert out2_dup.skipped
    audit_text = (root / "audit_report.md").read_text(encoding="utf-8")
    assert "- diff: diff_run_multi_1" in audit_text
    assert "- pages: 12" in audit_text
    assert "- diff: diff_run_multi_2" in audit_text
    assert "- pages: 15" in audit_text


def test_p1_3_pending_diff_patch_and_naming_exclude_system_files(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    git = GitExecutor(root)
    snap = git.current_head()
    # Interleaved system maintenance commit + agent commit
    (root / "log.md").write_text("system entry\n", encoding="utf-8", newline="\n")
    (root / "statistics.md").write_text("stats v2\n", encoding="utf-8", newline="\n")
    git.run("add", "--", "log.md", "statistics.md")
    git.run("commit", "-m", "chore(system): maintenance after run r1 (unfinished)")

    (root / "note.md").write_text("agent content\n", encoding="utf-8", newline="\n")
    git.run("add", "--", "note.md")
    git.run("commit", "-m", "feat: add note")
    head = git.current_head()

    manager = AgentRuntimeManager(root)
    try:
        manager.store.create_run(
            AgentRun(
                run_id="run_patch_filter",
                thread_id="t_pf",
                status=AgentRunStatus.SUCCEEDED,
                input_message="add note",
                snapshot_commit=snap,
            )
        )
        assert manager._maybe_publish_pending_diff("run_patch_filter", version_first=False)
        diff = manager.store.list_pending_diffs(limit=10)[0]
        assert diff.head_commit == head
        patch = manager.pending_diff_patch(diff.diff_id)
        assert "note.md" in patch
        assert "log.md" not in patch
        assert "statistics.md" not in patch

        naming = UnitNamingService(root, manager.store, manager._model_catalog)
        excerpt = naming._patch_excerpt(diff)
        assert "note.md" in excerpt
        assert "log.md" not in excerpt
    finally:
        manager.close()


def test_p1_4_reasoning_deltas_coalesce_without_losing_text(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    chunks = [f"tok{i} " for i in range(80)]

    class ChattyReasoningAdapter:
        def execute(self, *, thread_id: str, message: str, context: WikiAgentContext):
            for ch in chunks:
                yield RuntimeSignal(
                    type=AgentEventType.REASONING_DELTA,
                    message=ch,
                    model_call_id="call_r1",
                )
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="final answer",
                model_call_id="call_r1",
            )

    manager = AgentRuntimeManager(root, adapter=ChattyReasoningAdapter())
    try:
        started = manager.start(
            thread_id="t_coalesce",
            message="think",
            context=WikiAgentContext(thread_id="t_coalesce"),
        )
        _wait_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        events = manager.store.list_events(started.run_id)
        r_events = [e for e in events if e.type == AgentEventType.REASONING_DELTA]
        # 80 tiny tokens (~480 chars) collapse dramatically into far fewer DB rows.
        assert 1 <= len(r_events) <= 4
        assert "".join(e.message or "" for e in r_events) == "".join(chunks)
        assert manager._replayed_reasoning(started.run_id) == "".join(chunks)
    finally:
        manager.close()


def test_p1_7_and_p2_5_workspace_edit_rejects_system_files_and_writes_lf(
    tmp_path: Path,
) -> None:
    root = _init_repo(tmp_path)
    manager = AgentRuntimeManager(root)
    try:
        for sys_file in ("log.md", "overview.md", "statistics.md", "audit_report.md"):
            with pytest.raises(ValueError, match="system-maintained"):
                manager.propose_workspace_edit(sys_file, "tamper")
        # Editing index.md with CRLF normalizes to LF on disk.
        run = manager.propose_workspace_edit("index.md", "# Index\r\n\r\nline 2\r\n")
        assert run.status == AgentRunStatus.SUCCEEDED
        assert b"\r\n" not in (root / "index.md").read_bytes()
    finally:
        manager.close()


def test_p1_9_mid_run_timeout_with_checkpoint_becomes_unfinished(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _init_repo(tmp_path)
    manager = AgentRuntimeManager(root)
    try:
        run = AgentRun(
            run_id="run_timeout_mid",
            thread_id="t_to",
            status=AgentRunStatus.RUNNING,
            input_message="long task",
        )
        manager.store.create_run(run)
        monkeypatch.setattr(manager, "_run_checkpoint_is_resumable", lambda _r: True)
        settled = manager._finish_failed(run.run_id, TimeoutError("Read timed out"))
        assert settled.status == AgentRunStatus.UNFINISHED
    finally:
        manager.close()


def test_p1_10_read_only_run_does_not_hijack_preplaced_raw_files(
    tmp_path: Path,
) -> None:
    root = _init_repo(tmp_path)
    raw_paper = root / "raw" / "zheng_2021" / "paper.md"
    raw_paper.parent.mkdir(parents=True, exist_ok=True)
    raw_paper.write_text("# Preplaced paper\n", encoding="utf-8", newline="\n")

    class ReadOnlyAdapter:
        def execute(self, *, thread_id: str, message: str, context: WikiAgentContext):
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="read-only reply",
                model_call_id="c_ro",
            )

    manager = AgentRuntimeManager(root, adapter=ReadOnlyAdapter())
    try:
        started = manager.start(
            thread_id="t_ro",
            message="answer only",
            context=WikiAgentContext(thread_id="t_ro"),
        )
        _wait_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        assert manager.store.list_pending_diffs(limit=10) == []
        assert raw_paper.is_file()
    finally:
        manager.close()

    # Now an agent that creates a new file auto-versions ONLY the new file, leaving raw_paper untouched.
    class WriteOneAdapter:
        def execute(self, *, thread_id: str, message: str, context: WikiAgentContext):
            (root / "agent_note.md").write_text("created\n", encoding="utf-8", newline="\n")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="created note",
                model_call_id="c_w",
            )

    manager2 = AgentRuntimeManager(root, adapter=WriteOneAdapter())
    try:
        started2 = manager2.start(
            thread_id="t_w",
            message="write note",
            context=WikiAgentContext(thread_id="t_w"),
        )
        _wait_status(manager2, started2.run_id, {AgentRunStatus.SUCCEEDED})
        deadline = time.monotonic() + 5.0
        diffs = []
        while time.monotonic() < deadline:
            diffs = manager2.store.list_pending_diffs(limit=10)
            if diffs:
                break
            time.sleep(0.02)
        assert len(diffs) == 1
        assert diffs[0].status == PendingDiffStatus.PENDING
        assert diffs[0].files == ["agent_note.md"]
    finally:
        manager2.close()


def test_p1_12_and_p2_12_create_app_scopes_env_root_and_returns_404_for_missing_file(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = _init_repo(tmp_path)
    monkeypatch.delenv("AUTO_ACCEPT_PENDING_DIFFS", raising=False)
    monkeypatch.delenv("AGENT_MEMORY_ENABLED", raising=False)

    app = create_app(root)
    with TestClient(app) as client:
        assert (
            client.post(
                "/api/settings",
                json={"scope": "global", "agent_memory_enabled": True},
            ).status_code
            == 200
        )
        assert client.get("/api/memory").json()["status"]["enabled"] is True

        assert (
            client.post(
                "/api/settings",
                json={"scope": "workspace", "agent_memory_enabled": False},
            ).status_code
            == 200
        )
        mem = client.get("/api/memory")
        assert mem.status_code == 200
        assert mem.json()["status"]["enabled"] is False

        missing = client.get("/api/workspace/file", params={"path": "wiki/does_not_exist.md"})
        assert missing.status_code == 404


def test_p2_1_l1_skips_frontmatter_fences_and_metadata_lines_with_real_line_numbers(
    tmp_path: Path,
) -> None:
    root = _init_repo(tmp_path)
    schema_text = (Path(__file__).resolve().parents[1] / "schema.md").read_text(encoding="utf-8")
    (root / "schema.md").write_text(schema_text, encoding="utf-8", newline="\n")
    ci_dir = root / "wiki" / "cell_identities"
    ci_dir.mkdir(parents=True, exist_ok=True)
    page_path = ci_dir / "s100b_glial.md"
    page_path.write_text(
        "---\nid: s100b_glial\ntype: cell_identity\ngranularity: cell_type\n"
        "title: S100B Glial Cell\naliases: [\"S100B --- calcium binding\"]\n"
        "core_signature:\n  rna: { pos: [S100B] }\n---\n\n"
        "# S100B Glial Cell\n\n"
        "> Summary with +S100B[r1].\n\n"
        "```yaml\nignored_link: [[ignored_in_fence]]\n```\n\n"
        "## Contexts\n\n"
        "### Homo sapiens · Nerve (normal)\n"
        "- **RNA**: +S100B[r1]\n\n"
        "## Distinguishing\n\n"
        "- Distinct from [[uncreated_neighbor]][r1].\n\n"
        "## References\n\n"
        "- [r1] Author (2025). Title. Cell. | year: 2025 | if: 40.0 | weight: 39.0\n\n"
        "## Notes\n\n"
        "- Regression check for frontmatter delimiter, code fences, and real file line numbers.\n",
        encoding="utf-8",
        newline="\n",
    )
    report = inspect_projection(root, changed_paths=["wiki/cell_identities/s100b_glial.md"])
    assert report["error_count"] == 0, report["issues"]
    l1 = [i for i in report["issues"] if i.get("type") == "broken_wikilink"]
    assert len(l1) == 1, l1
    expected_line = next(
        idx
        for idx, ln in enumerate(page_path.read_text(encoding="utf-8").splitlines(), start=1)
        if "[[uncreated_neighbor]]" in ln
    )
    assert l1[0]["locator"] == f"wiki/cell_identities/s100b_glial.md:{expected_line}"


def test_p2_3_and_p2_4_live_usage_and_multiturn_paragraph_breaks(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)

    class TwoTurnAdapter:
        def execute(self, *, thread_id: str, message: str, context: WikiAgentContext):
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="先检查工作区。",
                model_call_id="turn_a",
                input_tokens=100,
                output_tokens=10,
            )
            yield RuntimeSignal(
                type=AgentEventType.TOOL_STARTED,
                message="glob",
                data={"tool_name": "glob", "tool_call_id": "t1"},
                model_call_id="turn_a",
            )
            yield RuntimeSignal(
                type=AgentEventType.TOOL_COMPLETED,
                message="glob ok",
                data={"tool_name": "glob", "tool_call_id": "t1"},
            )
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA,
                message="## 结论",
                model_call_id="turn_b",
                input_tokens=150,
                output_tokens=20,
            )

    manager = AgentRuntimeManager(root, adapter=TwoTurnAdapter())
    try:
        started = manager.start(
            thread_id="t_turns",
            message="check",
            context=WikiAgentContext(thread_id="t_turns"),
        )
        final_run = _wait_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        assert final_run.usage.input_tokens == 250
        assert final_run.usage.output_tokens == 30
        events = manager.store.list_events(started.run_id)
        final_ev = next(e for e in events if e.type == AgentEventType.FINAL_RESPONSE)
        assert final_ev.message == "先检查工作区。\n\n## 结论"
        assert manager._replayed_answer(started.run_id) == "先检查工作区。\n\n## 结论"
        usage_events = [e for e in events if e.type == AgentEventType.USAGE_UPDATED]
        assert len(usage_events) >= 2  # at least one live event + final flush
    finally:
        manager.close()


def test_p2_6_cancel_unfinished_reports_uncommitted_files(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    manager = AgentRuntimeManager(root)
    try:
        run = AgentRun(
            run_id="run_unfin_dirty",
            thread_id="t_ud",
            status=AgentRunStatus.UNFINISHED,
            input_message="work",
        )
        manager.store.create_run(run)
        manager._run_dirty_baselines[run.run_id] = {}
        (root / "leftover.md").write_text("partial\n", encoding="utf-8", newline="\n")
        cancelled = manager.cancel(run.run_id)
        assert cancelled.status == AgentRunStatus.CANCELLED
        events = manager.store.list_events(run.run_id)
        assert any(
            "leftover.md" in (e.data or {}).get("uncommitted_paths", [])
            for e in events
        )
        # Invariant 2: file stays untouched on disk (no git clean/reset --hard).
        assert (root / "leftover.md").is_file()
    finally:
        manager.close()


def test_p2_7_chinese_provider_slug_and_first_default(tmp_path: Path) -> None:
    catalog = ModelCatalogService(tmp_path, prefer_system_store=False)
    p1 = catalog.create_provider(
        name="阿里云百炼",
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        protocol="responses",
        models=[ProviderModel(id="deepseek-v4", max_input_tokens=512000)],
        api_key="sk-test-1111",
    )
    assert p1.id == "dashscope-aliyuncs"
    view = catalog.public_view()
    assert view["default_selection"] == {
        "provider_id": "dashscope-aliyuncs",
        "model_id": "deepseek-v4",
    }
    # Second Chinese provider with same host gets unique -2 suffix instead of colliding.
    p2 = catalog.create_provider(
        name="阿里云百炼备用",
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
        protocol="responses",
        models=[ProviderModel(id="qwen-max")],
    )
    assert p2.id == "dashscope-aliyuncs-2"


def test_p2_9_promote_to_raw_readable_slug_and_collision(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    att1 = tmp_path / "att_abcd1234__Huo_2023_NeuroOncol_complete.md"
    att1.write_text("# Huo 2023\n", encoding="utf-8", newline="\n")
    r1 = promote_to_raw(root, attachment_path=att1)
    assert r1["source_id"] == "huo_2023_neurooncol"

    r2 = promote_to_raw(root, attachment_path=att1)
    assert r2["source_id"] == "huo_2023_neurooncol_2"

    r3 = promote_to_raw(root, attachment_path=att1, source_id="custom_paper_2025")
    assert r3["source_id"] == "custom_paper_2025"


def test_p2_11_thread_naming_allows_unfinished_run(tmp_path: Path) -> None:
    root = _init_repo(tmp_path)
    manager = AgentRuntimeManager(root)
    try:
        manager.store.create_run(
            AgentRun(
                run_id="run_u_name",
                thread_id="t_u_name",
                status=AgentRunStatus.UNFINISHED,
                input_message="整合单细胞论文",
            )
        )
        manager.store.append_message(
            thread_id="t_u_name",
            run_id="run_u_name",
            role="user",
            content="整合单细胞论文",
            data={},
        )
        svc = UnitNamingService(
            root,
            manager.store,
            manager._model_catalog,
            completer=lambda _prompt: json.dumps({"title": "单细胞论文整合"}),
        )
        svc.name_thread_once("t_u_name")
        assert manager.store.get_thread_title_state("t_u_name") == ("单细胞论文整合", "llm")
    finally:
        manager.close()
