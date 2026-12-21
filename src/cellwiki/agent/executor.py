# =============================================================================
# 白名单工具执行器 —— 八工具 + P1-P4 沙箱 + P4 审计
# =============================================================================
# File/Glob/Grep/Git 工具进入白名单，作为 Coordinator 的默认工作区工具集：
#   glob / grep / read_file / write_file / edit_file / delete_file /
#   rename_file / git
# 工具名与规范顺序的唯一定义在 domain/agent_tools.py，此处只实现工具本身。

# - P1 路径校验、P2 symlink 策略：统一走 services/path_guard.py；
# - P3 进程白名单：git 仅白名单六动作（services/git_executor.py）；
# - P4 审计：工具输入参数与输出哈希由运行时 Seam 记录（run 级只读），
#   不重复实现框架级日志；本模块不依赖任何真实工具化/AST 方案。
# =============================================================================

"""Whitelisted workspace tools: File ops, Glob, Grep, and Git."""

from __future__ import annotations

import difflib
import fnmatch
import hashlib
import json
import os
import re
import tempfile
import threading
import time
from pathlib import Path
from typing import Any, Literal

import yaml
from langchain_core.tools import BaseTool, tool
from pydantic import BaseModel, Field

from cellwiki.domain.agent_tools import (
    AGENT_VISIBLE_TOOL_NAMES,
    MEMORY_TOOL_NAMES,
    RESEARCH_TOOL_NAMES,
    agent_tool_names,
)
from cellwiki.config import settings
from cellwiki.services.git_executor import GitCommandError, GitExecutor
from cellwiki.services.path_guard import PathGuardError, validate_workspace_path
from cellwiki.services.workspace import SYSTEM_OWNED_FILES

AGENT_READ_ONLY_FILES = SYSTEM_OWNED_FILES | {"schema.md"}

MAX_READ_BYTES = 20 * 1024 * 1024  # read_file/edit_file 单文件字节上限（范围读取取代 200KB 硬失败）
MAX_WRITE_BYTES = 400_000         # write_file 单次写入上限
MAX_GLOB_RESULTS = 500
MAX_GREP_RESULTS = 200
MAX_TOOL_OUTPUT = 60_000          # 工具返回给模型的输出上限
MAX_ATTACHMENT_READ_BYTES = MAX_READ_BYTES  # 附件读取沿用同一字节上限

_WIKI_PAGE_KINDS = frozenset({"cell_identities", "contexts", "features", "assays"})
_INLINE_REF_GROUP_RE = re.compile(r"\[(r\d+(?:\s*,\s*r\d+)*)\](?!\()")
_REF_DEF_RE = re.compile(r"^\s*-\s*\[(r\d+)\]\s+")
_FENCE_RE = re.compile(r"^\s*```")
_RUNTIME_SQLITE_NAMES = frozenset(
    {
        "cellwiki.db",
        "cellwiki.db-wal",
        "cellwiki.db-shm",
        "checkpoints.sqlite",
        "checkpoints.sqlite-wal",
        "checkpoints.sqlite-shm",
    }
)


# 工具清单由 domain/agent_tools.py 的注册表派生——它是"Agent 能干什么"的
# 唯一事实源。变量名保持不变：services/subagents.py 用前者校验子 Agent 的
# 工具声明必须落在主白名单内。
WHITELISTED_TOOL_NAMES: frozenset[str] = AGENT_VISIBLE_TOOL_NAMES


def current_tool_order(
    *,
    memory_enabled: bool | None = None,
    research_enabled: bool | None = None,
) -> tuple[str, ...]:
    """Canonical order for the active run/process: optional tools append when enabled."""

    mem_flag = settings.agent_memory_enabled if memory_enabled is None else memory_enabled
    research_flag = (
        settings.enable_external_research
        if research_enabled is None
        else research_enabled
    )
    return agent_tool_names(
        include_memory=mem_flag,
        include_research=research_flag,
    )


def effective_whitelist(
    *,
    memory_enabled: bool | None = None,
    research_enabled: bool | None = None,
) -> frozenset[str]:
    """Allowlist for the active run/process; optional tools only when switches are on."""

    mem_flag = settings.agent_memory_enabled if memory_enabled is None else memory_enabled
    research_flag = (
        settings.enable_external_research
        if research_enabled is None
        else research_enabled
    )
    allowed: set[str] = set(WHITELISTED_TOOL_NAMES)
    if mem_flag:
        allowed.update(MEMORY_TOOL_NAMES)
    if research_flag:
        allowed.update(RESEARCH_TOOL_NAMES)
    return frozenset(allowed)


def canonical_tool_sort_key(
    tool_name: str,
    *,
    memory_enabled: bool | None = None,
    research_enabled: bool | None = None,
) -> tuple[int, str]:
    order = current_tool_order(
        memory_enabled=memory_enabled,
        research_enabled=research_enabled,
    )
    try:
        return (order.index(tool_name), tool_name)
    except ValueError:
        return (len(order), tool_name)


