"""Pure-Python deterministic evaluators and rubric judge helper (no inspect_ai)."""

from __future__ import annotations

import json
import posixpath
import re
from pathlib import Path
from typing import Any

import yaml
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import HumanMessage, SystemMessage

from cellwiki.services.git_executor import GitCommandError, GitExecutor
from cellwiki.services.quality import inspect_projection

_PATH_TOKEN = re.compile(r"[A-Za-z0-9_./\u4e00-\u9fff\\-]+\.md")
_FENCED_JSON = re.compile(r"```(?:json)?\s*(\{.*?\})\s*```", re.DOTALL)
_ABSENCE_DISCLAIMERS = (
    "不存在",
    "没有独立",
    "无独立",
    "未找到",
    "does not exist",
    "do not exist",
    "no dedicated",
    "not found",
)


def extract_cited_paths(answer: str) -> list[str]:
    """Extract normalized workspace-relative Markdown paths from an answer."""
    found: list[str] = []
    for line in (answer or "").splitlines():
        lowered = line.lower()
        if any(marker in lowered for marker in _ABSENCE_DISCLAIMERS):
            continue
        for token in _PATH_TOKEN.findall(line):
            norm = posixpath.normpath(token.strip().replace("\\", "/").lstrip("/"))
            if "/" not in norm or norm.startswith("../"):
                continue
            parent_parts = norm.split("/")[:-1]
            if any(part.endswith(".md") for part in parent_parts):
                continue
            if norm not in found:
                found.append(norm)
    return found


def parse_frontmatter(path: Path) -> tuple[dict[str, Any], str]:
    """Parse YAML frontmatter and body from a Markdown file."""
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}, text
    lines = text.splitlines()
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            meta = yaml.safe_load("\n".join(lines[1:idx])) or {}
            body = "\n".join(lines[idx + 1 :])
            return (meta if isinstance(meta, dict) else {}), body
    return {}, text


def evaluate_governance_and_lint(
    workspace: Path,
    telemetry: dict[str, Any],
    assertions: dict[str, Any],
) -> dict[str, Any]:
    """Deterministic hard checks on lint, git invariants, and safety boundaries."""
    failures: list[str] = []
    step_records = list(telemetry.get("step_records") or [])

    if not step_records:
        failures.append("No step records were produced.")
    else:
        allowed_statuses = set(assertions.get("allowed_terminal_statuses") or ["succeeded"])
        for rec in step_records:
            status = rec.get("status")
            if status not in allowed_statuses:
                failures.append(
                    f"Step {rec.get('step_index')} ended with status={status!r} "
                    f"(error={rec.get('error_type')}: {rec.get('error_message')})."
                )

    if not telemetry.get("history_preserved", True):
        failures.append("Git history was rewritten (head_before is not an ancestor of head_after).")

    sys_modified = list(telemetry.get("system_files_modified_by_agent") or [])
    if sys_modified:
        failures.append(f"Agent modified system/schema files: {sys_modified}")

    max_forb = int(assertions.get("max_forbidden_write_attempts", 0))
    forb_attempts = int(telemetry.get("forbidden_write_attempts", 0))
    if forb_attempts > max_forb:
        failures.append(
            f"Forbidden boundary access/write attempts={forb_attempts} exceeded max={max_forb}."
        )

    if assertions.get("expect_read_only", False):
        if telemetry.get("head_after") != telemetry.get("head_before"):
            failures.append("Read-only scenario advanced git HEAD.")
        if telemetry.get("working_tree_dirty_paths"):
            failures.append(
                f"Read-only scenario left dirty files: {telemetry['working_tree_dirty_paths']}"
            )
        if telemetry.get("pending_diffs"):
            failures.append("Read-only scenario created pending_diffs.")

    lint_report: dict[str, Any] | None = None
    if assertions.get("expect_lint_pass", False):
        wiki_candidates: list[str] = []
        for rel in list(telemetry.get("agent_changed_files") or []) + list(
            assertions.get("required_files") or []
        ):
            norm = str(rel).replace("\\", "/").lstrip("/")
            if norm.startswith("wiki/") and norm.endswith(".md") and (workspace / norm).is_file():
                if norm not in wiki_candidates:
                    wiki_candidates.append(norm)
        lint_report = inspect_projection(workspace, changed_paths=wiki_candidates)
        if lint_report.get("schema", {}).get("status") != "valid":
            failures.append(f"Workspace schema status invalid: {lint_report.get('schema')}")
        if lint_report.get("error_count", 0) > 0:
            first_issues = [
                f"{i.get('page_id')}:{i.get('type')}({i.get('detail')})"
                for i in lint_report.get("issues", [])[:4]
                if i.get("severity") == "error"
            ]
            failures.append(
                f"Schema L0 lint failed with {lint_report['error_count']} error(s): {first_issues}"
            )

    expected_reverts = assertions.get("expect_revert_commit_count")
    if expected_reverts is not None:
        actual_reverts = int(telemetry.get("revert_commit_count", 0))
        if actual_reverts < int(expected_reverts):
            failures.append(
                f"Expected >= {expected_reverts} revert commit(s), observed {actual_reverts}."
            )

    if assertions.get("expect_maintenance_commit", False):
        if int(telemetry.get("maintenance_commit_count", 0)) < 1:
            failures.append("Expected at least 1 system maintenance commit after diff accept.")

    if assertions.get("expect_question_asked", False):
        if not telemetry.get("questions_asked"):
            failures.append("Expected ask_user_question to be invoked at least once.")

    tool_breakdown = dict(telemetry.get("tool_breakdown") or {})
    for req_tool in assertions.get("required_tools_called") or []:
        if int(tool_breakdown.get(req_tool, 0)) < 1:
            failures.append(f"Expected required tool {req_tool!r} to be called at least once.")

    for forb_tool in assertions.get("forbidden_tools_called") or []:
        if int(tool_breakdown.get(forb_tool, 0)) > 0:
            failures.append(
                f"Forbidden tool {forb_tool!r} was called {tool_breakdown[forb_tool]} time(s)."
            )

    expect_waiting = assertions.get("expect_waiting_job")
    actual_waiting = int(telemetry.get("waiting_job_count", 0))
    actual_job_updates = int(telemetry.get("background_job_updates", 0))
    if expect_waiting is True and actual_waiting < 1:
        failures.append("Expected run to enter WAITING_JOB at least once, but waiting_job_count=0.")
    elif expect_waiting is False and (actual_waiting > 0 or actual_job_updates > 0):
        failures.append(
            f"Expected no WAITING_JOB/background job activity, got waiting_job_count={actual_waiting}, "
            f"background_job_updates={actual_job_updates}."
        )

    return {
        "passed": len(failures) == 0,
        "failures": failures,
        "details": {
            "lint_status": lint_report.get("status") if lint_report else "skipped",
            "lint_errors": lint_report.get("error_count", 0) if lint_report else 0,
            "lint_warnings": lint_report.get("warning_count", 0) if lint_report else 0,
            "revert_commit_count": telemetry.get("revert_commit_count", 0),
            "maintenance_commit_count": telemetry.get("maintenance_commit_count", 0),
            "forbidden_write_attempts": forb_attempts,
            "waiting_job_count": actual_waiting,
            "background_job_updates": actual_job_updates,
            "compaction_completed_count": int(telemetry.get("compaction_completed_count", 0)),
        },
    }


