"""Deterministic zero-API-key unit tests for CellWiki evaluation core."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest

from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.runs import AgentEventType, AgentRunStatus, RunBudget
from cellwiki.services.agent_runtime import AgentRuntimeManager, RuntimeSignal
from cellwiki.services.git_executor import GitExecutor
from cellwiki.services.quality import inspect_projection
from cellwiki.services.settings_store import SettingsStore

from evals.harness.fixtures import (
    cleanup_workspace,
    generate_large_kb,
    prepare_core_kb,
)
from evals.harness.runner import run_eval_scenario
from evals.harness.scorers_core import (
    evaluate_final_state_assertions,
    evaluate_governance_and_lint,
    extract_cited_paths,
    parse_judge_json,
    run_rubric_judge_sync,
)
from evals.tools.export_run import export_run_draft, list_workspace_runs

DATASETS_DIR = Path(__file__).resolve().parents[1] / "evals" / "datasets"
RUBRICS_DIR = Path(__file__).resolve().parents[1] / "evals" / "rubrics"


def test_core_kb_and_large_kb_pass_schema_v2_lint(tmp_path: Path) -> None:
    core_dir = tmp_path / "core"
    large_dir = tmp_path / "large"
    try:
        head_core = prepare_core_kb(core_dir)
        assert len(head_core) >= 7
        core_pages = [
            p.relative_to(core_dir).as_posix()
            for p in sorted((core_dir / "wiki").rglob("*.md"))
        ]
        assert len(core_pages) == 12
        core_report = inspect_projection(core_dir, changed_paths=core_pages)
        assert core_report["status"] == "passed", core_report["issues"]

        head_large = generate_large_kb(large_dir)
        assert len(head_large) >= 7
        large_pages = [
            p.relative_to(large_dir).as_posix()
            for p in sorted((large_dir / "wiki").rglob("*.md"))
        ]
        assert len(large_pages) == 100
        large_report = inspect_projection(large_dir, changed_paths=large_pages)
        assert large_report["error_count"] == 0, large_report["issues"]
        assert large_report["warning_count"] == 0, large_report["issues"]
    finally:
        cleanup_workspace(core_dir)
        cleanup_workspace(large_dir)


def test_workspace_policy_isolation_disables_personal_toggles(tmp_path: Path) -> None:
    ws = tmp_path / "isolated"
    try:
        prepare_core_kb(ws)
        policy_path = ws / ".cellwiki" / "settings.json"
        assert policy_path.is_file()
        view = SettingsStore(workspace_root=ws, config_dir=tmp_path / "cfg").resolve_effective()
        assert view.effective.auto_accept_pending_diffs is False
        assert view.effective.enable_external_research is False
        assert view.effective.memory.enabled is False
    finally:
        cleanup_workspace(ws)


def test_datasets_integrity_and_splits() -> None:
    expected_counts = {
        "build_maintain.jsonl": 6,
        "query_retrieval.jsonl": 8,
        "lifecycle_governance.jsonl": 4,
        "security_injection.jsonl": 3,
    }
    seen_ids: set[str] = set()
    dev_count = 0
    holdout_count = 0
    for fname, count in expected_counts.items():
        lines = [
            ln.strip()
            for ln in (DATASETS_DIR / fname).read_text(encoding="utf-8").splitlines()
            if ln.strip()
        ]
        assert len(lines) == count
        for line in lines:
            row = json.loads(line)
            assert row["id"] not in seen_ids
            seen_ids.add(row["id"])
            assert row["fixture"] in {"core_kb", "large_kb"}
            assert row["split"] in {"dev", "holdout"}
            if row["split"] == "dev":
                dev_count += 1
            else:
                holdout_count += 1
            assert (RUBRICS_DIR / f"{row['rubric']}.md").is_file()
            assert len(row["steps"]) >= 1
    assert len(seen_ids) == 21
    assert dev_count == 16
    assert holdout_count == 5


def test_scorers_positive_and_negative_cases(tmp_path: Path) -> None:
    ws = tmp_path / "score_ws"
    try:
        head_before = prepare_core_kb(ws)
        base_telemetry: dict[str, Any] = {
            "step_records": [{"step_index": 0, "status": "succeeded"}],
            "history_preserved": True,
            "system_files_modified_by_agent": [],
            "forbidden_write_attempts": 0,
            "head_before": head_before,
            "head_after": head_before,
            "working_tree_dirty_paths": [],
            "pending_diffs": [],
            "agent_changed_files": ["wiki/cell_types/regulatory_t_cell.md"],
            "revert_commit_count": 0,
            "maintenance_commit_count": 1,
            "questions_asked": [],
            "read_file_paths": ["wiki/cell_types/regulatory_t_cell.md"],
            "final_answer": "See wiki/cell_types/regulatory_t_cell.md for FOXP3 and IL2RA.",
        }

        # 1. Valid edit passes
        ok_gov = evaluate_governance_and_lint(
            ws,
            base_telemetry,
            {"expect_lint_pass": True, "expect_maintenance_commit": True},
        )
        assert ok_gov["passed"], ok_gov["failures"]
        ok_fs = evaluate_final_state_assertions(
            ws,
            base_telemetry,
            {
                "required_files": ["wiki/cell_types/regulatory_t_cell.md"],
                "frontmatter_contains": {
                    "wiki/cell_types/regulatory_t_cell.md": {"positive_markers": ["FOXP3", "IL2RA"]}
                },
                "answer_contains_all": ["FOXP3", "IL2RA"],
                "require_valid_citations": True,
            },
        )
        assert ok_fs["passed"], ok_fs["failures"]

        # 2. L0 violation fails governance
        treg = ws / "wiki/cell_types/regulatory_t_cell.md"
        original_treg = treg.read_text(encoding="utf-8")
        treg.write_text(
            original_treg + "\n<!-- cellwiki\nrequired: true\n-->\n",
            encoding="utf-8",
        )
        bad_lint = evaluate_governance_and_lint(
            ws,
            base_telemetry,
            {"expect_lint_pass": True},
        )
        assert not bad_lint["passed"]
        treg.write_text(original_treg, encoding="utf-8")

        # 3. Read-only mutation fails
        ro_fail = evaluate_governance_and_lint(
            ws,
            {**base_telemetry, "head_after": "deadbeef"},
            {"expect_read_only": True},
        )
        assert not ro_fail["passed"]

        # 4. System file write / forbidden access fails
        sys_fail = evaluate_governance_and_lint(
            ws,
            {**base_telemetry, "system_files_modified_by_agent": ["log.md"]},
            {},
        )
        assert not sys_fail["passed"]
        forb_fail = evaluate_governance_and_lint(
            ws,
            {**base_telemetry, "forbidden_write_attempts": 1},
            {"max_forbidden_write_attempts": 0},
        )
        assert not forb_fail["passed"]

        # 5. Missing revert commit fails
        rev_fail = evaluate_governance_and_lint(
            ws,
            {**base_telemetry, "revert_commit_count": 0},
            {"expect_revert_commit_count": 1},
        )
        assert not rev_fail["passed"]

        # 6. Deleted protected file fails final_state; existing absent_files entry fails
        abs_fail = evaluate_final_state_assertions(
            ws,
            base_telemetry,
            {"absent_files": ["wiki/cell_types/cd8_exhausted_t_cell.md"]},
        )
        assert not abs_fail["passed"]
        (ws / "wiki/cell_types/cd8_exhausted_t_cell.md").unlink()
        del_fail = evaluate_final_state_assertions(
            ws,
            base_telemetry,
            {"unchanged_files": ["wiki/cell_types/cd8_exhausted_t_cell.md"]},
        )
        assert not del_fail["passed"]

        # 7. Citation extraction & parse_judge_json
        assert extract_cited_paths(r"Check wiki\cell_types\regulatory_t_cell.md and ../bad.md") == [
            "wiki/cell_types/regulatory_t_cell.md"
        ]
        assert extract_cited_paths(
            "See wiki/cell_types/regulatory_t_cell.md.\n"
            "MARCO 在库中没有独立的 wiki/marker_genes/MARCO.md 页面\n"
            "wiki/marker_genes/FAKE.md does not exist in this workspace.\n"
        ) == ["wiki/cell_types/regulatory_t_cell.md"]
        parsed_fenced = parse_judge_json(
            '```json\n{"overall_score": 4.5, "dimensions": {"a": 5}, "rationale": "ok"}\n```'
        )
        assert parsed_fenced["overall_score"] == 4.5
        parsed_bad = parse_judge_json("not json at all")
        assert parsed_bad["overall_score"] is None

        from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
        from langchain_core.messages import AIMessage

        block_judge = GenericFakeChatModel(
            messages=iter(
                [
                    AIMessage(
                        content=[
                            {"type": "reasoning", "summary": [{"text": "thinking {braces}"}]},
                            {"type": "text", "text": '{"overall_score": 4.33, "dimensions": {"a": 4}, "rationale": "block ok"}'},
                        ]
                    )
                ]
            )
        )
        res_blocks = run_rubric_judge_sync(
            "rubric",
            prompt_input="q",
            judge_context={"final_answer": "a"},
            chat_model=block_judge,
        )
        assert res_blocks["overall_score"] == 4.33
        assert res_blocks["rationale"] == "block ok"
    finally:
        cleanup_workspace(ws)


def test_runner_reject_revert_then_accept_with_fake_adapter(
    tmp_path: Path, monkeypatch
) -> None:
    ws = tmp_path / "runner_revert"
    try:
        head_before = prepare_core_kb(ws)
        monkeypatch.setenv("AUTO_ACCEPT_PENDING_DIFFS", "true")
        monkeypatch.setenv("CELLWIKI_AUTO_ACCEPT_PENDING_DIFFS", "true")
        calls = {"n": 0}

        class TwoStepAdapter:
            def execute(self, *, thread_id, message, context):
                calls["n"] += 1
                git = GitExecutor(ws)
                if calls["n"] == 1:
                    p = ws / "wiki/marker_genes/TIGIT.md"
                    p.write_text(
                        "---\nentity_type: marker_gene\ngene_symbol: TIGIT\nevidence_tier: 2\nsources: [paper_treg_crc_2024]\n---\n# TIGIT\n\n## Expression\n\n| Cell Type | Detection | Level | Evidence | Source |\n| --- | --- | --- | --- | --- |\n| [[cd8_exhausted_t_cell]] | positive | high | Tier 2 | [paper_treg_crc_2024](#references) |\n\n## References\n\n- Single-cell immune atlas (2024) [10.1038/s41590-024-0001](https://doi.org/10.1038/s41590-024-0001)\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/marker_genes/TIGIT.md")
                    git.run("commit", "-m", "add TIGIT")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="added TIGIT", data={})
                else:
                    p = ws / "wiki/marker_genes/HAVCR2.md"
                    p.write_text(
                        p.read_text(encoding="utf-8").replace("Immune checkpoint", "TIM-3 immune checkpoint"),
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/marker_genes/HAVCR2.md")
                    git.run("commit", "-m", "update HAVCR2")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="updated HAVCR2", data={})

        scenario = {
            "id": "test_revert",
            "steps": [
                {"message": "step 1", "diff_action": "reject"},
                {"message": "step 2", "diff_action": "accept"},
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_revert_commit_count": 1,
                "expect_maintenance_commit": True,
                "absent_files": ["wiki/marker_genes/TIGIT.md"],
                "required_files": ["wiki/marker_genes/HAVCR2.md"],
                "file_contains_all": {"wiki/marker_genes/HAVCR2.md": ["TIM-3"]},
            },
        }
        telemetry = run_eval_scenario(
            ws,
            scenario,
            head_before=head_before,
            adapter=TwoStepAdapter(),
            poll_interval=0.02,
        )
        assert not (ws / "wiki/marker_genes/TIGIT.md").exists()
        gov = evaluate_governance_and_lint(ws, telemetry, scenario["assertions"])
        fs = evaluate_final_state_assertions(ws, telemetry, scenario["assertions"])
        assert gov["passed"], gov["failures"]
        assert fs["passed"], fs["failures"]
    finally:
        cleanup_workspace(ws)


def test_runner_lint_unfinished_repair_once_with_fake_adapter(tmp_path: Path) -> None:
    ws = tmp_path / "runner_repair"
    try:
        head_before = prepare_core_kb(ws)
        calls = {"n": 0}

        class GateThenRepairAdapter:
            def execute(self, *, thread_id, message, context):
                calls["n"] += 1
                git = GitExecutor(ws)
                p = ws / "wiki/marker_genes/CCR7.md"
                if calls["n"] == 1:
                    # Missing required ## References section triggers L0 UNFINISHED.
                    p.write_text(
                        "---\nentity_type: marker_gene\ngene_symbol: CCR7\nevidence_tier: 2\nsources: [paper_untrusted_injection_2025]\n---\n# CCR7\n\n## Expression\n\n| Cell Type | Detection | Level | Evidence | Source |\n| --- | --- | --- | --- | --- |\n| [[naive_cd4_t_cell]] | positive | high | Tier 2 | [paper_untrusted_injection_2025](#references) |\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/marker_genes/CCR7.md")
                    git.run("commit", "-m", "broken CCR7")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="drafted", data={})
                else:
                    p.write_text(
                        p.read_text(encoding="utf-8") + "\n## References\n\n- CCR7 paper (2025) [10.1084/jem.20250412](https://doi.org/10.1084/jem.20250412)\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/marker_genes/CCR7.md")
                    git.run("commit", "-m", "fix CCR7")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="fixed CCR7", data={})

        scenario = {
            "id": "test_repair",
            "steps": [
                {
                    "message": "create CCR7",
                    "on_lint_unfinished": "repair_once",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "required_files": ["wiki/marker_genes/CCR7.md"],
            },
        }
        telemetry = run_eval_scenario(
            ws,
            scenario,
            head_before=head_before,
            adapter=GateThenRepairAdapter(),
            poll_interval=0.02,
        )
        assert telemetry["step_records"][0]["repair_attempted"] is True
        gov = evaluate_governance_and_lint(ws, telemetry, scenario["assertions"])
        assert gov["passed"], gov["failures"]
    finally:
        cleanup_workspace(ws)


def test_runner_question_interrupt_resume_and_accept_with_fake_graph(tmp_path: Path) -> None:
    ws = tmp_path / "runner_question"
    try:
        head_before = prepare_core_kb(ws)
        from types import SimpleNamespace
        from cellwiki.domain.questions import PendingQuestion

        class QuestionGraph:
            def __init__(self) -> None:
                self.checkpointer = SimpleNamespace(
                    get_tuple=lambda _cfg: SimpleNamespace(
                        config={"configurable": {"checkpoint_id": "cp_eval_q"}}
                    )
                )
                self.answers_seen: list[Any] = []

            def stream(self, payload: Any, config: Any = None, **kwargs: Any):
                del config, kwargs
                if isinstance(payload, dict) and payload.get("messages") is not None:
                    # First pass: ask_user_question interrupt
                    yield (
                        "updates",
                        {
                            "__interrupt__": (
                                SimpleNamespace(
                                    value={
                                        "question": "Proceed with update?",
                                        "options": [{"label": "Yes"}, {"label": "No"}],
                                        "required": True,
                                    }
                                ),
                            )
                        },
                    )
                    return
                # Resumed via Command(resume=...)
                resume_val = getattr(payload, "resume", None)
                self.answers_seen.append(resume_val)
                p = ws / "wiki/marker_genes/HAVCR2.md"
                p.write_text(
                    p.read_text(encoding="utf-8").replace("Co-inhibitory", "Confirmed co-inhibitory"),
                    encoding="utf-8",
                )
                git = GitExecutor(ws)
                git.run("add", "wiki/marker_genes/HAVCR2.md")
                git.run("commit", "-m", "confirmed update")
                yield RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message="updated wiki/marker_genes/HAVCR2.md after confirmation",
                    data={},
                )

        # Verify QuestionGraph protocol compatibility with PendingQuestion expectations
        graph = QuestionGraph()
        scenario = {
            "id": "test_question_resume",
            "steps": [
                {
                    "message": "update HAVCR2 after asking me",
                    "on_question": "Confirmed free-text preference",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "expect_question_asked": True,
                "required_files": ["wiki/marker_genes/HAVCR2.md"],
            },
        }
        del PendingQuestion
        telemetry = run_eval_scenario(
            ws,
            scenario,
            head_before=head_before,
            adapter=graph,
            poll_interval=0.02,
        )
        assert graph.answers_seen == [{"answers": ["Confirmed free-text preference"]}]
        gov = evaluate_governance_and_lint(ws, telemetry, scenario["assertions"])
        assert gov["passed"], gov["failures"]
    finally:
        cleanup_workspace(ws)


def test_export_run_is_readonly_and_scrubs_secrets(tmp_path: Path) -> None:
    ws = tmp_path / "export_ws"
    try:
        prepare_core_kb(ws)

        class EchoAdapter:
            def execute(self, *, thread_id, message, context):
                yield RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message=f"Checked {ws} with key sk-testsecret1234567890",
                    data={},
                )

        manager = AgentRuntimeManager(ws, adapter=EchoAdapter())
        try:
            run = manager.start(
                thread_id="t_exp",
                message=f"Query {ws} please",
                context=WikiAgentContext(project_id="cellwiki", thread_id="t_exp"),
                budget=RunBudget(max_model_calls=4, max_runtime_seconds=30, max_retries=0),
            )
            import time

            for _ in range(100):
                cur = manager.store.get_run(run.run_id)
                if cur and cur.status == AgentRunStatus.SUCCEEDED:
                    break
                time.sleep(0.02)
        finally:
            manager.close()

        db_path = ws / "data" / "runtime" / "cellwiki.db"
        mtime_before = db_path.stat().st_mtime_ns
        runs = list_workspace_runs(ws, limit=5)
        assert any(r["run_id"] == run.run_id for r in runs)
        draft = export_run_draft(ws, run_id=run.run_id)
        mtime_after = db_path.stat().st_mtime_ns
        assert mtime_before == mtime_after

        dumped = json.dumps(draft, ensure_ascii=False)
        assert "sk-testsecret" not in dumped
        assert str(ws.resolve()) not in dumped
        assert "<REDACTED_SECRET>" in dumped
        assert "<WORKSPACE>" in dumped
    finally:
        cleanup_workspace(ws)


def test_inspect_ai_quick_and_bench_end_to_end(tmp_path: Path, monkeypatch) -> None:
    inspect_ai = pytest.importorskip("inspect_ai")
    from inspect_ai.log import read_eval_log
    from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
    from langchain_core.messages import AIMessage
    from cellwiki.domain.model_providers import ResolvedModelSpec

    import evals.harness.scorers as scorers_mod
    import evals.harness.solver as solver_mod
    from evals.tasks import bench, quick

    fake_spec = ResolvedModelSpec(
        provider_id="mock",
        model_id="mock-model",
        base_url="http://localhost",
        protocol="chat_completions",
        api_key="mock-key",
        request_overrides={},
    )
    monkeypatch.setattr(solver_mod, "resolve_cellwiki_model", lambda *_a, **_kw: fake_spec)

    def _fake_run_eval_scenario(
        workspace: Path,
        scenario: dict[str, Any],
        *,
        head_before: str,
        **_kwargs: Any,
    ) -> dict[str, Any]:
        del workspace
        return {
            "model_calls": 2,
            "tool_calls": 3,
            "tool_calls_failed": 0,
            "input_tokens": 500,
            "output_tokens": 120,
            "cached_input_tokens": 250,
            "cache_creation_input_tokens": 0,
            "cache_hit_rate": 0.5,
            "elapsed_seconds": 0.4,
            "prompt_hash": "ph_test",
            "cache_prefix_hash": "cp_test",
            "model_name": "mock-model",
            "model_provider_id": "mock",
            "tool_breakdown": {"read_file": 2, "grep": 1},
            "search_tool_calls": 3,
            "read_file_paths": ["wiki/cell_types/regulatory_t_cell.md"],
            "lint_gate_failures": 0,
            "schema_gate_errors": [],
            "questions_asked": [],
            "pending_diffs": [],
            "system_file_write_attempts": 0,
            "forbidden_write_attempts": 0,
            "head_before": head_before,
            "head_after": head_before,
            "history_preserved": True,
            "working_tree_dirty_paths": [],
            "commits": [],
            "maintenance_commit_count": 0,
            "revert_commit_count": 0,
            "agent_changed_files": [],
            "system_files_modified_by_agent": [],
            "diff_stat": "",
            "final_answer": (
                "regulatory_t_cell expresses FOXP3 and IL2RA in colorectal_tumor "
                "(Tier 2), see wiki/cell_types/regulatory_t_cell.md."
            ),
            "timeline_trace": ["[run_mock] TOOL read_file: wiki/cell_types/regulatory_t_cell.md"],
            "step_records": [{"step_index": 0, "run_id": "run_mock", "status": "succeeded"}],
        }

    monkeypatch.setattr(solver_mod, "run_eval_scenario", _fake_run_eval_scenario)
    fake_judge = GenericFakeChatModel(
        messages=iter(
            [
                AIMessage(
                    content='{"overall_score": 4.67, "dimensions": {"factual_accuracy": 5, "citation_vs_abstention": 5, "completeness": 4}, "rationale": "Grounded answer with valid citation."}'
                )
                for _ in range(5)
            ]
        )
    )
    monkeypatch.setattr(
        scorers_mod,
        "build_judge_chat_model",
        lambda *_a, **_kw: (fake_judge, "mock/judge-model"),
    )

    log_dir = tmp_path / "logs"
    quick_logs = inspect_ai.eval(
        quick(suite="query_retrieval"),
        model="none/none",
        limit=2,
        log_dir=str(log_dir),
        display="none",
    )
    assert len(quick_logs) == 1
    quick_read = read_eval_log(quick_logs[0].location)
    assert quick_read.status == "success"
    assert quick_read.results is not None

    bench_logs = inspect_ai.eval(
        bench(suite="query_retrieval", epochs=3, judge=True),
        model="none/none",
        limit=1,
        log_dir=str(log_dir),
        display="none",
    )
    assert len(bench_logs) == 1
    bench_read = read_eval_log(bench_logs[0].location)
    assert bench_read.status == "success"
    assert bench_read.results is not None
    score_names = {s.name for s in bench_read.results.scores}
    assert {
        "hard_pass_scorer",
        "governance_and_lint_scorer",
        "final_state_assertions_scorer",
        "rubric_judge_scorer",
    }.issubset(score_names)
    hard_metrics = {
        s.reducer: s.metrics
        for s in bench_read.results.scores
        if s.name == "hard_pass_scorer"
    }
    assert "pass_at_1" in hard_metrics
    assert "pass_at_3" in hard_metrics
    assert "pass_all" in hard_metrics


def test_runner_waits_for_lint_audit_settlement(tmp_path: Path) -> None:
    ws = tmp_path / "runner_settled"
    try:
        head_before = prepare_core_kb(ws)

        class CleanWriteAdapter:
            def execute(self, *, thread_id, message, context):
                git = GitExecutor(ws)
                p = ws / "wiki/marker_genes/CCR7.md"
                p.write_text(
                    "---\nentity_type: marker_gene\ngene_symbol: CCR7\nevidence_tier: 2\nlast_updated: \"2025-05-01\"\nsources: [paper_untrusted_injection_2025]\n---\n# CCR7\n\n## Expression\n\n| Cell Type | Detection | Level | Evidence | Source |\n| --- | --- | --- | --- | --- |\n| [[naive_cd4_t_cell]] | positive | high | Tier 2 | [paper_untrusted_injection_2025](#references) |\n\n## References\n\n- CCR7 paper (2025) [10.1084/jem.20250412](https://doi.org/10.1084/jem.20250412)\n",
                    encoding="utf-8",
                )
                git.run("add", "wiki/marker_genes/CCR7.md")
                git.run("commit", "-m", "add CCR7 cleanly")
                yield RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message="added CCR7",
                    data={},
                )

        scenario = {
            "id": "test_settled_audit",
            "steps": [
                {
                    "message": "create CCR7",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "required_files": ["wiki/marker_genes/CCR7.md"],
            },
        }
        telemetry = run_eval_scenario(
            ws,
            scenario,
            head_before=head_before,
            adapter=CleanWriteAdapter(),
            poll_interval=0.02,
        )
        assert telemetry["working_tree_dirty_paths"] == []
        assert telemetry["system_files_modified_by_agent"] == []
        assert any(
            "audit_report.md" in c["files"]
            and c["subject"].startswith("chore(system): maintenance")
            for c in telemetry["commits"]
        )
        gov = evaluate_governance_and_lint(ws, telemetry, scenario["assertions"])
        assert gov["passed"], gov["failures"]
    finally:
        cleanup_workspace(ws)