def tool_schema_text(
    tools: list[Any],
    *,
    memory_enabled: bool | None = None,
    research_enabled: bool | None = None,
) -> str:
    """Canonical tool-definition text: fingerprint and context estimate share one rendering."""

    payload: list[dict[str, Any]] = []
    for tool_item in sorted(
        tools,
        key=lambda item: canonical_tool_sort_key(
            str(getattr(item, "name", "") or ""),
            memory_enabled=memory_enabled,
            research_enabled=research_enabled,
        ),
    ):
        name = str(getattr(tool_item, "name", "") or "")
        description = str(getattr(tool_item, "description", "") or "")
        args_schema = getattr(tool_item, "args_schema", None)
        if args_schema is not None and hasattr(args_schema, "model_json_schema"):
            schema = args_schema.model_json_schema()
        else:
            schema = {}
        payload.append(
            {
                "name": name,
                "description": description,
                "schema": schema,
            }
        )
    return json.dumps(
        payload,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
    )


def tool_schema_fingerprint(
    tools: list[Any],
    *,
    memory_enabled: bool | None = None,
    research_enabled: bool | None = None,
) -> str:
    """Hash tool names, descriptions, schemas, and canonical ordering."""

    return hashlib.sha256(
        tool_schema_text(
            tools,
            memory_enabled=memory_enabled,
            research_enabled=research_enabled,
        ).encode("utf-8")
    ).hexdigest()

# read_attachment 的线程作用域解析器与附件读取预算：由 AgentRuntimeManager 在每次 run 前安装
# （严格串行执行，因此单一槽位即可；run 结束或异常后必须清除）。
_ATTACHMENT_RESOLVER: Any = None
_ATTACHMENT_WORKSPACE_ROOT: Path | None = None
_ATTACHMENT_THREAD_DIR: Path | None = None
_ATTACHMENT_READ_CHARS: int = 0
_ATTACHMENT_BUDGET_TOTAL: int = 0


def set_attachment_resolver(resolver: Any) -> None:
    """Install the thread-scoped attachment resolver for the current serial run."""
    global _ATTACHMENT_RESOLVER
    _ATTACHMENT_RESOLVER = resolver


def clear_attachment_resolver() -> None:
    """Drop the resolver after a run ends (never leak thread scope across runs)."""
    global _ATTACHMENT_RESOLVER
    _ATTACHMENT_RESOLVER = None


def set_attachment_scope(
    resolver: Any,
    workspace_root: Path,
    thread_dir: Path | None,
    budget_chars: int,
) -> None:
    """Install the current run attachment scope (resolver, allowed dir, read budget)."""
    global _ATTACHMENT_RESOLVER, _ATTACHMENT_WORKSPACE_ROOT, _ATTACHMENT_THREAD_DIR
    global _ATTACHMENT_READ_CHARS, _ATTACHMENT_BUDGET_TOTAL
    _ATTACHMENT_RESOLVER = resolver
    _ATTACHMENT_WORKSPACE_ROOT = Path(workspace_root).resolve() if workspace_root else None
    _ATTACHMENT_THREAD_DIR = Path(thread_dir).resolve() if thread_dir else None
    _ATTACHMENT_READ_CHARS = 0
    _ATTACHMENT_BUDGET_TOTAL = max(0, int(budget_chars or 0))


def clear_attachment_scope() -> None:
    """Drop the attachment scope after a run ends (never leak across runs)."""
    global _ATTACHMENT_RESOLVER, _ATTACHMENT_WORKSPACE_ROOT, _ATTACHMENT_THREAD_DIR
    global _ATTACHMENT_READ_CHARS, _ATTACHMENT_BUDGET_TOTAL
    _ATTACHMENT_RESOLVER = None
    _ATTACHMENT_WORKSPACE_ROOT = None
    _ATTACHMENT_THREAD_DIR = None
    _ATTACHMENT_READ_CHARS = 0
    _ATTACHMENT_BUDGET_TOTAL = 0
    global _PROMOTE_HANDLER
    _PROMOTE_HANDLER = None


def get_attachment_scope() -> tuple[Any, Any, Any]:
    """Return (resolver, workspace_root, thread_dir) for the current run."""
    return _ATTACHMENT_RESOLVER, _ATTACHMENT_WORKSPACE_ROOT, _ATTACHMENT_THREAD_DIR

def attachment_read_stats() -> tuple[int, int]:
    """Return (chars_read, est_tokens) consumed by attachment reads this run."""
    return _ATTACHMENT_READ_CHARS, (_ATTACHMENT_READ_CHARS + 3) // 4

# promote 回调：由 AgentRuntimeManager 安装，把登记结果写回附件记录
_PROMOTE_HANDLER: Any = None


def set_promotion_handler(handler: Any) -> None:
    """Install the thread-scoped post-promote callback for the current run."""
    global _PROMOTE_HANDLER
    _PROMOTE_HANDLER = handler


def get_promotion_handler() -> Any:
    """Return the installed post-promote callback (None when absent)."""
    return _PROMOTE_HANDLER


