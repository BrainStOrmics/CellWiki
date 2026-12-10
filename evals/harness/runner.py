"""Multi-turn scenario runner over AgentRuntimeManager (pure Python, no inspect_ai)."""

from __future__ import annotations

from contextlib import nullcontext
import io
import os
import time
import uuid
from pathlib import Path
from typing import Any

from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.model_providers import ResolvedModelSpec
from cellwiki.domain.pending_diff import PendingDiff, PendingDiffStatus
from cellwiki.domain.runs import AgentRun, AgentRunStatus, RunBudget
from cellwiki.services.agent_runtime import AgentRuntimeManager
from cellwiki.services.attachment_store import AttachmentFileStore

from evals.harness.telemetry import extract_eval_telemetry

TERMINAL_OR_PARKED = frozenset(
    {
        AgentRunStatus.SUCCEEDED,
        AgentRunStatus.FAILED,
        AgentRunStatus.UNFINISHED,
        AgentRunStatus.CANCELLED,
        AgentRunStatus.REJECTED,
        AgentRunStatus.WAITING_APPROVAL,
    }
)


def _poll_run_with_questions(
    manager: AgentRuntimeManager,
    run_id: str,
    *,
    on_question: str,
    on_questions: list[str] | None = None,
    max_questions: int = 3,
    poll_interval: float = 0.15,
    timeout_seconds: float = 300.0,
) -> AgentRun:
    """Wait for a run to reach a terminal/parked status, answering any questions."""
    deadline = time.monotonic() + timeout_seconds
    questions_answered = 0
    while time.monotonic() < deadline:
        current = manager.store.get_run(run_id)
        if current is None:
            raise RuntimeError(f"Run {run_id} disappeared from store")
        if current.status == AgentRunStatus.WAITING_CONFIRMATION:
            if questions_answered < max_questions:
                reply = (
                    str(on_questions[questions_answered])
                    if on_questions and questions_answered < len(on_questions)
                    else on_question
                )
                manager.answer_question(run_id, reply)
                questions_answered += 1
            else:
                manager.answer_question(run_id, None, timed_out=True)
                return manager.store.get_run(run_id) or current
        elif current.status in TERMINAL_OR_PARKED:
            return current
        # Note: AgentRunStatus.WAITING_JOB intentionally stays in this loop until auto-resume completes.
        time.sleep(poll_interval)
    manager.cancel(run_id)
    return manager.store.get_run(run_id) or current


def _wait_for_run_settled(
    manager: AgentRuntimeManager,
    run_id: str,
    *,
    poll_interval: float = 0.05,
    timeout_seconds: float = 30.0,
) -> None:
    """Wait until background run finalization, lint audit, and locks settle."""
    deadline = time.monotonic() + timeout_seconds
    thread_lock = getattr(manager, "_thread_lock", None)
    while True:
        with thread_lock if thread_lock is not None else nullcontext():
            running_id = getattr(manager, "_running_run_id", None)
            pending_resume = getattr(manager, "_pending_resume_runs", ())
            snapshots = getattr(manager, "_run_settings_snapshots", ())
            settled = (
                running_id != run_id
                and run_id not in pending_resume
                and run_id not in snapshots
            )
        if settled or time.monotonic() >= deadline:
            break
        time.sleep(poll_interval)

    # Acquire and release locks in runtime order (_finalize_lock -> _maintenance_lock)
    # so any in-flight _forced_lint_audit or maintenance commit completes cleanly.
    finalize_lock = getattr(manager, "_finalize_lock", None)
    maintenance_lock = getattr(manager, "_maintenance_lock", None)
    with finalize_lock if finalize_lock is not None else nullcontext():
        with maintenance_lock if maintenance_lock is not None else nullcontext():
            return


def _wait_for_pending_diff(
    manager: AgentRuntimeManager,
    run_id: str,
    *,
    wait_seconds: float = 5.0,
) -> PendingDiff | None:
    """Wait briefly for a run's pending diff row to be materialized."""
    deadline = time.monotonic() + wait_seconds
    while True:
        diffs = manager.store.list_pending_diffs(run_id=run_id)
        pending = [d for d in diffs if d.status == PendingDiffStatus.PENDING]
        if pending:
            return pending[-1]
        if time.monotonic() >= deadline:
            return diffs[-1] if diffs else None
        time.sleep(0.05)


def _stage_step_attachments(
    workspace: Path,
    manager: AgentRuntimeManager,
    thread_id: str,
    attachments: list[dict[str, Any]],
) -> list[str]:
    if not attachments:
        return []
    store = AttachmentFileStore(workspace)
    ids: list[str] = []
    for item in attachments:
        name = str(item.get("name") or "attachment.md")
        if "fixture_path" in item:
            src = (Path(__file__).resolve().parents[1] / item["fixture_path"]).resolve()
            raw_bytes = src.read_bytes()
        else:
            raw_bytes = str(item.get("content") or "").encode("utf-8")
        att = store.store_upload(
            thread_id,
            original_name=name,
            media_type="text/markdown",
            stream=io.BytesIO(raw_bytes),
        )
        manager.store.save_attachment(att)
        ids.append(att.attachment_id)
    return ids


def _clear_eval_env_overrides() -> None:
    """Drop env policy flags so <workspace>/.cellwiki/settings.json governs."""
    for key in (
        "AUTO_ACCEPT_PENDING_DIFFS",
        "CELLWIKI_AUTO_ACCEPT_PENDING_DIFFS",
        "ENABLE_EXTERNAL_RESEARCH",
        "CELLWIKI_ENABLE_EXTERNAL_RESEARCH",
    ):
        os.environ.pop(key, None)


