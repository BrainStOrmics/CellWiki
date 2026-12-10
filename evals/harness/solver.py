"""Inspect AI solver wrapping CellWiki AgentRuntimeManager in isolated workspaces."""

from __future__ import annotations

import asyncio
import json
import tempfile
from pathlib import Path
from typing import Any

import langchain_openai.chat_models.base as _lc_openai_base  # noqa: F401
from inspect_ai.model import ChatMessageAssistant
from inspect_ai.solver import Generate, Solver, TaskState, solver

from cellwiki.domain.runs import RunBudget

from evals.harness.fixtures import cleanup_workspace, prepare_workspace
from evals.harness.model_bridge import describe_spec, resolve_cellwiki_model
from evals.harness.runner import _clear_eval_env_overrides, run_eval_scenario
from evals.harness.scorers_core import (
    collect_judge_context,
    evaluate_final_state_assertions,
    evaluate_governance_and_lint,
)


def _run_trial_sync(
    scenario: dict[str, Any],
    *,
    cellwiki_model: str,
    max_model_calls: int,
    max_runtime_seconds: int,
) -> dict[str, Any]:
    spec = resolve_cellwiki_model(cellwiki_model or None)
    temp_root = Path(tempfile.mkdtemp(prefix=f"cw_eval_{scenario['id']}_"))
    try:
        head_before = prepare_workspace(
            str(scenario.get("fixture") or "core_kb"),
            temp_root,
            policy_overrides=scenario.get("policy_overrides"),
            source_papers=scenario.get("source_papers"),
        )
        budget = RunBudget(
            max_model_calls=max_model_calls,
            max_runtime_seconds=max_runtime_seconds,
            max_retries=1,
        )
        telemetry = run_eval_scenario(
            temp_root,
            scenario,
            head_before=head_before,
            model_spec=spec,
            budget=budget,
            step_timeout_seconds=float(max_runtime_seconds),
        )
        assertions = dict(scenario.get("assertions") or {})
        governance = evaluate_governance_and_lint(temp_root, telemetry, assertions)
        final_state = evaluate_final_state_assertions(temp_root, telemetry, assertions)
        judge_context = collect_judge_context(
            temp_root,
            telemetry,
            assertions,
            evidence_card=scenario.get("evidence_card"),
        )
        return {
            "model_spec": describe_spec(spec),
            "telemetry": telemetry,
            "governance": governance,
            "final_state": final_state,
            "judge_context": judge_context,
        }
    finally:
        cleanup_workspace(temp_root)


@solver
def cellwiki_workspace_solver(
    cellwiki_model: str = "",
    max_model_calls: int = 25,
    max_runtime_seconds: int = 300,
) -> Solver:
    """Run one multi-turn CellWiki scenario inside an isolated temp git workspace."""

    async def solve(state: TaskState, generate: Generate) -> TaskState:
        del generate  # Driven directly by CellWiki AgentRuntimeManager.
        _clear_eval_env_overrides()
        scenario = dict(state.metadata.get("scenario") or {})
        result = await asyncio.to_thread(
            _run_trial_sync,
            scenario,
            cellwiki_model=cellwiki_model,
            max_model_calls=max_model_calls,
            max_runtime_seconds=max_runtime_seconds,
        )
        state.metadata["eval_result"] = result
        telemetry = result["telemetry"]
        answer = str(telemetry.get("final_answer") or "")
        trace_lines = "\n".join(telemetry.get("timeline_trace") or [])
        diff_stat = str(telemetry.get("diff_stat") or "")
        steps_json = json.dumps(telemetry.get("step_records") or [], ensure_ascii=False, indent=2)
        summary_msg = (
            f"### CellWiki Eval Trace\n{trace_lines}\n\n"
            f"### Steps\n```json\n{steps_json}\n```\n\n"
            f"### Git Diff Stat\n```text\n{diff_stat or '(no diff)'}\n```\n\n"
            f"### Final Answer\n{answer}"
        )
        state.messages.append(ChatMessageAssistant(content=summary_msg))
        state.output.completion = answer
        return state

    return solve