def _is_attachment_path(target: Path, root: Path) -> bool:
    """True when the target lives under data/runtime/attachments/ in the workspace."""
    try:
        rel = target.relative_to(root).as_posix()
    except ValueError:
        return False
    return rel.startswith('data/runtime/attachments/')


def _attachment_allowed(target: Path) -> bool:
    """Only the current thread attachment directory is readable."""
    if _ATTACHMENT_THREAD_DIR is None:
        return False
    try:
        target.relative_to(_ATTACHMENT_THREAD_DIR)
        return True
    except ValueError:
        return False


def _is_blocked_runtime_file(target: Path) -> bool:
    """Deny runtime databases, staging files, and git internals."""
    if target.name in _RUNTIME_SQLITE_NAMES:
        return True
    if target.name.endswith('.staging'):
        return True
    if '.git' in target.parts:
        return True
    return False


def _is_under_runtime_dir(root: Path, target: Path) -> bool:
    """Return True when target is equal to or inside <root>/data/runtime."""
    runtime_dir = (root / "data" / "runtime").resolve()
    resolved = target.resolve()
    return resolved == runtime_dir or runtime_dir in resolved.parents


def _is_ignored_search_path(rel: str, *, include_runtime: bool) -> bool:
    """Exclude internal metadata directories (.git, .cellwiki) and runtime storage."""
    cleaned = rel.strip("/")
    if not cleaned:
        return False
    parts = cleaned.split("/")
    if ".git" in parts or ".cellwiki" in parts:
        return True
    if cleaned == "data/runtime" or cleaned.startswith("data/runtime/"):
        if not include_runtime:
            return True
        if parts[-1] in _RUNTIME_SQLITE_NAMES or parts[-1].endswith(".staging"):
            return True
    return False


def _is_agent_read_only_file(target: Path, root: Path) -> bool:
    """True when target is a root file the Agent must not edit directly."""
    try:
        rel = target.relative_to(root)
    except ValueError:
        return False
    return len(rel.parts) == 1 and rel.parts[0] in AGENT_READ_ONLY_FILES


def _remaining_budget() -> int | None:
    """Remaining attachment read budget; None when unlimited (budget 0)."""
    if _ATTACHMENT_BUDGET_TOTAL <= 0:
        return None
    return max(0, _ATTACHMENT_BUDGET_TOTAL - _ATTACHMENT_READ_CHARS)


def _rel_or_name(root: Path | None, target: Path) -> str:
    """Workspace-relative path, or the bare name when the root is unknown."""
    if root is not None:
        try:
            return target.relative_to(root).as_posix()
        except ValueError:
            pass
    return target.name


def _normalize_newlines(text: str) -> str:
    """Collapse CRLF and lone CR line endings to LF so tool I/O stays stable."""

    return text.replace("\r\n", "\n").replace("\r", "\n")


def _atomic_write_bytes(target: Path, data: bytes) -> None:
    """Replace a file atomically via a same-directory temp file."""
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(
        prefix=f".{target.name}.", suffix=".tmp", dir=str(target.parent)
    )
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        for attempt in range(5):
            try:
                os.replace(tmp, target)
                break
            except PermissionError:
                if attempt == 4:
                    raise
                time.sleep(0.01 * (2**attempt))
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except OSError:
                pass


def _split_brace_alternatives(body: str) -> list[str]:
    """Split a brace body on top-level commas, keeping nested groups intact."""
    alternatives: list[str] = []
    current: list[str] = []
    depth = 0
    for char in body:
        if char == "{":
            depth += 1
        elif char == "}":
            depth = max(0, depth - 1)
        if char == "," and depth == 0:
            alternatives.append("".join(current))
            current = []
            continue
        current.append(char)
    alternatives.append("".join(current))
    return alternatives


def _expand_braces(pattern: str, limit: int = 32) -> list[str]:
    """Expand simple {a,b} alternatives; non-comma groups stay literal."""
    start = pattern.find("{")
    while start != -1:
        depth = 0
        end = -1
        for index in range(start, len(pattern)):
            if pattern[index] == "{":
                depth += 1
            elif pattern[index] == "}":
                depth -= 1
                if depth == 0:
                    end = index
                    break
        if end == -1:
            break
        alternatives = _split_brace_alternatives(pattern[start + 1 : end])
        if len(alternatives) > 1:
            expanded: list[str] = []
            for alternative in alternatives:
                expanded.extend(
                    _expand_braces(
                        pattern[:start] + alternative + pattern[end + 1 :], limit
                    )
                )
                if len(expanded) >= limit:
                    return expanded[:limit]
            return expanded
        start = pattern.find("{", end + 1)
    return [pattern]


def _normalize_glob_pattern(pattern: str) -> str:
    """Normalize a user glob so a trailing '**' also matches files."""
    normalized = pattern.strip().replace("\\", "/")
    if normalized in ("", "."):
        return "*"
    normalized = normalized.rstrip("/")
    if normalized == "**":
        return "**/*"
    if normalized.endswith("/**"):
        return normalized + "/*"
    return normalized