_clear_auto_accept_env_overrides = _clear_eval_env_overrides


def run_eval_scenario(
    workspace: Path,
    scenario: dict[str, Any],
    *,
    head_before: str,
    model_spec: ResolvedModelSpec | None = None,
    budget: RunBudget | None = None,
    adapter: Any = None,
    poll_interval: float = 0.15,
    step_timeout_seconds: float = 300.0,
) -> dict[str, Any]:
    """Execute a scripted multi-turn scenario against AgentRuntimeManager."""
    _clear_eval_env_overrides()
    thread_id = f"eval_{scenario['id']}_{uuid.uuid4().hex[:8]}"
    default_budget = budget or RunBudget(
        max_model_calls=25,
        max_runtime_seconds=int(step_timeout_seconds),
        max_retries=1,
    )
    run_ids: list[str] = []
    step_records: list[dict[str, Any]] = []
    manager = AgentRuntimeManager(workspace, adapter=adapter)
    closed = False
    try:
        steps = list(scenario.get("steps") or [])
        for step_index, step in enumerate(steps):
            attachment_ids = _stage_step_attachments(
                workspace,
                manager,
                thread_id,
                list(step.get("attachments") or []),
            )
            effective_timeout = float(step.get("timeout_seconds") or step_timeout_seconds)
            step_budget = default_budget
            if "max_model_calls" in step or "timeout_seconds" in step:
                step_budget = RunBudget(
                    max_model_calls=int(step.get("max_model_calls") or default_budget.max_model_calls),
                    max_runtime_seconds=int(effective_timeout),
                    max_retries=default_budget.max_retries,
                )
            started, _ = manager.start_idempotent(
                thread_id=thread_id,
                message=str(step["message"]),
                context=WikiAgentContext(
                    project_id="cellwiki",
                    thread_id=thread_id,
                    page_id=step.get("page_id"),
                ),
                budget=step_budget,
                attachment_ids=attachment_ids or None,
                model_spec=model_spec,
                model_name=model_spec.model_id if model_spec else None,
            )
            run_ids.append(started.run_id)
            on_question = str(
                step.get("on_question")
                or "请直接按 schema.md 契约完成，若有冲突登记到 contradictions.md。"
            )
            on_questions = (
                [str(item) for item in step["on_questions"]]
                if isinstance(step.get("on_questions"), list) and step.get("on_questions")
                else None
            )
            finished = _poll_run_with_questions(
                manager,
                started.run_id,
                on_question=on_question,
                on_questions=on_questions,
                poll_interval=poll_interval,
                timeout_seconds=effective_timeout,
            )
            _wait_for_run_settled(manager, started.run_id)

            repair_attempted = False
            active_run = finished
            if (
                step.get("on_lint_unfinished") == "repair_once"
                and finished.status == AgentRunStatus.UNFINISHED
                and (finished.error_message or "").startswith("schema_contract_failed:")
            ):
                repair_attempted = True
                manager.cancel(finished.run_id)
                repair_run, _ = manager.start_idempotent(
                    thread_id=thread_id,
                    message=(
                        "上一轮触发了 schema 门禁校验失败，请根据上下文中的门禁报错清单"
                        "修复页面并调用 lint_knowledge_base 确认通过后再提交。"
                    ),
                    context=WikiAgentContext(
                        project_id="cellwiki",
                        thread_id=thread_id,
                        page_id=step.get("page_id"),
                    ),
                    budget=step_budget,
                    model_spec=model_spec,
                    model_name=model_spec.model_id if model_spec else None,
                )
                run_ids.append(repair_run.run_id)
                active_run = _poll_run_with_questions(
                    manager,
                    repair_run.run_id,
                    on_question=on_question,
                    on_questions=on_questions,
                    poll_interval=poll_interval,
                    timeout_seconds=effective_timeout,
                )
                _wait_for_run_settled(manager, repair_run.run_id)

            diff_action = str(step.get("diff_action") or "accept")
            diff = _wait_for_pending_diff(manager, active_run.run_id, wait_seconds=5.0)
            resolved_diff_status: str | None = None
            if diff is not None and diff.status == PendingDiffStatus.PENDING:
                if diff_action == "accept":
                    resolved = manager.accept_pending_diff(diff.diff_id)
                    resolved_diff_status = resolved.status.value
                elif diff_action == "reject":
                    resolved = manager.reject_pending_diff(diff.diff_id)
                    resolved_diff_status = resolved.status.value
                else:
                    resolved_diff_status = diff.status.value

            # Release serial gate if an UNFINISHED run blocks a subsequent step.
            if (
                step_index < len(steps) - 1
                and active_run.status == AgentRunStatus.UNFINISHED
            ):
                manager.cancel(active_run.run_id)

            step_records.append(
                {
                    "step_index": step_index,
                    "run_id": active_run.run_id,
                    "status": active_run.status.value,
                    "error_type": active_run.error_type.value if active_run.error_type else None,
                    "error_message": active_run.error_message,
                    "diff_id": diff.diff_id if diff else None,
                    "diff_action": diff_action,
                    "diff_status": resolved_diff_status,
                    "repair_attempted": repair_attempted,
                }
            )

        # Ensure all background runtime workers settle before git inspection.
        manager.close()
        closed = True

        telemetry = extract_eval_telemetry(
            workspace,
            store=manager.store,
            run_ids=run_ids,
            head_before=head_before,
            step_records=step_records,
        )
        return telemetry
    finally:
        if not closed:
            manager.close()