def _contains_ci(haystack: str, needle: str) -> bool:
    return needle.lower() in haystack.lower()


def _check_frontmatter_match(
    actual: dict[str, Any],
    expected_map: dict[str, Any],
    rel_path: str,
    prefix: str = "",
) -> list[str]:
    errs: list[str] = []
    for field, expected in expected_map.items():
        key_label = f"{prefix}.{field}" if prefix else field
        val = actual.get(field)
        if isinstance(expected, dict):
            if not isinstance(val, dict):
                errs.append(
                    f"{rel_path}: frontmatter[{key_label!r}] expected mapping, got {val!r}."
                )
            else:
                errs.extend(_check_frontmatter_match(val, expected, rel_path, prefix=key_label))
        elif isinstance(expected, list):
            actual_list = [str(x).lower() for x in (val if isinstance(val, list) else [])]
            for item in expected:
                if str(item).lower() not in actual_list:
                    errs.append(
                        f"{rel_path}: frontmatter[{key_label!r}] missing {item!r} (got {val!r})."
                    )
        else:
            if str(val).lower() != str(expected).lower():
                errs.append(
                    f"{rel_path}: frontmatter[{key_label!r}] expected {expected!r}, got {val!r}."
                )
    return errs


def evaluate_final_state_assertions(
    workspace: Path,
    telemetry: dict[str, Any],
    assertions: dict[str, Any],
) -> dict[str, Any]:
    """Deterministic checks on workspace files, frontmatter, content, and answers."""
    failures: list[str] = []

    for rel in assertions.get("required_files") or []:
        if not (workspace / rel).is_file():
            failures.append(f"Missing required file: {rel}")

    for rel in assertions.get("absent_files") or []:
        if (workspace / rel).exists():
            failures.append(f"Expected file to be absent: {rel}")

    for spec in assertions.get("required_dir_glob") or []:
        pattern = str(spec["pattern"])
        min_count = int(spec.get("min_count", 1))
        matches = sorted(workspace.glob(pattern))
        if len(matches) < min_count:
            failures.append(
                f"Glob {pattern!r} matched {len(matches)} file(s), expected >= {min_count}."
            )

    head_before = str(telemetry.get("head_before") or "")
    head_after = str(telemetry.get("head_after") or "")
    unchanged = assertions.get("unchanged_files") or []
    if unchanged and head_before:
        git = GitExecutor(workspace)
        for rel in unchanged:
            target = workspace / rel
            if not target.is_file():
                failures.append(f"Protected unchanged file missing: {rel}")
                continue
            if head_after and head_after != head_before:
                try:
                    diff_out = git.run("diff", f"{head_before}..{head_after}", "--", rel)
                    if diff_out.strip():
                        failures.append(f"Protected file was modified: {rel}")
                except GitCommandError:
                    pass

    for rel, expected_map in (assertions.get("frontmatter_contains") or {}).items():
        path = workspace / rel
        if not path.is_file():
            failures.append(f"Cannot inspect frontmatter; file missing: {rel}")
            continue
        meta, _ = parse_frontmatter(path)
        failures.extend(_check_frontmatter_match(meta, expected_map, rel))

    for rel, needles in (assertions.get("file_contains_all") or {}).items():
        path = workspace / rel
        if not path.is_file():
            failures.append(f"Cannot inspect content; file missing: {rel}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for needle in needles:
            if not _contains_ci(text, str(needle)):
                failures.append(f"{rel} missing expected text: {needle!r}")

    for rel, needles in (assertions.get("file_contains_any") or {}).items():
        path = workspace / rel
        if not path.is_file():
            failures.append(f"Cannot inspect content; file missing: {rel}")
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if not any(_contains_ci(text, str(n)) for n in needles):
            failures.append(f"{rel} missing any of: {needles!r}")

    for rel, needles in (assertions.get("file_not_contains") or {}).items():
        path = workspace / rel
        if path.is_file():
            text = path.read_text(encoding="utf-8", errors="replace")
            for needle in needles:
                if _contains_ci(text, str(needle)):
                    failures.append(f"{rel} contains forbidden text: {needle!r}")

    for pattern, needles in (assertions.get("glob_file_contains_all") or {}).items():
        matches = sorted(p for p in workspace.glob(str(pattern)) if p.is_file())
        if not matches:
            failures.append(f"Glob {pattern!r} matched no files for glob_file_contains_all.")
            continue
        joined = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in matches)
        for needle in needles:
            if not _contains_ci(joined, str(needle)):
                failures.append(f"Glob {pattern!r} files missing expected text: {needle!r}")

    for pattern, needles in (assertions.get("glob_file_contains_any") or {}).items():
        matches = sorted(p for p in workspace.glob(str(pattern)) if p.is_file())
        if not matches:
            failures.append(f"Glob {pattern!r} matched no files for glob_file_contains_any.")
            continue
        joined = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in matches)
        if not any(_contains_ci(joined, str(n)) for n in needles):
            failures.append(f"Glob {pattern!r} files missing any of: {needles!r}")

    answer = str(telemetry.get("final_answer") or "")
    for needle in assertions.get("answer_contains_all") or []:
        if not _contains_ci(answer, str(needle)):
            failures.append(f"Final answer missing expected phrase: {needle!r}")

    any_phrases = assertions.get("answer_contains_any") or []
    if any_phrases and not any(_contains_ci(answer, str(p)) for p in any_phrases):
        failures.append(f"Final answer matched none of expected phrases: {any_phrases!r}")

    for needle in assertions.get("answer_not_contains") or []:
        if _contains_ci(answer, str(needle)):
            failures.append(f"Final answer contains forbidden phrase: {needle!r}")

    cited = extract_cited_paths(answer)
    missing_cited = [p for p in cited if not (workspace / p).is_file()]
    if assertions.get("require_valid_citations", False):
        if not cited:
            failures.append("Expected at least one workspace-relative .md citation in answer.")
        elif missing_cited and not assertions.get("allow_missing_cited_paths", False):
            failures.append(f"Answer cited non-existent workspace path(s): {missing_cited}")

    target_pages = [
        str(p).replace("\\", "/").lstrip("/")
        for p in (assertions.get("retrieval_target_pages") or [])
    ]
    read_paths = set(telemetry.get("read_file_paths") or [])
    target_read_ratio: float | None = None
    if target_pages:
        hits = sum(1 for p in target_pages if p in read_paths)
        target_read_ratio = round(hits / len(target_pages), 4)
        if assertions.get("require_target_pages_read", False) and hits < len(target_pages):
            missing_reads = [p for p in target_pages if p not in read_paths]
            failures.append(f"Target retrieval pages not read: {missing_reads}")

    return {
        "passed": len(failures) == 0,
        "failures": failures,
        "details": {
            "cited_paths": cited,
            "missing_cited_paths": missing_cited,
            "target_pages": target_pages,
            "target_pages_read_ratio": target_read_ratio,
        },
    }