def _glob_pattern_is_unsafe(pattern: str) -> bool:
    """Reject absolute, drive-qualified, and parent-traversal glob patterns."""
    normalized = pattern.replace("\\", "/")
    if normalized.startswith("/"):
        return True
    if re.match(r"^[A-Za-z]:", normalized):
        return True
    return ".." in normalized.split("/")


def _wiki_page_warnings(root: Path, target: Path, text: str) -> list[str]:
    """Return immediate frontmatter warnings for a workspace wiki page.

    These are advisory only: the file is written unchanged, and the same rules
    remain enforced by ``lint_knowledge_base``.
    """
    try:
        rel = target.relative_to(root)
    except ValueError:
        return []
    if (
        len(rel.parts) < 3
        or rel.parts[0] != "wiki"
        or rel.parts[1] not in _WIKI_PAGE_KINDS
        or target.suffix.lower() != ".md"
        or not text.startswith("---")
    ):
        return []
    closing = text.find("\n---", 3)
    if closing < 0:
        return []
    try:
        frontmatter = yaml.safe_load(text[4:closing])
    except yaml.YAMLError:
        return []
    if not isinstance(frontmatter, dict):
        return []
    body = text[closing + 4 :]
    warnings: list[str] = []

    declared_id = frontmatter.get("id")
    if isinstance(declared_id, str) and declared_id.strip() and declared_id.strip() != target.stem:
        warnings.append(
            f"frontmatter id {declared_id.strip()!r} does not match filename stem {target.stem!r}"
        )

    defined_refs: set[str] = set()
    used_refs: list[str] = []
    seen_used: set[str] = set()
    in_fence = False
    in_references = False
    for line in body.splitlines():
        if _FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("## "):
            in_references = line[3:].strip().casefold() == "references"
            continue
        if in_references:
            ref_def = _REF_DEF_RE.match(line)
            if ref_def:
                defined_refs.add(ref_def.group(1))
        else:
            for match in _INLINE_REF_GROUP_RE.finditer(line):
                for token in match.group(1).split(","):
                    ref_id = token.strip()
                    if ref_id and ref_id not in seen_used:
                        seen_used.add(ref_id)
                        used_refs.append(ref_id)

    missing_refs = [ref_id for ref_id in used_refs if ref_id not in defined_refs]
    if missing_refs:
        warnings.append(
            f"undefined inline reference(s): {', '.join(missing_refs)}; define them under ## References"
        )
    return warnings


def _nearest_line(text: str, needle: str) -> tuple[int, str] | None:
    """Best-effort line hint for a failed edit_file match."""
    lines = text.splitlines()
    if not lines or not needle:
        return None
    needle_first = needle.splitlines()[0] if needle.splitlines() else needle
    for index, line in enumerate(lines, start=1):
        if needle_first and needle_first.casefold() in line.casefold():
            return index, line
    needle_words = set(re.findall(r"[A-Za-z0-9_]+", needle_first.casefold()))
    best_line = 0
    best_score: tuple[int, float] = (0, 0.0)
    for index, line in enumerate(lines, start=1):
        line_words = set(re.findall(r"[A-Za-z0-9_]+", line.casefold()))
        overlap = len(needle_words & line_words)
        ratio = difflib.SequenceMatcher(
            None, needle_first.casefold(), line.casefold()
        ).ratio()
        score = (overlap, ratio)
        if score > best_score:
            best_score = score
            best_line = index
    if best_line and (best_score[0] > 0 or best_score[1] >= 0.5):
        return best_line, lines[best_line - 1]
    return None


