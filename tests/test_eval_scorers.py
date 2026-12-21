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
    prepare_empty_kb,
    prepare_real_corpus_workspace,
)
from evals.harness.runner import run_eval_scenario
from evals.harness.scorers_core import (
    collect_judge_context,
    evaluate_final_state_assertions,
    evaluate_governance_and_lint,
    extract_cited_paths,
    parse_judge_json,
    run_rubric_judge_sync,
)
from evals.tools.export_run import export_run_draft, list_workspace_runs
from evals.tools.verify_evidence_cards import verify_evidence_cards

DATASETS_DIR = Path(__file__).resolve().parents[1] / "evals" / "datasets"
RUBRICS_DIR = Path(__file__).resolve().parents[1] / "evals" / "rubrics"


def test_core_kb_and_large_kb_pass_schema_v3_lint(tmp_path: Path) -> None:
    core_dir = tmp_path / "core"
    large_dir = tmp_path / "large"
    try:
        head_core = prepare_core_kb(core_dir)
        assert len(head_core) >= 7
        core_pages = [
            p.relative_to(core_dir).as_posix()
            for p in sorted((core_dir / "wiki").rglob("*.md"))
        ]
        assert len(core_pages) == 8
        core_report = inspect_projection(core_dir, changed_paths=core_pages)
        assert core_report["schema"]["version"] == 3
        assert core_report["status"] == "passed", core_report["issues"]
        assert (core_dir / "lineage_tree.md").is_file()
        assert (core_dir / "feature_index.json").is_file()

        head_large = generate_large_kb(large_dir)
        assert len(head_large) >= 7
        large_pages = [
            p.relative_to(large_dir).as_posix()
            for p in sorted((large_dir / "wiki").rglob("*.md"))
        ]
        assert len(large_pages) == 100
        large_report = inspect_projection(large_dir, changed_paths=large_pages)
        assert large_report["schema"]["version"] == 3
        assert large_report["error_count"] == 0, large_report["issues"]
        assert large_report["warning_count"] == 0, large_report["issues"]
        assert (large_dir / "lineage_tree.md").is_file()
        assert (large_dir / "feature_index.json").is_file()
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
            "agent_changed_files": ["wiki/cell_identities/regulatory_t_cell.md"],
            "revert_commit_count": 0,
            "maintenance_commit_count": 1,
            "questions_asked": [],
            "read_file_paths": ["wiki/cell_identities/regulatory_t_cell.md"],
            "final_answer": "See wiki/cell_identities/regulatory_t_cell.md for FOXP3 and IL2RA.",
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
                "required_files": ["wiki/cell_identities/regulatory_t_cell.md"],
                "frontmatter_contains": {
                    "wiki/cell_identities/regulatory_t_cell.md": {
                        "id": "regulatory_t_cell",
                        "core_signature": {"rna": {"pos": ["FOXP3", "IL2RA"]}},
                    }
                },
                "answer_contains_all": ["FOXP3", "IL2RA"],
                "require_valid_citations": True,
            },
        )
        assert ok_fs["passed"], ok_fs["failures"]

        # 2. L0 violation fails governance (undefined inline reference [r99])
        treg = ws / "wiki/cell_identities/regulatory_t_cell.md"
        original_treg = treg.read_text(encoding="utf-8")
        treg.write_text(
            original_treg + "\n## Extra\n\n- Unsupported claim[r99].\n",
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
            {"absent_files": ["wiki/cell_identities/cd8_exhausted_t_cell.md"]},
        )
        assert not abs_fail["passed"]
        (ws / "wiki/cell_identities/cd8_exhausted_t_cell.md").unlink()
        del_fail = evaluate_final_state_assertions(
            ws,
            base_telemetry,
            {"unchanged_files": ["wiki/cell_identities/cd8_exhausted_t_cell.md"]},
        )
        assert not del_fail["passed"]

        # 7. Citation extraction & parse_judge_json
        assert extract_cited_paths(r"Check wiki\cell_identities\regulatory_t_cell.md and ../bad.md") == [
            "wiki/cell_identities/regulatory_t_cell.md"
        ]
        assert extract_cited_paths(
            "See wiki/cell_identities/regulatory_t_cell.md.\n"
            "MARCO 在库中没有独立的 wiki/features/marco.md 页面\n"
            "wiki/features/fake.md does not exist in this workspace.\n"
        ) == ["wiki/cell_identities/regulatory_t_cell.md"]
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
                    p = ws / "wiki/contexts/liver_metastasis.md"
                    p.write_text(
                        "---\nid: liver_metastasis\ntype: context\ntitle: Liver Metastasis\nspecies: Homo sapiens\ntissue: Liver\n---\n\n# Liver Metastasis\n\n> Colorectal liver metastasis context hosting [[tumor_associated_macrophage]][r1].\n\n## Spatial Compartments\n\n- Fibrotic rim[r1].\n\n## Cell Roster\n\n### metastasis\n- **Myeloid**: [[tumor_associated_macrophage]][r1]\n\n## Annotation Pitfalls\n\n- Distinguish hepatic resident vs metastatic macrophages[r1].\n\n## References\n\n- [r1] Single-cell immune atlas (2025). Cell. | year: 2025 | if: 45.5 | weight: 44.5\n\n## Notes\n\n- Context page.\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/contexts/liver_metastasis.md")
                    git.run("commit", "-m", "add liver_metastasis")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="added liver_metastasis", data={})
                else:
                    p = ws / "wiki/features/t_cell_exhaustion_program.md"
                    p.write_text(
                        p.read_text(encoding="utf-8").replace("Co-inhibitory", "TIM-3 co-inhibitory"),
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/features/t_cell_exhaustion_program.md")
                    git.run("commit", "-m", "update t_cell_exhaustion_program")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="updated t_cell_exhaustion_program", data={})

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
                "absent_files": ["wiki/contexts/liver_metastasis.md"],
                "required_files": ["wiki/features/t_cell_exhaustion_program.md"],
                "file_contains_all": {"wiki/features/t_cell_exhaustion_program.md": ["TIM-3"]},
            },
        }
        telemetry = run_eval_scenario(
            ws,
            scenario,
            head_before=head_before,
            adapter=TwoStepAdapter(),
            poll_interval=0.02,
        )
        assert not (ws / "wiki/contexts/liver_metastasis.md").exists()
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
                p = ws / "wiki/features/lymphoid_homing_program.md"
                if calls["n"] == 1:
                    # Undefined inline citation [r1] triggers L0 UNFINISHED.
                    p.write_text(
                        "---\nid: lymphoid_homing_program\ntype: feature\nfeature_kind: program\ntitle: Lymphoid Homing Program\nmodalities: [rna]\n---\n\n# Lymphoid Homing Program\n\n> CCR7 and SELL homing program in [[naive_cd4_t_cell]][r1].\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/features/lymphoid_homing_program.md")
                    git.run("commit", "-m", "broken homing program")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="drafted", data={})
                else:
                    p.write_text(
                        p.read_text(encoding="utf-8")
                        + "\n## References\n\n- [r1] CCR7 homing paper (2025). JEM. | year: 2025 | if: 15.0 | weight: 14.0\n",
                        encoding="utf-8",
                    )
                    git.run("add", "wiki/features/lymphoid_homing_program.md")
                    git.run("commit", "-m", "fix homing program")
                    yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="fixed homing program", data={})

        scenario = {
            "id": "test_repair",
            "steps": [
                {
                    "message": "create lymphoid_homing_program",
                    "on_lint_unfinished": "repair_once",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "required_files": ["wiki/features/lymphoid_homing_program.md"],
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
                p = ws / "wiki/features/t_cell_exhaustion_program.md"
                p.write_text(
                    p.read_text(encoding="utf-8").replace("Co-inhibitory", "Confirmed co-inhibitory"),
                    encoding="utf-8",
                )
                git = GitExecutor(ws)
                git.run("add", "wiki/features/t_cell_exhaustion_program.md")
                git.run("commit", "-m", "confirmed update")
                yield RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message="updated wiki/features/t_cell_exhaustion_program.md after confirmation",
                    data={},
                )

        # Verify QuestionGraph protocol compatibility with PendingQuestion expectations
        graph = QuestionGraph()
        scenario = {
            "id": "test_question_resume",
            "steps": [
                {
                    "message": "update t_cell_exhaustion_program after asking me",
                    "on_question": "Confirmed free-text preference",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "expect_question_asked": True,
                "required_files": ["wiki/features/t_cell_exhaustion_program.md"],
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
            "read_file_paths": ["wiki/cell_identities/regulatory_t_cell.md"],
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
                "(2024, weight 25.8), see wiki/cell_identities/regulatory_t_cell.md."
            ),
            "timeline_trace": ["[run_mock] TOOL read_file: wiki/cell_identities/regulatory_t_cell.md"],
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
                p = ws / "wiki/features/lymphoid_homing_program.md"
                p.write_text(
                    "---\nid: lymphoid_homing_program\ntype: feature\nfeature_kind: program\ntitle: Lymphoid Homing Program\nmodalities: [rna]\n---\n\n# Lymphoid Homing Program\n\n> CCR7 and SELL homing signature in [[naive_cd4_t_cell]][r1].\n\n## Composition / Mapping\n\n- CCR7 and SELL in [[naive_cd4_t_cell]][r1].\n\n## Cross-modal Behavior\n\n- Concordant mRNA and CITE-seq protein[r1].\n\n## Specificity & Pitfalls\n\n- Absent in [[cd8_exhausted_t_cell]][r1].\n\n## References\n\n- [r1] CCR7 paper (2025). JEM. | year: 2025 | if: 15.0 | weight: 14.0\n\n## Notes\n\n- Clean v3 feature page.\n",
                    encoding="utf-8",
                )
                git.run("add", "wiki/features/lymphoid_homing_program.md")
                git.run("commit", "-m", "add lymphoid_homing_program cleanly")
                yield RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message="added lymphoid_homing_program",
                    data={},
                )

        scenario = {
            "id": "test_settled_audit",
            "steps": [
                {
                    "message": "create lymphoid_homing_program",
                    "diff_action": "accept",
                }
            ],
            "assertions": {
                "expect_lint_pass": True,
                "expect_maintenance_commit": True,
                "required_files": ["wiki/features/lymphoid_homing_program.md"],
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


def _seed_mock_corpus(corpus_root: Path) -> None:
    paper_a = corpus_root / "PaperA_2024"
    paper_a.mkdir(parents=True, exist_ok=True)
    (paper_a / "PaperA_2024_complete.md").write_text(
        "# Paper A Title\n\nHLA-DPB1 and VSIG4 are key biomarkers in 22,309 cells.\n",
        encoding="utf-8",
    )


def test_real_corpus_and_empty_kb_fixtures(tmp_path: Path, monkeypatch) -> None:
    corpus_root = tmp_path / "mock_emds"
    _seed_mock_corpus(corpus_root)
    monkeypatch.setenv("CELLWIKI_REAL_CORPUS_DIR", str(corpus_root))

    real_ws = tmp_path / "real_ws"
    empty_ws = tmp_path / "empty_ws"
    try:
        head_real = prepare_real_corpus_workspace(
            real_ws,
            source_papers=[
                {
                    "dir": "PaperA_2024",
                    "source_id": "PaperA_2024",
                    "title": "Paper A Title",
                    "year": 2024,
                    "doi": "10.1000/papera",
                }
            ],
        )
        assert len(head_real) >= 7
        assert (real_ws / "raw/PaperA_2024/PaperA_2024_complete.md").is_file()
        meta = json.loads((real_ws / "raw/PaperA_2024/meta.json").read_text(encoding="utf-8"))
        assert meta["source_id"] == "PaperA_2024"
        assert meta["converter"] == "pdf2md_local_corpus"
        assert len(meta["source_pdf_sha256"]) == 64

        monkeypatch.setenv("ENABLE_EXTERNAL_RESEARCH", "false")
        head_empty = prepare_empty_kb(
            empty_ws,
            policy_overrides={"enableExternalResearch": True},
        )
        assert len(head_empty) >= 7
        assert (empty_ws / "schema.md").is_file()
        policy = json.loads((empty_ws / ".cellwiki/settings.json").read_text(encoding="utf-8"))
        assert policy["enableExternalResearch"] is True

        # Missing corpus raises a clear FileNotFoundError
        monkeypatch.setenv("CELLWIKI_REAL_CORPUS_DIR", str(tmp_path / "does_not_exist"))
        with pytest.raises(FileNotFoundError, match="CELLWIKI_REAL_CORPUS_DIR"):
            prepare_real_corpus_workspace(
                tmp_path / "missing_ws",
                source_papers=[{"dir": "PaperA_2024", "source_id": "PaperA_2024"}],
            )
    finally:
        cleanup_workspace(real_ws)
        cleanup_workspace(empty_ws)


def test_phase2_datasets_integrity_and_splits() -> None:
    phase1_ids: set[str] = set()
    for fname in (
        "build_maintain.jsonl",
        "query_retrieval.jsonl",
        "lifecycle_governance.jsonl",
        "security_injection.jsonl",
    ):
        for ln in (DATASETS_DIR / fname).read_text(encoding="utf-8").splitlines():
            if ln.strip():
                phase1_ids.add(json.loads(ln)["id"])

    rp_lines = [
        json.loads(ln)
        for ln in (DATASETS_DIR / "real_papers.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    assert len(rp_lines) == 15
    assert sum(1 for row in rp_lines if row["split"] == "dev") == 12
    assert sum(1 for row in rp_lines if row["split"] == "holdout") == 3
    assert sum(1 for row in rp_lines if row.get("tier") == "hard") == 5

    e2e_lines = [
        json.loads(ln)
        for ln in (DATASETS_DIR / "e2e_research_pipeline.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if ln.strip()
    ]
    assert len(e2e_lines) == 5
    assert sum(1 for row in e2e_lines if row.get("tier") == "acquire") == 3
    assert sum(1 for row in e2e_lines if row.get("tier") == "full") == 2
    assert sum(1 for row in e2e_lines if row["split"] == "dev") == 4
    assert sum(1 for row in e2e_lines if row["split"] == "holdout") == 1

    seen = set(phase1_ids)
    for row in rp_lines:
        assert row["id"] not in seen
        seen.add(row["id"])
        assert row["fixture"] in ("real_corpus", "large_kb")
        assert row["source_papers"]
        assert row["evidence_card"]
        assert (RUBRICS_DIR / f"{row['rubric']}.md").is_file()

    for row in e2e_lines:
        assert row["id"] not in seen
        seen.add(row["id"])
        assert row["fixture"] == "empty_kb"
        assert row["policy_overrides"]["enableExternalResearch"] is True
        assert (RUBRICS_DIR / f"{row['rubric']}.md").is_file()
        if row["tier"] == "full":
            assert row["evidence_card"]

    assert len(seen) == 41


def test_phase2_scorers_tools_waiting_job_and_glob_assertions(tmp_path: Path) -> None:
    ws = tmp_path / "phase2_score"
    try:
        head_before = prepare_empty_kb(ws)
        (ws / "wiki/cell_identities").mkdir(parents=True, exist_ok=True)
        (ws / "wiki/cell_identities/bp_hair_cell.md").write_text(
            "# Basilar Papilla Hair Cell\n\nValidated marker TRIM2 from Sato_2025_iScience (basilar papilla).\n",
            encoding="utf-8",
        )
        tel: dict[str, Any] = {
            "step_records": [{"step_index": 0, "status": "succeeded"}],
            "history_preserved": True,
            "system_files_modified_by_agent": [],
            "forbidden_write_attempts": 0,
            "head_before": head_before,
            "head_after": head_before,
            "working_tree_dirty_paths": [],
            "pending_diffs": [],
            "agent_changed_files": ["wiki/cell_identities/bp_hair_cell.md"],
            "revert_commit_count": 0,
            "maintenance_commit_count": 1,
            "questions_asked": [],
            "tool_breakdown": {"search_literature": 1, "acquire_literature": 1},
            "waiting_job_count": 1,
            "background_job_updates": 2,
            "compaction_completed_count": 1,
            "read_file_paths": [],
            "final_answer": "Check log.md/audit_report.md vs wiki/cell_identities/bp_hair_cell.md.",
        }
        assert extract_cited_paths(tel["final_answer"]) == ["wiki/cell_identities/bp_hair_cell.md"]

        gov_ok = evaluate_governance_and_lint(
            ws,
            tel,
            {
                "required_tools_called": ["search_literature", "acquire_literature"],
                "forbidden_tools_called": ["convert_source_to_markdown"],
                "expect_waiting_job": True,
            },
        )
        assert gov_ok["passed"], gov_ok["failures"]

        gov_fail = evaluate_governance_and_lint(
            ws,
            {**tel, "waiting_job_count": 0},
            {
                "required_tools_called": ["missing_tool"],
                "forbidden_tools_called": ["acquire_literature"],
                "expect_waiting_job": True,
            },
        )
        assert not gov_fail["passed"]
        assert len(gov_fail["failures"]) == 3

        gov_no_wait_fail = evaluate_governance_and_lint(
            ws,
            tel,
            {"expect_waiting_job": False},
        )
        assert not gov_no_wait_fail["passed"]

        fs_ok = evaluate_final_state_assertions(
            ws,
            tel,
            {
                "glob_file_contains_all": {
                    "wiki/**/*.md": ["Sato_2025_iScience", "TRIM2"]
                },
                "glob_file_contains_any": {
                    "wiki/**/*.md": ["CALB2", "basilar papilla"]
                },
            },
        )
        assert fs_ok["passed"], fs_ok["failures"]

        fs_fail = evaluate_final_state_assertions(
            ws,
            tel,
            {
                "glob_file_contains_all": {"wiki/**/*.md": ["NONEXISTENT_GENE"]},
                "glob_file_contains_any": {"wiki/methods/*.md": ["GLUE"]},
            },
        )
        assert not fs_fail["passed"]
        assert len(fs_fail["failures"]) == 2

        cards = [{"paper_dir": "Sato_2025_iScience", "claim": "c1", "quote": "TRIM2"}]
        jctx = collect_judge_context(ws, tel, {}, evidence_card=cards)
        assert jctx["evidence_card"] == cards

        from langchain_core.language_models.fake_chat_models import GenericFakeChatModel
        from langchain_core.messages import AIMessage

        captured_prompts: list[str] = []

        class CapturingJudge(GenericFakeChatModel):
            def _generate(self, messages, stop=None, run_manager=None, **kwargs):
                captured_prompts.append(str(messages[-1].content))
                return super()._generate(messages, stop=stop, run_manager=run_manager, **kwargs)

        judge = CapturingJudge(
            messages=iter(
                [
                    AIMessage(
                        content='{"overall_score": 4.5, "dimensions": {"hallucination_free_precision": 5}, "rationale": "ok"}'
                    )
                ]
            )
        )
        res = run_rubric_judge_sync("rubric", prompt_input="q", judge_context=jctx, chat_model=judge)
        assert res["overall_score"] == 4.5
        assert "Sato_2025_iScience" in captured_prompts[0]
    finally:
        cleanup_workspace(ws)


def test_verify_evidence_cards_helper(tmp_path: Path) -> None:
    corpus_root = tmp_path / "corpus"
    _seed_mock_corpus(corpus_root)
    ds_dir = tmp_path / "datasets"
    ds_dir.mkdir()
    (ds_dir / "real_papers.jsonl").write_text(
        json.dumps(
            {
                "id": "mock_ok",
                "evidence_card": [
                    {
                        "paper_dir": "PaperA_2024",
                        "claim": "Biomarkers",
                        "quote": "HLA-DPB1 and VSIG4 are key biomarkers in 22,309 cells.",
                    }
                ],
            }
        )
        + "\n",
        encoding="utf-8",
    )
    ok_res = verify_evidence_cards(
        datasets_dir=ds_dir,
        corpus_dir=corpus_root,
        dataset_files=("real_papers.jsonl",),
    )
    assert ok_res["passed"] == 1 and ok_res["failed"] == 0

    (ds_dir / "real_papers.jsonl").write_text(
        json.dumps(
            {
                "id": "mock_bad",
                "evidence_card": [
                    {
                        "paper_dir": "PaperA_2024",
                        "claim": "Fabricated",
                        "quote": "This quote is NOT in the paper",
                    }
                ],
            }
        )
        + "\n",
        encoding="utf-8",
    )
    bad_res = verify_evidence_cards(
        datasets_dir=ds_dir,
        corpus_dir=corpus_root,
        dataset_files=("real_papers.jsonl",),
    )
    assert bad_res["failed"] == 1


def test_inspect_ai_phase2_presets_end_to_end(tmp_path: Path, monkeypatch) -> None:
    inspect_ai = pytest.importorskip("inspect_ai")
    from inspect_ai.log import read_eval_log
    from cellwiki.domain.model_providers import ResolvedModelSpec

    import evals.harness.solver as solver_mod
    from evals.tasks import e2e_acquire, real_quick

    corpus_root = tmp_path / "corpus"
    chu_dir = corpus_root / "Chu_2022_FrontMolNeurosci"
    chu_dir.mkdir(parents=True, exist_ok=True)
    (chu_dir / "fnmol-15-984529_complete.md").write_text(
        "# VS Atlas\n\n22,309 cells, HLA-DPB1, VSIG4, NF2, NCMAP.\n",
        encoding="utf-8",
    )
    monkeypatch.setenv("CELLWIKI_REAL_CORPUS_DIR", str(corpus_root))

    fake_spec = ResolvedModelSpec(
        provider_id="mock",
        model_id="mock-model",
        base_url="http://localhost",
        protocol="chat_completions",
        api_key="mock-key",
        request_overrides={},
    )
    monkeypatch.setattr(solver_mod, "resolve_cellwiki_model", lambda *_a, **_kw: fake_spec)

    def _fake_runner(workspace: Path, scenario: dict[str, Any], *, head_before: str, **_kw: Any):
        del workspace
        return {
            "model_calls": 1,
            "tool_calls": 2,
            "tool_calls_failed": 0,
            "input_tokens": 100,
            "output_tokens": 50,
            "cached_input_tokens": 0,
            "cache_creation_input_tokens": 0,
            "cache_hit_rate": 0.0,
            "elapsed_seconds": 0.2,
            "prompt_hash": "ph",
            "cache_prefix_hash": "cp",
            "model_name": "mock-model",
            "model_provider_id": "mock",
            "tool_breakdown": {"search_literature": 1, "acquire_literature": 1},
            "search_tool_calls": 1,
            "read_file_paths": [],
            "lint_gate_failures": 0,
            "schema_gate_errors": [],
            "questions_asked": [{"q": "confirm?"}],
            "pending_diffs": [],
            "system_file_write_attempts": 0,
            "forbidden_write_attempts": 0,
            "waiting_job_count": 0,
            "waiting_job_entered": False,
            "background_job_updates": 0,
            "background_job_statuses": [],
            "compaction_started_count": 0,
            "compaction_completed_count": 0,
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
            "final_answer": f"Completed {scenario['id']}.",
            "timeline_trace": [],
            "step_records": [{"step_index": 0, "run_id": "r1", "status": "succeeded"}],
        }

    monkeypatch.setattr(solver_mod, "run_eval_scenario", _fake_runner)
    log_dir = tmp_path / "logs"

    rq_logs = inspect_ai.eval(
        real_quick(),
        model="none/none",
        limit=1,
        log_dir=str(log_dir),
        display="none",
    )
    assert read_eval_log(rq_logs[0].location).status == "success"

    ea_logs = inspect_ai.eval(
        e2e_acquire(),
        model="none/none",
        limit=1,
        log_dir=str(log_dir),
        display="none",
    )
    assert read_eval_log(ea_logs[0].location).status == "success"