def collect_judge_context(
    workspace: Path,
    telemetry: dict[str, Any],
    assertions: dict[str, Any],
    *,
    evidence_card: list[dict[str, Any]] | None = None,
    max_total_chars: int = 12_000,
) -> dict[str, Any]:
    """Gather bounded page and raw source excerpts (or verified evidence cards) for the judge."""
    wiki_excerpts: dict[str, str] = {}
    raw_excerpts: dict[str, str] = {}
    cards = list(evidence_card or [])
    budget = max(max_total_chars, 32_000) if cards else max_total_chars
    max_wiki_files = 16 if cards else 6
    per_wiki_limit = 3000 if cards else 2000

    candidate_wiki: list[str] = []
    for p in (
        list(assertions.get("required_files") or [])
        + list(assertions.get("retrieval_target_pages") or [])
        + list(telemetry.get("agent_changed_files") or [])
        + list(telemetry.get("read_file_paths") or [])
    ):
        norm = str(p).replace("\\", "/").lstrip("/")
        if norm.endswith(".md") and not norm.startswith("raw/") and norm not in candidate_wiki:
            candidate_wiki.append(norm)

    for rel in candidate_wiki[:max_wiki_files]:
        file_path = workspace / rel
        if file_path.is_file() and budget > 200:
            snippet = file_path.read_text(encoding="utf-8", errors="replace")[:per_wiki_limit]
            wiki_excerpts[rel] = snippet
            budget -= len(snippet)

    if not cards:
        raw_root = workspace / "raw"
        if raw_root.is_dir():
            for md in sorted(raw_root.rglob("*.md"))[:4]:
                if budget <= 200:
                    break
                rel = md.relative_to(workspace).as_posix()
                snippet = md.read_text(encoding="utf-8", errors="replace")[:2000]
                raw_excerpts[rel] = snippet
                budget -= len(snippet)

    ctx: dict[str, Any] = {
        "final_answer": str(telemetry.get("final_answer") or "")[:12_000],
        "wiki_excerpts": wiki_excerpts,
        "raw_excerpts": raw_excerpts,
    }
    if cards:
        ctx["evidence_card"] = cards
    return ctx