def _read_workspace_text(
    root: Path | None,
    target: Path,
    *,
    offset: int = 0,
    length: int = 0,
    start_line: int = 0,
    end_line: int = 0,
    attachment: bool = False,
) -> dict[str, Any]:
    """Read UTF-8 text with char or 1-based line ranges, output caps, and budget."""
    global _ATTACHMENT_READ_CHARS
    try:
        data = target.read_bytes()
    except OSError as error:
        return {"error": f"cannot read {target.name}: {error}"}
    if len(data) > MAX_READ_BYTES:
        return {
            "error": f"file exceeds the {MAX_READ_BYTES}-byte read limit; use the extracted text when present",
            "path": _rel_or_name(root, target),
        }
    if b"\x00" in data[:4096]:
        return {"error": "file is not valid UTF-8 text", "path": _rel_or_name(root, target)}
    text = _normalize_newlines(data.decode("utf-8", errors="replace"))
    total = len(text)
    total_lines: int | None = None
    returned_start_line: int | None = None
    returned_end_line: int | None = None
    requested_start_line = int(start_line or 0)
    requested_end_line = int(end_line or 0)
    if requested_start_line > 0 or requested_end_line > 0:
        lines = text.splitlines(keepends=True)
        total_lines = len(lines)
        first = max(1, requested_start_line)
        last = (
            min(total_lines, requested_end_line)
            if requested_end_line > 0
            else total_lines
        )
        if total_lines == 0 or last < first:
            start = 0
            end = 0
            returned_start_line = first
            returned_end_line = first - 1
        else:
            start = sum(len(line) for line in lines[: first - 1])
            end = start + sum(len(line) for line in lines[first - 1 : last])
            returned_start_line = first
            returned_end_line = last
    else:
        start = min(total, max(0, int(offset or 0)))
        end = total
        if length and int(length) > 0:
            end = min(total, start + int(length))
    if end < start:
        end = start
    sliced = text[start:end]
    if attachment:
        remaining = _remaining_budget()
        if remaining is not None and remaining <= 0:
            return {
                "error": "attachment_read_budget_exceeded",
                "budget_chars": _ATTACHMENT_BUDGET_TOTAL,
                "read_chars": _ATTACHMENT_READ_CHARS,
                "suggestion": "focus on one paper or use the preview to triage",
            }
        if remaining is not None and len(sliced) > remaining:
            sliced = sliced[:remaining]
    if len(sliced) > MAX_TOOL_OUTPUT:
        sliced = sliced[:MAX_TOOL_OUTPUT]
    if (
        total_lines is not None
        and returned_start_line is not None
        and returned_end_line is not None
    ):
        span = sliced.count("\n")
        if sliced and not sliced.endswith("\n"):
            span += 1
        if span <= 0:
            returned_end_line = returned_start_line - 1
        else:
            returned_end_line = min(returned_end_line, returned_start_line + span - 1)
    if attachment:
        _ATTACHMENT_READ_CHARS += len(sliced)
    next_offset = start + len(sliced)
    payload: dict[str, Any] = {
        "path": _rel_or_name(root, target),
        "content": sliced,
        "offset": start,
        "next_offset": next_offset if next_offset < total else None,
        "truncated": next_offset < total,
        "total_chars": total,
    }
    if total_lines is not None:
        payload["start_line"] = returned_start_line
        payload["end_line"] = returned_end_line
        payload["total_lines"] = total_lines
    return payload




def build_attachment_tools() -> list[BaseTool]:
    """Provide thread-scoped read of uploaded attachments (temporary Agent context)."""

    @tool("read_attachment")
    def read_attachment(
        attachment_id: str,
        offset: int = 0,
        length: int = 0,
        start_line: int = 0,
        end_line: int = 0,
    ) -> str:
        """Read one thread-scoped attachment as UTF-8 text (alias of read_file with
        the same range/budget semantics)."""
        resolver = _ATTACHMENT_RESOLVER
        if resolver is None:
            return _tool_json({"error": "no active run context"})
        try:
            target = resolver(attachment_id)
        except Exception as error:  # 解析器异常不应让 run 崩溃
            return _tool_json({"error": f"cannot resolve attachment: {error}"})
        if target is None:
            return _tool_json({"error": "attachment_not_found"})
        if target.suffix.lower() == ".pdf":
            sidecar = target.with_name(target.name + ".extracted.txt")
            if not sidecar.is_file():
                return _tool_json({"error": "attachment_text_unavailable"})
            target = sidecar
        return _tool_json(
            _read_workspace_text(
                _ATTACHMENT_WORKSPACE_ROOT,
                target,
                offset=offset,
                length=length,
                start_line=start_line,
                end_line=end_line,
                attachment=True,
            )
        )

    return [read_attachment]


def _tool_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, default=str)


def _read_text_safely(path: Path, max_bytes: int) -> str:
    try:
        data = path.read_bytes()
    except OSError as error:
        raise ValueError(f"cannot read {path.name}: {error}") from error
    if len(data) > max_bytes:
        raise ValueError(f"file exceeds the {max_bytes}-byte read limit")
    try:
        text = data.decode("utf-8", errors="replace")
    except UnicodeDecodeError:
        raise ValueError("file is not valid UTF-8 text") from None
    return _normalize_newlines(text)


class _EditOperation(BaseModel):
    """One exact string replacement step inside edit_file."""

    old_string: str = Field(description="Exact text to replace.")
    new_string: str = Field(description="Replacement text.")
    replace_all: bool = Field(
        default=False,
        description="Replace every occurrence of old_string instead of requiring a unique match.",
    )


class _EditFileArgs(BaseModel):
    """Single-edit or atomic multi-edit replacement parameters for edit_file."""

    path: str = Field(description="Workspace-relative file path to edit.")
    old_string: str = Field(
        default="",
        description="Exact text to replace (single-edit mode; omit when passing edits).",
    )
    new_string: str = Field(
        default="",
        description="Replacement text (single-edit mode; omit when passing edits).",
    )
    replace_all: bool = Field(
        default=False,
        description="Replace all occurrences in single-edit mode.",
    )
    edits: list[_EditOperation] | None = Field(
        default=None,
        description="Ordered list of atomic replacements applied sequentially; omit when passing old_string/new_string.",
    )


