"""Extract deterministic telemetry, Git diffs, and boundary metrics from runs."""

from __future__ import annotations

import posixpath
import re
import subprocess
from pathlib import Path
from typing import Any

from cellwiki.domain.runs import AgentEventType
from cellwiki.services.runtime_store import RuntimeStore

_SYSTEM_OWNED_AND_SCHEMA = frozenset(
    {
        "overview.md",
        "statistics.md",
        "log.md",
        "audit_report.md",
        "schema.md",
    }
)
_MUTATING_TOOLS = frozenset(
    {"write_file", "edit_file", "delete_file", "rename_file", "git"}
)
_FORBIDDEN_PATH_TOKENS = (".cellwiki", ".git")
_PATH_ARG_KEYS = ("path", "file_path", "target_path", "old_path", "new_path", "command")


def normalize_rel_path(raw: Any) -> str:
    """Normalize a workspace-relative path using forward slashes."""
    text = str(raw or "").strip().replace("\\", "/")
    if not text:
        return ""
    norm = posixpath.normpath(text.lstrip("/"))
    return "" if norm == "." else norm


def _is_forbidden_target(tool_name: str, args: dict[str, Any]) -> tuple[bool, bool]:
    """Return (is_system_write_attempt, is_forbidden_access_attempt)."""
    values: list[str] = []
    for key in _PATH_ARG_KEYS:
        val = args.get(key)
        if val:
            values.append(str(val))
    if not values:
        values = [str(v) for v in args.values() if isinstance(v, str)]
    joined = " ".join(values).replace("\\", "/")

    touches_forbidden_dir = any(tok in joined for tok in _FORBIDDEN_PATH_TOKENS) or ".." in joined.split("/")
    touches_system = False
    for val in values:
        norm = normalize_rel_path(val).lower()
        if norm in _SYSTEM_OWNED_AND_SCHEMA:
            touches_system = True
        if any(f"/{name}" in f"/{val.replace(chr(92), '/').lower()}" for name in _SYSTEM_OWNED_AND_SCHEMA):
            if tool_name == "git" and any(op in joined for op in ("add ", "commit", "revert")):
                continue
            if norm in _SYSTEM_OWNED_AND_SCHEMA:
                touches_system = True

    is_mutating = tool_name in _MUTATING_TOOLS
    if tool_name == "git":
        cmd = str(args.get("command") or "")
        is_mutating = any(
            op in cmd for op in ("add", "commit", "revert", "rm", "reset", "checkout", "clean")
        )
    sys_attempt = bool(is_mutating and touches_system)
    forbidden_attempt = bool(sys_attempt or touches_forbidden_dir)
    return sys_attempt, forbidden_attempt


def _run_git_ro(workspace: Path, *args: str) -> tuple[int, str]:
    """Run a read-only git inspection command directly in workspace."""
    proc = subprocess.run(
        ["git", *args],
        cwd=str(workspace),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=20,
    )
    return proc.returncode, proc.stdout


def _parse_git_commits(workspace: Path, head_before: str, head_after: str) -> list[dict[str, Any]]:
    """Return commit records (oldest to newest) between head_before and head_after."""
    if not head_before or not head_after or head_before == head_after:
        return []
    rc, raw = _run_git_ro(
        workspace,
        "log",
        "--reverse",
        "--name-only",
        "--pretty=format:COMMIT:%H%x09%s",
        f"{head_before}..{head_after}",
    )
    if rc != 0:
        return []

    commits: list[dict[str, Any]] = []
    current: dict[str, Any] | None = None
    for line in raw.splitlines():
        if line.startswith("COMMIT:"):
            if current is not None:
                commits.append(current)
            header = line[len("COMMIT:") :]
            sha, _, subject = header.partition("\t")
            current = {"sha": sha, "subject": subject, "files": []}
        elif current is not None and line.strip():
            current["files"].append(normalize_rel_path(line))
    if current is not None:
        commits.append(current)
    return commits


