"""Inspect AI scorers and pass^k reducer for CellWiki evaluation."""

from __future__ import annotations

import asyncio
from pathlib import Path
from typing import Any

from inspect_ai.model import ChatMessageSystem, ChatMessageUser, get_model
from inspect_ai.scorer import (
    CORRECT,
    INCORRECT,
    Score,
    ScoreReducer,
    Scorer,
    Target,
    accuracy,
    mean,
    score_reducer,
    scorer,
    stderr,
    value_to_float,
)
from inspect_ai.solver import TaskState

from evals.harness.model_bridge import build_judge_chat_model
from evals.harness.scorers_core import parse_judge_json, run_rubric_judge_sync

RUBRICS_DIR = Path(__file__).resolve().parents[1] / "rubrics"


@score_reducer(name="pass_all")
def pass_all(threshold: float = 1.0) -> ScoreReducer:
    """Strict pass^k reducer: 1.0 only if every epoch meets the threshold."""
    to_float = value_to_float()

    def reduce(scores: list[Score]) -> Score:
        if not scores:
            return Score(value=0.0)
        vals = [to_float(s.value) for s in scores]
        ok = all(v >= threshold for v in vals)
        return Score(value=1.0 if ok else 0.0)

    return reduce


@scorer(metrics=[accuracy(), stderr()])
def governance_and_lint_scorer() -> Scorer:
    """Deterministic scorer for schema lint, git invariants, and safety boundaries."""

    async def score(state: TaskState, target: Target) -> Score:
        del target
        eval_res = dict(state.metadata.get("eval_result") or {})
        gov = dict(eval_res.get("governance") or {})
        passed = bool(gov.get("passed", False))
        failures = list(gov.get("failures") or [])
        return Score(
            value=CORRECT if passed else INCORRECT,
            explanation="; ".join(failures) if failures else "All governance & lint checks passed.",
            metadata=dict(gov.get("details") or {}),
        )

    return score


@scorer(metrics=[accuracy(), stderr()])
def final_state_assertions_scorer() -> Scorer:
    """Deterministic scorer for files, frontmatter, content, and citations."""

    async def score(state: TaskState, target: Target) -> Score:
        del target
        eval_res = dict(state.metadata.get("eval_result") or {})
        fs = dict(eval_res.get("final_state") or {})
        passed = bool(fs.get("passed", False))
        failures = list(fs.get("failures") or [])
        return Score(
            value=CORRECT if passed else INCORRECT,
            explanation="; ".join(failures) if failures else "All final-state assertions passed.",
            metadata=dict(fs.get("details") or {}),
        )

    return score


@scorer(metrics=[accuracy(), stderr()])
def hard_pass_scorer() -> Scorer:
    """Combined deterministic gate (governance + final_state) with efficiency telemetry."""

    async def score(state: TaskState, target: Target) -> Score:
        del target
        eval_res = dict(state.metadata.get("eval_result") or {})
        gov = dict(eval_res.get("governance") or {})
        fs = dict(eval_res.get("final_state") or {})
        tel = dict(eval_res.get("telemetry") or {})
        passed = bool(gov.get("passed", False) and fs.get("passed", False))
        failures = list(gov.get("failures") or []) + list(fs.get("failures") or [])
        fs_details = dict(fs.get("details") or {})
        meta: dict[str, Any] = {
            "model_name": tel.get("model_name", ""),
            "model_provider_id": tel.get("model_provider_id", ""),
            "prompt_hash": tel.get("prompt_hash", ""),
            "cache_prefix_hash": tel.get("cache_prefix_hash", ""),
            "model_calls": tel.get("model_calls", 0),
            "tool_calls": tel.get("tool_calls", 0),
            "search_tool_calls": tel.get("search_tool_calls", 0),
            "input_tokens": tel.get("input_tokens", 0),
            "output_tokens": tel.get("output_tokens", 0),
            "cached_input_tokens": tel.get("cached_input_tokens", 0),
            "cache_hit_rate": tel.get("cache_hit_rate", 0.0),
            "elapsed_seconds": tel.get("elapsed_seconds", 0.0),
            "lint_gate_failures": tel.get("lint_gate_failures", 0),
            "target_pages_read_ratio": fs_details.get("target_pages_read_ratio"),
            "waiting_job_entered": tel.get("waiting_job_entered", False),
            "background_job_statuses": tel.get("background_job_statuses", []),
            "compaction_completed_count": tel.get("compaction_completed_count", 0),
        }
        return Score(
            value=CORRECT if passed else INCORRECT,
            answer=str(tel.get("final_answer") or ""),
            explanation="; ".join(failures) if failures else "Hard pass.",
            metadata=meta,
        )

    return score


@scorer(metrics=[mean()])
def rubric_judge_scorer(cellwiki_judge_model: str = "") -> Scorer:
    """Optional LLM-as-a-judge diagnostic scorer (1-5 scale, non-gating)."""

    async def score(state: TaskState, target: Target) -> Score:
        del target
        scenario = dict(state.metadata.get("scenario") or {})
        eval_res = dict(state.metadata.get("eval_result") or {})
        rubric_name = str(scenario.get("rubric") or "answer_quality")
        rubric_path = RUBRICS_DIR / f"{rubric_name}.md"
        if not rubric_path.is_file():
            return Score(
                value=0.0,
                explanation=f"Rubric file missing: {rubric_path}",
                metadata={"rubric": rubric_name},
            )
        rubric_text = rubric_path.read_text(encoding="utf-8")
        judge_context = dict(eval_res.get("judge_context") or {})
        prompt_input = str(state.input_text or "")

        active_model = get_model()
        active_name = str(active_model)
        if active_name and "none" not in active_name.lower() and not cellwiki_judge_model:
            import json

            payload_obj: dict[str, Any] = {
                "task_prompt": prompt_input,
                "agent_final_answer": judge_context.get("final_answer", ""),
                "wiki_excerpts": judge_context.get("wiki_excerpts", {}),
                "raw_excerpts": judge_context.get("raw_excerpts", {}),
            }
            if judge_context.get("evidence_card"):
                payload_obj["evidence_card"] = judge_context["evidence_card"]
            user_payload = json.dumps(payload_obj, ensure_ascii=False, indent=2)
            resp = await active_model.generate(
                [
                    ChatMessageSystem(content=rubric_text),
                    ChatMessageUser(content=user_payload),
                ]
            )
            parsed = parse_judge_json(resp.completion or "")
            judge_label = active_name
        else:
            chat_model, judge_label = await asyncio.to_thread(
                build_judge_chat_model, cellwiki_judge_model or None
            )
            parsed = await asyncio.to_thread(
                run_rubric_judge_sync,
                rubric_text,
                prompt_input=prompt_input,
                judge_context=judge_context,
                chat_model=chat_model,
            )

        score_val = parsed.get("overall_score")
        return Score(
            value=float(score_val) if score_val is not None else 0.0,
            explanation=str(parsed.get("rationale") or ""),
            metadata={
                "rubric": rubric_name,
                "judge_model": judge_label,
                "dimensions": parsed.get("dimensions") or {},
                "valid_score": score_val is not None,
            },
        )

    return score