def build_workspace_tools(project_root: Path) -> list[BaseTool]:
    """Assemble the eight whitelisted workspace tools for the coordinator.

    ``ls`` 已于 2026-09-21 退役；目录枚举与计数由 ``glob(entry_type='dirs'|'all')``
    覆盖，``run_powershell`` 已随 search 增强一并退役。
    """

    root = Path(project_root).resolve()
    file_write_lock = threading.Lock()

    @tool("read_file")
    def read_file(
        path: str,
        offset: int = 0,
        length: int = 0,
        start_line: int = 0,
        end_line: int = 0,
    ) -> str:
        """Read a UTF-8 text file inside the workspace; supports char-based
        offset/length and 1-based inclusive start_line/end_line ranges."""
        try:
            target = validate_workspace_path(root, path)
        except PathGuardError as error:
            return _tool_json({"error": str(error)})
        if _is_blocked_runtime_file(target):
            return _tool_json({"error": "runtime file is not readable", "path": path})
        if not target.is_file():
            return _tool_json({"error": "file_not_found", "path": _rel_or_name(root, target)})
        attachment = _is_attachment_path(target, root)
        if attachment and not _attachment_allowed(target):
            return _tool_json({"error": "attachment_not_found", "path": path})
        return _tool_json(
            _read_workspace_text(
                root,
                target,
                offset=offset,
                length=length,
                start_line=start_line,
                end_line=end_line,
                attachment=attachment,
            )
        )

    @tool("write_file")
    def write_file(path: str, content: str) -> str:
        """Write UTF-8 text to a workspace file (creates parents); binary and oversized writes are rejected."""
        try:
            target = validate_workspace_path(root, path, allow_missing=True)
        except PathGuardError as error:
            return _tool_json({"error": str(error)})
        if _is_agent_read_only_file(target, root):
            return _tool_json({"error": "system-owned file is not writable", "path": _rel_or_name(root, target)})
        if "\x00" in content:
            return _tool_json({"error": "binary content is not allowed"})
        data = _normalize_newlines(content).encode("utf-8")
        if len(data) > MAX_WRITE_BYTES:
            return _tool_json({"error": f"content exceeds the {MAX_WRITE_BYTES}-byte limit"})
        try:
            with file_write_lock:
                _atomic_write_bytes(target, data)
        except OSError as error:
            return _tool_json({"error": f"write failed: {error}"})
        payload: dict[str, Any] = {
            "ok": True,
            "path": target.relative_to(root).as_posix(),
            "bytes": len(data),
        }
        warnings = _wiki_page_warnings(root, target, content)
        if warnings:
            payload["warnings"] = warnings
        return _tool_json(payload)

    @tool("edit_file", args_schema=_EditFileArgs)
    def edit_file(
        path: str,
        old_string: str = "",
        new_string: str = "",
        replace_all: bool = False,
        edits: list[_EditOperation] | None = None,
    ) -> str:
        """Apply one exact replacement (old_string/new_string, optional replace_all) or an atomic list of sequential edits (edits=[...])."""
        try:
            target = validate_workspace_path(root, path)
        except PathGuardError as error:
            return _tool_json({"error": str(error)})
        if _is_agent_read_only_file(target, root):
            return _tool_json({"error": "system-owned file is not writable", "path": _rel_or_name(root, target)})
        if edits is not None:
            if old_string or new_string:
                return _tool_json(
                    {"error": "provide either edits or old_string/new_string, not both"}
                )
            if not edits:
                return _tool_json({"error": "edits must not be empty"})
            operations = [
                op if isinstance(op, _EditOperation) else _EditOperation.model_validate(op)
                for op in edits
            ]
            multi_mode = True
        else:
            if not old_string:
                return _tool_json({"error": "old_string must not be empty"})
            operations = [
                _EditOperation(
                    old_string=old_string,
                    new_string=new_string,
                    replace_all=replace_all,
                )
            ]
            multi_mode = False
        try:
            with file_write_lock:
                if not target.is_file():
                    return _tool_json({"error": "file_not_found", "path": target.relative_to(root).as_posix()})
                content = _read_text_safely(target, MAX_READ_BYTES)
                updated = content
                total_replacements = 0
                for index, op in enumerate(operations):
                    norm_old = _normalize_newlines(op.old_string)
                    norm_new = _normalize_newlines(op.new_string)
                    if not norm_old:
                        error_payload: dict[str, Any] = {"error": "old_string must not be empty"}
                        if multi_mode:
                            error_payload["failed_index"] = index
                        return _tool_json(error_payload)
                    count = updated.count(norm_old)
                    if count == 0:
                        error_payload = {"error": "old_string not found"}
                        if multi_mode:
                            error_payload["failed_index"] = index
                        nearest = _nearest_line(updated, norm_old)
                        if nearest is not None:
                            error_payload["nearest_line"] = nearest[0]
                            error_payload["nearest_text"] = nearest[1][:200]
                        return _tool_json(error_payload)
                    if count > 1 and not op.replace_all:
                        error_payload = {
                            "error": "old_string is ambiguous; include more context or set replace_all=True"
                        }
                        if multi_mode:
                            error_payload["failed_index"] = index
                        return _tool_json(error_payload)
                    if op.replace_all:
                        updated = updated.replace(norm_old, norm_new)
                        total_replacements += count
                    else:
                        updated = updated.replace(norm_old, norm_new, 1)
                        total_replacements += 1
                encoded = updated.encode("utf-8")
                if len(encoded) > MAX_WRITE_BYTES:
                    return _tool_json({"error": f"result exceeds the {MAX_WRITE_BYTES}-byte limit"})
                _atomic_write_bytes(target, encoded)
        except (OSError, ValueError) as error:
            return _tool_json({"error": f"edit failed: {error}"})
        payload: dict[str, Any] = {
            "ok": True,
            "path": target.relative_to(root).as_posix(),
            "bytes": len(encoded),
            "edits_applied": len(operations),
            "replacements": total_replacements,
        }
        warnings = _wiki_page_warnings(root, target, updated)
        if warnings:
            payload["warnings"] = warnings
        return _tool_json(payload)

    @tool("delete_file")
    def delete_file(path: str) -> str:
        """Delete one file inside the workspace (never directories)."""
        try:
            target = validate_workspace_path(root, path)
        except PathGuardError as error:
            return _tool_json({"error": str(error)})
        if _is_agent_read_only_file(target, root):
            return _tool_json({"error": "system-owned file is not writable", "path": _rel_or_name(root, target)})
        try:
            with file_write_lock:
                if not target.is_file():
                    return _tool_json({"error": "file_not_found", "path": path})
                target.unlink()
        except OSError as error:
            return _tool_json({"error": f"delete failed: {error}"})
        return _tool_json({"ok": True, "path": target.relative_to(root).as_posix()})

    @tool("rename_file")
    def rename_file(path: str, new_path: str) -> str:
        """Rename or move one file to another workspace path (single-file move)."""
        try:
            source = validate_workspace_path(root, path)
            target = validate_workspace_path(root, new_path, allow_missing=True)
        except PathGuardError as error:
            return _tool_json({"error": str(error)})
        if _is_agent_read_only_file(source, root) or _is_agent_read_only_file(target, root):
            return _tool_json({"error": "system-owned file is not writable", "path": _rel_or_name(root, source)})
        if target == source:
            return _tool_json({"error": "new_path must differ from path"})
        try:
            with file_write_lock:
                if not source.is_file():
                    return _tool_json({"error": "file_not_found", "path": path})
                target.parent.mkdir(parents=True, exist_ok=True)
                source.replace(target)
        except OSError as error:
            return _tool_json({"error": f"rename failed: {error}"})
        return _tool_json(
            {
                "ok": True,
                "path": target.relative_to(root).as_posix(),
            }
        )

    @tool("glob")
    def glob(
        pattern: str,
        folder: str = ".",
        entry_type: Literal["files", "dirs", "all"] = "files",
        max_results: int = MAX_GLOB_RESULTS,
    ) -> str:
        """List workspace files and/or directories matching a glob pattern (e.g. **/*.md).

        Supports entry_type='files' (default), 'dirs', or 'all', simple {a,b} expansion,
        trailing ** matching everything underneath, and always reports total_matched.
        Excludes .git, .cellwiki, and root-level data/runtime unless folder targets runtime.
        """
        if not (pattern or "").strip():
            return _tool_json({"error": "pattern must not be empty"})
        if entry_type not in {"files", "dirs", "all"}:
            return _tool_json(
                {"error": "entry_type must be one of 'files', 'dirs', or 'all'"}
            )
        limit = max(1, min(int(max_results or MAX_GLOB_RESULTS), MAX_GLOB_RESULTS))
        patterns = [
            _normalize_glob_pattern(item) for item in _expand_braces(pattern.strip())
        ]
        for item in patterns:
            if _glob_pattern_is_unsafe(item):
                return _tool_json({"error": "pattern must stay inside the workspace"})
        base = root
        if (folder or ".") != ".":
            try:
                base = validate_workspace_path(root, folder, allow_missing=True)
            except PathGuardError as error:
                return _tool_json({"error": str(error)})
        include_runtime = _is_under_runtime_dir(root, base)
        results: list[str] = []
        seen: set[str] = set()
        directories_matched = 0
        total_matched = 0
        for glob_pattern in patterns:
            if not base.is_dir():
                break
            for candidate in sorted(base.rglob(glob_pattern)):
                rel = candidate.relative_to(root).as_posix()
                if _is_ignored_search_path(rel, include_runtime=include_runtime):
                    continue
                if candidate.is_dir():
                    directories_matched += 1
                    if entry_type in {"dirs", "all"}:
                        entry = f"{rel}/"
                        if entry not in seen:
                            seen.add(entry)
                            total_matched += 1
                            if len(results) < limit:
                                results.append(entry)
                elif candidate.is_file():
                    if entry_type in {"files", "all"}:
                        if rel not in seen:
                            seen.add(rel)
                            total_matched += 1
                            if len(results) < limit:
                                results.append(rel)
        payload: dict[str, Any] = {
            "results": results,
            "total_matched": total_matched,
            "truncated": total_matched > limit,
        }
        if entry_type == "files" and not results and directories_matched:
            payload["directories_matched"] = directories_matched
            payload["hint"] = (
                "glob defaults to entry_type='files'; pass entry_type='dirs' or entry_type='all' to include directories"
            )
        return _tool_json(payload)

    @tool("grep")
    def grep(
        pattern: str,
        path: str = ".",
        case_sensitive: bool = False,
        max_results: int = MAX_GREP_RESULTS,
        regex: bool = True,
        glob_filter: str = "",
        files_only: bool = False,
        context_lines: int = 0,
    ) -> str:
        """Search workspace text files line by line using regex by default (set regex=False for literal).

        Supports glob_filter (e.g. '*.md'), files_only=True (per-file match counts), and
        context_lines (0..5 surrounding lines). Automatically excludes .git, .cellwiki, and
        root-level data/runtime unless path explicitly targets data/runtime/.
        """
        if (path or ".") == ".":
            base = root
        else:
            try:
                base = validate_workspace_path(root, path, allow_missing=True)
            except PathGuardError as error:
                return _tool_json({"error": str(error)})
        compiled: re.Pattern[str] | None = None
        if regex:
            flags = 0 if case_sensitive else re.IGNORECASE
            try:
                compiled = re.compile(pattern, flags)
            except re.error as error:
                return _tool_json(
                    {
                        "error": f"invalid regex pattern: {error}",
                        "hint": "Escape regex metacharacters or pass regex=False for literal search.",
                    }
                )
        limit = max(1, min(int(max_results or MAX_GREP_RESULTS), MAX_GREP_RESULTS))
        ctx = max(0, min(int(context_lines or 0), 5))
        filter_patterns = (
            _expand_braces(glob_filter.strip().replace("\\", "/"))
            if (glob_filter or "").strip()
            else []
        )
        include_runtime = _is_under_runtime_dir(root, base)
        needle = pattern if case_sensitive else pattern.lower()
        matches: list[dict[str, Any]] = []
        truncated = False
        if base.is_dir():
            candidates = sorted(base.rglob("*"))
        else:
            candidates = [base]
        for candidate in candidates:
            if not candidate.is_file():
                continue
            rel = candidate.relative_to(root).as_posix()
            if _is_ignored_search_path(rel, include_runtime=include_runtime) or _is_blocked_runtime_file(candidate):
                continue
            if filter_patterns:
                matched_filter = any(
                    fnmatch.fnmatch(rel, flt) if "/" in flt else fnmatch.fnmatch(candidate.name, flt)
                    for flt in filter_patterns
                )
                if not matched_filter:
                    continue
            try:
                size = candidate.stat().st_size
                if size > 2_000_000:
                    continue
                lines = candidate.read_text(encoding="utf-8", errors="replace").splitlines()
            except OSError:
                continue
            if files_only:
                file_hits = 0
                for line in lines:
                    if compiled is not None:
                        matched = compiled.search(line) is not None
                    else:
                        haystack = line if case_sensitive else line.lower()
                        matched = needle in haystack
                    if matched:
                        file_hits += 1
                if file_hits > 0:
                    if len(matches) >= limit:
                        truncated = True
                        break
                    matches.append({"file": rel, "matches": file_hits})
                continue
            for idx, line in enumerate(lines):
                if compiled is not None:
                    matched = compiled.search(line) is not None
                else:
                    haystack = line if case_sensitive else line.lower()
                    matched = needle in haystack
                if matched:
                    if len(matches) >= limit:
                        truncated = True
                        break
                    entry: dict[str, Any] = {
                        "file": rel,
                        "line": idx + 1,
                        "text": line[:400],
                    }
                    if ctx > 0:
                        before = [lines[j][:400] for j in range(max(0, idx - ctx), idx)]
                        after = [
                            lines[j][:400]
                            for j in range(idx + 1, min(len(lines), idx + 1 + ctx))
                        ]
                        if before:
                            entry["before"] = before
                        if after:
                            entry["after"] = after
                    matches.append(entry)
            if truncated:
                break
        return _tool_json({"results": matches, "truncated": truncated})

    class _GitArgs(BaseModel):
        """Whitelisted git action plus its flags and explicit paths."""

        args: list[str] = Field(description="git subcommand tokens, e.g. ['status', '--short']")

    @tool("git", args_schema=_GitArgs)
    def git(args: list[str]) -> str:
        """Run a whitelisted git action (status/diff/log/add/commit/revert) inside
        the workspace; git add requires explicit paths and rejects -A."""
        if not args:
            return _tool_json({"error": "no git arguments provided"})
        try:
            return _tool_json({"stdout": GitExecutor(root).run(*args)})
        except GitCommandError as error:
            return _tool_json({"error": str(error)[:2000]})

    return [
        read_file,
        write_file,
        edit_file,
        glob,
        grep,
        git,
        delete_file,
        rename_file,
    ]