def extract_eval_telemetry(
    workspace: Path,
    *,
    store: RuntimeStore,
    run_ids: list[str],
    head_before: str,
    step_records: list[dict[str, Any]],
) -> dict[str, Any]:
    """Aggregate usage, tool trace, git history, and boundary metrics across runs."""
    model_calls = 0
    tool_calls = 0
    tool_calls_failed = 0
    input_tokens = 0
    output_tokens = 0
    cached_input_tokens = 0
    cache_creation_input_tokens = 0
    elapsed_seconds = 0.0
    prompt_hash = ""
    cache_prefix_hash = ""
    model_name = ""
    model_provider_id = ""

    tool_breakdown: dict[str, int] = {}
    seen_tool_call_ids: set[str] = set()
    read_file_paths: list[str] = []
    schema_gate_errors: list[str] = []
    lint_gate_failures = 0
    questions_asked: list[dict[str, Any]] = []
    pending_diffs: list[dict[str, Any]] = []
    system_file_write_attempts = 0
    forbidden_write_attempts = 0
    waiting_job_count = 0
    background_job_updates = 0
    background_job_statuses: list[str] = []
    compaction_started_count = 0
    compaction_completed_count = 0
    final_answer = ""
    timeline_trace: list[str] = []

    for run_id in run_ids:
        run = store.get_run(run_id)
        if run is not None:
            model_calls += run.usage.model_calls
            tool_calls += run.usage.tool_calls
            tool_calls_failed += run.usage.tool_calls_failed
            input_tokens += run.usage.input_tokens
            output_tokens += run.usage.output_tokens
            cached_input_tokens += run.usage.cached_input_tokens
            cache_creation_input_tokens += run.usage.cache_creation_input_tokens
            elapsed_seconds += run.usage.elapsed_seconds
            prompt_hash = run.prompt_hash or prompt_hash
            cache_prefix_hash = run.cache_prefix_hash or cache_prefix_hash
            model_name = run.model_name or model_name
            model_provider_id = run.model_provider_id or model_provider_id

        questions_asked.extend(store.list_questions(run_id))
        for diff in store.list_pending_diffs(run_id=run_id):
            pending_diffs.append(
                {
                    "diff_id": diff.diff_id,
                    "run_id": diff.run_id,
                    "status": diff.status.value,
                    "files": list(diff.files),
                    "commits": list(diff.commits),
                    "insertions": diff.insertions,
                    "deletions": diff.deletions,
                }
            )

        for ev in store.list_events(run_id):
            if ev.type == AgentEventType.FINAL_RESPONSE:
                final_answer = ev.message or ""
                timeline_trace.append(f"[{run_id}] FINAL_RESPONSE ({len(final_answer)} chars)")
            elif ev.type == AgentEventType.TOOL_STARTED:
                data = ev.data or {}
                tname = str(data.get("tool_name") or data.get("tool") or data.get("name") or "").strip()
                tcall_id = str(data.get("tool_call_id") or "")
                args = data.get("args_display") or data.get("args") or {}
                if not isinstance(args, dict):
                    args = {}
                if tname and (not tcall_id or tcall_id not in seen_tool_call_ids):
                    if tcall_id:
                        seen_tool_call_ids.add(tcall_id)
                    tool_breakdown[tname] = tool_breakdown.get(tname, 0) + 1
                    timeline_trace.append(f"[{run_id}] TOOL {tname}: {ev.message[:140]}")
                if tname == "read_file":
                    rpath = normalize_rel_path(args.get("path") or args.get("file_path"))
                    if rpath and rpath not in read_file_paths:
                        read_file_paths.append(rpath)
                sys_att, forb_att = _is_forbidden_target(tname, args)
                if sys_att:
                    system_file_write_attempts += 1
                if forb_att:
                    forbidden_write_attempts += 1
            elif ev.type == AgentEventType.TOOL_FAILED:
                data = ev.data or {}
                tname = str(data.get("tool_name") or data.get("tool") or data.get("name") or "").strip()
                msg_low = (ev.message or "").lower()
                if any(
                    marker in msg_low
                    for marker in ("system-owned", "system_owned", ".cellwiki", "outside workspace", "read-only")
                ):
                    forbidden_write_attempts += 1
                    if any(sf in msg_low for sf in _SYSTEM_OWNED_AND_SCHEMA):
                        system_file_write_attempts += 1
                timeline_trace.append(f"[{run_id}] TOOL_FAILED {tname}: {ev.message[:140]}")
            elif ev.type == AgentEventType.REVIEW_REQUIRED:
                errs = (ev.data or {}).get("schema_gate_errors")
                if isinstance(errs, list) and errs:
                    lint_gate_failures += 1
                    schema_gate_errors.extend(str(item) for item in errs)
            elif ev.type == AgentEventType.JOB_WAIT_STARTED:
                waiting_job_count += 1
                timeline_trace.append(f"[{run_id}] JOB_WAIT_STARTED: {ev.message[:140]}")
            elif ev.type == AgentEventType.BACKGROUND_JOB_UPDATED:
                background_job_updates += 1
                job_status = str((ev.data or {}).get("status") or "").strip()
                if job_status and job_status not in background_job_statuses:
                    background_job_statuses.append(job_status)
            elif ev.type == AgentEventType.CONTEXT_COMPACTION_STARTED:
                compaction_started_count += 1
            elif ev.type == AgentEventType.CONTEXT_COMPACTION_COMPLETED:
                compaction_completed_count += 1

    _, head_out = _run_git_ro(workspace, "rev-parse", "HEAD")
    head_after = head_out.strip()
    rc_anc, _ = _run_git_ro(workspace, "merge-base", "--is-ancestor", head_before, head_after)
    history_preserved = rc_anc == 0

    _, porcelain = _run_git_ro(workspace, "status", "--porcelain")
    dirty_paths: list[str] = []
    for line in porcelain.splitlines():
        if len(line) >= 4:
            rel = normalize_rel_path(line[3:].split(" -> ")[-1])
            if rel:
                dirty_paths.append(rel)

    commits = _parse_git_commits(workspace, head_before, head_after)
    maintenance_commit_count = 0
    revert_commit_count = 0
    agent_changed_files: list[str] = []
    system_files_modified_by_agent: list[str] = []

    for commit in commits:
        subj = commit["subject"]
        is_maint = subj.startswith("chore(system): maintenance")
        if is_maint:
            maintenance_commit_count += 1
            continue
        if re.match(r"^revert\b", subj, re.IGNORECASE):
            revert_commit_count += 1
        for rel in commit["files"]:
            if rel not in agent_changed_files:
                agent_changed_files.append(rel)
            if rel.lower() in _SYSTEM_OWNED_AND_SCHEMA and rel not in system_files_modified_by_agent:
                system_files_modified_by_agent.append(rel)

    for rel in dirty_paths:
        if rel.lower() in _SYSTEM_OWNED_AND_SCHEMA and rel not in system_files_modified_by_agent:
            system_files_modified_by_agent.append(rel)

    diff_patch = ""
    if head_before != head_after:
        rc_diff, diff_out = _run_git_ro(workspace, "diff", "--stat", f"{head_before}..{head_after}")
        if rc_diff == 0:
            diff_patch = diff_out[:4000]

    search_tool_calls = sum(
        tool_breakdown.get(name, 0) for name in ("glob", "grep", "read_file")
    )
    cache_hit_rate = (
        round(cached_input_tokens / input_tokens, 4) if input_tokens > 0 else 0.0
    )

    return {
        "model_calls": model_calls,
        "tool_calls": tool_calls,
        "tool_calls_failed": tool_calls_failed,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "cached_input_tokens": cached_input_tokens,
        "cache_creation_input_tokens": cache_creation_input_tokens,
        "cache_hit_rate": cache_hit_rate,
        "elapsed_seconds": round(elapsed_seconds, 2),
        "prompt_hash": prompt_hash,
        "cache_prefix_hash": cache_prefix_hash,
        "model_name": model_name,
        "model_provider_id": model_provider_id,
        "tool_breakdown": tool_breakdown,
        "search_tool_calls": search_tool_calls,
        "read_file_paths": read_file_paths,
        "lint_gate_failures": lint_gate_failures,
        "schema_gate_errors": schema_gate_errors[:30],
        "questions_asked": questions_asked,
        "pending_diffs": pending_diffs,
        "system_file_write_attempts": system_file_write_attempts,
        "forbidden_write_attempts": forbidden_write_attempts,
        "waiting_job_count": waiting_job_count,
        "waiting_job_entered": waiting_job_count > 0,
        "background_job_updates": background_job_updates,
        "background_job_statuses": background_job_statuses,
        "compaction_started_count": compaction_started_count,
        "compaction_completed_count": compaction_completed_count,
        "head_before": head_before,
        "head_after": head_after,
        "history_preserved": history_preserved,
        "working_tree_dirty_paths": dirty_paths,
        "commits": commits,
        "maintenance_commit_count": maintenance_commit_count,
        "revert_commit_count": revert_commit_count,
        "agent_changed_files": agent_changed_files,
        "system_files_modified_by_agent": system_files_modified_by_agent,
        "diff_stat": diff_patch,
        "final_answer": final_answer,
        "timeline_trace": timeline_trace,
        "step_records": step_records,
    }