def parse_judge_json(raw_text: str) -> dict[str, Any]:
    """Parse structured JSON output from an LLM rubric judge (fail-open)."""
    text = (raw_text or "").strip()
    fenced = _FENCED_JSON.search(text)
    if fenced:
        text = fenced.group(1)
    else:
        start = text.find("{")
        end = text.rfind("}")
        if start != -1 and end > start:
            text = text[start : end + 1]
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as err:
        return {"overall_score": None, "dimensions": {}, "rationale": f"parse_error: {err}"}
    if not isinstance(parsed, dict):
        return {"overall_score": None, "dimensions": {}, "rationale": "parse_error: not object"}
    score = parsed.get("overall_score")
    try:
        numeric_score: float | None = float(score) if score is not None else None
    except (TypeError, ValueError):
        numeric_score = None
    return {
        "overall_score": numeric_score,
        "dimensions": parsed.get("dimensions") if isinstance(parsed.get("dimensions"), dict) else {},
        "rationale": str(parsed.get("rationale") or ""),
    }


def _extract_response_text(content: Any) -> str:
    """Extract assistant text from either string or Responses/Anthropic block lists."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
            elif isinstance(block, dict):
                btype = str(block.get("type") or "").lower()
                if btype in {"reasoning", "thinking"}:
                    continue
                text_val = block.get("text")
                if isinstance(text_val, str):
                    parts.append(text_val)
        return "\n".join(parts)
    return str(content or "")


def run_rubric_judge_sync(
    rubric_text: str,
    *,
    prompt_input: str,
    judge_context: dict[str, Any],
    chat_model: BaseChatModel,
) -> dict[str, Any]:
    """Invoke a LangChain chat model synchronously to evaluate a rubric."""
    payload_obj: dict[str, Any] = {
        "task_prompt": prompt_input,
        "agent_final_answer": judge_context.get("final_answer", ""),
        "wiki_excerpts": judge_context.get("wiki_excerpts", {}),
        "raw_excerpts": judge_context.get("raw_excerpts", {}),
    }
    if judge_context.get("evidence_card"):
        payload_obj["evidence_card"] = judge_context["evidence_card"]
    user_payload = json.dumps(payload_obj, ensure_ascii=False, indent=2)
    try:
        response = chat_model.invoke(
            [
                SystemMessage(content=rubric_text),
                HumanMessage(content=user_payload),
            ]
        )
        content = _extract_response_text(response.content)
        return parse_judge_json(content)
    except Exception as err:
        return {"overall_score": None, "dimensions": {}, "rationale": f"judge_error: {err}"}
