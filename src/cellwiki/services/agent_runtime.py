# =============================================================================
# 简化 Agent 运行时 —— 工作区版
# =============================================================================
# 生命周期：QUEUED -> RUNNING -> SUCCEEDED / FAILED / UNFINISHED / CANCELLED；
# 预算/超时进入 UNFINISHED（记录 checkpoint，可继续/恢复），失败可 retry。
# - 严格串行门禁：同时只允许 1 个 active run，新 run 请求返回 409。
# - pending diff：一个 run 可产生一串审批单元（diff_<run_id>_<n>）。首单元基线 =
#   run 开始时记录的 git 快照点，其后单元基线 = 上一已判定单元的 head。单元边界 =
#   判定而非发布：上一单元仍未判定时重发布就地刷新该行（question 挂起/续跑不产生
#   第二行）。accept 记录判定，reject 逐个 revert **本单元** commit，二者之后的
#   判定不可回退（见 domain/pending_diff.py 合同注释）。
# - P4 审计：工具输入（label_args 白名单键）与输出（payload sha256）由运行时
#   Seam 记录。时间线卡片可携带有界展示投影（args_display 命令 ≤2000 字符、
#   其余键 ≤200 字符；result_preview head/tail ≤8KB；edit_diff_display 行级 diff
#   ≤80 行 / ≤6000 字符，带截断标记），完整参数与原始大输出仍不离开本边界。
# =============================================================================

from __future__ import annotations

import difflib
import hashlib
import json
import logging
import re
import time
import uuid
from concurrent.futures import ThreadPoolExecutor
from queue import Empty
from contextlib import contextmanager, suppress
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from pathlib import Path
from threading import Event, RLock, Thread
from typing import Any, Callable, Generator, Iterable, cast

from langchain_core.messages import AIMessage, AIMessageChunk, RemoveMessage, ToolMessage

from cellwiki.agent.app import (
    build_coordinator_model,
    build_coordinator_tools,
    build_model,
    build_wiki_agent,
    coordinator_tool_schema_hash,
    prompt_cache_policy_for_settings,
    prompt_cache_policy_for_spec,
    stable_system_prompt_text,
)
from cellwiki.config import Settings, settings
from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.jobs import (
    BackgroundJob,
    BackgroundJobStatus,
    TERMINAL_JOB_STATUSES,
)
from cellwiki.domain.model_provider import normalize_wire_protocol
from cellwiki.domain.model_providers import ModelSelection, ResolvedModelSpec
from cellwiki.domain.pending_diff import PendingDiff, PendingDiffStatus
from cellwiki.domain.questions import PendingQuestion, normalize_question_options
from cellwiki.domain.runs import (
    AgentErrorType,
    AgentEventType,
    AgentRun,
    AgentRunOutcome,
    AgentRunStatus,
    AgentSpan,
    RunBudget,
    RunUsage,
)
from cellwiki.services.checkpoints import (
    CheckpointMissingError,
    checkpoint_state_key,
    delete_run_checkpoints,
    has_run_checkpoint,
    latest_checkpoint_id,
)
from cellwiki.services.model_transcript import (
    CHARS_PER_TOKEN,
    TOOL_RESULT_BATCH_CHAR_THRESHOLD,
    TOOL_RESULT_CHAR_THRESHOLD,
    estimate_records_tokens,
    estimate_transcript_tokens,
    preview_tool_result,
    prune_transcript_for_model,
    render_model_messages,
)
from cellwiki.agent.compaction import SUMMARY_MESSAGE_ID
from cellwiki.services.model_catalog import ModelCatalogService
from cellwiki.services.settings_store import SettingsStore
from cellwiki.services.unit_naming import UnitNamingService
from cellwiki.services.agent_memory import WorkspaceMemoryStore
from cellwiki.services.agent_memory_extract import MemoryExtractionService
from cellwiki.services.agent_memory_merge import MemoryConsolidationService
from cellwiki.services.run_scope import (
    clear_run_scope,
    porcelain_paths as _porcelain_dirty_paths,
    set_run_scope,
)
from cellwiki.services.prompt_layers import (
    LAYER_A_TEXT,
    build_turn_context,
    calibration_ratio,
)
from cellwiki.services.prompt_runtime import (
    ModelRequestFingerprint,
    PromptRunContext,
    current_prompt_run_context,
    reset_prompt_run_context,
    set_prompt_run_context,
)
from cellwiki.agent.executor import (
    attachment_read_stats,
    clear_attachment_resolver,
    clear_attachment_scope,
    set_attachment_scope,
    set_promotion_handler,
    tool_schema_text,
)
from cellwiki.services.attachment_store import AttachmentFileStore
from cellwiki.services.background_jobs import BackgroundJobManager, JobNotFoundError
from cellwiki.services.git_executor import GitCommandError, GitDiff, GitExecutor
from cellwiki.services.logging_context import log_context
from cellwiki.services.pdf2md_env import resolve_pdf2md_paths
from cellwiki.services.pdf2md_worker import Pdf2MdConfig
from cellwiki.services.quality import inspect_projection
from cellwiki.services.schema_contract import (
    SchemaContractError,
    load_workspace_schema,
    workspace_schema_hash,
)
from cellwiki.services.runtime_store import (
    InvalidRunTransitionError,
    RuntimeStore,
    SerialGateViolationError,
    TerminalRunError,
)
from cellwiki.services.workspace_maintenance import (
    MAINTENANCE_COMMIT_PREFIX,
    maintain_after_accept,
    maintain_after_lint,
    maintain_after_reject,
    maintain_after_unfinished,
    take_maintenance_warning,
)

logger = logging.getLogger(__name__)

# 墙钟超时下限（秒）：避免测试中预算/超时语义被极小值绕过
MAX_RUN_SECONDS_FLOOR = 10
SCHEMA_GATE_ERROR_PREFIX = "schema_contract_failed: "

# 代判策略：策略开启时，只有这两个终态的收尾发布由
# 系统代发接受；failed 与其他终态保持待判（人工兜底）。字符串会写进单元的
# data 快照，改动等于审计语义变化。
AUTO_ACCEPT_POLICY = "succeeded+unfinished"
AUTO_ACCEPT_STATUSES = frozenset(
    {AgentRunStatus.SUCCEEDED, AgentRunStatus.UNFINISHED}
)
MEMORY_JOB_POLL_SECONDS = 60.0

_TOOL_ACTIVITY_CODES = {
    "read_file": "reading_page",
    "write_file": "editing",
    "edit_file": "editing",
    "glob": "searching",
    "grep": "searching",
    "git": "versioning",
    "lint_knowledge_base": "checking_quality",
    "convert_source_to_markdown": "converting",
    "background_jobs": "managing_jobs",
    "search_literature": "searching",
    "acquire_literature": "acquiring",
}


def prompt_configuration_hash(budget: RunBudget, model_name: str | None = None) -> str:
    """Layer A + model + budget 的短哈希，作为执行配置快照。

    历史 run 因此能说明自己是在哪份提示词与预算下跑的，不受之后的 .env 漂移影响。
    公式不变：``model`` 取该 run 的生效模型名（供应商目录选中或 legacy 全局配置），
    由调用方在创建 run 前解析。
    """
    digest = hashlib.sha256()
    digest.update(LAYER_A_TEXT.encode("utf-8"))
    effective_model = (
        model_name if model_name is not None else (settings.openai_model or "")
    )
    digest.update((effective_model or "").encode("utf-8"))
    digest.update(budget.model_dump_json().encode("utf-8"))
    return digest.hexdigest()[:16]


class AgentRuntimeError(RuntimeError):
    """Base error for the simplified agent runtime."""


class AgentRunNotFoundError(AgentRuntimeError):
    """Raised when a run_id does not exist."""


class AgentRunInProgressError(AgentRuntimeError):
    """Raised by the strict serial gate when another run is active."""


class AgentBudgetExceeded(AgentRuntimeError):
    """Raised internally when a run exceeds its model-call budget."""


class AgentRetryLimitExceeded(AgentRuntimeError):
    """Raised internally when a run exceeds its retry budget."""


class _RunTimeoutError(AgentRuntimeError):
    """Raised internally when a run exceeds its wall-clock budget."""


class RunVersioningError(AgentRuntimeError):
    """不变式 1 收口失败：run 存在未提交改动但系统无法代为版本化。

    收尾点捕获后把 run 落 ``unfinished``，禁止"脏改动 + SUCCEEDED"状态存在。
    """


class RunTranscriptVersionError(AgentRuntimeError):
    """run 声明的 model transcript 版本高于本实现支持的版本，拒绝静默重放。"""


# 唯一的 model transcript 组装版本（legacy 组装器 2026-09-22 退役）。
# `AgentRun.transcript_version` 字段保留为历史标记：v1 存量 run 由 v2 组装器重建。
SUPPORTED_TRANSCRIPT_VERSION = 2


# 系统维护文件不参与自动收口：它们由 workspace_maintenance 在判定事件维护，
# 出现在脏区只可能是外部改动，不能被卷进 Agent run 的审批单元。
_SYSTEM_MAINTAINED_FILES = frozenset(
    {
        "overview.md",
        "statistics.md",
        "log.md",
        "audit_report.md",
        "lineage_tree.md",
        "feature_index.json",
    }
)

# 自动收口 add/commit 共用的整树排除式 pathspec。显式路径 add 对"已暂存的
# 删除/改名旧路径"必现 fatal（pathspec 已不匹配任何文件，2026-09-18 事故
# 根因），只有整树 pathspec 能收口该状态；Git ≥2.0 的 ``git add -- <pathspec>``
# 默认即 -A 语义（含删除），白名单无需放行 -A。
#
# 凭据排除项必须写成 ``glob`` + ``**/`` 形态：字面量排除项（``:(exclude).env``）
# 会命中 ``git add`` 对显式点名 ignored 文件的检查，而新工作区脚手架的
# .gitignore 本就忽略 ``.env``，于是整条 add fatal、收口失败、每个 run 落
# unfinished。``glob`` 形态不触发该检查，``**/`` 同时覆盖根级与嵌套凭据文件。
_VERSION_EXCLUDE_PATHSPEC = tuple(
    f":(exclude){name}" for name in sorted(_SYSTEM_MAINTAINED_FILES)
) + (
    ":(exclude,glob)**/.cellwiki",
    ":(exclude,glob)**/.cellwiki/**",
    ":(exclude,glob)**/.env",
    ":(exclude,glob)**/.env.*",
)


def _is_sensitive_path(path: str) -> bool:
    """Local credential and workspace config files never enter the approval unit or its diff."""

    normalized = path.replace("\\", "/").strip("/")
    parts = [part.lower() for part in normalized.split("/") if part]
    if ".cellwiki" in parts:
        return True
    name = parts[-1] if parts else ""
    return name == ".env" or name.startswith(".env.")


# 兼容别名：API 仍在使用旧名（严格串行门禁语义）
AgentRuntimeBusyError = AgentRunInProgressError


def is_retryable_run(run: AgentRun) -> bool:
    """Whether a failed/unfinished run can be retried (system/provider errors only)."""
    if run.status not in {AgentRunStatus.FAILED, AgentRunStatus.UNFINISHED}:
        return False
    if run.retry_count >= run.budget.max_retries:
        return False
    return run.error_type in {
        AgentErrorType.SYSTEM,
        AgentErrorType.RATE_LIMIT,
        AgentErrorType.TIMEOUT,
    }


def outcome_retryable(
    run: AgentRun, *, status: AgentRunStatus, error_type: AgentErrorType | None
) -> bool:
    """终局落盘前的"可重试"判定：与 ``is_retryable_run`` 用同一条规则。

    终局事件里的 ``retryable`` 曾恒为默认假（各收口点不赋值），于是实时会话不
    点亮「重试」，刷新后 run 视图（走 ``is_retryable_run``）又显示可重试——两处
    打架。用预演对象走同一条判定，保证事件与 run 视图永远一致。
    """

    return is_retryable_run(
        run.model_copy(update={"status": status, "error_type": error_type})
    )


def _mentions_status_code(message: str, code: str) -> bool:
    """状态码必须是独立数字：行号/列号（如 "column 401482"）里的子串不算。

    2026-10-14 实测：缺 thinking 的 422 报错正文带 "at line 1 column 401482"，
    裸子串匹配把它误判成 401，run 落 authentication、界面提示"检查 API key"，
    而真实原因与凭据无关。
    """

    return re.search(rf"\b{code}\b", message) is not None


def classify_agent_error(error: Exception) -> AgentErrorType:
    """Map an adapter/provider exception to a stable error category."""
    message = str(error).lower()
    if isinstance(error, TimeoutError) or "timed out" in message or "timeout" in message:
        return AgentErrorType.TIMEOUT
    if (
        _mentions_status_code(message, "429")
        or "rate limit" in message
        or "quota" in message
    ):
        return AgentErrorType.RATE_LIMIT
    if (
        "authentication" in message
        or "api key" in message
        or _mentions_status_code(message, "401")
    ):
        return AgentErrorType.AUTHENTICATION
    if "budget" in message or "max_model_calls" in message:
        return AgentErrorType.BUDGET
    return AgentErrorType.SYSTEM


def _signal_payload(
    segment: str,
    message: str,
    metadata: dict[str, Any],
    *,
    model_call_id: str | None = None,
    input_tokens: int = 0,
    output_tokens: int = 0,
) -> dict[str, Any]:
    """Build the persisted, redacted event payload (P4 audit boundary)."""
    raw_data = {k: str(v)[:500] for k, v in metadata.items()}
    safe_keys = {
        "tool_call_id",
        "page_id",
        "query",
        "path",
        "file",
        "thread_id",
        "run_id",
        "status",
        "answer",
        "decision",
        "project_id",
        "model_name",
    }
    label_args = {k: v for k, v in raw_data.items() if k in safe_keys}
    payload = hashlib.sha256(
        f"{segment}\x00{message}\x00{raw_data}".encode("utf-8")
    ).hexdigest()
    event_payload = {
        "payload": payload,
        "label_args": label_args,
        "model_call_id": model_call_id,
        "token_usage": {"input_tokens": input_tokens, "output_tokens": output_tokens},
    }
    # Timeline card fields pass through at top level so the durable event
    # stream can rebuild tool cards after reload: tool identity for matching
    # started -> completed, plus the bounded projections from
    # _tool_args_display / _tool_result_preview.
    for key in ("tool_name", "tool_call_id"):
        value = metadata.get(key)
        if isinstance(value, str) and value:
            event_payload[key] = value
    for key in ("args_display", "result_preview", "edit_diff_display"):
        value = metadata.get(key)
        if isinstance(value, dict) and value:
            event_payload[key] = value
    return event_payload


@dataclass
class _ConsumeOutcome:
    """Result of consuming one stream: terminal info + whether a question or job paused the run."""

    final_answer: str | None = None
    cancelled: bool = False
    question_pending: bool = False
    waiting_job: dict[str, Any] | None = None
    # 本段流有没有真正吐出过信号。续跑一个已经跑完的图时它是 False，用来把
    # "没有可继续的内容"与"跑完了却没有答案"这两种零产出分开。
    saw_any_signal: bool = False


@dataclass
class RuntimeSignal:
    """One normalized stream item passed from the adapter to the runtime."""

    type: AgentEventType
    message: str = ""
    data: dict[str, Any] = field(default_factory=dict)
    progress: int = 0
    model_call_id: str | None = None
    input_tokens: int = 0
    output_tokens: int = 0
    cached_input_tokens: int = 0
    cache_creation_input_tokens: int = 0
    model_message: dict[str, Any] | None = None
    tool_calls: int = 0
    assembled_from_update: bool = False


def _message_text(content: Any) -> str:
    """Extract visible assistant text from string or provider content blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if isinstance(block, str):
                parts.append(block)
                continue
            if isinstance(block, dict):
                for key in ("text", "content", "output_text"):
                    value = block.get(key)
                    if isinstance(value, str):
                        parts.append(value)
                        break
        return "".join(parts)
    return str(content or "")


def _usage_from_message(message: Any) -> tuple[int, int, int, int]:
    """Read input/output/cached token counts from AIMessage usage metadata.

    LangChain normalizes provider usage into `usage_metadata` and renames cache
    fields (`cached_tokens` -> `input_token_details.cache_read`; responses
    `cache_read_input_tokens` -> `cache_read`). DeepSeek/Aliyun gateways expose
    `prompt_cache_hit_tokens` that LangChain drops, so fall back to the raw
    `response_metadata` / `additional_kwargs` usage before reporting zero.
    """
    metadata = _as_dict(getattr(message, "usage_metadata", None))
    response_metadata = _as_dict(getattr(message, "response_metadata", None))
    extra = _as_dict(getattr(message, "additional_kwargs", None))
    input_tokens = _first_int(metadata, "input_tokens", "prompt_tokens")
    output_tokens = _first_int(metadata, "output_tokens", "completion_tokens")
    cached = _read_cached_tokens(metadata)
    cache_creation = _read_cache_creation_tokens(metadata)
    if not cached:
        for ignored_key in ("token_usage", "usage"):
            nested = _dig(response_metadata, ignored_key)
            if isinstance(nested, dict):
                cached = _read_cached_tokens(nested)
                if cached:
                    break
    if not cache_creation:
        for ignored_key in ("token_usage", "usage"):
            nested = _dig(response_metadata, ignored_key)
            if isinstance(nested, dict):
                cache_creation = _read_cache_creation_tokens(nested)
                if cache_creation:
                    break
    if not cached:
        cached = _read_cached_tokens(response_metadata)
    if not cached:
        cached = _read_cached_tokens(extra)
    if not cache_creation:
        cache_creation = _read_cache_creation_tokens(response_metadata)
    if not cache_creation:
        cache_creation = _read_cache_creation_tokens(extra)
    return input_tokens, output_tokens, cached, cache_creation


def _as_dict(value: Any) -> dict[str, Any]:
    """Normalize pydantic/dict metadata to a plain dict."""
    if isinstance(value, dict):
        return value
    if hasattr(value, "model_dump"):
        dumped = value.model_dump()
        return dumped if isinstance(dumped, dict) else {}
    return {}


def _dig(source: dict[str, Any], *keys: str) -> Any:
    current: Any = source
    for key in keys:
        if not isinstance(current, dict):
            return None
        current = current.get(key)
    return current


def _first_int(source: dict[str, Any], *keys: str) -> int:
    for key in keys:
        value = source.get(key)
        if value is None:
            continue
        try:
            return int(value)
        except (TypeError, ValueError):
            continue
    return 0


def _read_cached_tokens(usage: dict[str, Any]) -> int:
    """Best-effort cache token lookup across chat/responses/DeepSeek shapes."""
    candidates = (
        _dig(usage, "input_token_details", "cache_read"),
        _dig(usage, "input_token_details", "cached_tokens"),
        _dig(usage, "prompt_tokens_details", "cached_tokens"),
        _dig(usage, "prompt_tokens_details", "cache_read"),
        usage.get("cache_read_input_tokens"),
        usage.get("prompt_cache_hit_tokens"),
        usage.get("cached_tokens"),
        usage.get("cache_read"),
    )
    for value in candidates:
        if value is None:
            continue
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            continue
        if parsed > 0:
            return parsed
    return 0


def _read_cache_creation_tokens(usage: dict[str, Any]) -> int:
    """Best-effort cache-write lookup across OpenAI/Anthropic usage shapes."""

    candidates = (
        _dig(usage, "input_token_details", "cache_creation"),
        _dig(usage, "input_token_details", "cache_write"),
        usage.get("cache_creation_input_tokens"),
        usage.get("cache_write_input_tokens"),
        usage.get("cache_creation_tokens"),
    )
    for value in candidates:
        if value is None:
            continue
        try:
            parsed = int(value)
        except (TypeError, ValueError):
            continue
        if parsed > 0:
            return parsed
    return 0


def _reasoning_text(message: Any) -> str | None:
    """Extract visible reasoning text from provider-specific channels, or None."""
    try:
        extra = getattr(message, "additional_kwargs", None) or {}
    except Exception:
        extra = {}
    if isinstance(extra, dict):
        for key in ("reasoning_content", "reasoning"):
            value = extra.get(key)
            if isinstance(value, str) and value.strip():
                return value
    content = getattr(message, "content", None)
    if isinstance(content, list):
        parts: list[str] = []
        for block in content:
            if not isinstance(block, dict):
                continue
            # responses 的标准推理摘要是 "reasoning" 块；anthropic 的原生 thinking
            # 块（langchain-anthropic 逐 thinking_delta 产出）是 "thinking" 块，
            # 文本在 "thinking" 字段而不是 "text"。
            if block.get("type") not in {"reasoning", "thinking"}:
                continue
            summary = block.get("summary")
            if isinstance(summary, list):
                parts.extend(
                    str(item.get("text", "")) for item in summary if isinstance(item, dict)
                )
            elif isinstance(summary, str):
                parts.append(summary)
            for key in ("text", "thinking"):
                raw = block.get(key)
                if isinstance(raw, str):
                    parts.append(raw)
                    break
        # 逐 delta 调用，因此不能 strip：那会吃掉英文的词间空格（"I need " + "to run"
        # 拼成 "Ineedto run"），纯空白 delta 还会被整条丢弃。前端是逐字拼接的。
        joined = "".join(parts)
        if joined:
            return joined
    return None


def _tool_args_summary(tool_name: str, args: Any) -> str | None:
    """Compact one-line argument summary for a tool call (P4-safe, no raw dump)."""
    parsed: Any = args
    if isinstance(args, str):
        try:
            parsed = json.loads(args)
        except (TypeError, ValueError):
            parsed = None
        if parsed is None:
            one_line = " ".join(args.split())
            return one_line[:120] or None
    if not isinstance(parsed, dict):
        return None if parsed is None else str(parsed)[:120]
    picks: dict[str, Any] = {}
    for key in (
        "action",
        "attachment_id",
        "command",
        "file",
        "identifier",
        "job_id",
        "name",
        "path",
        "pattern",
        "query",
        "source_id",
        "url",
    ):
        if key in parsed:
            value = parsed[key]
            picks[key] = value[:200] if isinstance(value, str) else value
    if "args" in parsed and isinstance(parsed["args"], list):
        picks["args"] = [str(item)[:120] for item in parsed["args"]][:8]
    if "content" in parsed and isinstance(parsed["content"], str):
        picks["content_chars"] = len(parsed["content"])
    return None if not picks else json.dumps(picks, ensure_ascii=False)[:160]


def _tool_result_summary(tool_name: str, content: str) -> str:
    """Short human summary of a tool result; the raw output is never persisted."""
    text = (content or "").strip()
    if not text:
        return f"{tool_name} completed."
    parsed: Any = None
    try:
        parsed = json.loads(text)
    except (TypeError, ValueError):
        parsed = None
    if isinstance(parsed, dict):
        if parsed.get("error"):
            return f"{tool_name} → error: {str(parsed['error'])[:120]}"
        if "results" in parsed and isinstance(parsed["results"], list):
            return f"{tool_name} → {len(parsed['results'])} results"
        if "matches" in parsed and isinstance(parsed["matches"], list):
            return f"{tool_name} → {len(parsed['matches'])} matches"
        if "chars" in parsed:
            return f"{tool_name} → {parsed['chars']} chars"
        if isinstance(parsed.get("stdout"), str):
            head = parsed["stdout"].strip().splitlines()
            first = (head[0] if head else "").strip()
            return f"{tool_name} → {first[:120]}" if first else f"{tool_name} → ok"
        if parsed.get("ok") is True:
            return f"{tool_name} → ok"
        path = str(parsed.get("path") or parsed.get("file") or "")
        if path:
            return f"{tool_name} → {path[:120]}"
        return f"{tool_name} → {json.dumps(parsed, ensure_ascii=False)[:140]}"
    one_line = " ".join(text.split())
    return f"{tool_name} → {one_line[:140]}"


# Bounded display projections for timeline tool cards. These extend the P4
# audit payload with whitelisted, size-capped views of tool input/output; they
# never dump raw arguments or full results beyond the documented bounds.
_ARGS_COMMAND_MAX = 2_000
_RESULT_PREVIEW_LINE_MAX = 40
_RESULT_PREVIEW_BYTES = 8_000
_RESULT_TITLE_MAX = 120
# edit_file 真行级 diff 走**独立新字段** edit_diff_display，自带下面这组
# 上界与截断标记；上面 args_display 的 200 字符上界一字未动。
_EDIT_DIFF_CONTEXT = 2          # 每处改动保留的上下文行数
_EDIT_DIFF_LINE_MAX = 80        # 最多下发行数
_EDIT_DIFF_LINE_CHARS = 200     # 单行字符上限
_EDIT_DIFF_CHARS = 6_000        # 整个投影的字符预算


def _tool_display_title(tool_name: str, picks: dict[str, Any]) -> str:
    """Derive a one-line human title for a tool card from projected args."""
    command = picks.get("command")
    if isinstance(command, str) and command:
        head = command.strip().splitlines()[0] if command.strip() else ""
        return head[:_RESULT_TITLE_MAX]
    for key in ("path", "file", "pattern", "query", "folder", "attachment_id"):
        value = picks.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip().replace("\\", "/").rsplit("/", 1)[-1] or value.strip()[:_RESULT_TITLE_MAX]
    args = picks.get("args")
    if isinstance(args, list) and args:
        return " ".join(str(item) for item in args)[:_RESULT_TITLE_MAX]
    return ""


def _tool_args_display(tool_name: str, args: Any) -> dict[str, Any] | None:
    """Whitelisted bounded projection of tool arguments for the timeline card.

    Returns None when nothing displayable survives the whitelist; the payload
    keeps only per-key caps (command <= 2000 chars, other strings <= 200).
    """
    parsed: Any = args
    if isinstance(args, str):
        try:
            parsed = json.loads(args)
        except (TypeError, ValueError):
            parsed = None
    if not isinstance(parsed, dict):
        return None
    picks: dict[str, Any] = {}
    for key in (
        "command",
        "path",
        "file",
        "pattern",
        "query",
        "folder",
        "page_id",
        # 附件卡的标识与晋升目标类型；同样吃 200 字符的既有上界，不新增放宽。
        "attachment_id",
        "source_type",
        "source_id",
        "job_id",
        "action",
        "identifier",
    ):
        value = parsed.get(key)
        if isinstance(value, str) and value.strip():
            cap = _ARGS_COMMAND_MAX if key == "command" else 200
            picks[key] = value[:cap]
    raw_args = parsed.get("args")
    if isinstance(raw_args, list):
        picks["args"] = [str(item)[:120] for item in raw_args][:8]
    # read_file range reads need the char offset or line range so the card can
    # number lines.
    for key in ("offset", "length", "start_line", "end_line"):
        value = parsed.get(key)
        if isinstance(value, int) and value > 0:
            picks[key] = value
    if not picks:
        return None
    display: dict[str, Any] = dict(picks)
    title = _tool_display_title(tool_name, picks)
    if title:
        display["title"] = title
    return display


def _diff_edit_pair(old: str, new: str) -> tuple[list[dict[str, Any]], int, int]:
    """Compute bounded line-level diff rows for one old/new string pair."""
    old_lines = old.splitlines()
    new_lines = new.splitlines()

    rows: list[dict[str, Any]] = []
    removed = added = 0
    old_no = new_no = 0
    for tag, old_start, old_end, new_start, new_end in difflib.SequenceMatcher(
        a=old_lines, b=new_lines, autojunk=False
    ).get_opcodes():
        if tag == "equal":
            # 只保留紧邻改动的上下文行，长段未变内容折叠成一个计数行。
            unchanged = old_lines[old_start:old_end]
            keep = unchanged[:_EDIT_DIFF_CONTEXT] + unchanged[-_EDIT_DIFF_CONTEXT:]
            if len(unchanged) > len(keep):
                rows.append({"kind": "gap", "text": "", "count": len(unchanged) - len(keep)})
            for line in unchanged if len(unchanged) <= len(keep) else keep:
                old_no += 1
                new_no += 1
                rows.append(
                    {"kind": "context", "text": line[:_EDIT_DIFF_LINE_CHARS], "old_no": old_no, "new_no": new_no}
                )
            continue
        for line in old_lines[old_start:old_end]:
            old_no += 1
            removed += 1
            rows.append(
                {"kind": "removed", "text": line[:_EDIT_DIFF_LINE_CHARS], "old_no": old_no, "new_no": None}
            )
        for line in new_lines[new_start:new_end]:
            new_no += 1
            added += 1
            rows.append(
                {"kind": "added", "text": line[:_EDIT_DIFF_LINE_CHARS], "old_no": None, "new_no": new_no}
            )
    return rows, removed, added


def _tool_edit_diff_display(tool_name: str, args: Any) -> dict[str, Any] | None:
    """新增的有界投影：``edit_file`` 的真行级 diff（支持单次替换与 edits[] 多段编辑）。

    卡片此前只有一个路径，用户看不到 Agent 到底改了什么。这里从工具自己的
    ``old_string`` / ``new_string`` 或 ``edits[]`` 参数算 diff（stdlib difflib，
    不新增依赖），作为独立字段 ``edit_diff_display`` 下发，自带行数/字符上界与截断
    标记——**不放宽** ``_tool_args_display`` 里 200 字符的既有上界。
    """
    if tool_name != "edit_file":
        return None
    parsed: Any = args
    if isinstance(args, str):
        try:
            parsed = json.loads(args)
        except (TypeError, ValueError):
            parsed = None
    if not isinstance(parsed, dict):
        return None

    pairs: list[tuple[str, str]] = []
    old = parsed.get("old_string")
    new = parsed.get("new_string")
    raw_edits = parsed.get("edits")
    if isinstance(old, str) and isinstance(new, str) and old:
        pairs.append((old, new))
    elif isinstance(raw_edits, list) and raw_edits:
        for item in raw_edits:
            if not isinstance(item, dict):
                continue
            item_old = item.get("old_string")
            item_new = item.get("new_string")
            if isinstance(item_old, str) and isinstance(item_new, str) and item_old:
                pairs.append((item_old, item_new))
    elif isinstance(old, str) and isinstance(new, str):
        pairs.append((old, new))

    if not pairs:
        return None

    rows: list[dict[str, Any]] = []
    removed = added = 0
    for idx, (pair_old, pair_new) in enumerate(pairs):
        if idx > 0 and rows:
            rows.append({"kind": "gap", "text": "", "count": 0})
        pair_rows, pair_removed, pair_added = _diff_edit_pair(pair_old, pair_new)
        rows.extend(pair_rows)
        removed += pair_removed
        added += pair_added

    truncated = False
    if len(rows) > _EDIT_DIFF_LINE_MAX:
        rows = rows[:_EDIT_DIFF_LINE_MAX]
        truncated = True
    budget = _EDIT_DIFF_CHARS
    kept: list[dict[str, Any]] = []
    for row in rows:
        cost = len(row["text"]) + 1
        if cost > budget:
            truncated = True
            break
        budget -= cost
        kept.append(row)
    if not kept:
        return None
    return {
        "lines": kept,
        "removed": removed,
        "added": added,
        "truncated": truncated,
    }


def _bounded_preview(text: str) -> dict[str, Any]:
    """Head+tail line-bounded preview capped at _RESULT_PREVIEW_BYTES chars."""
    lines = text.splitlines()
    total_chars = len(text)
    total_lines = len(lines)
    if total_lines <= _RESULT_PREVIEW_LINE_MAX * 2 and total_chars <= _RESULT_PREVIEW_BYTES:
        return {
            "head": text,
            "tail": "",
            "total_chars": total_chars,
            "total_lines": total_lines,
            "truncated": False,
        }
    head_lines = lines[:_RESULT_PREVIEW_LINE_MAX]
    tail_lines = lines[-_RESULT_PREVIEW_LINE_MAX:]
    head = "\n".join(head_lines)
    tail = "\n".join(tail_lines)
    budget = _RESULT_PREVIEW_BYTES - len(head)
    if budget <= 0:
        head, tail = head[:_RESULT_PREVIEW_BYTES], ""
    else:
        tail = tail[:budget]
    return {
        "head": head,
        "tail": tail,
        "total_chars": total_chars,
        "total_lines": total_lines,
        "truncated": True,
    }


def _lint_report_summary(parsed: dict[str, Any]) -> dict[str, Any] | None:
    """lint_knowledge_base 报告的结论摘要（只有标量，不带 issue 正文）。

    报告本体几乎必然被预览上界截断，卡片因此读不出"过没过"。这里在截断**之前**
    摘出结论，且只摘 4 个计数与一个状态串，不放宽任何既有上界。
    """
    status = parsed.get("status")
    if not isinstance(status, str) or "issue_count" not in parsed:
        return None
    return {
        "status": status[:40],
        "page_count": int(parsed.get("page_count") or 0),
        "error_count": int(parsed.get("error_count") or 0),
        "warning_count": int(parsed.get("warning_count") or 0),
    }


def _tool_result_preview(tool_name: str, content: str) -> dict[str, Any] | None:
    """Bounded output preview attached to tool_completed events (P4-capped).

    For structured tool results the preview uses the meaningful text field
    (stdout / content / markdown) instead of the JSON envelope; errors keep
    their message so the failed card can show why.
    """
    text = (content or "").strip()
    if not text:
        return None
    parsed: Any = None
    try:
        parsed = json.loads(text)
    except (TypeError, ValueError):
        parsed = None
    if isinstance(parsed, dict):
        if parsed.get("error"):
            preview = _bounded_preview(str(parsed["error"])[:_RESULT_PREVIEW_BYTES])
            preview["kind"] = "error"
            return preview
        # lint_knowledge_base 的报告几乎总是超过预览上界；先把结论摘出来，
        # 卡片才不至于在截断之后只剩一坨读不出结果的 JSON。
        summary = _lint_report_summary(parsed)
        for key in ("stdout", "content", "markdown", "diff"):
            value = parsed.get(key)
            if isinstance(value, str) and value.strip():
                preview = _bounded_preview(value)
                preview["kind"] = "text"
                return preview
        results = parsed.get("results")
        if isinstance(results, list):
            rendered = "\n".join(
                json.dumps(item, ensure_ascii=False) if not isinstance(item, str) else item
                for item in results
            )
            preview = _bounded_preview(rendered)
            preview["kind"] = "results"
            preview["count"] = len(results)
            return preview
        preview = _bounded_preview(text)
        preview["kind"] = "text"
        if summary:
            preview["summary"] = summary
        return preview
    preview = _bounded_preview(text)
    preview["kind"] = "text"
    return preview


def _signal_key(segment: str, signal: RuntimeSignal) -> tuple[str, AgentEventType]:
    """Build a stable deduplication key for non-streaming lifecycle signals."""
    tool_call_id = str((signal.data or {}).get("tool_call_id") or "")
    compaction_id = str((signal.data or {}).get("compaction_id") or "")
    identity = tool_call_id or compaction_id or signal.message[:200] or segment
    return (f"{signal.type.value}:{identity}", signal.type)


def _interrupt_payload(value: Any) -> dict[str, Any]:
    """Extract the plain payload from langgraph's Interrupt object (nested config wrapper tolerated)."""
    payload = getattr(value, "value", value)
    if isinstance(payload, dict) and "value" in payload and "config" in payload:
        payload = payload["value"]
    return payload if isinstance(payload, dict) else {}


def _signals_from_interrupt(value: Any) -> list[RuntimeSignal]:
    """Turn one langgraph interrupt value into a waiting_job or ask_user_question signal."""
    payload = _interrupt_payload(value)
    if payload.get("kind") == "waiting_job":
        job_id = str(payload.get("job_id") or "").strip()
        if not job_id:
            return []
        source_id = str(payload.get("source_id") or "").strip()
        stage = str(payload.get("stage") or "queued").strip()
        return [
            RuntimeSignal(
                type=AgentEventType.JOB_WAIT_STARTED,
                message=f"Waiting for background job {job_id} ({stage}).",
                data={
                    "interrupt": {
                        "kind": "waiting_job",
                        "job_id": job_id,
                        "source_id": source_id,
                        "stage": stage,
                    }
                },
            )
        ]
    question = str(payload.get("question") or "")[:2_000]
    if not question:
        return []
    options = [
        option.model_dump()
        for option in normalize_question_options(payload.get("options"))
    ]
    return [
        RuntimeSignal(
            type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
            message=f"Waiting for the user: {question[:180]}",
            data={
                "interrupt": {
                    "question": question,
                    "options": options,
                    "required": bool(payload.get("required", True)),
                    "tool_call_id": str(payload.get("tool_call_id") or "") or None,
                }
            },
        )
    ]


def _job_resume_payload(job: BackgroundJob) -> dict[str, Any]:
    """Build the JSON payload returned to a resumed WAITING_JOB checkpoint."""
    payload: dict[str, Any] = {
        "job_id": job.job_id,
        "kind": job.kind.value,
        "status": job.status.value,
        "source_id": job.source_id,
        "stage": job.stage,
        "detached": False,
        "progress": job.progress.model_dump(mode="json"),
        "result": dict(job.result),
    }
    if job.error_message:
        payload["error_message"] = job.error_message
    if job.status == BackgroundJobStatus.SUCCEEDED:
        payload["message"] = (
            f"Background job {job.job_id} succeeded for source '{job.source_id}'."
        )
    elif job.status == BackgroundJobStatus.PARTIAL_FAILED:
        failed_panels = list(
            job.result.get("failed_panels") or job.progress.failed_panels
        )
        payload["failed_panels"] = failed_panels
        payload["available_actions"] = ["retry", "publish_partial"]
        payload["message"] = (
            f"Background job {job.job_id} ended with partial_failed "
            f"({len(failed_panels)} failed panel(s)). Ask the user via "
            "ask_user_question whether to retry failed panels or publish_partial."
        )
    elif job.status == BackgroundJobStatus.FAILED:
        payload["message"] = (
            f"Background job {job.job_id} failed: {job.error_message or 'unknown error'}"
        )
    elif job.status == BackgroundJobStatus.CANCELLED:
        payload["message"] = f"Background job {job.job_id} was cancelled."
    return payload


def _signals_from_stream_item(
    item: tuple[str, tuple[Any, dict[str, Any]] | Any] | Any,
) -> list[RuntimeSignal]:
    """Translate LangGraph message/update chunks into runtime signals."""
    responses: list[RuntimeSignal] = []
    if not isinstance(item, tuple) or len(item) < 2:
        return responses
    # LangGraph 子图流：(() , "messages"|"updates"|"custom", payload) 三元组
    if len(item) == 3 and isinstance(item[1], str) and item[1] in {"messages", "updates", "custom"}:
        name, payload = item[1], item[2]
    else:
        name, payload = item[0], item[1]
    if name == "__interrupt__":
        if isinstance(payload, (list, tuple)):
            payload = payload[0] if payload else None
        return _signals_from_interrupt(payload)

    if name == "custom":
        # 压缩中间件的水位通知：runtime 是唯一写者，这里把它转成压缩事件信号，
        # 并在 completed 时携带 summary + retained tail，由消费循环落库。
        if not isinstance(payload, dict):
            return responses
        if payload.get("kind") == "context_microcompact":
            responses.append(
                RuntimeSignal(
                    type=AgentEventType.PROGRESS,
                    message="Context tool results compacted.",
                    data={
                        "_internal_kind": "context_microcompact",
                        "pre_tokens": int(payload.get("pre_tokens") or 0),
                        "post_tokens": int(payload.get("post_tokens") or 0),
                        "threshold": int(payload.get("threshold") or 0),
                        "replacements": payload.get("replacements") or [],
                    },
                )
            )
            return responses
        if payload.get("kind") != "context_compaction":
            return responses
        phase = str(payload.get("phase") or "")
        if phase == "started":
            responses.append(
                RuntimeSignal(
                    type=AgentEventType.CONTEXT_COMPACTION_STARTED,
                    message="Compacting context.",
                    data={
                        "mode": "local",
                        "compaction_id": str(payload.get("compaction_id") or ""),
                        "reason": str(payload.get("reason") or "threshold"),
                        "pre_tokens": int(payload.get("pre_tokens") or 0),
                        "estimated_tokens": int(payload.get("estimated_tokens") or 0),
                        "threshold": int(payload.get("threshold") or 0),
                        "effective_context_limit": int(
                            payload.get("effective_context_limit") or 0
                        ),
                        "window_source": str(payload.get("window_source") or "fallback"),
                    },
                )
            )
            return responses
        if phase == "completed":
            responses.append(
                RuntimeSignal(
                    type=AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                    message="Context compacted.",
                    data={
                        "mode": "local",
                        "compaction_id": str(payload.get("compaction_id") or ""),
                        "changed": bool(payload.get("changed", True)),
                        "reason": str(payload.get("reason") or "threshold"),
                        "summary_source": str(payload.get("summary_source") or "llm"),
                        "summary": str(payload.get("summary") or ""),
                        "summary_usage": payload.get("summary_usage") or {},
                        "tail": payload.get("tail") or [],
                        "retained_messages": int(payload.get("retained_messages") or 0),
                        "retained_groups": int(payload.get("retained_groups") or 0),
                        "boundary_type": str(
                            payload.get("boundary_type") or "message_group"
                        ),
                        "forced": bool(payload.get("forced", False)),
                        "pre_tokens": int(payload.get("pre_tokens") or 0),
                        "post_tokens": int(payload.get("post_tokens") or 0),
                        "tail_tokens": int(payload.get("tail_tokens") or 0),
                        "estimated_tokens": int(payload.get("estimated_tokens") or 0),
                        "threshold": int(payload.get("threshold") or 0),
                        "effective_context_limit": int(
                            payload.get("effective_context_limit") or 0
                        ),
                        "window_source": str(payload.get("window_source") or "fallback"),
                        "ptl_attempts": int(payload.get("ptl_attempts") or 0),
                    },
                )
            )
            return responses
        return responses

    if name == "messages":
        if not isinstance(payload, tuple) or not payload:
            return responses
        message = payload[0]
        metadata = payload[1] if len(payload) > 1 and isinstance(payload[1], dict) else {}
        # 受控摘要调用（压缩中间件的嵌套 LLM 调用）流经同一管道：按标签剔除，
        # 否则摘要正文会进旁白、最终回答与模型历史（2026-09 事故的同类形态）。
        tags = metadata.get("tags") or []
        flow_role = metadata.get("cellwiki_role")
        if flow_role == "summarizer" or "cellwiki:summarizer" in tags:
            return responses
        # 压缩中间件重注入的摘要/tail 会再次以 messages 条目出现：
        # RemoveMessage 与摘要占位消息都不进事件流，避免重复旁白。
        if isinstance(message, RemoveMessage):
            return responses
        message_id = str(getattr(message, "id", "") or "")
        if message_id == SUMMARY_MESSAGE_ID or message_id.startswith(
            f"{SUMMARY_MESSAGE_ID}:"
        ):
            return responses
        if isinstance(message, (AIMessage, AIMessageChunk)):
            model_call_id = str(getattr(message, "id", "") or "") or None
            input_tokens, output_tokens, cached_tokens, cache_creation_tokens = (
                _usage_from_message(message)
            )
            reasoning = _reasoning_text(message)
            if reasoning:
                responses.append(
                    RuntimeSignal(
                        type=AgentEventType.REASONING_DELTA,
                        message=reasoning,
                        data={"source": "reasoning"},
                        model_call_id=model_call_id,
                    )
                )
            content_blocks = getattr(message, "content", None)
            if isinstance(content_blocks, list):
                for block in content_blocks:
                    if not isinstance(block, dict) or block.get("type") != "compaction":
                        continue
                    responses.append(
                        RuntimeSignal(
                            type=AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                            message="Context compacted.",
                            data={
                                "mode": "provider_native",
                                "changed": True,
                                "compaction_id": block.get("id"),
                                "source": "compaction",
                            },
                            model_call_id=model_call_id,
                            model_message={
                                "kind": "compaction",
                                "role": "assistant",
                                "content": {"provider": "openai", "item": block},
                                "message_key": f"compaction:{block.get('id') or uuid.uuid4().hex}",
                            },
                        )
                    )
            tool_calls = getattr(message, "tool_calls", []) or []
            if not tool_calls:
                tool_calls = getattr(message, "tool_call_chunks", []) or []
            for tool_call in tool_calls:
                tool_name = str(tool_call.get("name") or "").strip()
                if tool_name:
                    args_display = _tool_args_display(tool_name, tool_call.get("args"))
                    # Streamed chunks carry partial args; the updates branch
                    # emits the assembled tool call with a complete projection
                    # instead, so skip the incomplete chunk here.
                    if isinstance(message, AIMessageChunk) and args_display is None:
                        continue
                    args_summary = _tool_args_summary(tool_name, tool_call.get("args"))
                    display = (
                        f"{tool_name} · {args_summary}"
                        if args_summary
                        else f"{tool_name} started."
                    )
                    signal_data: dict[str, Any] = {
                        "tool_name": tool_name,
                        "tool_call_id": str(tool_call.get("id") or ""),
                    }
                    if args_display:
                        signal_data["args_display"] = args_display
                    edit_diff = _tool_edit_diff_display(tool_name, tool_call.get("args"))
                    if edit_diff:
                        signal_data["edit_diff_display"] = edit_diff
                    responses.append(
                        RuntimeSignal(
                            type=AgentEventType.TOOL_STARTED,
                            message=display,
                            data=signal_data,
                            model_call_id=model_call_id,
                            input_tokens=input_tokens,
                            output_tokens=output_tokens,
                            cached_input_tokens=cached_tokens,
                            cache_creation_input_tokens=cache_creation_tokens,
                        )
                    )
            text = _message_text(getattr(message, "content", ""))
            # Streaming responses attach usage only to a final, text-empty
            # chunk; emit a delta signal for it anyway so run usage keeps
            # accumulating (the runtime persists message only when non-empty).
            if text or input_tokens or output_tokens or cached_tokens:
                responses.append(
                    RuntimeSignal(
                        type=AgentEventType.MESSAGE_DELTA,
                        message=text,
                        data={"source": "model", **metadata},
                        model_call_id=model_call_id,
                        input_tokens=input_tokens,
                        output_tokens=output_tokens,
                        cached_input_tokens=cached_tokens,
                        cache_creation_input_tokens=cache_creation_tokens,
                    )
                )
        elif isinstance(message, ToolMessage):
            tool_name = message.name or "tool"
            tool_call_id = message.tool_call_id or ""
            result_text = _message_text(message.content)
            completed_data: dict[str, Any] = {
                "tool_name": tool_name,
                "tool_call_id": tool_call_id,
            }
            result_preview = _tool_result_preview(tool_name, result_text)
            if result_preview:
                completed_data["result_preview"] = result_preview
            responses.append(
                RuntimeSignal(
                    type=AgentEventType.TOOL_COMPLETED,
                    message=_tool_result_summary(tool_name, result_text),
                    data=completed_data,
                    model_message={
                        "kind": "tool_result",
                        "role": "tool",
                        "content": {
                            "text": result_text,
                            "tool_call_id": tool_call_id or None,
                            "name": tool_name,
                        },
                        "tool_call_id": tool_call_id or None,
                        "name": tool_name,
                        "message_key": f"tool_result:{tool_call_id or uuid.uuid4().hex}",
                    },
                )
            )
    elif name == "updates" and isinstance(payload, dict):
        for node_name, update in payload.items():
            if node_name != "__interrupt__":
                # The messages stream already carries AIMessageChunk/ToolMessage
                # values. Do not parse the full update message again or text is
                # duplicated in the desktop transcript. Exception: streamed
                # tool-call chunks arrive with empty/partial args, so the model
                # node's assembled AIMessage is the only place a complete
                # args_display projection exists. TOOL_STARTED dedupes by
                # tool_call_id downstream, so re-emitting it is safe.
                if node_name == "model" and isinstance(update, dict):
                    node_messages = update.get("messages")
                    if isinstance(node_messages, (list, tuple)):
                        for node_message in node_messages:
                            if not isinstance(node_message, AIMessage):
                                continue
                            node_tool_calls = getattr(node_message, "tool_calls", []) or []
                            model_tool_calls = [
                                {
                                    "name": str(call.get("name") or ""),
                                    "args": call.get("args") or {},
                                    "id": str(call.get("id") or ""),
                                }
                                for call in node_tool_calls
                                if isinstance(call, dict)
                            ]
                            model_message = (
                                {
                                    "kind": "assistant",
                                    "role": "assistant",
                                    "content": {
                                        "text": _message_text(
                                            getattr(node_message, "content", "")
                                        ),
                                        "tool_calls": model_tool_calls,
                                    },
                                    "message_key": (
                                        f"assistant:{getattr(node_message, 'id', '') or uuid.uuid4().hex}"
                                    ),
                                }
                                if model_tool_calls
                                else None
                            )
                            emitted_model_message = False
                            for tool_call in node_tool_calls:
                                tool_name = str(tool_call.get("name") or "").strip()
                                if not tool_name:
                                    continue
                                args_summary = _tool_args_summary(tool_name, tool_call.get("args"))
                                display = (
                                    f"{tool_name} · {args_summary}"
                                    if args_summary
                                    else f"{tool_name} started."
                                )
                                assembled_data: dict[str, Any] = {
                                    "tool_name": tool_name,
                                    "tool_call_id": str(tool_call.get("id") or ""),
                                }
                                args_display = _tool_args_display(tool_name, tool_call.get("args"))
                                if args_display:
                                    assembled_data["args_display"] = args_display
                                assembled_diff = _tool_edit_diff_display(
                                    tool_name, tool_call.get("args")
                                )
                                if assembled_diff:
                                    assembled_data["edit_diff_display"] = assembled_diff
                                responses.append(
                                    RuntimeSignal(
                                        type=AgentEventType.TOOL_STARTED,
                                        message=display,
                                        data=assembled_data,
                                        model_message=(
                                            model_message
                                            if not emitted_model_message
                                            else None
                                        ),
                                        # No model_call_id here: the assembled
                                        # message id (resp_*) differs from the
                                        # streamed chunk id (lc_run_*), and
                                        # registering it would inflate model
                                        # spans and the per-round call count.
                                        assembled_from_update=True,
                                    )
                                )
                                if model_message is not None:
                                    emitted_model_message = True
                continue
            value = update
            if isinstance(value, (list, tuple)):
                value = value[0] if value else None
            responses.extend(_signals_from_interrupt(value))
    return responses


class _CancellationGate:
    """Small threading-safe cancellation gate (avoids asyncio in worker threads)."""

    def __init__(self) -> None:
        self._flag = False

    def set(self) -> None:
        self._flag = True

    def is_set(self) -> bool:
        return self._flag


class _StreamWatchdog:
    """一条流式模型调用的活性看门狗。

    取消门与墙钟预算都只在**分段边界**检查，而边界要等模型调用返回才到得了一次；
    连接挂起时（SSE keepalive 会不断重置 httpx 的 read 超时）两者永远轮不到——实测
    一个 run 在 ``cancelling`` 上停了 8.5 小时，一直占着串行门禁，连 sidecar 都无法
    优雅关闭（``close()`` 是 ``shutdown(wait=True)``）。

    到期动作照 ``adapters/openai_structured_output._watch_cancellation`` 的既有做法：
    关掉模型的 HTTP client。httpcore 的连接池关闭**包含忙连接**，于是在飞的 socket 被
    关掉、阻塞读抛错、LangGraph 的任务 future 完成，生成器得以沿既有的
    ``_iterate_safe`` finally 路径退栈——记账落盘、checkpoint 回写、门禁释放。所以
    不需要僵尸线程、不需要第二个 checkpoint 写方（第二个写方会退化成双写竞态），也不需要
    抛弃工作线程——抛弃会让 Agent 在用户以为已停止之后继续写文件甚至 commit。

    一个 manager 一条线程就够：run 严格串行，同时至多一段流在跑。
    """

    def __init__(self, on_expire: Callable[[str, bool], None]) -> None:
        self._on_expire = on_expire
        self._lock = RLock()
        self._stop = Event()
        self._thread: Thread | None = None
        self._run_id: str | None = None
        self._deadline: float | None = None
        # 用户已经点过停止：此后的流式增量不再顺延界，否则挂起的流永远等不到升级。
        self._escalated = False

    def start(self) -> None:
        self._thread = Thread(target=self._loop, name="cellwiki-agent-idle", daemon=True)
        self._thread.start()

    def arm(self, run_id: str, idle_seconds: float) -> None:
        """一段流开始：装上空闲界。"""
        with self._lock:
            self._run_id = run_id
            self._deadline = time.monotonic() + idle_seconds
            self._escalated = False

    def touch(self, idle_seconds: float | None) -> None:
        """收到流式增量：顺延空闲界。

        ``None`` 表示本段正有工具在飞——工具执行期间本来就产出不了任何增量（一次
        ingest 可以合法地静默好几分钟），此时必须挂起空闲界，否则会误杀健康的 run。
        已升级（用户点过停止）时既不顺延也不解除：那正是要强制断开的场景。
        """
        with self._lock:
            if self._run_id is None or self._escalated:
                return
            self._deadline = (
                None if idle_seconds is None else time.monotonic() + idle_seconds
            )

    def escalate(self, run_id: str, grace_seconds: float) -> None:
        """用户点了停止：把界收紧到宽限期，协作式取消落不定就强制断开。"""
        with self._lock:
            if self._run_id != run_id:
                return
            self._escalated = True
            self._deadline = time.monotonic() + grace_seconds

    def disarm(self) -> None:
        """一段流结束（唯一清理点是 ``_finish_run_segment``）。"""
        with self._lock:
            self._run_id = None
            self._deadline = None
            self._escalated = False

    def stop(self) -> None:
        self._stop.set()
        thread = self._thread
        if thread is not None:
            thread.join(timeout=1.0)
        self._thread = None

    def _loop(self) -> None:
        while not self._stop.wait(0.05):
            with self._lock:
                run_id = self._run_id
                deadline = self._deadline
                if run_id is None or deadline is None or time.monotonic() < deadline:
                    continue
                escalated = self._escalated
                self._run_id = None
                self._deadline = None
                self._escalated = False
            # 回调在锁外跑：它要关 HTTP client，可能阻塞一小会儿。
            self._on_expire(run_id, escalated)


class AgentRuntimeManager:
    """Serialize every agent run and own the lifecycle + approval boundary."""

    def __init__(
        self,
        project_root: Path,
        adapter: Any = None,
        *,
        max_retries: int = 2,
        seed: str | None = None,
        model_catalog: ModelCatalogService | None = None,
        settings_store: SettingsStore | None = None,
        runtime_settings: Settings | None = None,
        job_manager: BackgroundJobManager | None = None,
    ) -> None:
        self.project_root = Path(project_root).resolve()
        self.max_retries = max_retries
        self.seed = seed
        self._settings_override = runtime_settings
        self.store = RuntimeStore(self.project_root)
        self.adapter = adapter
        self._model_catalog = model_catalog or ModelCatalogService(
            self.project_root, settings_store=settings_store
        )
        self._settings_store = (
            settings_store
            or getattr(self._model_catalog, "store", None)
            or SettingsStore(self.project_root)
        )
        self._run_settings_snapshots: dict[str, Settings] = {}
        # 启动时收敛孤儿运行（重启窗口：running -> unfinished 可继续/恢复）。
        # 协议型 adapter 没有图状态，挂起态归外部服务，不参与 checkpoint 收敛。
        self.store.recover_stale_runs(
            graph_state_durable=adapter is None or not hasattr(adapter, "execute")
        )
        self._executor = ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="cellwiki-agent",
        )
        # 命名（展示性元数据）：单线程 + 指纹去重，避免同一单元反复调用模型；
        # 不参与串行门禁、不写 git，失败只落 data 字段与服务日志。
        self._naming = UnitNamingService(
            self.project_root, self.store, self._model_catalog
        )
        # 工作区记忆：候选队列与成型文件共用同一 store；提取服务在
        # run 终态后按信号门 + 去抖窗口排期，失败只记日志，不影响 run 收尾。
        self._memory_store = WorkspaceMemoryStore(self.project_root, self.store.path)
        # Phase 2：单写方合并。候选由提取服务落库后经回调触发，绝不与提取并发写文件。
        self._memory_merge = MemoryConsolidationService(
            self._memory_store,
            self._model_catalog,
            model_spec_for_run=self._memory_model_spec_for_run,
        )
        self._memory_extraction = MemoryExtractionService(
            self.project_root,
            self.store,
            self._memory_store,
            self._model_catalog,
            model_spec_for_run=self._memory_model_spec_for_run,
            on_candidates=self._memory_merge.consolidate,
            settings_provider=self._live_cfg,
        )
        self._memory_job_stop = Event()
        self._memory_job_thread: Thread | None = None
        self._naming_executor = ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="cellwiki-naming",
        )
        # diff_id -> commits 指纹：只在内容变化时重新命名（挂起发布会刷新单元）。
        # 只在 run 工作线程里读写（run 严格串行），无需加锁。
        self._named_units: dict[str, tuple[str, ...]] = {}
        self._thread_lock = RLock()
        self._built_adapter: Any | None = None
        self._built_cache_policy: Any | None = None
        # 当前 _built_adapter 用的模型键（见 _adapter_cache_key）；legacy 链为
        # ("", settings.openai_model)。解析结果任何影响模型/压缩策略的字段变化
        # 都据此重建编译图。
        self._built_adapter_key: tuple[str, ...] | None = None
        # 看门狗要靠它才能关掉模型的 HTTP client。注入 adapter 时为空，看门狗到期
        # 也就无操作——测试替身没有真实连接可断。
        self._agent_model: Any | None = None
        self._cancellations: dict[str, _CancellationGate] = {}
        # run_id -> "cancel" | "idle"：看门狗强制断开过谁的连接。_execute_bound 的兜底
        # except 据此改写分类——原始异常是"连接已关闭"一类，classify_agent_error 会把它
        # 归成 SYSTEM，读起来像我们的 bug，而它其实是超时或用户取消。
        self._forced_closes: dict[str, str] = {}
        # provider-native compaction 的开始只能按阈值预判；完成信号到达前
        # 保持 pending，以便流结束没有 opaque item 时给 UI 一个明确的收尾。
        self._provider_compaction_pending: dict[str, dict[str, Any]] = {}
        # 写入时预览化的轮次记账：run_id -> 本轮工具结果 (message_id, chars) 列表
        self._round_tool_results: dict[str, list[tuple[str, int]]] = {}
        self._running_run_id: str | None = None
        self._watchdog = _StreamWatchdog(self._on_stream_watchdog_expire)
        self._watchdog.start()
        self._git: GitExecutor | None = None
        # 系统维护（audit 快照与 accept/reject/unfinished 写入）串行化：
        # run 收尾线程的 lint 快照与 API 线程的判定维护互不交错提交。
        self._maintenance_lock = RLock()
        # 收尾与准入的原子性：run 写终态、发布本 run 审批单元与代判判定对后续
        # run 的准入判定必须是一个观察面。少了这把锁，准入会在"终态已写、单元
        # 尚未发布"的窗口里读到无待审单元并放行新 run，绕过阻断式审批门禁。
        # 锁序：本锁在最外层，内部可以再取 _thread_lock / _maintenance_lock；
        # 反向获取一律禁止。
        self._run_dirty_baselines: dict[str, dict[str, str]] = {}
        self._finalize_lock = RLock()
        self._pending_resume_runs: set[str] = set()
        self._owns_job_manager = job_manager is None
        self.job_manager = job_manager or BackgroundJobManager(
            self.project_root,
            pdf2md_config_provider=self._resolve_pdf2md_config_and_vlm,
        )
        self._unsub_job_events = self.job_manager.subscribe(
            self._on_background_job_event
        )
        self._unsub_job_terminal = self.job_manager.on_terminal(
            self._on_background_job_terminal
        )
        # Reconcile any WAITING_JOB run whose background job already terminated across a restart.
        for candidate_run in self.store.list_runs(limit=100):
            if (
                candidate_run.status == AgentRunStatus.WAITING_JOB
                and candidate_run.waiting_job_id
            ):
                self._reconcile_waiting_job_if_terminal(candidate_run.run_id)
        if self._live_cfg().agent_memory_enabled and self._live_cfg().agent_memory_auto_extract:
            self._start_memory_job_worker()

    def _resolve_pdf2md_config_and_vlm(
        self,
    ) -> tuple[Pdf2MdConfig | None, dict[str, Any] | None]:
        """Resolve live pdf2md converter config and optional VLM credentials from SettingsStore."""
        view = self._settings_store.resolve_effective()
        pdf2md_cfg = view.effective.converters.pdf2md
        if not pdf2md_cfg.enabled:
            return None, None
        resolved = resolve_pdf2md_paths(
            pdf2md_cfg, config_dir=self._settings_store.config_dir
        )
        if not resolved.python_path or not resolved.pipeline_path:
            return None, None
        retry_path = resolved.retry_path if resolved.retry_path else None
        config = Pdf2MdConfig(
            python_path=resolved.python_path,
            pipeline_path=resolved.pipeline_path,
            retry_path=retry_path,
            filter_size_kb=pdf2md_cfg.filter_size_kb,
            offline=pdf2md_cfg.offline,
            timeout_seconds=pdf2md_cfg.timeout_seconds,
            extra_env=resolved.extra_env,
        )
        vlm_cfg: dict[str, Any] | None = None
        try:
            resolved_vlm = self._settings_store.resolve_vlm_credentials()
            if (
                resolved_vlm is not None
                and resolved_vlm.get("model")
                and resolved_vlm.get("api_base")
                and resolved_vlm.get("api_key")
            ):
                vlm_cfg = resolved_vlm
        except Exception:
            logger.warning("Failed to resolve VLM credentials for pdf2md", exc_info=True)
            vlm_cfg = None
        return config, vlm_cfg

    def _live_cfg(self) -> Settings:
        if self._settings_override is not None:
            return self._settings_override
        return self._settings_store.effective_runtime_settings()

    def _cfg_for_run(self, run_id: str | None) -> Settings:
        if run_id is not None:
            with self._thread_lock:
                snap = self._run_settings_snapshots.get(run_id)
            if snap is not None:
                return snap
        return self._live_cfg()

    def _capture_run_settings_snapshot(self, run_id: str) -> Settings:
        snap = self._live_cfg()
        with self._thread_lock:
            self._run_settings_snapshots[run_id] = snap
        if snap.agent_memory_enabled and snap.agent_memory_auto_extract:
            self._start_memory_job_worker()
        return snap

    @property
    def _cfg(self) -> Settings:
        return self._cfg_for_run(self._running_run_id)

    # ---- 公共生命周期 ----
    def _start_memory_job_worker(self) -> None:
        if self._memory_job_thread is not None:
            return
        self._memory_job_thread = Thread(
            target=self._memory_job_loop,
            name="cellwiki-memory-jobs",
            daemon=True,
        )
        self._memory_job_thread.start()

    def _memory_job_loop(self) -> None:
        """Recover and process persistent memory jobs in the background."""

        while not self._memory_job_stop.is_set():
            try:
                self._memory_extraction.run_due_jobs()
            except Exception:  # noqa: BLE001 - 后台记忆失败不影响 run 或服务
                logger.warning("memory job worker failed", exc_info=True)
            if self._memory_job_stop.wait(MEMORY_JOB_POLL_SECONDS):
                return

    def start(
        self,
        thread_id: str,
        message: str,
        context: WikiAgentContext,
        budget: RunBudget | None = None,
        *,
        attachment_ids: list[str] | None = None,
        request_id: str | None = None,
    ) -> AgentRun:
        """Start exactly one run; reject any second active run (strict serial gate)."""
        run, _replayed = self.start_idempotent(
            thread_id,
            message,
            context,
            budget,
            attachment_ids=attachment_ids,
            request_id=request_id,
        )
        return run

    def start_idempotent(
        self,
        thread_id: str,
        message: str,
        context: WikiAgentContext,
        budget: RunBudget | None = None,
        *,
        attachment_ids: list[str] | None = None,
        request_id: str | None = None,
        model_spec: ResolvedModelSpec | None = None,
        model_name: str | None = None,
    ) -> tuple[AgentRun, bool]:
        """幂等提交 + 执行配置快照，返回 ``(run, replayed)``。

        命中同一 ``request_id`` 时返回既有 run 且 ``replayed=True``，调用方仍回 202。
        串行门禁的权威判定在 ``create_run_if_idle`` 的同一事务里；事务外的快速检查
        只为了给出更具体的错误消息，因此仅在**没有** ``request_id`` 时跑——否则重试
        风暴里原 run 还活动着，幂等命中会被误判成 409。

        ``model_spec`` 是供应商目录解析出的本次 run 模型（API 层按
        request.model → 目录默认链路解析后传入）；None = legacy `.env` 链。
        ``model_name`` 覆盖快照模型名（目录链路即 ``spec.model_id``）。
        执行者稍后按 run 记录里的 provider/model 重建编译图，因此这里只需
        把快照写进 run 记录，不必传 spec 进执行器。
        """
        # 带 request_id 时不在事务外做任何预检。重试风暴里原 run 往往还是
        # 活动的，预检会把"命中既有 run"误判成 409；权威判定（先查 replay、再查
        # 活动 run、最后插入）全在 create_run_if_idle 的同一 BEGIN IMMEDIATE 里。
        #
        # 下面这次只是快速路径：省掉被拒路径上的 git 快照与 run 构造。真正的
        # 判定在 _admit_run 内，与 run 收尾共用 _finalize_lock。
        if request_id is None:
            self._raise_when_gate_busy()
        # 重试上次失败的维护（best-effort，失败不阻塞新 run）
        self._retry_failed_maintenance()
        run_id = _new_run_id()
        run_cfg = self._live_cfg()
        snapshot = self._git_snapshot()
        task_payload: dict[str, Any] = {}
        has_carryover, carryover_snapshot, carryover_run_id = (
            self._unapproved_carryover_baseline(thread_id, snapshot)
        )
        if has_carryover:
            task_payload["carryover_baseline_present"] = True
            task_payload["carryover_snapshot_commit"] = carryover_snapshot
            task_payload["carryover_from_run_id"] = carryover_run_id
        configured_model_call_budget = (
            run_cfg.agent_max_model_calls
            if run_cfg.agent_max_model_calls is not None
            else run_cfg.agent_max_tool_steps
        )
        budget = budget or RunBudget(
            max_model_calls=configured_model_call_budget,
            max_runtime_seconds=max(run_cfg.agent_run_max_seconds, MAX_RUN_SECONDS_FLOOR),
        )
        effective_model_name = (model_name if model_name is not None else run_cfg.openai_model) or ""
        run = AgentRun(
            run_id=run_id,
            thread_id=thread_id,
            project_id=context.project_id,
            # 直播看到的上下文必须落库：回放与诊断读的是这条记录，不是内存里的
            # context 对象。此前 API 把它们送进了 WikiAgentContext 却被这里丢掉。
            source_id=context.source_id,
            page_id=context.page_id,
            selected_text=context.selected_text,
            task_payload=task_payload,
            status=AgentRunStatus.QUEUED,
            input_message=message.strip()[:60_000],
            budget=budget,
            created_at=datetime.now(UTC),
            snapshot_commit=snapshot,
            attachment_ids=list(dict.fromkeys(attachment_ids or [])),
            # Diagnostics read run.model_name; without this write the field stays
            # empty even though model spans carry the name.
            model_name=effective_model_name,
            model_provider_id=model_spec.provider_id if model_spec else "",
            # 执行配置快照，使历史 run 不受 .env 漂移影响。
            # 公式不变；模型项取本次 run 的生效模型（目录选中或 legacy 全局）。
            prompt_hash=prompt_configuration_hash(budget, effective_model_name),
            transcript_version=2,
            request_id=request_id,
        )
        created, replayed = self._admit_run(run, request_id=request_id)
        if replayed:
            # 幂等命中：不提交第二个执行者，直接把既有 run 交回调用方。
            return created, True
        with self._thread_lock:
            self._cancellations[created.run_id] = _CancellationGate()
            self._run_settings_snapshots[created.run_id] = run_cfg
        if run_cfg.agent_memory_enabled and run_cfg.agent_memory_auto_extract:
            self._start_memory_job_worker()
        self._executor.submit(
            self._execute, created.run_id, thread_id, message, context, budget
        )
        return created, False

    def _raise_when_gate_busy(self) -> None:
        """串行门禁的快速预检；权威判定在 :meth:`_admit_run` 的临界区里。"""

        active = self._ensure_single_active_run()
        if active is not None:
            raise AgentRunInProgressError(
                f"another agent run is active: {active.run_id} ({active.status.value})"
            )
        pending = [
            diff
            for diff in self.store.list_pending_diffs(limit=50)
            if diff.status == PendingDiffStatus.PENDING
        ]
        if pending:
            raise AgentRunInProgressError(
                f"a pending diff requires review before a new run: {pending[0].diff_id}"
            )

    def _admit_run(
        self, run: AgentRun, *, request_id: str | None
    ) -> tuple[AgentRun, bool]:
        """准入门：与 run 收尾共享 ``_finalize_lock``。

        收尾在锁内完成"写终态 → 发布本 run 审批单元 → 代判判定"，所以这里
        要么看到收尾前的状态，要么看到收尾后的确定状态；不会读到"终态已写、
        单元尚未发布"的中间态——那个窗口会让新 run 绕过阻断式审批门禁。
        """

        with self._finalize_lock:
            if request_id is None:
                self._raise_when_gate_busy()
            try:
                return self.store.create_run_if_idle(run, request_id=request_id)
            except SerialGateViolationError as error:
                raise AgentRunInProgressError(str(error)) from None

    def retry(self, run_id: str, *, reason: str = "retry") -> AgentRun:
        """retry = 先删该 run 的状态键，再从有界 transcript 重放。

        仍是同一 ``run_id``（守 ``CONTEXT.md`` 不变量 7）；累计用量、已产生的 commit
        与审批单元关联保留。与 resume 分道：resume 不清状态、从 checkpoint 续跑。
        """
        run = self.store.get_run(run_id)
        if run is not None:
            delete_run_checkpoints(self.project_root, run.thread_id, run_id)
            self.store.delete_run_model_messages(run_id)
        return self._claim_and_submit(run_id, AgentRunStatus.RETRYING, reason)

    def _run_checkpoint_is_resumable(self, run: AgentRun) -> bool:
        """判定的是"载体里有没有该 run 的图状态"。

        三类都要正确落地：清过 ``data/`` 或换了机器的是"字段在、状态没了"；升级前
        产生的 run 是"字段空、载体也空"（那时用进程内 ``InMemorySaver``）；被硬杀的
        run 是"字段空、状态还在"——回写只发生在流关闭/分段边界，进程被杀时钩子没
        机会跑。修订前把最后一类判成不可续跑，崩溃恢复就成了死结：run 落
        ``unfinished``、UI 给「继续」、点下去必然 409，而发送键仍禁用。

        这里只需要**存在性**，不需要标识值：``_open_stream_continue`` 以 ``None`` 输入
        起图、只传 run 作用域状态键，最新 checkpoint 由 LangGraph 自己解析。回滚闸
        （``inmemory``）下没有可查的持久载体，图状态只活在本进程里，因此退回按字段判定。
        """
        if self._cfg.agent_checkpointer != "sqlite":
            return bool(run.checkpoint_id)
        return has_run_checkpoint(self.project_root, run.thread_id, run.run_id)

    def _run_uses_retired_ingest_tool(self, run_id: str) -> bool:
        """Detect persisted runs whose transcript depends on the retired tool."""
        for event in self.store.list_events(run_id):
            if event.type not in {
                AgentEventType.TOOL_STARTED,
                AgentEventType.TOOL_COMPLETED,
                AgentEventType.TOOL_FAILED,
            }:
                continue
            if str(event.data.get("tool_name") or "") == "ingest_sources":
                return True
            if event.message.startswith("ingest_sources"):
                return True
        return False

    def resume(self, run_id: str, *, reason: str = "resume") -> AgentRun:
        """resume = 同一 run 回到 RUNNING、继承剩余预算，从 checkpoint 续跑。"""
        run = self.store.get_run(run_id)
        if run is None:
            raise KeyError(f"unknown run: {run_id}")
        if self._run_uses_retired_ingest_tool(run_id):
            raise CheckpointMissingError(
                "this run used the retired ingest_sources tool; resend the ingest request"
            )
        adapter = self.adapter or self._built_adapter
        # adapter 为空意味着稍后会构建产品图，因此同样按图路径判定。
        graph_path = adapter is None or not hasattr(adapter, "execute")
        # 闸门问的是"载体里有没有该 run 的图状态"，不是
        # "字段有没有记下来"——硬杀会让字段停在 NULL 而载体完好。载体里也没有才显式
        # 失败（API 映射 409 并给出可操作提示），禁止在空图上静默重放。协议型 adapter
        # 没有图状态，续跑就是按原输入重放，不受这道闸门约束。
        if graph_path and not self._run_checkpoint_is_resumable(run):
            raise CheckpointMissingError(
                f"run {run_id} has no usable checkpoint; resend the message to start a new run"
            )
        claimed = self.store.claim_resume_unfinished(run_id)
        with self._thread_lock:
            self._cancellations[claimed.run_id] = _CancellationGate()
        self._executor.submit(
            self._execute,
            claimed.run_id,
            claimed.thread_id,
            claimed.input_message,
            self._context_for_run(claimed),
            claimed.budget,
            continue_from_checkpoint=graph_path,
        )
        return claimed

    def cancel(self, run_id: str) -> AgentRun:
        """Cancel at the next safe event boundary; unfinished/paused-question runs cancel directly."""
        run = self.store.get_run(run_id)
        if run.status == AgentRunStatus.UNFINISHED:
            leftover = self._uncommitted_agent_paths(run.run_id)
            message = "Unfinished run cancelled by the user."
            if leftover:
                preview = ", ".join(leftover[:5])
                suffix = f" (+{len(leftover) - 5} more)" if len(leftover) > 5 else ""
                message = (
                    f"{message} Note: {len(leftover)} uncommitted workspace file(s) "
                    f"remain on disk: {preview}{suffix}."
                )
                with suppress(TerminalRunError):
                    self.store.append_event(
                        run.run_id,
                        AgentEventType.PROGRESS,
                        message=message,
                        data={"uncommitted_paths": leftover},
                    )
            self._run_dirty_baselines.pop(run.run_id, None)
            cancelled = self.store.finalize_run(
                run.run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.CANCELLED,
                    message=message,
                ),
            )
            self._queue_thread_naming(run.thread_id)
            return cancelled
        if run.status == AgentRunStatus.QUEUED:
            self._run_dirty_baselines.pop(run.run_id, None)
            return self.store.finalize_run(
                run.run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.CANCELLED,
                    message="Queued run cancelled before execution started.",
                ),
            )
        if run.status == AgentRunStatus.WAITING_CONFIRMATION:
            # 用户主动取消挂起在问题上的 run：关闭未回答的问题并直接终结，
            # 串行闸门随即释放（与“超时跳过”不同，这里给明确的无条件取消语义）。
            leftover = self._uncommitted_agent_paths(run.run_id)
            message = "Question cancelled by the user."
            if leftover:
                preview = ", ".join(leftover[:5])
                suffix = f" (+{len(leftover) - 5} more)" if len(leftover) > 5 else ""
                message = (
                    f"{message} Note: {len(leftover)} uncommitted workspace file(s) "
                    f"remain on disk: {preview}{suffix}."
                )
                with suppress(TerminalRunError):
                    self.store.append_event(
                        run.run_id,
                        AgentEventType.PROGRESS,
                        message=message,
                        data={"uncommitted_paths": leftover},
                    )
            self._run_dirty_baselines.pop(run.run_id, None)
            self.store.answer_question(run_id, [], timed_out=True)
            cancelled = self.store.finalize_run(
                run.run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.CANCELLED,
                    message=message,
                ),
            )
            self._queue_thread_naming(run.thread_id)
            return cancelled
        if run.status == AgentRunStatus.WAITING_JOB:
            # Stopping a WAITING_JOB run pauses it cleanly into UNFINISHED without
            # disturbing the running background job.
            detached_job_id = run.waiting_job_id
            with self._finalize_lock:
                paused = self.store.transition(
                    run.run_id,
                    AgentRunStatus.UNFINISHED,
                    waiting_job_id=None,
                    message=(
                        "Stopped while waiting for background job. "
                        "The background job continues running; resume or cancel when ready."
                    ),
                    data={
                        "reason": "user_stop_waiting_job",
                        "detached_job_id": detached_job_id,
                    },
                    finished_at=datetime.now(UTC),
                )
                self._publish_segment_unit_locked(run.run_id, version_first=True)
            self._queue_thread_naming(run.thread_id)
            return paused
        if run.status in {AgentRunStatus.RUNNING, AgentRunStatus.RETRYING}:
            cancelled = self.store.transition(
                run_id,
                AgentRunStatus.CANCELLING,
                message="Cancellation requested; waiting for a safe boundary.",
            )
            with self._thread_lock:
                gate = self._cancellations.get(run_id)
                if gate is not None:
                    gate.set()
            # 协作式取消只在分段边界生效，而边界要等模型调用返回才到得了一次。装上
            # 门的同时把看门狗收紧到宽限期：落不定就强制断开模型连接，让退栈沿既有的
            # finally 路径走完（事故背景见 _StreamWatchdog）。
            self._watchdog.escalate(run_id, self._cfg.agent_cancel_grace_seconds)
            return cancelled
        raise InvalidRunTransitionError(
            f"cannot cancel run {run_id}: status {run.status.value}"
        )

    def delete_thread(self, thread_id: str) -> int:
        """Delete runs, events, spans and pending diffs for one thread."""
        return self.store.delete_thread(thread_id)

    @staticmethod
    def _context_for_run(run: AgentRun) -> WikiAgentContext:
        """Rebuild one run's context from its durable record.

        续跑段（resume / retry / 答题续跑）此前用空的 WikiAgentContext 起图，
        于是首段看到的页面与选中文本在续跑段消失。上下文既然已随 run 落库，
        回放就必须读同一份。
        """
        return WikiAgentContext(
            project_id=run.project_id,
            source_id=run.source_id,
            page_id=run.page_id,
            selected_text=run.selected_text,
            thread_id=run.thread_id,
            attachment_ids=list(run.attachment_ids),
        )

    # ---- pending diff 审批 ----
    def pending_diff_patch(self, diff_id: str) -> str:
        """Return the unified patch text for one pending diff (review UI).

        Uses a dedicated git executor with a larger output cap: the review
        UI needs the complete patch, while agent-facing git calls keep the
        default 200 KB bound.
        """
        diff = self.store.get_pending_diff(diff_id)
        if diff is None:
            raise KeyError(diff_id)
        if self._git_executor() is None:
            return ""
        # 审批单元的内容由发布时记录的 head_commit 决定；实时 diff 到 HEAD
        # 会把之后的系统维护提交（如 audit_report.md 快照）卷进用户判定范围。
        right = diff.head_commit or "HEAD"
        refs = {right}
        if diff.snapshot_commit is not None:
            refs.add(diff.snapshot_commit)
        reviewer = GitExecutor(self.project_root, max_output_bytes=10_000_000)
        return reviewer.diff_between(
            diff.snapshot_commit,
            right=right,
            enabled_refs=frozenset(refs),
            exclude_paths=tuple(sorted(_SYSTEM_MAINTAINED_FILES)),
        ).patch

    @contextmanager
    def annotation_read_guard(self):
        from cellwiki.services.annotation_support import AnnotationUnavailable

        if not self._maintenance_lock.acquire(blocking=False):
            raise AnnotationUnavailable("KNOWLEDGE_BUSY")
        try:
            yield
        finally:
            self._maintenance_lock.release()

    def accept_pending_diff(
        self,
        diff_id: str,
        *,
        resolved_by: str = "user",
        data: dict[str, Any] | None = None,
    ) -> PendingDiff:
        """Accept one approval unit: its commits stay, the verdict is recorded,
        then system maintenance runs.

        判定不可回退：只有 PENDING 单元可以接受。审批单元边界即 diff 行本身，
        预算暂停—"继续"后的新提交落在序号更大的新单元里，
        因此不存在"重发布把已批准 commit 装回待判范围"的窗口。

        ``resolved_by`` 记录判定来源：人工点击为 ``"user"``，自动接受策略代发
        为 ``"auto"``（策略快照随 ``data`` 落盘）。审计上必须可辨——代判不等于
        人看过。
        """
        with self._maintenance_lock:
            current = self.store.get_pending_diff(diff_id)
            if current.status != PendingDiffStatus.PENDING:
                raise InvalidRunTransitionError(
                    f"diff {diff_id} is already {current.status.value}"
                )
            diff = self.store.update_pending_diff(
                diff_id,
                status=PendingDiffStatus.ACCEPTED,
                resolution="accepted",
                data={"resolved_by": resolved_by, **(data or {})},
            )
            self._run_maintenance_locked("accept", diff)
        return diff

    def reject_pending_diff(self, diff_id: str) -> PendingDiff:
        """Reject one approval unit: revert **this unit's** commits, newest-first.

        revert 生成的提交 sha 记入 ``data.revert_commits``：它们物理上会位于后续
        单元的基线之后，排除集合让后续单元既不装入也不二次回滚它们。
        """
        diff = self.store.get_pending_diff(diff_id)
        if diff.status != PendingDiffStatus.PENDING:
            raise InvalidRunTransitionError(
                f"diff {diff_id} is already {diff.status.value}"
            )
        with self._maintenance_lock:
            git = self._git_executor()
            revert_shas: list[str] = []
            if git is not None and diff.commits:
                revert_shas = git.revert_commits(diff.commits)
            diff = self.store.update_pending_diff(
                diff_id,
                status=PendingDiffStatus.REJECTED,
                resolution="rejected",
                data={"revert_commits": revert_shas, "resolved_by": "user"},
            )
            self._run_maintenance_locked("reject", diff)
        return diff

    def reopen_pending_diff(self, diff_id: str) -> PendingDiff:
        """No-op reopen for a still-pending unit; resolved units are immutable.

        接口保留兼容旧调用方，但"一行一次判定"之后不存在把已判定单元改回
        pending 的语义（撤销走 reject + 新 run 重做，而不是重开旧判定）。
        """
        current = self.store.get_pending_diff(diff_id)
        if current.status != PendingDiffStatus.PENDING:
            raise InvalidRunTransitionError(
                f"diff {diff_id} is already {current.status.value} and cannot be reopened"
            )
        return current

    def _maybe_auto_accept_pending_diff(self, run_id: str) -> PendingDiff | None:
        """代判策略：run 以 succeeded/unfinished 收尾后，其未判定单元由系统接受。

        判定条件缺一不可：策略开启、run 终态 ∈ {succeeded, unfinished}、该 run
        仍有未判定单元。策略关闭时零副作用（早退，不读库、不写事件）。策略在
        进程内恒定（设置改动随重启生效），单元上的来源快照因此无歧义。

        调用点在"发布 + 强制 lint 快照"之后，且按 run 终态判定而不是按"是否刚
        发布"判定：挂起发布不判定（单元就地刷新），调过的 run 续跑后也只需在
        终态判一次。失败不吞——单元保持 pending、另发可操作 error 事件，新 run
        门禁照常生效；自动接受是便利，不是必须成功的链路。
        """
        if not self._cfg_for_run(run_id).auto_accept_pending_diffs:
            return None
        try:
            run = self.store.get_run(run_id)
        except KeyError:
            return None
        if run.status not in AUTO_ACCEPT_STATUSES:
            return None
        try:
            pending = [
                diff
                for diff in self.store.list_pending_diffs(run_id=run_id, limit=50)
                if diff.status == PendingDiffStatus.PENDING
            ]
            if not pending:
                return None
            return self.accept_pending_diff(
                pending[0].diff_id,
                resolved_by="auto",
                data={
                    "auto_accept": {
                        "at": datetime.now(UTC).isoformat(),
                        "policy": AUTO_ACCEPT_POLICY,
                    }
                },
            )
        except Exception as error:  # noqa: BLE001 - 代判失败必须可见，人工作为兜底
            with suppress(Exception):
                self.store.append_event(
                    run_id,
                    AgentEventType.ERROR,
                    message=(
                        "Auto-accept failed; the pending diff still requires "
                        f"manual review: {error}"
                    ),
                    data={
                        "kind": "auto_accept_failed",
                        "error": str(error)[:500],
                        "remediation": (
                            "Accept or reject the unit in the pending diff panel; "
                            "the next run stays blocked until it is decided."
                        ),
                    },
                    allow_terminal=True,
                )
            return None

    # ---- 命名（展示性元数据）----
    def name_pending_diff(self, diff_id: str) -> PendingDiff:
        """Synchronously regenerate one unit's title + summary (panel action)."""
        self._naming.name_pending_diff(diff_id, source="manual_regen")
        return self.store.get_pending_diff(diff_id)

    def _queue_unit_naming(self, diff: PendingDiff) -> None:
        """Enqueue naming only when the unit's content changed (commits fingerprint)."""
        fingerprint = tuple(diff.commits[:5])
        if self._named_units.get(diff.diff_id) == fingerprint:
            return
        self._named_units[diff.diff_id] = fingerprint
        self._naming_executor.submit(self._name_unit_safely, diff.diff_id)

    def _name_unit_safely(self, diff_id: str) -> None:
        try:
            self._naming.name_pending_diff(diff_id)
        except Exception:  # noqa: BLE001 - 后台任务绝不让异常逃逸
            logger.exception("unit naming task crashed for %s", diff_id)

    def _queue_thread_naming(self, thread_id: str) -> None:
        """每段收尾都问一次；服务内部按 title_source 幂等，只会真命名一次。"""
        self._naming_executor.submit(self._name_thread_safely, thread_id)

    def _name_thread_safely(self, thread_id: str) -> None:
        try:
            self._naming.name_thread_once(thread_id)
        except Exception:  # noqa: BLE001 - 后台任务绝不让异常逃逸
            logger.exception("thread naming task crashed for %s", thread_id)

    # ---- 内部执行 ----
    def _persist_run_checkpoint(self, run_id: str, thread_id: str) -> None:
        """每段结束后把最新 checkpoint 标识写回 run。

        必须等图流真正关闭之后再读：中断段的 checkpoint 是底层流收敛时才落盘的，
        在记账钩子里读会拿到空值，于是可续跑的 run 反而被判成无状态。
        best-effort——写回失败绝不能顶替真正的 run 错误。协议型 adapter 没有图状态。
        """
        adapter = self.adapter or self._built_adapter
        if adapter is None or hasattr(adapter, "execute"):
            return
        try:
            self.store.set_run_checkpoint(
                run_id, latest_checkpoint_id(adapter, thread_id, run_id)
            )
        except Exception:  # noqa: BLE001 - checkpoint 回写失败不得顶替 run 错误
            with suppress(Exception):
                self.store.append_event(
                    run_id,
                    AgentEventType.ERROR,
                    message="Checkpoint write-back failed for this segment.",
                )

    def _equip_run_scope(
        self,
        run: AgentRun,
        *,
        resuming_job_id: str | None = None,
    ) -> None:
        """一次配齐这一段运行的附件作用域（首段与续跑段共用）。

        续跑段此前只装 resolver、不装 scope：``workspace_root`` / ``thread_dir``
        与读预算都是空的，于是附件读不出来、预算也不生效。
        """
        scope_snapshot = run.snapshot_commit
        if (
            isinstance(run.task_payload, dict)
            and run.task_payload.get("carryover_baseline_present") is True
        ):
            carried = run.task_payload.get("carryover_snapshot_commit")
            scope_snapshot = str(carried) if carried is not None else None
        set_run_scope(
            run.run_id,
            scope_snapshot,
            thread_id=run.thread_id,
            resuming_job_id=resuming_job_id,
        )
        thread_id = run.thread_id
        files = AttachmentFileStore(self.project_root)
        set_attachment_scope(
            lambda attachment_id: self.resolve_attachment_path(thread_id, attachment_id),
            self.project_root,
            files._thread_dir(thread_id),
            self._cfg.agent_attachment_read_budget_chars,
        )
        set_promotion_handler(
            lambda scope_thread_id, attachment_id, source_id: (
                self.store.mark_attachment_promoted(
                    scope_thread_id, attachment_id, source_id
                )
            )
        )

    def _finish_run_segment(self, run_id: str, thread_id: str) -> None:
        """一段运行结束的**唯一**清理点。

        首段与续跑段共用同一份收尾，因此"只清一次"是可验证的：作用域若跨 run
        泄漏，表现就是下一个 run 读到上一个会话的附件。
        """
        # 先解除看门狗：它不该在 checkpoint 回写或发布收尾期间到期。
        self._watchdog.disarm()
        self._persist_run_checkpoint(run_id, thread_id)
        clear_attachment_resolver()
        clear_attachment_scope()
        clear_run_scope()
        with self._thread_lock:
            pending_resume = run_id in self._pending_resume_runs
            if self._running_run_id == run_id and not pending_resume:
                self._running_run_id = None
            if not pending_resume:
                self._cancellations.pop(run_id, None)
            forced_close = self._forced_closes.pop(run_id, None)
        if forced_close is not None:
            # 看门狗断连后这段流可能是"正常结束"而不是抛错（取消门在安全事件边界
            # 命中时走的就是这条：_consume_stream 直接 break，_execute_bound 的
            # 兜底 except 轮不到）。这里不轮换，图里就永远挂着已被 close() 的
            # client，之后每个 run 都复用坏图、以 APIConnectionError 失败，直到
            # daemon 重启（2026-10-19 实测：取消一次后所有 run 全部 Connection
            # error，重启 daemon 即恢复）。轮换是幂等的：抛错路径已轮换过时这条
            # 记录早被 _take_forced_close 取走。
            logger.warning(
                "rotating the built agent after a forced close for run %s (%s)",
                run_id,
                forced_close,
            )
            self._rotate_agent_after_forced_close()
        latest_run: AgentRun | None = None
        with suppress(Exception):
            latest_run = self.store.get_run(run_id)
        is_suspended = latest_run is not None and latest_run.status in {
            AgentRunStatus.WAITING_CONFIRMATION,
            AgentRunStatus.WAITING_JOB,
        }
        # 挂起态（WAITING_CONFIRMATION / WAITING_JOB）不是 run 结束：不提前触发
        # 自动版本化、schema lint 或待审 diff 发布，避免把单次任务拆成半成品审批单元。
        # 挂起恢复后在最终收尾点（或用户停止/跳过进入 UNFINISHED 时）统一收口。
        if not is_suspended:
            # 段尾兜底发布与代判同属收尾：持同一把收尾锁，避免准入判定在这个
            # 窗口里读到"终态已写、本 run 单元尚未发布"的中间态。
            with self._finalize_lock:
                self._publish_segment_unit_locked(run_id)
        with self._thread_lock:
            if not is_suspended and run_id not in self._pending_resume_runs:
                self._run_settings_snapshots.pop(run_id, None)
        # 会话命名：同一服务，服务内部按 title_source 幂等（只对一个会话命名一次）。
        self._queue_thread_naming(thread_id)

    def _publish_segment_unit_locked(
        self, run_id: str, *, version_first: bool = False
    ) -> None:
        """在 ``_finalize_lock`` 内补发本段已产生的 pending diff、审计快照与自动代判。"""
        try:
            # 先基于已提交（或按需刚版本化）的 agent 变更完成强制 lint 审计快照，
            # 再把 PendingDiff 写入 SQLite：这样任何等待 diff 出现的调用方（或外部
            # git 操作）都不会与审计提交竞争 .git/index.lock。
            collected = self._collect_run_agent_diff(run_id, version_first=version_first)
            if collected is not None:
                self._forced_lint_audit(
                    run_id,
                    diff_id=collected[1],
                    changed_paths=list(collected[-1].files),
                )
            # 上一步已按需完成版本化；这里保持只读发布。
            self._maybe_publish_pending_diff(run_id, version_first=False)
        except (GitCommandError, OSError, RunVersioningError) as error:
            # 发布是幂等收尾；git 异常不得掩盖这一段真正的运行结果。收口失败在
            # SUCCEEDED 落点前已被拦截，这里的兜底只保证不掩盖真实运行结果。
            if isinstance(error, RunVersioningError):
                self._emit_versioning_failure_event(run_id, error)
        # 中断收尾（预算/超时耗尽）的单元只在这里存在：它的发布就是上面那次
        # 段尾兜底发布，终态收尾点在当时还没有单元可判。成功收尾与主动停止的
        # 单元已在持串行门时判过，这里是幂等空读；failed/cancelled 由助手内部
        # 排除，仍留给人看。
        self._maybe_auto_accept_pending_diff(run_id)

    def _finalize_segment_exception(self, run_id: str, error: Exception) -> None:
        """在 ``_finalize_lock`` 内原子写入异常/中断终态并发布本段单元。"""
        with self._finalize_lock:
            if isinstance(error, _RunTimeoutError):
                self._finalize_unfinished(run_id, AgentErrorType.TIMEOUT, str(error))
            elif isinstance(error, (AgentBudgetExceeded, AgentRetryLimitExceeded)):
                self._finalize_unfinished(run_id, AgentErrorType.BUDGET, str(error))
            else:
                forced = self._take_forced_close(run_id)
                if forced is not None:
                    self._finish_forced_close(run_id, forced)
                elif self.store.get_run(run_id).status == AgentRunStatus.CANCELLING:
                    self._finalize_user_stop(run_id)
                else:
                    self._finish_failed(run_id, error)
            self._publish_segment_unit_locked(run_id)

    def _on_stream_watchdog_expire(self, run_id: str, escalated: bool) -> None:
        """看门狗到期：关掉模型的 HTTP client，让挂起的流式读抛错。

        ``escalated`` 为真表示用户点过停止而协作式取消落不定；为假表示流在没有取消
        请求的情况下静默超时。两者都要断开，但收尾状态不同，所以先把意图记下来，
        由 ``_execute_bound`` 的兜底 except 在退栈时读取。

        注入 adapter（测试替身、e2e 夹具）时 ``_agent_model`` 为空：没有真实连接可断，
        直接返回，不记意图——否则替身流会被误判成"已强制断开"。
        """
        client = getattr(self._agent_model, "root_client", None)
        if client is None:
            return
        reason = "cancel" if escalated else "idle"
        with self._thread_lock:
            self._forced_closes[run_id] = reason
        logger.warning(
            "force-closing the model connection for run %s (%s)", run_id, reason
        )
        try:
            client.close()
        except Exception:  # noqa: BLE001 - 断开是尽力而为，不得盖掉运行本身的错误
            pass

    def _take_forced_close(self, run_id: str) -> str | None:
        with self._thread_lock:
            return self._forced_closes.pop(run_id, None)

    def _rotate_agent_after_forced_close(self) -> None:
        """强制断开之后必须换掉懒建的 adapter。

        模型的 HTTP client 已经关了，而编译图还持有它，以及那条进程级的 ``SqliteSaver``
        连接（``build_checkpointer`` 开了从不关）。丢掉两者，下一个 run 重新装配——这
        也是在"不重新加锁"的前提下维持单写方不变量的方式：万一还有线程挂在
        旧连接上，它写的是已经被丢弃的那一份。注入的 ``self.adapter`` 不动。
        """
        self._built_adapter = None
        self._built_adapter_key = None
        self._agent_model = None

    def _finish_forced_close(self, run_id: str, reason: str) -> None:
        """看门狗强制断开模型连接之后的收尾：按**可达的**状态落定。

        不能交给 ``_finish_failed``：它的僵尸守卫只放行 RUNNING/RETRYING，而取消升级
        时 run 已经是 CANCELLING——恰恰是最需要收尾的那个状态。漏掉它，run 就会永远
        停在 ``cancelling`` 上并一直占着串行门禁——那正是看门狗要防的死结。

        落点由迁移表决定，不由意图决定。``cancel()`` 先把 run 转成 CANCELLING 再升级
        看门狗，所以 CANCELLING 就是"用户按过停止"：交给 ``_finalize_user_stop``，
        载体里有图状态就落 ``unfinished`` 留着「继续」，没有才落 ``cancelled``。
        RUNNING/RETRYING **落不了** CANCELLED——那不是合法迁移，硬走会把
        ``InvalidRunTransitionError`` 抛出兜底 except，run 反而永远停在 RUNNING 上。
        它们落 ``unfinished`` 而不是 ``failed``：图状态已按最后完成的超步落盘，
        ``_finish_run_segment`` 还会把标识回写，所以仍然可以续跑。

        轮换放在 ``finally`` 里：``_stopped_run_is_resumable`` 要读 ``_built_adapter``
        来分辨图路径与协议路径，轮换会把它置空，所以收尾必须先跑；但轮换又必须保证
        发生——被 ``close()`` 过的客户端不能留给下一个 run。
        """
        current = self.store.get_run(run_id)
        try:
            if current.status == AgentRunStatus.CANCELLING:
                self._finalize_user_stop(run_id)
                return
            if current.status not in {AgentRunStatus.RUNNING, AgentRunStatus.RETRYING}:
                return
            # reason == "cancel" 而 run 还在 RUNNING，只有一种来源：close() 在关停时对一
            # 个还没被点停止的 run 升级看门狗（``shutdown(wait=True)`` 否则永远等不到）。
            stalled = (
                "the model connection was force-closed while the runtime was shutting down"
                if reason == "cancel"
                else "the model connection stalled and was force-closed"
            )
            self._finalize_unfinished(run_id, AgentErrorType.TIMEOUT, stalled)
        finally:
            self._rotate_agent_after_forced_close()

    def _build_agent(
        self,
        model_spec: ResolvedModelSpec | None = None,
        cfg: Settings | None = None,
    ) -> Any:
        """懒建产品图，并记住模型句柄供看门狗断开连接。"""
        active_cfg = cfg if cfg is not None else self._cfg
        if model_spec is not None:
            model = build_coordinator_model(model_spec, configuration=active_cfg)
            cache_policy = prompt_cache_policy_for_spec(
                model_spec, configuration=active_cfg
            )
            model_label = model_spec.model_id
        else:
            model = build_model(active_cfg)
            cache_policy = prompt_cache_policy_for_settings(active_cfg)
            model_label = active_cfg.openai_model
        if cache_policy.input_window_source == "fallback":
            logger.warning(
                "model %s does not declare max_input_tokens; using conservative "
                "fallback %s for prompt compaction",
                model_label,
                cache_policy.model_input_tokens,
            )
        self._agent_model = model
        self._built_cache_policy = cache_policy
        return build_wiki_agent(
            self.project_root,
            model=model,
            cache_policy=cache_policy,
            compaction_baseline_provider=self.store.last_prompt_tokens,
            runtime_settings=active_cfg,
            job_manager=self.job_manager,
            settings_store=self._settings_store,
        )

    def _cache_policy_for_run(self, run: AgentRun) -> Any:
        if self._built_cache_policy is not None and self._running_run_id == run.run_id:
            return self._built_cache_policy
        active_cfg = self._cfg_for_run(run.run_id)
        spec = self._model_spec_for_run(run)
        return (
            prompt_cache_policy_for_spec(spec, configuration=active_cfg)
            if spec is not None
            else prompt_cache_policy_for_settings(active_cfg)
        )

    def _workspace_schema_metadata(self) -> tuple[int, str]:
        try:
            schema = load_workspace_schema(self.project_root)
            return schema.schema_version, workspace_schema_hash(self.project_root)
        except (SchemaContractError, OSError):
            return 3, "unavailable"

    def _cache_prefix_hash(
        self, schema_contract_hash: str, schema_version: int = 3
    ) -> str:
        include_memory = self._cfg.agent_memory_enabled
        include_research = bool(self._cfg.enable_external_research)
        digest = hashlib.sha256()
        digest.update(
            stable_system_prompt_text(
                schema_version,
                schema_contract_hash,
                include_memory=include_memory,
                include_research=include_research,
            ).encode("utf-8")
        )
        digest.update(
            coordinator_tool_schema_hash(
                self.project_root,
                include_memory=include_memory,
                include_research=include_research,
            ).encode("utf-8")
        )
        return digest.hexdigest()[:16]

    def _last_call_output_tokens(self, thread_id: str) -> int:
        """最近一次模型调用的输出大小，从最新 run 的最后一个模型 span 上取。

        记录用的列是随本次改动新增的，升级前的会话还没有值；span 一直都在，于是
        拿它当兜底，老会话第一次打开就能显示"上轮回答"那一段。
        """

        runs = self.store.list_runs(thread_id=thread_id, limit=1)
        if not runs:
            return 0
        for span in reversed(self.store.list_spans(runs[0].run_id)):
            if span.kind == "model" and span.output_tokens:
                return int(span.output_tokens)
        return 0

    def context_composition(self, thread_id: str) -> dict[str, Any]:
        """把"现在上下文里有什么"拆成几节，锚到上一次模型调用的实测用量。

        总量 = 上次调用的**输入 + 输出**：那条回答下一轮会被连同 prompt 一起重发，
        只报输入会让占用少一块。分节比例来自字符估算（与压缩基线同口径
        ``CHARS_PER_TOKEN``），再用同一个校准系数（``calibration_ratio``，压缩判定也
        在用）折到实测输入上——中文密度让固定估算系统性偏低（真机实测：估算 275K /
        实测 371K），不折的话差额会以"其他"的名义吃掉三分之一。折完
        ``used_tokens - estimated_tokens - last_output_tokens`` 只剩真正未归属的部分
        （聊天模板开销、钳制到边界的偏差）。分节只报数字，不吐提示词原文。
        """
        live_cfg = self._live_cfg()
        include_memory = live_cfg.agent_memory_enabled
        include_research = bool(live_cfg.enable_external_research)
        schema_version, schema_contract_hash = self._workspace_schema_metadata()
        records = self.store.list_model_messages(thread_id)
        estimates = {
            "messages": estimate_records_tokens(
                [record for record in records if record.get("kind") != "run_context"]
            ),
            "injection": estimate_records_tokens(
                [record for record in records if record.get("kind") == "run_context"]
            ),
            "tools": len(
                tool_schema_text(
                    build_coordinator_tools(
                        self.project_root,
                        include_memory=include_memory,
                        include_research=include_research,
                    ),
                    memory_enabled=include_memory,
                    research_enabled=include_research,
                )
            )
            // CHARS_PER_TOKEN,
            "system_prompt": len(
                stable_system_prompt_text(
                    schema_version,
                    schema_contract_hash,
                    include_memory=include_memory,
                    include_research=include_research,
                )
            )
            // CHARS_PER_TOKEN,
        }
        last_input_tokens = self.store.last_prompt_tokens(thread_id) or 0
        last_output_tokens = self.store.last_completion_tokens(thread_id) or (
            self._last_call_output_tokens(thread_id)
        )
        ratio = calibration_ratio(last_input_tokens, sum(estimates.values()))
        sections = {
            key: int(round(value * ratio)) for key, value in estimates.items()
        }
        summary = self.store.thread_usage_summary(thread_id)
        runs = self.store.list_runs(thread_id=thread_id, limit=1)
        if runs:
            policy = self._cache_policy_for_run(runs[0])
        else:
            default_spec = None
            try:
                default_spec = self._model_catalog.resolve(None)
            except Exception:
                default_spec = None
            policy = (
                prompt_cache_policy_for_spec(default_spec, configuration=live_cfg)
                if default_spec is not None
                else prompt_cache_policy_for_settings(live_cfg)
            )
        return {
            "thread_id": thread_id,
            "used_tokens": last_input_tokens + last_output_tokens,
            "last_input_tokens": last_input_tokens,
            "last_output_tokens": last_output_tokens,
            "estimated_tokens": sum(sections.values()),
            "sections": sections,
            "avg_cache_hit_rate": summary["avg_cache_hit_rate"],
            "model_input_tokens": policy.model_input_tokens,
            "input_window_source": policy.input_window_source,
            "effective_context_limit": policy.effective_context_limit,
            "compaction_threshold": policy.compact_threshold,
            "retained_tokens": policy.retained_tokens,
        }

    def _append_context_compaction_started(
        self,
        run_id: str,
        *,
        mode: str,
        estimated_tokens: int,
        threshold: int,
        measured_tokens: int | None = None,
        calibration: float | None = None,
    ) -> None:
        data = {
            "mode": mode,
            "estimated_tokens": estimated_tokens,
            "threshold": threshold,
        }
        if measured_tokens is not None:
            data["measured_tokens"] = measured_tokens
        if calibration is not None:
            data["calibration_ratio"] = calibration
        if mode == "provider_native":
            self._provider_compaction_pending[run_id] = dict(data)
        self.store.append_event(
            run_id,
            AgentEventType.CONTEXT_COMPACTION_STARTED,
            message="Compacting context.",
            data=data,
        )

    def _append_context_compaction_completed(
        self,
        run_id: str,
        *,
        mode: str,
        changed: bool,
        estimated_tokens: int,
        threshold: int,
        retained_messages: int = 0,
        new_epoch: int | None = None,
        measured_tokens: int | None = None,
        calibration: float | None = None,
    ) -> None:
        self._provider_compaction_pending.pop(run_id, None)
        data = {
            "mode": mode,
            "changed": changed,
            "estimated_tokens": estimated_tokens,
            "threshold": threshold,
            "retained_messages": retained_messages,
            "new_epoch": new_epoch,
        }
        if measured_tokens is not None:
            data["measured_tokens"] = measured_tokens
        if calibration is not None:
            data["calibration_ratio"] = calibration
        self.store.append_event(
            run_id,
            AgentEventType.CONTEXT_COMPACTION_COMPLETED,
            message=(
                "Context compacted."
                if changed
                else "Context compaction not triggered."
            ),
            data=data,
        )

    def _prepare_v2_transcript(
        self,
        run: AgentRun,
        message: str,
        context: WikiAgentContext,
        adapter: Any,
    ) -> tuple[list[dict[str, Any]], PromptRunContext]:
        del adapter  # the adapter only matters for the legacy graph path
        self.store.bootstrap_model_transcript(
            run.thread_id, exclude_run_id=run.run_id
        )
        policy = self._cache_policy_for_run(run)
        self._cold_prune_transcript(run)
        records = self.store.list_model_messages(run.thread_id)
        # 压缩判定已改由图内中间件在每次模型调用前完成（2026-09-22 对齐工作）：
        # runtime 只保留 bootstrap、消息追加与渲染。provider-native 仍在这里发
        # 一次预测性 started——服务端不提供“开始压缩”回调。
        if policy.provider_native_compaction and records:
            estimated_tokens = estimate_transcript_tokens(records)
            measured_tokens = self.store.last_prompt_tokens(run.thread_id)
            calibration = calibration_ratio(measured_tokens, estimated_tokens)
            if (measured_tokens or estimated_tokens) > policy.compact_threshold:
                self._append_context_compaction_started(
                    run.run_id,
                    mode="provider_native",
                    estimated_tokens=estimated_tokens,
                    threshold=policy.compact_threshold,
                    measured_tokens=measured_tokens,
                    calibration=calibration,
                )
        self.store.append_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            role="user",
            content=message,
            data={"source": "agent_runtime"},
        )
        self.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="user",
            role="user",
            content={"text": message},
            message_key="user",
        )
        turn_context = build_turn_context(
            current_message=message,
            git_status=self._git_status_text(),
            open_page=self._open_page_snapshot(context.page_id),
            attachments=self._attachment_manifest(run),
            selected_text=context.selected_text,
            gate_issues=self._previous_gate_issues(run),
            memory_summary=self._memory_summary_for_thread(run),
        )
        self.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="run_context",
            role="user",
            content={"text": turn_context},
            message_key="run_context",
        )
        schema_version, schema_hash = self._workspace_schema_metadata()
        cache_prefix_hash = self._cache_prefix_hash(schema_hash, schema_version)
        epoch = self.store.current_transcript_epoch(run.thread_id)
        self.store.update_run_cache_metadata(
            run.run_id,
            cache_prefix_hash=cache_prefix_hash,
            transcript_epoch=epoch,
            cache_mode=policy.mode,
        )
        prompt_context = PromptRunContext(
            schema_version=schema_version,
            schema_contract_hash=schema_hash,
            transcript_epoch=epoch,
            cache_prefix_hash=cache_prefix_hash,
            cache_mode=policy.mode,
            thread_id=run.thread_id,
        )
        return render_model_messages(self.store.list_model_messages(run.thread_id)), prompt_context

    def _memory_summary_for_thread(self, run: AgentRun) -> str:
        """Injected memory summary, pinned to the first run of a thread.

        摘要只在"新线程第一次 run"注入并随该线程的 ``run_context`` 一起持久化；
        同线程后续 run 复用已写入的快照——这样记忆库可以频繁更新而不改变活跃
        线程的 provider prefix，缓存代价是每线程一次冷启动首调用。
        """

        if not self._cfg.agent_memory_enabled or not self._cfg.agent_memory_use:
            return ""
        if self.store.thread_has_run_context(run.thread_id, exclude_run_id=run.run_id):
            return ""
        return self._memory_store.read_summary()

    def _model_spec_for_run(self, run: AgentRun) -> ResolvedModelSpec | None:
        """按 run 记录解析模型；legacy 链（无 provider id）返回 None。

        目录链路在此重解析（key 不落 run 记录）：供应商在 run 与构建之间被
        删除/禁用/清 key 会在这里显式失败，而不是拿旧 key 静默续跑。
        """
        if not run.model_provider_id:
            return None
        return self._model_catalog.resolve(
            ModelSelection(provider_id=run.model_provider_id, model_id=run.model_name)
        )

    def _memory_model_spec_for_run(self, run_id: str) -> ResolvedModelSpec | None:
        """Resolve the model that produced one run, for the memory pipeline.

        记忆的提取与合并复用该 run 的模型；
        供应商被删除/禁用等结构性错误由调用方回落默认模型，不影响 run。
        """

        try:
            run = self.store.get_run(run_id)
        except KeyError:
            return None
        return self._model_spec_for_run(run)

    def _adapter_cache_key(
        self,
        model_spec: ResolvedModelSpec | None,
        cfg: Settings | None = None,
    ) -> tuple[str, ...]:
        """模型图缓存键：覆盖解析结果与运行时快照里全部影响模型/压缩/工具面的字段。"""
        active_cfg = cfg if cfg is not None else self._cfg
        runtime_tail = (
            str(active_cfg.agent_context_max_tokens),
            str(active_cfg.agent_context_retained_tokens),
            str(active_cfg.openai_request_timeout_seconds),
            str(bool(active_cfg.agent_streaming)),
            str(bool(active_cfg.agent_memory_enabled)),
            str(bool(active_cfg.enable_external_research)),
            str(active_cfg.agent_checkpointer),
        )
        if model_spec is None:
            return ("", active_cfg.openai_model or "", *runtime_tail)
        return (
            model_spec.provider_id,
            model_spec.model_id,
            normalize_wire_protocol(model_spec.protocol),
            model_spec.base_url,
            json.dumps(model_spec.request_overrides, sort_keys=True, default=str),
            hashlib.sha256(model_spec.api_key.encode("utf-8")).hexdigest()[:16],
            str(model_spec.max_input_tokens),
            *runtime_tail,
        )

    def _close_cached_model(self) -> None:
        """换模型重建前关掉旧模型的 HTTP client，防止连接池泄漏。"""
        client = getattr(self._agent_model, "root_client", None)
        if client is None:
            return
        try:
            client.close()
        except Exception:  # noqa: BLE001 - 与强制断连同款尽力而为
            pass

    def _ensure_adapter_for_run(self, run: AgentRun) -> Any:
        """取（或按本次 run 的模型键与运行时快照重建）编译图；串行门禁保证无并发重建。"""
        if self.adapter is not None:
            return self.adapter
        active_cfg = self._cfg_for_run(getattr(run, "run_id", None))
        model_spec = self._model_spec_for_run(run)
        cache_key = self._adapter_cache_key(model_spec, active_cfg)
        if self._built_adapter is not None and self._built_adapter_key == cache_key:
            return self._built_adapter
        self._close_cached_model()
        build_fn = self._build_agent
        if getattr(build_fn, "__func__", None) is AgentRuntimeManager._build_agent:
            adapter = build_fn(model_spec, cfg=active_cfg)
        else:
            adapter = build_fn(model_spec)
        self._built_adapter = adapter
        self._built_adapter_key = cache_key
        return adapter

    def _execute(
        self,
        run_id: str,
        thread_id: str,
        message: str,
        context: WikiAgentContext,
        budget: RunBudget,
        *,
        continue_from_checkpoint: bool = False,
    ) -> None:
        try:
            with log_context(run_id=run_id, thread_id=thread_id):
                self._execute_bound(
                    run_id,
                    thread_id,
                    message,
                    context,
                    budget,
                    continue_from_checkpoint=continue_from_checkpoint,
                )
        except Exception as error:  # noqa: BLE001 - 兜底任何在 _execute_bound 内 try 外逃逸的异常
            try:
                current = self.store.get_run(run_id)
                if current.status in {
                    AgentRunStatus.QUEUED,
                    AgentRunStatus.RUNNING,
                    AgentRunStatus.RETRYING,
                    AgentRunStatus.CANCELLING,
                }:
                    self._finalize_segment_exception(run_id, error)
            except Exception:  # noqa: BLE001 - 终态兜底不得阻断 finally 释放串行锁
                logger.exception(
                    "failed to finalize run %s after unexpected error", run_id
                )
        finally:
            self._finish_run_segment(run_id, thread_id)
            self._reconcile_waiting_job_if_terminal(run_id)

    def _execute_bound(
        self,
        run_id: str,
        thread_id: str,
        message: str,
        context: WikiAgentContext,
        budget: RunBudget,
        *,
        continue_from_checkpoint: bool = False,
    ) -> None:
        run = self.store.get_run(run_id)
        if run.status == AgentRunStatus.QUEUED:
            run = self.store.transition(
                run_id, AgentRunStatus.RUNNING, message="Run started."
            )
        elif run.status == AgentRunStatus.RETRYING:
            run = self.store.transition(
                run_id, AgentRunStatus.RUNNING, message="Retry started."
            )
        with self._thread_lock:
            self._running_run_id = run_id
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()

        if not continue_from_checkpoint and run_id not in self._run_dirty_baselines:
            self._capture_dirty_baseline(run_id)
        # 墙钟预算跨段累计——续跑段继承已消耗的时间而不是重新计时，
        # "崩溃恢复继承剩余预算"因此可测。
        started_at = time.monotonic() - (
            run.usage.elapsed_seconds if continue_from_checkpoint else 0.0
        )
        seen: set[tuple[str, AgentEventType]] = set()
        prompt_token = None
        try:
            self._equip_run_scope(run)
            adapter = self._ensure_adapter_for_run(run)
            if continue_from_checkpoint:
                # 续跑段从该 run 自己的 checkpoint 继续，
                # 不重放 transcript，也不再落一条重复的用户消息。
                schema_version, schema_hash = self._workspace_schema_metadata()
                cache_policy = self._cache_policy_for_run(run)
                prompt_token = set_prompt_run_context(
                    PromptRunContext(
                        schema_version=schema_version,
                        schema_contract_hash=schema_hash,
                        transcript_epoch=run.transcript_epoch,
                        cache_prefix_hash=run.cache_prefix_hash or "",
                        cache_mode=run.cache_mode or cache_policy.mode,
                        thread_id=thread_id,
                    )
                )
                stream = self._open_stream_continue(
                    adapter, thread_id, message, context, run_id=run_id
                )
            elif run.transcript_version > SUPPORTED_TRANSCRIPT_VERSION:
                # legacy 组装器已于 2026-09-22 退役：未知的更高版本
                # 说明这份数据来自更新的实现，宁可直接失败也不要静默按 v2 重放。
                raise RunTranscriptVersionError(
                    f"run {run_id} declares transcript_version="
                    f"{run.transcript_version}, but this build only supports "
                    f"{SUPPORTED_TRANSCRIPT_VERSION}"
                )
            else:
                # 2026-09-22 起只有 v2 一条组装路径。v1 存量 run（历史数据）由 v2
                # 组装器重建：`_prepare_v2_transcript` 先 bootstrap 一份 model
                # transcript，再照常追加本轮消息。
                messages_in, prompt_context = self._prepare_v2_transcript(
                    run, message, context, adapter
                )
                prompt_token = set_prompt_run_context(prompt_context)
                stream = self._open_stream(
                    adapter, thread_id, messages_in, context, run_id=run_id
                )
            outcome = self._consume_stream(
                run_id,
                thread_id,
                stream,
                budget,
                started_at=started_at,
                seen=seen,
                adapter=adapter,
            )
            if outcome.question_pending:
                # ask_user_question 挂起：保持 WAITING_CONFIRMATION 直到用户回复；
                # answer_question() 以 Command(resume=answers) 续跑，在最终收尾统一收口。
                return
            if outcome.waiting_job is not None:
                # 后台任务挂起：等待任务终态自动续跑或用户分离/停止，不提前发布半成品 diff。
                self._enter_waiting_job(run_id, outcome.waiting_job)
                return
            # 收尾临界区：终态写入、本 run 单元发布与代判判定对同一次准入
            # 判定必须是一个观察面，窗口内不得放行新 run。
            with self._finalize_lock:
                self._finalize_stream_outcome(
                    run_id,
                    thread_id,
                    outcome,
                    continued=continue_from_checkpoint,
                )
                # 尽早发布 pending diff（幂等：git 异常不影响运行结果）
                try:
                    published = self._maybe_publish_pending_diff(run_id)
                except (GitCommandError, OSError, RunVersioningError):
                    published = False
                if published:
                    # 内容型 run：强制 lint 快照写入 audit_report.md（仅记录，不改门禁语义）
                    self._forced_lint_audit(run_id)
                # 代判按 run 终态判定，不按"是否刚发布"判定：挂起过、收尾无新提交
                # 的 run 也在这里补上判定。
                self._maybe_auto_accept_pending_diff(run_id)
        except (_RunTimeoutError, AgentBudgetExceeded, AgentRetryLimitExceeded) as error:
            self._finalize_segment_exception(run_id, error)
        except Exception as error:  # noqa: BLE001 - 边界必须收敛所有异常
            # 看门狗强制断开过连接时，原始异常是"连接已关闭"一类，classify_agent_error
            # 会把它归成 SYSTEM，读起来像我们的 bug；它其实是用户取消或流空闲超时。
            self._finalize_segment_exception(run_id, error)
        finally:
            if prompt_token is not None:
                reset_prompt_run_context(prompt_token)

    def _replayed_answer(self, run_id: str) -> str:
        """Concat the run's message_delta events in sequence order with turn breaks."""
        parts: list[str] = []
        last_call_id: str | None = None
        for event in self.store.list_events(run_id):
            if event.type != AgentEventType.MESSAGE_DELTA:
                continue
            chunk = event.message or ""
            if not chunk:
                continue
            call_id_raw = (event.data or {}).get("model_call_id")
            call_id = str(call_id_raw) if call_id_raw else None
            if (
                parts
                and last_call_id is not None
                and call_id is not None
                and call_id != last_call_id
                and not parts[-1].endswith("\n")
                and not chunk.startswith("\n")
            ):
                parts.append("\n\n")
            parts.append(chunk)
            if call_id is not None:
                last_call_id = call_id
        return "".join(parts)

    def _unpersisted_answer(self, run_id: str, thread_id: str) -> str:
        """Return the tail of the run's streamed text that has no assistant record yet.

        `_replayed_answer` 拼接整个 run 的 `message_delta`：带 tool_calls 的中间轮
        已经各自落成 assistant 记录，只有最后一段（或被停止/续跑留下的尾部）没有
        独立记录。`assistant_final` 只应保存这段尾部，否则重建历史会把中间文本
        重复一遍（实测 run_20260924133343_e01987e2：809 字的 final 里有 400 余字
        是已落库的过渡句）。
        """

        full = self._replayed_answer(run_id)
        if not full:
            return ""
        persisted_chunks = [
            str(content.get("text") or "")
            for record in self.store.list_model_messages(thread_id)
            if record.get("run_id") == run_id
            and record.get("kind") == "assistant"
            and record.get("message_key") != "assistant_final"
            for content in [record.get("content")]
            if isinstance(content, dict) and str(content.get("text") or "")
        ]
        if not persisted_chunks:
            return full
        persisted = "".join(persisted_chunks)
        if full.startswith(persisted):
            return full[len(persisted) :].lstrip("\n") if "\n\n" in full else full[len(persisted) :]
        # Match persisted chunks across turn-break separators ("\n\n") inserted by _replayed_answer.
        offset = 0
        for piece in persisted_chunks:
            while offset < len(full) and full[offset] == "\n" and not piece.startswith("\n"):
                offset += 1
            if not full.startswith(piece, offset):
                return full
            offset += len(piece)
        while offset < len(full) and full[offset] == "\n":
            offset += 1
        return full[offset:]

    def _replayed_reasoning(self, run_id: str) -> str:
        """Concat the run's reasoning_delta events: the thought stream behind the answer.

        思考只能从事件流读到；把它随回答一起写进消息记录，重开会话时历史 run 才有
        思考块可见（打开会话只回放最新一条 run 的事件，更早的 run 只读消息表）。
        """
        return "".join(
            event.message or ""
            for event in self.store.list_events(run_id)
            if event.type == AgentEventType.REASONING_DELTA
        )

    def _finalize_stream_outcome(
        self,
        run_id: str,
        thread_id: str,
        outcome: _ConsumeOutcome,
        *,
        continued: bool = False,
    ) -> None:
        """Persist the assistant text and make normal graph termination explicit."""
        # 落库以事件流为准：final_answer 只含最后一段流的累积，被提问/停止打断后又续跑
        # 的 run，打断前说过的段落只活在 message_delta 里；只落最后一段会让模型历史
        # 丢掉它自己在 run 中途说过的话（实测 6fbd4609：2423 字只落了 1481 字）。
        answer = self._unpersisted_answer(run_id, thread_id) or outcome.final_answer or ""
        # 答案一旦产生就落盘，与这段流是正常结束还是被停止打断无关：停止可以正好发生
        # 在最终答案之后（实测：用户看到答案按了 Esc），不落盘线程里就永远没有这条
        # 回答，而续跑时图已无事可做，答案就此丢失。
        if answer.strip():
            message_data: dict[str, str] = {"source": "agent_runtime"}
            # 思考与回答同批落库：它是用户在会话里看过的那半个过程，缺了它重开
            # 历史 run 就只剩工具行和答案（打开会话只回放最新一条 run 的事件）。
            reasoning = self._replayed_reasoning(run_id)
            if reasoning:
                message_data["reasoning"] = reasoning
            self.store.append_message(
                thread_id=thread_id,
                run_id=run_id,
                role="assistant",
                content=answer,
                data=message_data,
            )
            self.store.append_model_message(
                thread_id=thread_id,
                run_id=run_id,
                kind="assistant",
                role="assistant",
                content={"text": answer},
                message_key="assistant_final",
            )
        if outcome.cancelled:
            # 落到安全事件边界了：图流已关、checkpoint 已回写（见 _consume_stream 的
            # finally），所以这是一次可续跑的暂停，不是一个终态。
            self._finalize_user_stop(run_id)
            return
        if answer.strip():
            try:
                self._ensure_run_versioned(run_id)
            except RunVersioningError as error:
                # 不变式 1 收口失败：宁可 unfinished 也不让脏改动以 SUCCEEDED 收场。
                self._emit_versioning_failure_event(run_id, error)
                self._finalize_unfinished(run_id, AgentErrorType.SYSTEM, str(error))
                return
            if not self._schema_gate_before_success(run_id):
                return
            self.store.finalize_run(
                run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.SUCCEEDED,
                    message="Run completed.",
                ),
            )
            self._notify_memory_settled(run_id)
            return
        if continued and not outcome.saw_any_signal:
            # 续跑一个其实已经跑完的图：图直接结束，一个信号都不产出。那不是系统故障，
            # 是"没有可继续的内容"（实测：答案落盘后点继续，得到 failed/system 与
            # 一条用户看不懂的"运行出错"）。
            try:
                self._ensure_run_versioned(run_id)
            except RunVersioningError as error:
                self._emit_versioning_failure_event(run_id, error)
                self._finalize_unfinished(run_id, AgentErrorType.SYSTEM, str(error))
                return
            if not self._schema_gate_before_success(run_id):
                return
            self.store.finalize_run(
                run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.SUCCEEDED,
                    message="Run had already completed; nothing left to continue.",
                ),
            )
            self._notify_memory_settled(run_id)
            return
        try:
            self._ensure_run_versioned(run_id)
        except RunVersioningError as error:
            # 失败 run 的收口尽力而为：改动已被 error 语义覆盖，不再翻转状态。
            self._emit_versioning_failure_event(run_id, error)
        current = self.store.get_run(run_id)
        self.store.finalize_run(
            run_id,
            AgentRunOutcome(
                status=AgentRunStatus.FAILED,
                message="Agent completed without a textual answer.",
                error_type=AgentErrorType.SYSTEM,
                error_message="Agent completed without a textual answer.",
                retryable=outcome_retryable(
                    current, status=AgentRunStatus.FAILED, error_type=AgentErrorType.SYSTEM
                ),
            ),
        )

    def _persist_model_message(
        self,
        run_id: str,
        thread_id: str,
        payload: dict[str, Any],
    ) -> None:
        """Persist one normalized model-visible message without touching UI rows.

        工具结果在**第一次进入上下文之前**完成预览化：单条超过阈值的输出把
        全文落到工作区运行时目录，转录只留预览 + 取回路径。因此模型看到的
        这条消息从诞生起就是小形态，缓存前缀不会在后续被改小。
        """

        kind = str(payload.get("kind") or "").strip()
        if not kind:
            return
        content = payload.get("content")
        if content is None:
            content = {"text": str(payload.get("text") or "")}
        role = str(
            payload.get("role")
            or ("assistant" if kind in {"assistant", "compaction"} else "tool")
        )
        if kind == "assistant" and isinstance(content, dict) and content.get("tool_calls"):
            # 新一轮工具调用开始：重置本轮批量记账
            self._round_tool_results.pop(run_id, None)
        if kind == "tool_result" and isinstance(content, dict):
            content = self._preview_tool_result_content(run_id, content)
        message = self.store.append_model_message(
            thread_id=thread_id,
            run_id=run_id,
            kind=kind,
            role=role,
            content=content,
            message_key=str(
                payload.get("message_key") or f"{kind}:{uuid.uuid4().hex}"
            ),
            tool_call_id=payload.get("tool_call_id"),
            name=payload.get("name"),
            new_epoch=kind == "compaction",
        )
        if kind == "tool_result" and isinstance(content, dict):
            self._track_round_tool_result(run_id, thread_id, message, content)

    def _notify_memory_settled(self, run_id: str) -> None:
        """Offer a settled run to the memory pipeline (best effort).

        只在终态调用；记忆关闭时服务自身直接返回。任何失败都不得影响 run 收尾。
        """

        try:
            run = self.store.get_run(run_id)
            live = self._live_cfg()
            if live.agent_memory_enabled and live.agent_memory_auto_extract:
                self._start_memory_job_worker()
            self._memory_extraction.notify_run_settled(
                run_id, run.thread_id, run.input_message or ""
            )
        except Exception:  # noqa: BLE001 - 记忆失败不改变任何 run 语义
            logger.warning("memory settle notification failed for %s", run_id, exc_info=True)

    def _preview_tool_result_content(
        self, run_id: str, content: dict[str, Any]
    ) -> dict[str, Any]:
        """Return the model-visible content for one tool result (preview if huge).

        The full text is written to `data/runtime/tool-results/<run_id>/` first;
        the transcript keeps a bounded preview plus the retrieval path. Failures
        to write the sidecar file fall back to the original text: never lose the
        only copy of a tool result.
        """

        text = content.get("text")
        if not isinstance(text, str) or len(text) <= TOOL_RESULT_CHAR_THRESHOLD:
            return content
        tool_call_id = str(content.get("tool_call_id") or "unknown")
        tool_name = str(content.get("name") or "tool")
        try:
            from cellwiki.services.model_transcript import PRUNE_RELATIVE_DIR

            target_dir = self.project_root / PRUNE_RELATIVE_DIR / run_id
            target_dir.mkdir(parents=True, exist_ok=True)
            (target_dir / f"{tool_call_id}.txt").write_text(
                text, encoding="utf-8"
            )
        except OSError:
            logger.warning("could not persist oversized tool output sidecar", exc_info=True)
            return content
        return {
            **content,
            "text": preview_tool_result(
                text,
                run_id=run_id,
                tool_name=tool_name,
                tool_call_id=tool_call_id,
            ),
        }

    def _track_round_tool_result(
        self,
        run_id: str,
        thread_id: str,
        message: dict[str, Any],
        content: dict[str, Any],
    ) -> None:
        """Apply the per-round aggregate rule (batch > 200K chars).

        All results of one round land before the next model call renders the
        transcript, so previewing the round's earlier entries here still
        happens before they are ever sent.
        """

        text = content.get("text")
        size = len(text) if isinstance(text, str) else 0
        entries = self._round_tool_results.setdefault(run_id, [])
        entries.append((str(message.get("message_id") or ""), size))
        if sum(size for _mid, size in entries) <= TOOL_RESULT_BATCH_CHAR_THRESHOLD:
            return
        # 批量超限：把本轮尚未预览化的条目按同一条规则重写为预览形态。
        for message_id, chars in entries:
            if chars <= TOOL_RESULT_CHAR_THRESHOLD:
                continue
            record = next(
                (
                    item
                    for item in self.store.list_model_messages(thread_id)
                    if str(item.get("message_id") or "") == message_id
                ),
                None,
            )
            if record is None:
                continue
            record_content = record.get("content")
            if not isinstance(record_content, dict):
                continue
            record_text = record_content.get("text")
            if not isinstance(record_text, str) or record_text.startswith(
                "[tool result preview:"
            ):
                continue
            rewritten = self._preview_tool_result_content(run_id, record_content)
            if rewritten is not record_content:
                self.store.replace_thread_model_messages(
                    thread_id,
                    [{"message_id": message_id, "content": rewritten}],
                )

    def _persist_microcompact(
        self,
        run_id: str,
        thread_id: str,
        signal: RuntimeSignal,
    ) -> None:
        """Persist silent tool-result clearing without creating a new epoch."""

        data = signal.data or {}
        replacements = data.get("replacements")
        if not isinstance(replacements, list) or not replacements:
            return
        by_call_id = {
            str(record.get("tool_call_id") or ""): record
            for record in self.store.list_model_messages(thread_id)
            if str(record.get("kind") or "") == "tool_result"
            and str(record.get("tool_call_id") or "")
        }
        updates: list[dict[str, Any]] = []
        for replacement in replacements:
            if not isinstance(replacement, dict):
                continue
            call_id = str(replacement.get("tool_call_id") or "")
            record = by_call_id.get(call_id)
            if record is None:
                continue
            content = record.get("content")
            copied = dict(content) if isinstance(content, dict) else {}
            copied["text"] = str(
                replacement.get("text") or "[Old tool result content cleared]"
            )
            updates.append(
                {
                    "message_id": record.get("message_id"),
                    "content": copied,
                }
            )
        if not updates:
            return
        self.store.replace_thread_model_messages(thread_id, updates)
        with suppress(Exception):
            self.store.upsert_span(
                AgentSpan(
                    span_id=f"microcompact:{run_id}:{uuid.uuid4().hex[:8]}",
                    run_id=run_id,
                    kind="compaction",
                    name="microcompact",
                    status="completed",
                    started_at=datetime.now(UTC),
                    finished_at=datetime.now(UTC),
                    input_tokens=int(data.get("pre_tokens") or 0),
                    output_tokens=int(data.get("post_tokens") or 0),
                    data={
                        "replaced_tool_results": len(updates),
                        "threshold": int(data.get("threshold") or 0),
                    },
                )
            )

    def _persist_local_compaction(
        self,
        run_id: str,
        thread_id: str,
        signal: RuntimeSignal,
    ) -> None:
        """Persist a middleware-driven compaction as the new transcript boundary.

        Single-writer contract: the compaction middleware decides and summarizes,
        the runtime writes. The summary becomes the boundary record; the retained
        tail is re-appended verbatim so the next run replays exactly what this
        run's model saw. Provider-native compactions arrive as opaque items on
        separate signals and never reach this path.
        """

        data = signal.data or {}
        if str(data.get("mode") or "") != "local":
            return
        if data.get("changed") is False:
            return
        summary = str(data.get("summary") or "").strip()
        if not summary:
            return
        self.store.append_model_message(
            thread_id=thread_id,
            run_id=run_id,
            kind="compaction",
            role="user",
            content={
                "text": summary,
                "provider": "local",
                "summary_source": str(data.get("summary_source") or "llm"),
                "reason": str(data.get("reason") or "threshold"),
            },
            message_key=f"local_compaction:{uuid.uuid4().hex}",
            new_epoch=True,
        )
        tail = data.get("tail")
        if isinstance(tail, list):
            for record in tail:
                if not isinstance(record, dict):
                    continue
                self.store.append_model_message(
                    thread_id=thread_id,
                    run_id=run_id,
                    kind=str(record.get("kind") or "user"),
                    role=str(record.get("role") or "user"),
                    content=record.get("content")
                    or {"text": str(record.get("text") or "")},
                    message_key=f"retained:{uuid.uuid4().hex}",
                    tool_call_id=record.get("tool_call_id"),
                    name=record.get("name"),
                )

    # 冷点剪枝的缓存过期门槛（分钟）：缓存 TTL 远短于它，所以动手时前缀早已
    # 失效，剪枝本身不再产生额外损失。
    _COLD_PRUNE_GAP_MINUTES = 60

    def _cold_prune_transcript(self, run: AgentRun) -> None:
        """Prune old tool results only after a known cold interval.

        Older databases have no model-call timestamp. In that case we skip one
        prune cycle rather than infer cache expiry from transcript shape.
        """

        records = self.store.list_model_messages(run.thread_id)
        if not records:
            return
        last_model_call = self.store.last_model_call_at(run.thread_id)
        if last_model_call is None:
            return
        now = datetime.now(UTC)
        if last_model_call.tzinfo is None:
            last_model_call = last_model_call.replace(tzinfo=UTC)
        gap_minutes = (now - last_model_call).total_seconds() / 60.0
        if gap_minutes < self._COLD_PRUNE_GAP_MINUTES:
            return
        pruned_records, pruned = prune_transcript_for_model(records)
        if pruned <= 0:
            return
        self.store.replace_thread_model_messages(run.thread_id, pruned_records)
        freed = estimate_transcript_tokens(records) - estimate_transcript_tokens(
            pruned_records
        )
        logger.info("cold-spot pruned %d tool results (~%d tokens)", pruned, max(0, freed))
        with suppress(Exception):
            self.store.upsert_span(
                AgentSpan(
                    span_id=f"prune:{run.run_id}:{uuid.uuid4().hex[:8]}",
                    run_id=run.run_id,
                    kind="compaction",
                    name="cold_prune",
                    status="completed",
                    started_at=datetime.now(UTC),
                    finished_at=datetime.now(UTC),
                    data={"pruned_messages": pruned, "freed_tokens": max(0, freed)},
                )
            )

    def _consume_stream(
        self,
        run_id: str,
        thread_id: str,
        stream: Any,
        budget: RunBudget,
        *,
        started_at: float,
        seen: set[tuple[str, AgentEventType]],
        adapter: Any = None,
    ) -> _ConsumeOutcome:
        """消费一条流：统计用量、收集最终回答、持久化挂起问题，返回结局。"""
        # Track this segment's own start separately from back-dated cumulative
        # `started_at` (used solely for wall-clock budget enforcement) so
        # accumulate=True never doubles prior elapsed_seconds on resume.
        segment_started_at = time.monotonic()
        prior_usage = RunUsage()
        with suppress(Exception):
            prior_usage = self.store.get_run(run_id).usage.model_copy(deep=True)
        final_answer: str | None = None
        assistant_text_parts: list[str] = []
        last_text_model_call_id: str | None = None
        last_model_call_id: str | None = None
        # Coalesce high-frequency streaming delta chunks before SQLite INSERT so
        # reasoning_delta storms stay compact while preserving exact replay text
        # and matching the 0.2s SSE poll cadence.
        reasoning_buf: list[str] = []
        reasoning_buf_chars = 0
        reasoning_buf_started = 0.0
        reasoning_buf_meta: tuple[str, str | None, int, dict[str, Any]] | None = None
        last_emitted_usage_sig: tuple[int, int, int, int] = (0, 0, 0, 0)
        last_emitted_usage_at = 0.0

        def _flush_reasoning_buf() -> None:
            nonlocal reasoning_buf_chars, reasoning_buf_started, reasoning_buf_meta
            if not reasoning_buf or reasoning_buf_meta is None:
                return
            seg_name, mc_id, prog, meta_data = reasoning_buf_meta
            combined = "".join(reasoning_buf)
            reasoning_buf.clear()
            reasoning_buf_chars = 0
            reasoning_buf_started = 0.0
            reasoning_buf_meta = None
            with suppress(TerminalRunError):
                self.store.append_event(
                    run_id,
                    AgentEventType.REASONING_DELTA,
                    message=combined,
                    progress=prog,
                    data=_signal_payload(
                        seg_name,
                        combined,
                        {"source": "reasoning", **meta_data},
                        model_call_id=mc_id,
                    ),
                )

        def _flush_delta_buffers() -> None:
            _flush_reasoning_buf()
        call_usage: dict[str, list[int]] = {}
        call_diagnostics: dict[str, ModelRequestFingerprint] = {}
        # 分段边界或缺失信号会让指纹留在队列里；它们在 flush 时暂存，
        # 落 span 前按调用顺序补齐，避免诊断只剩第一轮（2026-09-24 实测：
        # run_20260924140428 的 39 次调用只有 1 次带诊断）。
        pending_diagnostics: list[ModelRequestFingerprint] = []
        # model_call_id -> 已落账的真实 prompt 大小（去重流式重复上报）
        recorded_prompt_tokens: dict[str, int] = {}
        # 同一调用的输出大小（同样按调用号去重）；与输入合成上下文占用
        recorded_completion_tokens: dict[str, int] = {}
        call_started: dict[str, float] = {}
        call_seen_last: dict[str, float] = {}
        # Open tool calls keyed by tool_call_id -> (name, started_monotonic).
        tool_open: dict[str, tuple[str, float]] = {}
        counted_tool_starts: set[str] = set()
        input_tokens = 0
        output_tokens = 0
        cached_input_tokens = 0
        cache_creation_input_tokens = 0
        tool_calls_started = 0
        tool_calls_completed = 0
        steps_at_end = 0
        question_pending = False
        waiting_job: dict[str, Any] | None = None
        accounting_flushed = False
        saw_any_signal = False

        def _flush_accounting() -> None:
            """落盘本段 spans + usage，恰好一次，中止也不例外。

            预算/墙钟中止是从下面的迭代里抛出去的，循环之后的代码永远不执行；
            没有这个钩子，每次挂起段的模型调用与 token 就从 run 记账里凭空消失
            （实测：4 段跑完 model_calls=0、model span 一条没有）。记账属于
            best-effort，绝不能盖掉真正的 run 错误。
            """
            nonlocal accounting_flushed
            if accounting_flushed:
                return
            accounting_flushed = True
            _flush_delta_buffers()
            request_context = current_prompt_run_context()
            if request_context is not None:
                while True:
                    try:
                        fingerprint = request_context.request_fingerprint_sink.get_nowait()
                    except Empty:
                        break
                    with suppress(Exception):
                        self.store.record_model_call_at(
                            thread_id, fingerprint.request_started_at
                        )
                    pending_diagnostics.append(fingerprint)
            backfilled = self._assign_pending_diagnostics(
                call_usage, call_diagnostics, pending_diagnostics
            )
            try:
                self._record_model_spans(
                    run_id,
                    call_usage,
                    call_started,
                    call_seen_last,
                    call_diagnostics,
                    backfilled=backfilled,
                )
                # Any tool call that never reported completion (cancelled/failed
                # run) still gets a span so the timeline totals reflect the time
                # it consumed.
                self._flush_open_tool_spans(run_id, tool_open)
                read_chars, read_tokens = attachment_read_stats()
                segment_usage = RunUsage(
                    model_calls=steps_at_end,
                    input_tokens=input_tokens
                    + sum(value[0] for value in call_usage.values()),
                    output_tokens=output_tokens
                    + sum(value[1] for value in call_usage.values()),
                    cached_input_tokens=cached_input_tokens
                    + sum(value[2] for value in call_usage.values()),
                    cache_creation_input_tokens=cache_creation_input_tokens
                    + sum(value[3] for value in call_usage.values()),
                    tool_calls=tool_calls_started,
                    tool_calls_started=tool_calls_started,
                    tool_calls_completed=tool_calls_completed,
                    elapsed_seconds=max(0.0, time.monotonic() - segment_started_at),
                    read_chars=read_chars,
                    read_tokens=read_tokens,
                )
                updated_run = self.store.update_usage(
                    run_id,
                    segment_usage,
                    # 每段只报自己的计数；跨 resume/retry 累加才是 run 生命周期总量。
                    accumulate=True,
                )
                # 每 run 用量进事件流，只在诊断面板展示，不进聊天气泡。
                self.store.append_event(
                    run_id,
                    AgentEventType.USAGE_UPDATED,
                    message="Run usage updated.",
                    data={
                        "segment": segment_usage.model_dump(mode="json"),
                        "cumulative": updated_run.usage.model_dump(mode="json"),
                    },
                )
            except Exception as error:  # noqa: BLE001 - 记账失败不得顶替 run 错误
                with suppress(Exception):
                    self.store.append_event(
                        run_id,
                        AgentEventType.ERROR,
                        message=f"Run accounting failed: {error}",
                    )

        # 看门狗在这段流开始时武装。取消门与墙钟预算都只在下面这个循环体里检查，而
        # 循环体要等模型调用吐出东西才进得去——连接挂起时两者永远轮不到。三个
        # _open_stream* 入口全部汇入这里，所以界不会漏装在某个入口上。
        self._watchdog.arm(run_id, self._cfg.agent_stream_idle_seconds)
        segments = self._iterate_safe(
            stream, budget, started_at, on_finish=_flush_accounting
        )
        try:
            for segment, signals, steps in segments:
                with self._thread_lock:
                    gate = self._cancellations.get(run_id)
                    if gate is not None and gate.is_set():
                        break
                saw_any_signal = True
                for signal in signals:
                    steps_at_end = steps
                    if (
                        signal.type == AgentEventType.PROGRESS
                        and str((signal.data or {}).get("_internal_kind") or "")
                        == "context_microcompact"
                    ):
                        self._persist_microcompact(run_id, thread_id, signal)
                        continue
                    if signal.model_message:
                        self._persist_model_message(
                            run_id, thread_id, signal.model_message
                        )
                    if signal.model_call_id:
                        now = time.monotonic()
                        if signal.model_call_id not in call_started:
                            call_started[signal.model_call_id] = now
                            with suppress(Exception):
                                self.store.record_model_call_at(thread_id)
                            request_context = current_prompt_run_context()
                            if request_context is not None:
                                try:
                                    fingerprint = (
                                        request_context.request_fingerprint_sink.get_nowait()
                                    )
                                except Empty:
                                    pass
                                else:
                                    call_diagnostics.setdefault(
                                        signal.model_call_id, fingerprint
                                    )
                                    with suppress(Exception):
                                        self.store.record_model_call_at(
                                            thread_id, fingerprint.request_started_at
                                        )
                        call_seen_last[signal.model_call_id] = now
                        usage = call_usage.setdefault(signal.model_call_id, [0, 0, 0, 0])
                        usage[0] = max(usage[0], signal.input_tokens)
                        usage[1] = max(usage[1], signal.output_tokens)
                        usage[2] = max(usage[2], signal.cached_input_tokens)
                        usage[3] = max(
                            usage[3], signal.cache_creation_input_tokens
                        )
                        if signal.input_tokens > recorded_prompt_tokens.get(
                            signal.model_call_id, 0
                        ):
                            # v2 压缩基线：记 provider 回报的真实 prompt 大小（流式
                            # 会重复报同一调用，按调用号取最大值去重）。记账失败不得
                            # 顶替 run 错误。
                            recorded_prompt_tokens[
                                signal.model_call_id
                            ] = signal.input_tokens
                            with suppress(Exception):
                                self.store.record_prompt_tokens(
                                    thread_id, signal.input_tokens
                                )
                        if signal.output_tokens > recorded_completion_tokens.get(
                            signal.model_call_id, 0
                        ):
                            # 上下文占用的另一半：这次调用生成的输出，下一轮会连同
                            # prompt 一起重发（容量浮层 = 输入 + 输出）。
                            recorded_completion_tokens[
                                signal.model_call_id
                            ] = signal.output_tokens
                            with suppress(Exception):
                                self.store.record_completion_tokens(
                                    thread_id, signal.output_tokens
                                )
                    else:
                        input_tokens += signal.input_tokens
                        output_tokens += signal.output_tokens
                        cached_input_tokens += signal.cached_input_tokens
                        cache_creation_input_tokens += (
                            signal.cache_creation_input_tokens
                        )
                    seg_in = input_tokens + sum(value[0] for value in call_usage.values())
                    seg_out = output_tokens + sum(value[1] for value in call_usage.values())
                    seg_cached = cached_input_tokens + sum(value[2] for value in call_usage.values())
                    seg_cache_create = cache_creation_input_tokens + sum(value[3] for value in call_usage.values())
                    usage_sig = (seg_in, seg_out, seg_cached, seg_cache_create)
                    now_usage = time.monotonic()
                    if (
                        usage_sig != last_emitted_usage_sig
                        and (seg_in > 0 or seg_out > 0)
                        and (now_usage - last_emitted_usage_at >= 0.5)
                    ):
                        last_emitted_usage_sig = usage_sig
                        last_emitted_usage_at = now_usage
                        live_elapsed = max(0.0, now_usage - segment_started_at)
                        live_segment = RunUsage(
                            model_calls=steps_at_end,
                            input_tokens=seg_in,
                            output_tokens=seg_out,
                            cached_input_tokens=seg_cached,
                            cache_creation_input_tokens=seg_cache_create,
                            tool_calls=tool_calls_started,
                            tool_calls_started=tool_calls_started,
                            tool_calls_completed=tool_calls_completed,
                            elapsed_seconds=live_elapsed,
                        )
                        live_cumulative = RunUsage(
                            model_calls=prior_usage.model_calls + steps_at_end,
                            input_tokens=prior_usage.input_tokens + seg_in,
                            output_tokens=prior_usage.output_tokens + seg_out,
                            cached_input_tokens=prior_usage.cached_input_tokens + seg_cached,
                            cache_creation_input_tokens=(
                                prior_usage.cache_creation_input_tokens + seg_cache_create
                            ),
                            tool_calls=prior_usage.tool_calls + tool_calls_started,
                            tool_calls_started=(
                                prior_usage.tool_calls_started + tool_calls_started
                            ),
                            tool_calls_completed=(
                                prior_usage.tool_calls_completed + tool_calls_completed
                            ),
                            elapsed_seconds=prior_usage.elapsed_seconds + live_elapsed,
                            read_chars=prior_usage.read_chars,
                            read_tokens=prior_usage.read_tokens,
                        )
                        with suppress(Exception):
                            self.store.append_event(
                                run_id,
                                AgentEventType.USAGE_UPDATED,
                                message="Run usage updated.",
                                data={
                                    "segment": live_segment.model_dump(mode="json"),
                                    "cumulative": live_cumulative.model_dump(mode="json"),
                                    "live": True,
                                },
                            )
                    if signal.type == AgentEventType.CONTEXT_COMPACTION_COMPLETED:
                        self._provider_compaction_pending.pop(run_id, None)
                    if signal.type == AgentEventType.TOOL_STARTED:
                        # Streaming and non-streaming paths can both surface the same
                        # call id (messages chunk + assembled updates AIMessage); the
                        # durable event dedup hides it, so count and open spans once.
                        start_id = str((signal.data or {}).get("tool_call_id") or "")
                        if not start_id or start_id not in counted_tool_starts:
                            counted_tool_starts.add(start_id)
                            tool_calls_started += 1
                            self._open_tool_span(tool_open, signal)
                    if signal.type == AgentEventType.TOOL_COMPLETED:
                        tool_calls_completed += 1
                        self._close_tool_span(run_id, tool_open, signal, "completed")
                    if signal.type == AgentEventType.TOOL_FAILED:
                        self._close_tool_span(run_id, tool_open, signal, "failed")
                    if signal.model_call_id:
                        last_model_call_id = signal.model_call_id
                    if signal.type == AgentEventType.FINAL_RESPONSE and signal.message.strip() and final_answer is None:
                        final_answer = signal.message
                    if signal.type == AgentEventType.TASK_CONFIRMATION_REQUIRED:
                        self._persist_question(run_id, thread_id, signal)
                        question_key: tuple[str, AgentEventType] = (segment, signal.type)
                        if question_key not in seen:
                            self.store.append_event(
                                run_id,
                                signal.type,
                                message=signal.message,
                                progress=signal.progress,
                                data=_signal_payload(
                                    segment,
                                    signal.message,
                                    signal.data,
                                    model_call_id=signal.model_call_id,
                                ),
                            )
                            seen.add(question_key)
                        question_pending = True
                        break
                    if signal.type == AgentEventType.JOB_WAIT_STARTED:
                        interrupt_payload = (signal.data or {}).get("interrupt") or {}
                        waiting_job = dict(interrupt_payload)
                        # Disarm stream watchdog immediately; WAITING_JOB consumes no budget.
                        self._watchdog.disarm()
                        break
                    if signal.type == AgentEventType.MESSAGE_DELTA:
                        _flush_reasoning_buf()
                        if signal.message:
                            curr_mc = signal.model_call_id
                            if (
                                assistant_text_parts
                                and last_text_model_call_id is not None
                                and curr_mc is not None
                                and curr_mc != last_text_model_call_id
                                and not assistant_text_parts[-1].endswith("\n")
                                and not signal.message.startswith("\n")
                            ):
                                assistant_text_parts.append("\n\n")
                            assistant_text_parts.append(signal.message)
                            if curr_mc is not None:
                                last_text_model_call_id = curr_mc
                            self.store.append_event(
                                run_id,
                                signal.type,
                                message=signal.message,
                                progress=signal.progress,
                                data=_signal_payload(
                                    segment,
                                    signal.message,
                                    signal.data,
                                    model_call_id=curr_mc,
                                    input_tokens=signal.input_tokens,
                                    output_tokens=signal.output_tokens,
                                ),
                            )
                        continue
                    if signal.type == AgentEventType.REASONING_DELTA:
                        if signal.message:
                            now_reason = time.monotonic()
                            if (
                                reasoning_buf_meta is not None
                                and (
                                    reasoning_buf_meta[0] != segment
                                    or reasoning_buf_meta[1] != signal.model_call_id
                                )
                            ):
                                _flush_reasoning_buf()
                            if reasoning_buf_meta is None:
                                reasoning_buf_started = now_reason
                                reasoning_buf_meta = (
                                    segment,
                                    signal.model_call_id,
                                    signal.progress,
                                    dict(signal.data or {}),
                                )
                            reasoning_buf.append(signal.message)
                            reasoning_buf_chars += len(signal.message)
                            if (
                                reasoning_buf_chars >= 1024
                                or (now_reason - reasoning_buf_started) >= 0.25
                            ):
                                _flush_reasoning_buf()
                        continue
                    _flush_delta_buffers()
                    if (
                        signal.type
                        in {
                            AgentEventType.CONTEXT_COMPACTION_STARTED,
                            AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                        }
                        and str((signal.data or {}).get("mode") or "") == "local"
                    ):
                        # 本地压缩：runtime 是唯一写者。completed 先落边界与保留尾部，
                        # 事件只带元数据（不暴露摘要正文与 tail），供时间线呈现。
                        if signal.type == AgentEventType.CONTEXT_COMPACTION_COMPLETED:
                            self._persist_local_compaction(run_id, thread_id, signal)
                        epoch = self.store.current_transcript_epoch(thread_id)
                        data = {
                            "mode": "local",
                            "reason": str((signal.data or {}).get("reason") or "threshold"),
                            "compaction_id": (signal.data or {}).get("compaction_id"),
                            "estimated_tokens": int(
                                (signal.data or {}).get("estimated_tokens") or 0
                            ),
                            "threshold": int((signal.data or {}).get("threshold") or 0),
                            "pre_tokens": int(
                                (signal.data or {}).get("pre_tokens") or 0
                            ),
                            "effective_context_limit": int(
                                (signal.data or {}).get("effective_context_limit") or 0
                            ),
                            "window_source": str(
                                (signal.data or {}).get("window_source")
                                or "fallback"
                            ),
                            "generation": epoch,
                        }
                        if signal.type == AgentEventType.CONTEXT_COMPACTION_COMPLETED:
                            data.update(
                                {
                                    "changed": bool(
                                        (signal.data or {}).get("changed", True)
                                    ),
                                    "summary_source": str(
                                        (signal.data or {}).get("summary_source")
                                        or "llm"
                                    ),
                                    "post_tokens": int(
                                        (signal.data or {}).get("post_tokens") or 0
                                    ),
                                    "tail_tokens": int(
                                        (signal.data or {}).get("tail_tokens") or 0
                                    ),
                                    "retained_groups": int(
                                        (signal.data or {}).get("retained_groups") or 0
                                    ),
                                    "boundary_type": str(
                                        (signal.data or {}).get("boundary_type")
                                        or "message_group"
                                    ),
                                    "forced": bool(
                                        (signal.data or {}).get("forced", False)
                                    ),
                                    "ptl_attempts": int(
                                        (signal.data or {}).get("ptl_attempts") or 0
                                    ),
                                    "retained_messages": int(
                                        (signal.data or {}).get("retained_messages") or 0
                                    ),
                                }
                            )
                        summary_usage = (signal.data or {}).get("summary_usage")
                        if isinstance(summary_usage, dict) and summary_usage:
                            data["summary_usage"] = {
                                k: int(v)
                                for k, v in summary_usage.items()
                                if isinstance(v, int)
                            }
                        key = _signal_key(segment, signal)
                        if key in seen:
                            continue
                        self.store.append_event(
                            run_id,
                            signal.type,
                            message=signal.message,
                            data=data,
                        )
                        seen.add(key)
                        continue
                    key = _signal_key(segment, signal)
                    if key in seen:
                        continue
                    self.store.append_event(
                        run_id,
                        signal.type,
                        message=signal.message,
                        progress=signal.progress,
                        data=_signal_payload(
                            segment,
                            signal.message,
                            signal.data,
                            model_call_id=signal.model_call_id,
                            input_tokens=signal.input_tokens,
                            output_tokens=signal.output_tokens,
                        ),
                    )
                    seen.add(key)
                # 有工具在飞时挂起空闲界：工具执行期间本来就产出不了任何流式增量
                # （一次 ingest 可以合法地静默好几分钟），按空闲判定会误杀健康的 run。
                # 必须放在信号循环**之后**——tool_open 是在循环里被打开/关闭的，提前
                # touch 会让"本条刚开了一个工具"晚一个增量才生效；而工具调用往往就是
                # 静默之前的最后一条增量，那一格窗口正好把健康的 run 判死。
                # 已升级（用户点过停止）时 touch 不改界。
                self._watchdog.touch(
                    None if tool_open else self._cfg.agent_stream_idle_seconds
                )
                if question_pending or waiting_job is not None:
                    _flush_delta_buffers()
                    break
        finally:
            # 挂起/取消段是从循环里 break 出去的：底层图流必须显式关闭，
            # checkpoint 才落盘，标识回写与其后的续跑才读得到它；
            # 等 GC 关闭会晚到不可用。
            segments.close()
            close_stream = getattr(stream, "close", None)
            if callable(close_stream):
                close_stream()
            # 图流一关就回写，别等到 _execute 的 finally——那时 run 早已
            # 是 WAITING_CONFIRMATION，快速作答的用户会撞上还没落盘的 checkpoint。
            if adapter is not None and not hasattr(adapter, "execute"):
                with suppress(Exception):
                    self.store.set_run_checkpoint(
                        run_id, latest_checkpoint_id(adapter, thread_id, run_id)
                    )
            pending_compaction = self._provider_compaction_pending.pop(
                run_id, None
            )
            if pending_compaction is not None:
                with suppress(Exception):
                    self.store.append_event(
                        run_id,
                        AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                        message="Context compaction not triggered.",
                        data={
                            "mode": "provider_native",
                            "changed": False,
                            "estimated_tokens": pending_compaction[
                                "estimated_tokens"
                            ],
                            "threshold": pending_compaction["threshold"],
                            "retained_messages": 0,
                            "new_epoch": None,
                            **(
                                {"calibration_ratio": pending_compaction[
                                    "calibration_ratio"
                                ]}
                                if "calibration_ratio" in pending_compaction
                                else {}
                            ),
                        },
                    )
        _flush_delta_buffers()
        assistant_text = "".join(assistant_text_parts).strip()
        if (
            final_answer is None
            and assistant_text
            and not question_pending
            and waiting_job is None
        ):
            final_answer = assistant_text
            self.store.append_event(
                run_id,
                AgentEventType.FINAL_RESPONSE,
                message=final_answer,
                data=_signal_payload(
                    "agent",
                    final_answer,
                    {"answer": final_answer},
                    model_call_id=last_model_call_id,
                ),
            )
        _flush_accounting()
        cancelled = False
        with self._thread_lock:
            gate = self._cancellations.get(run_id)
            cancelled = gate is not None and gate.is_set()
        return _ConsumeOutcome(
            final_answer=final_answer,
            cancelled=cancelled,
            question_pending=question_pending,
            waiting_job=waiting_job,
            saw_any_signal=saw_any_signal,
        )

    def _open_tool_span(
        self, tool_open: dict[str, tuple[str, float]], signal: RuntimeSignal
    ) -> None:
        """Remember when a tool call started, keyed by tool_call_id (idempotent)."""
        data = signal.data or {}
        call_id = str(data.get("tool_call_id") or "")
        if not call_id:
            return
        tool_name = str(data.get("tool_name") or "tool")
        tool_open.setdefault(call_id, (tool_name, time.monotonic()))

    def _close_tool_span(
        self,
        run_id: str,
        tool_open: dict[str, tuple[str, float]],
        signal: RuntimeSignal,
        status: str,
    ) -> None:
        """Emit one redacted timing span for a finished tool call."""
        call_id = str((signal.data or {}).get("tool_call_id") or "")
        opened = tool_open.pop(call_id, None) if call_id else None
        if opened is None:
            return
        tool_name, started = opened
        self._write_tool_span(run_id, tool_name, started, status)

    def _flush_open_tool_spans(
        self, run_id: str, tool_open: dict[str, tuple[str, float]]
    ) -> None:
        """Record spans for tool calls that never completed (cancel/failure)."""
        for tool_name, started in tool_open.values():
            self._write_tool_span(run_id, tool_name, started, "cancelled")
        tool_open.clear()

    def _write_tool_span(
        self, run_id: str, tool_name: str, started: float, status: str
    ) -> None:
        finished_at = datetime.now(UTC)
        duration_ms = max(0.0, (time.monotonic() - started) * 1000.0)
        self.store.upsert_span(
            AgentSpan(
                span_id=f"span_{uuid.uuid4().hex}",
                run_id=run_id,
                kind="tool",
                name=tool_name,
                status=status,
                started_at=finished_at - timedelta(seconds=duration_ms / 1000.0),
                finished_at=finished_at,
                duration_ms=duration_ms,
                data={"tool": True},
            )
        )

    @staticmethod
    def _assign_pending_diagnostics(
        call_usage: dict[str, list[int]],
        call_diagnostics: dict[str, ModelRequestFingerprint],
        pending: list[ModelRequestFingerprint],
    ) -> set[str]:
        """Fill diagnostics for calls the stream loop could not pair in time.

        主循环按 `model_call_id` 的出现顺序取指纹；分段边界、缺失信号或早到的
        指纹会让部分调用没配上。这里按调用顺序补齐，保证每个 model span 都带
        诊断，而不是只剩第一轮。返回被补齐的调用 id，供 span 标记来源。
        """

        if not pending:
            return set()
        unassigned = [
            call_id for call_id in call_usage if call_id not in call_diagnostics
        ]
        backfilled: set[str] = set()
        for call_id, fingerprint in zip(unassigned, pending):
            call_diagnostics[call_id] = fingerprint
            backfilled.add(call_id)
        return backfilled

    def _record_model_spans(
        self,
        run_id: str,
        call_usage: dict[str, list[int]],
        call_started: dict[str, float],
        call_seen_last: dict[str, float],
        call_diagnostics: dict[str, ModelRequestFingerprint] | None = None,
        backfilled: set[str] | None = None,
    ) -> None:
        """Write one redacted span per model call so diagnostics has per-round rows."""
        if not call_usage:
            return
        finished_at = datetime.now(UTC)
        monotonic_now = time.monotonic()
        # span 名跟随该 run 快照的模型（目录选中链路），而非当前全局配置。
        recorded = self.store.get_run(run_id)
        model_name = (
            (recorded.model_name if recorded and recorded.model_name else "")
            or self._cfg.openai_model
            or "model"
        )
        for call_id, tokens in call_usage.items():
            started = call_started.get(call_id, 0.0)
            last = call_seen_last.get(call_id, started)
            duration_ms = max(0.0, (last - started) * 1000.0)
            # 每个 span 用它自己那次调用的首/末 chunk 时刻（单调钟换算回墙钟）：
            # 让所有 span 共享"落盘时刻 − 窗口"会把 started_at 退化成按窗口长短排序，
            # 诊断表的轮次于是整列倒过来（2026-09-21 实测：16.2s/8.3s/2.3s 三轮被
            # 排成 1/2/3 反向，首轮冷缓存反而排在最后）。
            ended_at = (
                finished_at - timedelta(seconds=max(0.0, monotonic_now - last))
                if last > 0
                else finished_at
            )
            started_at = (
                ended_at - timedelta(seconds=duration_ms / 1000.0)
                if duration_ms > 0
                else ended_at
            )
            self.store.upsert_span(
                AgentSpan(
                    span_id=f"span_{uuid.uuid4().hex}",
                    run_id=run_id,
                    kind="model",
                    name=model_name,
                    status="completed",
                    started_at=started_at,
                    finished_at=ended_at,
                    duration_ms=duration_ms,
                    input_tokens=tokens[0],
                    output_tokens=tokens[1],
                    cached_input_tokens=tokens[2],
                    cache_creation_input_tokens=tokens[3] if len(tokens) > 3 else 0,
                    data={
                        "model_call_id": call_id,
                        **(
                            {"diagnostics_backfilled": True}
                            if backfilled and call_id in backfilled
                            else {}
                        ),
                        **(
                            call_diagnostics[call_id].__dict__
                            if call_diagnostics and call_id in call_diagnostics
                            else {}
                        ),
                    },
                )
            )


    def _persist_question(
        self, run_id: str, thread_id: str, signal: RuntimeSignal
    ) -> None:
        """持久化挂起问题并转入 WAITING_CONFIRMATION（非终态，等待用户回复）。"""
        payload = (signal.data or {}).get("interrupt") or {}
        question = PendingQuestion(
            question_id=f"q_{uuid.uuid4().hex}",
            run_id=run_id,
            thread_id=thread_id,
            tool_call_id=payload.get("tool_call_id"),
            question=str(payload.get("question") or "")[:2_000],
            options=normalize_question_options(payload.get("options")),
            required=bool(payload.get("required", True)),
        )
        self.store.save_pending_question_and_transition(
            question,
            message="Waiting for the user to answer a question.",
            data={"question_id": question.question_id},
        )


    def _open_stream_resume(
        self,
        adapter: Any,
        thread_id: str,
        context: WikiAgentContext,
        *,
        answers: list[str],
        run_id: str,
        checkpoint_id: str | None,
    ) -> Any:
        """以用户答案续跑：graph adapter 用 Command(resume)，协议 adapter 用 execute(resume=)。

        续跑段在该 run 自己的作用域键上、从记录的 checkpoint
        继续，不重放 transcript。显式拒绝在 ``answer_question`` 里、
        早于任何状态变更，因此到这里 ``checkpoint_id`` 对图 adapter 必定非空。
        """
        if hasattr(adapter, "execute"):
            return adapter.execute(
                thread_id=thread_id,
                message=None,
                context=context,
                resume=answers,
            )
        from langgraph.types import Command

        return adapter.stream(
            Command(resume={"answers": answers}),
            config={
                "configurable": {
                    "thread_id": checkpoint_state_key(thread_id, run_id),
                    "checkpoint_id": checkpoint_id,
                }
            },
            context=context,
            stream_mode=["messages", "updates", "custom"],
            subgraphs=True,
        )


    def answer_question(
        self, run_id: str, answers: object, *, timed_out: bool = False
    ) -> dict[str, Any]:
        """回复挂起问题并续跑（5+1：string | array）；timed_out 则按超时收尾。"""
        run = self.store.get_run(run_id)
        if run is None:
            raise KeyError(f"unknown run: {run_id}")
        if run.status != AgentRunStatus.WAITING_CONFIRMATION:
            raise InvalidRunTransitionError(
                f"run {run_id} is not waiting for a question ({run.status.value})"
            )
        if self._run_uses_retired_ingest_tool(run_id):
            raise CheckpointMissingError(
                "this run used the retired ingest_sources tool; resend the ingest request"
            )
        question = self.store.get_open_question(run_id)
        if question is None:
            raise ValueError(f"run {run_id} has no open question")
        if isinstance(answers, str):
            answers_list = [str(answers).strip()[:2_000]]
        elif answers is None:
            answers_list = []
        else:
            answers_list = [
                str(item).strip()[:2_000]
                for item in cast(Iterable[Any], answers)
            ]
        # 跳过（timed_out）优先于必答校验：放弃回答是合法出口，把 run 停在可继续的
        # 中断态；必答校验只管"要回答"这条路径（2026-09-20 实测：顺序反了会让必答
        # 问题的「跳过本题」永远 422）。
        if timed_out:
            with self._finalize_lock:
                self.store.answer_question(run_id, [], timed_out=True)
                self._finalize_unfinished(run_id, AgentErrorType.TIMEOUT, "question timed out")
                self._publish_segment_unit_locked(run_id, version_first=True)
            return self.store.get_run(run_id).model_dump(mode="json")  # type: ignore[union-attr]
        if question.get("required") and not answers_list:
            raise ValueError("required question needs at least one answer")
        with self._thread_lock:
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
        adapter = self._ensure_adapter_for_run(run)
        # 图 adapter 的续跑依赖该 run 自己的 checkpoint。升级前
        # 产生的 run 一律 checkpoint_id=NULL，必须在登记答案与转 RUNNING 之前显式
        # 失败，否则 run 会停在 RUNNING 而没有执行者。协议型 adapter 没有图状态。
        checkpoint_id = run.checkpoint_id
        if not hasattr(adapter, "execute"):
            if not checkpoint_id:
                # run 是在流里转成 WAITING_CONFIRMATION 的，回写发生在流关闭时；
                # 作答够快就会读到还没落盘的字段，因此拒绝前先向载体复核一次。
                checkpoint_id = latest_checkpoint_id(adapter, run.thread_id, run_id)
            if not checkpoint_id:
                raise CheckpointMissingError(
                    f"run {run_id} has no checkpoint; resend the message to start a new run"
                )
        self.store.answer_question(run_id, answers_list)
        self.store.transition(
            run_id, AgentRunStatus.RUNNING, message="Answer received. Resuming the run."
        )
        with self._thread_lock:
            self._running_run_id = run_id
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
            # 与 start_idempotent / _claim_and_submit 一致：提交执行者前先装取消门，
            # 否则续跑段无法在安全边界上被取消。
            self._cancellations[run_id] = _CancellationGate()
        # 续跑交给执行器：HTTP 线程只登记答案与状态迁移。此前整段模型调用都在请求
        # 线程里跑完，一次答题就能把 API 占住几分钟。
        self._executor.submit(self._execute_resume, run_id, answers_list, checkpoint_id)
        return self.store.get_run(run_id).model_dump(mode="json")  # type: ignore[union-attr]

    def _execute_resume(
        self, run_id: str, answers: list[str], checkpoint_id: str | None
    ) -> None:
        """答题续跑段：与首段同一份作用域、同一份收尾，跑在执行器线程里。"""
        run = self.store.get_run(run_id)
        thread_id = run.thread_id
        try:
            with log_context(run_id=run_id, thread_id=thread_id):
                self._execute_resume_bound(run, answers, checkpoint_id)
        finally:
            self._finish_run_segment(run_id, thread_id)
            self._reconcile_waiting_job_if_terminal(run_id)

    def _execute_resume_bound(
        self, run: AgentRun, answers: list[str], checkpoint_id: str | None
    ) -> None:
        run_id = run.run_id
        thread_id = run.thread_id
        with self._thread_lock:
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
        adapter = self._ensure_adapter_for_run(run)
        # 续跑段与首段配齐同一份作用域：附件可读、读预算真实生效、promote 有回调。
        self._equip_run_scope(run)
        context = self._context_for_run(run)
        try:
            stream = self._open_stream_resume(
                adapter,
                thread_id,
                context,
                answers=answers,
                run_id=run_id,
                checkpoint_id=checkpoint_id,
            )
            seen: set[tuple[str, AgentEventType]] = set()
            # 墙钟预算跨段累计——续跑段继承已消耗的时间，而不是重新计时，
            # "崩溃恢复继承剩余预算"因此可测。
            outcome = self._consume_stream(
                run_id,
                thread_id,
                stream,
                run.budget,
                started_at=time.monotonic() - run.usage.elapsed_seconds,
                seen=seen,
                adapter=adapter,
            )
            if outcome.question_pending:
                # 又停在新的问题上：保持 WAITING_CONFIRMATION，等下一次作答后再统一收口。
                return
            if outcome.waiting_job is not None:
                self._enter_waiting_job(run_id, outcome.waiting_job)
                return
            # 与首段同一条收尾临界区：续跑段的终态、单元发布与代判同样是
            # 一次不可分割的观察面。
            with self._finalize_lock:
                self._finalize_stream_outcome(run_id, thread_id, outcome)
                try:
                    published = self._maybe_publish_pending_diff(run_id)
                except (GitCommandError, OSError, RunVersioningError):
                    published = False
                if published:
                    # 与首段同一条门禁：续跑段发布的单元同样要留强制 lint 快照。
                    self._forced_lint_audit(run_id)
                self._maybe_auto_accept_pending_diff(run_id)
        except (_RunTimeoutError, AgentBudgetExceeded, AgentRetryLimitExceeded) as error:
            self._finalize_segment_exception(run_id, error)
        except Exception as error:  # noqa: BLE001 - 执行器线程里必须收敛所有异常
            # 与首段同理：提问续跑也走同一条 _consume_stream，因此同样被空闲界与
            # 取消升级覆盖，断开后的原始异常不该被归类成 SYSTEM。
            self._finalize_segment_exception(run_id, error)

    # ---- WAITING_JOB 挂起、自动续跑与手动分离 ----
    def _enter_waiting_job(
        self,
        run_id: str,
        waiting_job: dict[str, Any],
    ) -> AgentRun:
        """Transition a run into WAITING_JOB after stream close & checkpoint persistence."""
        self._watchdog.disarm()
        job_id = str(waiting_job.get("job_id") or "").strip()
        source_id = str(waiting_job.get("source_id") or "").strip()
        stage = str(waiting_job.get("stage") or "queued").strip()
        return self.store.enter_waiting_job(
            run_id,
            job_id,
            message=f"Waiting for background job {job_id}.",
            data={
                "job_id": job_id,
                "source_id": source_id,
                "stage": stage,
            },
        )

    def _reconcile_waiting_job_if_terminal(self, run_id: str) -> None:
        """Guard against fast-finishing jobs that completed before WAITING_JOB was persisted."""
        try:
            run = self.store.get_run(run_id)
        except KeyError:
            return
        if run.status != AgentRunStatus.WAITING_JOB or not run.waiting_job_id:
            return
        try:
            job = self.job_manager.get_job(run.waiting_job_id)
        except JobNotFoundError:
            return
        if job.status in TERMINAL_JOB_STATUSES:
            self._on_background_job_terminal(job)

    def _on_background_job_event(self, event: dict[str, Any]) -> None:
        """Forward background_job_updated events onto any run currently waiting on that job."""
        job_id = str(event.get("job_id") or "").strip()
        if not job_id:
            return
        try:
            waiting_runs = self.store.find_runs_waiting_for_job(job_id)
        except Exception:
            return
        if not waiting_runs:
            return
        progress_dict = event.get("progress")
        raw_percent = (
            progress_dict.get("percent") if isinstance(progress_dict, dict) else None
        )
        percent = (
            int(raw_percent)
            if isinstance(raw_percent, (int, float)) and not isinstance(raw_percent, bool)
            else None
        )
        stage = str(event.get("stage") or "")
        status_str = str(event.get("status") or "")
        message = (
            str(progress_dict.get("message") or "")
            if isinstance(progress_dict, dict)
            else ""
        ) or f"Background job {job_id}: {status_str} ({stage})"
        for waiting_run in waiting_runs:
            with suppress(Exception):
                self.store.append_event(
                    waiting_run.run_id,
                    AgentEventType.BACKGROUND_JOB_UPDATED,
                    message=message,
                    progress=percent,
                    data=dict(event),
                )

    def _on_background_job_terminal(self, job: BackgroundJob) -> None:
        """Auto-resume any WAITING_JOB run whose awaited background job reached a terminal state."""
        if job.status not in TERMINAL_JOB_STATUSES:
            return
        try:
            waiting_runs = self.store.find_runs_waiting_for_job(job.job_id)
        except Exception:
            logger.exception("Failed to look up runs waiting on job %s", job.job_id)
            return
        if not waiting_runs:
            return
        payload = _job_resume_payload(job)
        for waiting_run in waiting_runs:
            try:
                self._resume_waiting_job_run(
                    waiting_run.run_id,
                    job_id=job.job_id,
                    resume_payload=payload,
                    transition_message=(
                        f"Background job {job.job_id} finished ({job.status.value}). Resuming run."
                    ),
                    event_data={
                        "job_id": job.job_id,
                        "job_status": job.status.value,
                        "detached": False,
                    },
                )
            except InvalidRunTransitionError:
                # Another thread (e.g. detach_job_wait or reconcile) already claimed this run.
                continue
            except Exception:
                logger.exception(
                    "Failed to auto-resume WAITING_JOB run %s for job %s",
                    waiting_run.run_id,
                    job.job_id,
                )

    def detach_job_wait(self, run_id: str) -> dict[str, Any]:
        """Immediately resume a WAITING_JOB run while letting its background job keep running."""
        run = self.store.get_run(run_id)
        if run.status != AgentRunStatus.WAITING_JOB:
            raise InvalidRunTransitionError(
                f"run {run_id} is not waiting on a background job ({run.status.value})"
            )
        job_id = run.waiting_job_id
        current_status = "unknown"
        if job_id:
            try:
                current_status = self.job_manager.get_job(job_id).status.value
            except JobNotFoundError:
                current_status = "unknown"
        detach_payload: dict[str, Any] = {
            "job_id": job_id,
            "status": current_status,
            "detached": True,
            "message": "User moved this job to background.",
        }
        resumed = self._resume_waiting_job_run(
            run_id,
            job_id=job_id,
            resume_payload=detach_payload,
            transition_message=(
                "User detached job wait. Resuming run while background job continues."
            ),
            event_data={
                "job_id": job_id,
                "job_status": current_status,
                "detached": True,
            },
        )
        return resumed.model_dump(mode="json")

    def _resume_waiting_job_run(
        self,
        run_id: str,
        *,
        job_id: str | None,
        resume_payload: dict[str, Any],
        transition_message: str,
        event_data: dict[str, Any] | None = None,
    ) -> AgentRun:
        """Atomically claim a WAITING_JOB run and submit checkpoint resume on the serial executor."""
        run = self.store.get_run(run_id)
        if run.status != AgentRunStatus.WAITING_JOB:
            raise InvalidRunTransitionError(
                f"run {run_id} is not in WAITING_JOB ({run.status.value})"
            )
        with self._thread_lock:
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
        adapter = self._ensure_adapter_for_run(run)
        checkpoint_id = run.checkpoint_id
        if not hasattr(adapter, "execute"):
            if not checkpoint_id:
                checkpoint_id = latest_checkpoint_id(adapter, run.thread_id, run_id)
            if not checkpoint_id:
                raise CheckpointMissingError(
                    f"run {run_id} has no checkpoint; resend the message to start a new run"
                )
        claimed = self.store.claim_resume_waiting_job(
            run_id,
            expected_job_id=job_id,
            message=transition_message,
            data=event_data,
        )
        with self._thread_lock:
            self._pending_resume_runs.add(run_id)
            self._running_run_id = run_id
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
            self._cancellations[run_id] = _CancellationGate()
        self._executor.submit(
            self._execute_job_resume,
            run_id,
            job_id,
            resume_payload,
            checkpoint_id,
        )
        return claimed

    def _open_stream_job_resume(
        self,
        adapter: Any,
        thread_id: str,
        context: WikiAgentContext,
        *,
        resume_payload: dict[str, Any],
        run_id: str,
        checkpoint_id: str | None,
    ) -> Any:
        """Resume a WAITING_JOB checkpoint with the JSON completion/detach payload."""
        serialized = json.dumps(resume_payload, ensure_ascii=False, default=str)
        if hasattr(adapter, "execute"):
            return adapter.execute(
                thread_id=thread_id,
                message=None,
                context=context,
                resume=resume_payload,
            )
        from langgraph.types import Command

        return adapter.stream(
            Command(resume=serialized),
            config={
                "configurable": {
                    "thread_id": checkpoint_state_key(thread_id, run_id),
                    "checkpoint_id": checkpoint_id,
                }
            },
            context=context,
            stream_mode=["messages", "updates", "custom"],
            subgraphs=True,
        )

    def _execute_job_resume(
        self,
        run_id: str,
        job_id: str | None,
        resume_payload: dict[str, Any],
        checkpoint_id: str | None,
    ) -> None:
        """Background-job resume segment executed on the serial agent worker thread."""
        run = self.store.get_run(run_id)
        thread_id = run.thread_id
        try:
            with log_context(run_id=run_id, thread_id=thread_id):
                self._execute_job_resume_bound(
                    run, job_id, resume_payload, checkpoint_id
                )
        finally:
            with self._thread_lock:
                self._pending_resume_runs.discard(run_id)
            self._finish_run_segment(run_id, thread_id)
            self._reconcile_waiting_job_if_terminal(run_id)

    def _execute_job_resume_bound(
        self,
        run: AgentRun,
        job_id: str | None,
        resume_payload: dict[str, Any],
        checkpoint_id: str | None,
    ) -> None:
        run_id = run.run_id
        thread_id = run.thread_id
        with self._thread_lock:
            self._pending_resume_runs.discard(run_id)
            self._running_run_id = run_id
            if run_id not in self._run_settings_snapshots:
                self._run_settings_snapshots[run_id] = self._live_cfg()
            self._cancellations.setdefault(run_id, _CancellationGate())
        adapter = self._ensure_adapter_for_run(run)
        self._equip_run_scope(run, resuming_job_id=job_id)
        context = self._context_for_run(run)
        try:
            stream = self._open_stream_job_resume(
                adapter,
                thread_id,
                context,
                resume_payload=resume_payload,
                run_id=run_id,
                checkpoint_id=checkpoint_id,
            )
            seen: set[tuple[str, AgentEventType]] = set()
            outcome = self._consume_stream(
                run_id,
                thread_id,
                stream,
                run.budget,
                started_at=time.monotonic() - run.usage.elapsed_seconds,
                seen=seen,
                adapter=adapter,
            )
            if outcome.question_pending:
                return
            if outcome.waiting_job is not None:
                self._enter_waiting_job(run_id, outcome.waiting_job)
                return
            with self._finalize_lock:
                self._finalize_stream_outcome(run_id, thread_id, outcome)
                try:
                    published = self._maybe_publish_pending_diff(run_id)
                except (GitCommandError, OSError, RunVersioningError):
                    published = False
                if published:
                    self._forced_lint_audit(run_id)
                self._maybe_auto_accept_pending_diff(run_id)
        except (_RunTimeoutError, AgentBudgetExceeded, AgentRetryLimitExceeded) as error:
            self._finalize_segment_exception(run_id, error)
        except Exception as error:  # noqa: BLE001
            self._finalize_segment_exception(run_id, error)


    def _iterate_safe(
        self,
        stream: Iterable[Any],
        budget: RunBudget,
        started_at: float,
        on_finish: Callable[[], None] | None = None,
    ) -> Generator[tuple[str, list[RuntimeSignal], int], None, None]:
        """Bound the stream, then run ``on_finish`` as iteration unwinds.

        The ``finally`` is the caller's accounting hook for the abort paths: a
        budget/timeout raise skips everything after the consumer's loop. On a
        plain ``break`` the generator is only closed at collection time, so the
        consumer must flush explicitly too -- hence the caller's once-guard.

        返回 Generator 而不是 Iterable：调用方必须能 ``close()`` 它。挂起段是从
        循环里 break 出去的，不显式关闭就要等 GC，那时 checkpoint 还没落盘，
        checkpoint 标识的回写与其后的续跑都读不到。
        """
        try:
            yield from self._iterate_bounded(stream, budget, started_at)
        finally:
            if on_finish is not None:
                on_finish()

    def _iterate_bounded(
        self,
        stream: Iterable[Any],
        budget: RunBudget,
        started_at: float,
    ) -> Iterable[tuple[str, list[RuntimeSignal], int]]:
        """Bound the stream by model-call budget and wall-clock timeout."""
        model_calls = 0
        seen_model_call_ids: set[str] = set()
        had_streamed_model_turn = False
        for item in stream:
            if time.monotonic() - started_at > max(
                budget.max_runtime_seconds, MAX_RUN_SECONDS_FLOOR
            ):
                raise _RunTimeoutError(
                    "run exceeded the wall-clock budget and was interrupted"
                )
            signals = (
                [item]
                if isinstance(item, RuntimeSignal)
                else _signals_from_stream_item(item)
            )
            if not signals:
                continue
            # Count one logical model response, not every streamed text chunk.
            model_ids = {
                signal.model_call_id
                for signal in signals
                if signal.model_call_id
                and signal.type in {
                    AgentEventType.MESSAGE_DELTA,
                    AgentEventType.REASONING_DELTA,
                    AgentEventType.TOOL_STARTED,
                    AgentEventType.FINAL_RESPONSE,
                    AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                }
            }
            new_model_ids = model_ids - seen_model_call_ids
            if model_ids:
                seen_model_call_ids.update(new_model_ids)
                model_calls += len(new_model_ids)
                if new_model_ids:
                    had_streamed_model_turn = True
            elif all(
                signal.type in {
                    AgentEventType.TOOL_COMPLETED,
                    AgentEventType.TOOL_FAILED,
                    AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    AgentEventType.JOB_WAIT_STARTED,
                    AgentEventType.BACKGROUND_JOB_UPDATED,
                    AgentEventType.PROGRESS,
                    AgentEventType.CONTEXT_COMPACTION_STARTED,
                    AgentEventType.CONTEXT_COMPACTION_COMPLETED,
                }
                for signal in signals
            ):
                if any(
                    signal.type in {
                        AgentEventType.TOOL_COMPLETED,
                        AgentEventType.TOOL_FAILED,
                        AgentEventType.TASK_CONFIRMATION_REQUIRED,
                        AgentEventType.JOB_WAIT_STARTED,
                    }
                    for signal in signals
                ):
                    had_streamed_model_turn = False
            elif all(signal.assembled_from_update for signal in signals):
                # Assembled model-node updates mirror tool_calls already
                # streamed with a model_call_id; only count when an adapter
                # emits updates without preceding streamed chunks.
                if not had_streamed_model_turn:
                    model_calls += 1
                    had_streamed_model_turn = True
            else:
                # Protocol adapters may not expose a model id; retain a safe
                # one-signal fallback for those adapters.
                model_calls += 1
            if model_calls > budget.max_model_calls:
                raise AgentBudgetExceeded(
                    f"run exceeded the model-call budget ({budget.max_model_calls})"
                )
            yield ("agent", signals, model_calls)

    # ---- 终结 ----
    def _finalize_unfinished(
        self,
        run_id: str,
        error_type: AgentErrorType,
        message: str,
        *,
        data: dict[str, Any] | None = None,
    ) -> AgentRun:

        # transition 一次写入状态 + 错误字段 + finished_at：任何时刻读到
        # UNFINISHED 的行都带完整信息；没有后续覆盖写，resume（claim）不会被
        # 迟到的写回退。
        current = self.store.get_run(run_id)
        run = self.store.transition(
            run_id,
            AgentRunStatus.UNFINISHED,
            error_type=error_type,
            error_message=message[:2000],
            message=f"Run paused: {message}. Resume to continue.",
            data={
                "reason": "budget_or_timeout",
                # 实时会话靠事件里的 retryable 点亮「重试」；规则与 run 视图同源。
                "retryable": outcome_retryable(
                    current, status=AgentRunStatus.UNFINISHED, error_type=error_type
                ),
                **(data or {}),
            },
            finished_at=datetime.now(UTC),
        )
        self._maintain_unfinished(run)
        self._notify_memory_settled(run_id)
        return run

    def _stopped_run_is_resumable(self, run: AgentRun) -> bool:
        """主动停止之后这个 run 还能不能续跑。

        必须与 ``resume()`` 的判定同构：协议型 adapter 没有图状态，续跑就是按原输入
        重放，不受载体约束；图路径则要问载体里有没有该 run 的状态。判定错了就会造出
        新的死结——落 ``unfinished`` 让 UI 给出「继续」、点下去必然
        ``CheckpointMissingError`` 409，那正是实测问题 A 的形状。

        调用时机有约束：``_rotate_agent_after_forced_close`` 会把 ``_built_adapter``
        置空，从而改变这里的答案，所以必须在轮换**之前**问。
        """
        adapter = self.adapter or self._built_adapter
        graph_path = adapter is None or not hasattr(adapter, "execute")
        if not graph_path:
            return True
        return self._run_checkpoint_is_resumable(run)

    def _finalize_user_stop(self, run_id: str) -> AgentRun:
        """主动停止的落点：可续跑落 ``unfinished``，续不了才落 ``cancelled``。

        "用户停止后继续"与崩溃恢复、提问态本应并列为可从 checkpoint
        续跑的中断三态，但实现一直把停止送进 ``CANCELLED`` —— 那是个后继集合为空的
        终态，于是图状态明明还在载体里（取消路径不删 checkpoint，
        ``delete_run_checkpoints`` 全仓只有 ``retry()`` 一个调用点），用户却没有任何
        出路。停止是暂停，不是销毁。

        ``error_type`` 刻意留空：``is_retryable_run`` 因此返回假，主动停止只给
        「继续」不给「重试」——重试会删掉状态键从头重放，那不是按下停止的人想要的。
        被动中断（TIMEOUT）带可重试的 error_type，「继续」与「重试」两条出路都在；
        预算暂停（BUDGET）按同一判定不可重试，只给「继续」。区分靠事件
        ``data.reason``，不靠新增 ``AgentErrorType``：停止不是错误。

        走 ``transition`` 而不是 ``finalize_run``：后者的终态集合不含 ``unfinished``。
        """
        run = self.store.get_run(run_id)
        if not self._stopped_run_is_resumable(run):
            return self.store.finalize_run(
                run_id,
                AgentRunOutcome(
                    status=AgentRunStatus.CANCELLED,
                    message=(
                        "Stopped by the user, but nothing was resumable, "
                        "so the run was cancelled."
                    ),
                ),
            )
        stopped = self.store.transition(
            run_id,
            AgentRunStatus.UNFINISHED,
            message="Run paused: stopped by the user. Resume to continue.",
            data={"reason": "user_stopped", "retryable": False},
            finished_at=datetime.now(UTC),
        )
        self._maintain_unfinished(stopped)
        self._notify_memory_settled(run_id)
        return stopped

    def _finish_failed(self, run_id: str, error: Exception) -> AgentRun:
        # 僵尸 worker 防改写：运行已被恢复/终结时不再落盘 FAILED
        current = self.store.get_run(run_id)
        if current.status not in {
            AgentRunStatus.RUNNING,
            AgentRunStatus.RETRYING,
        }:
            return current
        error_type = classify_agent_error(error)
        adapter = self.adapter or self._built_adapter
        graph_path = adapter is None or not hasattr(adapter, "execute")
        if (
            error_type == AgentErrorType.TIMEOUT
            and graph_path
            and self._run_checkpoint_is_resumable(current)
        ):
            return self._finalize_unfinished(
                run_id, AgentErrorType.TIMEOUT, str(error)[:2000]
            )
        failed = self.store.finalize_run(
            run_id,
            AgentRunOutcome(
                status=AgentRunStatus.FAILED,
                message=str(error)[:2000],
                error_type=error_type,
                error_message=str(error)[:2000],
                retryable=outcome_retryable(
                    current, status=AgentRunStatus.FAILED, error_type=error_type
                ),
            ),
        )
        self._notify_memory_settled(run_id)
        return failed

    # ---- pending diff 发布（审批单元 = 一行一次判定）----
    def _unit_id(self, run_id: str, index: int) -> str:
        return f"diff_{run_id}_{index}"

    def _resolve_publish_target(
        self, run: AgentRun
    ) -> tuple[str, int, str | None]:
        """Return (diff_id, unit_index, baseline_commit) for the next publish.

        审批单元边界 = 判定，不是发布：最新单元仍未判定时复用它的行（就地刷新）；
        已判定（或尚无任何单元）时新建序号 +1 的单元。两条分支的基线都经
        :meth:`_newer_unit_baseline` 取"段起始快照与既有基线中较新者"（B1）：
        重试/续跑段重锚后的快照更新时，用它把段间其他会话的提交挡在审批单元外；
        同段内快照不变，行为与旧链式规则一致。旧库中无序号的 ``diff_<run_id>``
        视为单元 1，不重编号。
        """
        units = sorted(
            self.store.list_pending_diffs(run_id=run.run_id, limit=500),
            key=lambda d: d.created_at,
        )
        if units:
            latest = units[-1]
            if latest.status == PendingDiffStatus.PENDING:
                index = self._unit_index(latest.diff_id, run.run_id, len(units))
                return (
                    latest.diff_id,
                    index,
                    self._newer_unit_baseline(run, latest.snapshot_commit),
                )
            last_index = self._unit_index(latest.diff_id, run.run_id, len(units))
            return (
                self._unit_id(run.run_id, last_index + 1),
                last_index + 1,
                self._newer_unit_baseline(run, latest.head_commit),
            )
        return self._unit_id(run.run_id, 1), 1, run.snapshot_commit

    def _newer_unit_baseline(self, run: AgentRun, head_commit: str | None) -> str | None:
        """New-unit baseline = the newer of segment-start snapshot and unit chain head.

        段开始重锚（B1）后，``run.snapshot_commit`` 晚于上一单元 head 意味着
        段间有其他提交：以它为基线才能把外来提交挡在审批单元之外；快照更旧
        （同段连续发布）时维持逐单元链式基线，避免把已判定内容再次装入。
        读不到祖先关系（非 git 工作区、git 异常）时保守退回链式基线。
        """
        anchor = run.snapshot_commit
        if anchor is None or anchor == head_commit:
            return head_commit
        if head_commit is None:
            return anchor
        git = self._git_executor()
        if git is None:
            return head_commit
        try:
            if anchor in set(git.commits_since(head_commit)):
                return anchor
        except GitCommandError:
            pass
        return head_commit

    def _unit_index(self, diff_id: str, run_id: str, fallback: int) -> int:
        """Parse the unit index from a diff id; legacy suffix-less rows are unit 1."""
        prefix = f"diff_{run_id}_"
        if diff_id.startswith(prefix) and diff_id[len(prefix):].isdigit():
            return int(diff_id[len(prefix):])
        if diff_id == f"diff_{run_id}":
            return 1
        return fallback

    def _resolved_revert_commits(self, run_id: str) -> frozenset[str]:
        """Revert commits produced by rejecting earlier units of this run.

        拒绝单元 N 会生成一串新 commit；它们物理上位于单元 N+1 的基线之后，
        但既不是 Agent 内容也不是系统维护提交，必须从后续单元的审批范围里排除，
        否则"拒绝单元 2"会把"拒绝单元 1 的回滚"再次回滚。
        """
        shas: set[str] = set()
        for diff in self.store.list_pending_diffs(run_id=run_id, limit=500):
            if diff.status == PendingDiffStatus.PENDING:
                continue
            recorded = diff.data.get("revert_commits") if isinstance(diff.data, dict) else None
            if isinstance(recorded, list):
                shas.update(str(item) for item in recorded)
        return frozenset(shas)

    def _unapproved_carryover_baseline(
        self, thread_id: str, current_snapshot: str | None
    ) -> tuple[bool, str | None, str | None]:
        """Carry forward an interrupted/cancelled run's unapproved commit baseline.

        When a user sends a follow-up repair message after a schema-blocked or
        unfinished run is cancelled, the cancelled run's unapproved commits still
        sit on HEAD (Invariant 2 forbids history rewrite). Recording its baseline
        lets the follow-up write run include those commits in a single approval
        unit while keeping pure read-only queries unaffected.
        """
        try:
            recent = self.store.list_runs(thread_id=thread_id, limit=1)
        except Exception:  # noqa: BLE001 - baseline lookup must not block run creation
            return False, None, None
        if not recent:
            return False, None, None
        previous = recent[0]
        prev_payload = (
            previous.task_payload if isinstance(previous.task_payload, dict) else {}
        )
        try:
            prev_diffs = self.store.list_pending_diffs(run_id=previous.run_id, limit=500)
        except Exception:  # noqa: BLE001
            return False, None, None
        if previous.status == AgentRunStatus.CANCELLED:
            if prev_diffs:
                latest_diff = sorted(prev_diffs, key=lambda d: d.created_at)[-1]
                if latest_diff.status == PendingDiffStatus.PENDING:
                    return False, None, None
                candidate = latest_diff.head_commit
            elif prev_payload.get("carryover_baseline_present") is True:
                carried = prev_payload.get("carryover_snapshot_commit")
                candidate = str(carried) if carried is not None else None
            else:
                candidate = previous.snapshot_commit
        elif (
            previous.status == AgentRunStatus.SUCCEEDED
            and not prev_diffs
            and prev_payload.get("carryover_baseline_present") is True
        ):
            carried = prev_payload.get("carryover_snapshot_commit")
            candidate = str(carried) if carried is not None else None
        else:
            return False, None, None
        if candidate == current_snapshot:
            return False, None, None
        git = self._git_executor()
        if git is None:
            return False, None, None
        try:
            if not git.has_commits():
                return False, None, None
            commits = git.commits_since(candidate)
            reverted = self._resolved_revert_commits(previous.run_id)
            unapproved = [
                sha
                for sha in commits
                if sha not in reverted and not self._is_system_maintenance_commit(git, sha)
            ]
        except GitCommandError:
            return False, None, None
        if not unapproved:
            return False, None, None
        return True, candidate, previous.run_id

    def _workspace_dirty_paths(self, git: GitExecutor) -> list[str]:
        """Worktree/index paths that differ from HEAD (porcelain v1, gitignore-aware)."""
        output = (
            git.status_porcelain_all()
            if hasattr(git, "status_porcelain_all")
            else git.run("status", "--porcelain")
        )
        return _porcelain_dirty_paths(output)

    def _expand_dirty_files(self, dirty: list[str]) -> list[str]:
        expanded: list[str] = []
        for raw_path in dict.fromkeys(dirty):
            rel = raw_path.replace("\\", "/").rstrip("/")
            if not rel:
                continue
            target = self.project_root / rel
            if target.is_dir():
                for child in sorted(target.rglob("*")):
                    if child.is_file():
                        expanded.append(child.relative_to(self.project_root).as_posix())
            else:
                expanded.append(rel)
        return list(dict.fromkeys(expanded))

    def _path_signature(self, rel_path: str) -> str:
        target = self.project_root / rel_path
        if not target.exists():
            return "MISSING"
        if target.is_dir():
            return "DIR"
        try:
            digest = hashlib.sha256()
            with target.open("rb") as handle:
                for chunk in iter(lambda: handle.read(65536), b""):
                    digest.update(chunk)
            return f"FILE:{digest.hexdigest()}"
        except OSError:
            return "UNREADABLE"

    def _capture_dirty_baseline(self, run_id: str) -> None:
        """Record pre-existing dirty/untracked files so read-only runs do not hijack them.

        Unborn repositories (no initial HEAD commit yet) intentionally keep an empty
        baseline so the first run still versions and gates the workspace scaffold.
        """
        git = self._git_executor()
        if git is None:
            return
        try:
            if git.current_head() is None:
                self._run_dirty_baselines[run_id] = {}
                return
            dirty = self._workspace_dirty_paths(git)
        except GitCommandError:
            self._run_dirty_baselines[run_id] = {}
            return
        files = self._versionable_paths(self._expand_dirty_files(dirty))
        if not files:
            self._run_dirty_baselines[run_id] = {}
            return
        self._run_dirty_baselines[run_id] = {
            path: self._path_signature(path) for path in files
        }

    def _untouched_baseline_paths(
        self, run_id: str, versionable_files: list[str]
    ) -> list[str]:
        baseline = self._run_dirty_baselines.get(run_id)
        if not baseline:
            return []
        untouched: list[str] = []
        for path in versionable_files:
            expected = baseline.get(path)
            if expected is not None and self._path_signature(path) == expected:
                untouched.append(path)
        return untouched

    def _uncommitted_agent_paths(self, run_id: str) -> list[str]:
        git = self._git_executor()
        if git is None:
            return []
        try:
            dirty = self._workspace_dirty_paths(git)
        except GitCommandError:
            return []
        files = self._versionable_paths(self._expand_dirty_files(dirty))
        untouched = set(self._untouched_baseline_paths(run_id, files))
        return [path for path in files if path not in untouched]

    def _ensure_run_versioned(self, run_id: str) -> None:
        """不变式 1 收口：run 不得带着未提交的工作区改动离开审批视野。

        发现代码可版本化的脏路径（排除系统维护文件与 run 启动前即已存在且未被
        本 run 修改的预置/外部脏文件）时，系统以确定性 message 代为 add + commit。
        """
        git = self._git_executor()
        if git is None:
            return
        try:
            dirty = self._workspace_dirty_paths(git)
        except GitCommandError:
            return  # 连 status 都读不到（非 git 工作区等），无从收口
        expanded = self._versionable_paths(self._expand_dirty_files(dirty))
        untouched = set(self._untouched_baseline_paths(run_id, expanded))
        if not [path for path in expanded if path not in untouched]:
            return
        try:
            with self._maintenance_lock:
                # 两个收口调用可能并发读到同一份脏区；串行段内重读，
                # 让后到者在已无版本化路径时直接返回，而不是撞上
                # "nothing to commit"。
                dirty = self._workspace_dirty_paths(git)
                expanded = self._versionable_paths(self._expand_dirty_files(dirty))
                untouched_list = self._untouched_baseline_paths(run_id, expanded)
                untouched_set = set(untouched_list)
                versionable = [path for path in expanded if path not in untouched_set]
                if not versionable:
                    return
                excludes = (
                    *_VERSION_EXCLUDE_PATHSPEC,
                    *(f":(exclude){path}" for path in untouched_list),
                )
                git.run("add", "--", ".", *excludes)
                git.run(
                    "commit",
                    "--only",
                    "-m",
                    f"wip(agent): auto-version uncommitted changes from run {run_id}",
                    "--",
                    ".",
                    *excludes,
                )
                committed_paths = versionable
                if hasattr(git, "commit_files"):
                    try:
                        actual_files = git.commit_files(git.current_head())
                        if actual_files:
                            committed_paths = actual_files
                    except GitCommandError:
                        pass
        except GitCommandError as error:
            raise RunVersioningError(
                f"run {run_id} finished with uncommitted changes that could not "
                f"be auto-committed: {error}"
            ) from error
        # publish 兜底路径调用时 run 可能已终态；进度事件只是尽力而为的可观测性。
        try:
            self.store.append_event(
                run_id,
                AgentEventType.PROGRESS,
                message=(
                    f"系统已自动提交 {len(committed_paths)} 个未提交文件以进入待确认 "
                    "diff 审批（不变式 1 收口）"
                ),
                data={"auto_versioned_paths": committed_paths},
            )
        except TerminalRunError:
            pass

    @staticmethod
    def _versionable_paths(dirty: list[str]) -> list[str]:
        return [
            path
            for path in dict.fromkeys(dirty)
            if path not in _SYSTEM_MAINTAINED_FILES and not _is_sensitive_path(path)
        ]

    def _emit_versioning_failure_event(
        self, run_id: str, error: RunVersioningError
    ) -> None:
        """B2：版本化收口失败时给出可操作指引，不让用户对着"已中断"没头绪。

        终端 run 上事件写入会被拒（TerminalRunError）：收口失败发生在已终态
        run 之后的尽力而为发布路径时，指引无处附着，静默放弃是接受的取舍。
        """
        try:
            self.store.append_event(
                run_id,
                AgentEventType.ERROR,
                message=(
                    "自动版本化失败：本段改动未能提交进 git，未进入待审 diff。"
                    "可关闭占用工作区的程序后重试该 run，或手动 git add + commit "
                    "后再继续/重试。"
                ),
                data={
                    "reason": "auto_version_failed",
                    "remediation": [
                        "关闭占用工作区索引（.git/index.lock）的程序后重试该 run",
                        "在工作区手动 git add + commit 后再继续/重试该 run",
                    ],
                    "detail": str(error)[:500],
                },
            )
        except TerminalRunError:
            pass

    def _collect_run_agent_diff(
        self, run_id: str, *, version_first: bool = True
    ) -> tuple[AgentRun, str, str | None, str, list[str], GitDiff] | None:
        """Collect the current publish unit's agent commits and diff without saving it.

        ``version_first``（B2）：收集前无条件先做不变式 1 收口，堵住"有提交但
        树仍脏"时脏文件游离在审批视野外的缺口。唯一例外是段尾兜底发布
        （``_finish_run_segment``）：它在串行门清空之后运行，契约是只读
        （``_wait_for_segment_finish`` 依赖此事实），且收口已由各终态收尾点
        完成，此时若再写 git 会与测试/用户的 git 操作撞 index.lock。
        """
        run = self.store.get_run(run_id)
        if run is None:
            return None
        git = self._git_executor()
        if git is None:
            return None
        diff_id, unit_index, baseline = self._resolve_publish_target(run)
        if version_first:
            # 不变式 1 双保险（B2）：干净树上幂等（只读一次 status）。
            self._ensure_run_versioned(run_id)
            run = self.store.get_run(run_id) or run
        try:
            commits = git.commits_since(baseline)
        except GitCommandError:
            return None
        if not commits:
            return None
        reverted = self._resolved_revert_commits(run.run_id)
        agent_commits = [
            sha
            for sha in commits
            if sha not in reverted and not self._is_system_maintenance_commit(git, sha)
        ]
        if not agent_commits:
            return None
        # 本 run 确实产出了新提交（非只读查询）且为首单元（含首单元待审就地刷新）时，
        # 若携带了前序被取消 run 未入审批的基线，则把前序未审提交一并纳入同一个审批单元（不变式 1）。
        if (
            isinstance(run.task_payload, dict)
            and run.task_payload.get("carryover_baseline_present") is True
            and unit_index == 1
        ):
            carried_raw = run.task_payload.get("carryover_snapshot_commit")
            carried_baseline = str(carried_raw) if carried_raw is not None else None
            carried_from = run.task_payload.get("carryover_from_run_id")
            combined_reverted = set(reverted)
            if isinstance(carried_from, str) and carried_from:
                combined_reverted.update(self._resolved_revert_commits(carried_from))
            try:
                carried_commits = git.commits_since(carried_baseline)
                expanded_commits = [
                    sha
                    for sha in carried_commits
                    if sha not in combined_reverted
                    and not self._is_system_maintenance_commit(git, sha)
                ]
                if expanded_commits:
                    baseline = carried_baseline
                    agent_commits = expanded_commits
            except GitCommandError:
                pass
        head = agent_commits[0]
        refs = frozenset({head})
        if baseline is not None:
            refs = frozenset({baseline, head})
        diff = git.diff_between(
            baseline,
            right=head,
            enabled_refs=refs,
            exclude_paths=tuple(sorted(_SYSTEM_MAINTAINED_FILES)),
        )
        if not diff.files and not diff.patch.strip():
            return None
        return run, diff_id, baseline, head, agent_commits, diff

    def _schema_gate_report(self, changed_paths: Iterable[str]) -> dict[str, Any] | None:
        """Run schema lint only when the diff touches the schema or wiki pages."""
        paths = [str(path).replace("\\", "/") for path in changed_paths]
        gated = [
            path
            for path in paths
            if path == "schema.md" or (path.startswith("wiki/") and path.endswith(".md"))
        ]
        if not gated:
            return None
        return inspect_projection(self.project_root, changed_paths=gated)

    @staticmethod
    def _gate_error_items(report: dict[str, Any], limit: int = 50) -> list[dict[str, Any]]:
        """Serializable error rows for run data and next-run repair context."""

        return [
            {
                "type": issue.get("type"),
                "page_path": issue.get("page_path"),
                "locator": issue.get("locator"),
                "detail": issue.get("detail"),
            }
            for issue in report.get("issues", [])
            if issue.get("severity") == "error"
        ][:limit]

    @staticmethod
    def _schema_gate_message(report: dict[str, Any]) -> str:
        errors = AgentRuntimeManager._gate_error_items(report, 50)
        first: dict[str, Any] = errors[0] if errors else {}
        location = first.get("page_path") or first.get("locator") or "schema"
        detail = first.get("detail") or "schema contract violation"
        message = (
            SCHEMA_GATE_ERROR_PREFIX
            + f"{report.get('error_count', 0)} issue(s); first: {location}: {detail}"
        )
        for issue in errors[1:9]:
            extra_location = issue.get("page_path") or issue.get("locator") or "schema"
            extra_detail = str(issue.get("detail") or "violation")
            message += f"; next: {extra_location}: {extra_detail}"
        message += (
            "; fix the listed pages and resume to re-check, or send the list"
            " back to the agent to repair"
        )
        return message[:2000]

    def _record_schema_gate_event(self, run_id: str, report: dict[str, Any]) -> None:
        errors = [
            issue
            for issue in report.get("issues", [])
            if issue.get("severity") == "error"
        ]
        self.store.append_event(
            run_id,
            AgentEventType.REVIEW_REQUIRED,
            message="Schema lint blocked pending diff.",
            data={
                "status": report.get("status"),
                "error_count": report.get("error_count", 0),
                "warning_count": report.get("warning_count", 0),
                "issues": [
                    {
                        "type": issue.get("type"),
                        "page_path": issue.get("page_path"),
                        "locator": issue.get("locator"),
                        "detail": issue.get("detail"),
                    }
                    for issue in errors[:20]
                ],
            },
        )

    def _previous_gate_issues(self, run: AgentRun) -> list[str]:
        """Issue lines from the thread's most recent schema-gate failure.

        The publish gate parks a run instead of failing it, so the next run in
        the same thread must be able to see why its predecessor was blocked.
        """

        try:
            runs = self.store.list_runs(thread_id=run.thread_id, limit=10)
        except Exception:  # noqa: BLE001 - context enrichment must never break a run
            return []
        for previous in runs:
            if previous.run_id == run.run_id:
                continue
            if previous.status == AgentRunStatus.SUCCEEDED:
                try:
                    if self.store.list_pending_diffs(run_id=previous.run_id, limit=1):
                        return []
                except Exception:  # noqa: BLE001
                    return []
                continue
            if previous.status not in {
                AgentRunStatus.UNFINISHED,
                AgentRunStatus.CANCELLED,
            }:
                continue
            if (
                previous.status == AgentRunStatus.UNFINISHED
                and not (previous.error_message or "").startswith(SCHEMA_GATE_ERROR_PREFIX)
            ):
                continue
            try:
                events = self.store.list_events(previous.run_id)
            except Exception:  # noqa: BLE001 - context enrichment must never break a run
                return []
            for event in reversed(events):
                data = event.data if isinstance(event.data, dict) else {}
                items = data.get("schema_gate_errors") or data.get("issues")
                if not isinstance(items, list) or not items:
                    continue
                lines: list[str] = []
                for item in items[:30]:
                    if not isinstance(item, dict):
                        continue
                    location = item.get("page_path") or item.get("locator") or "schema"
                    lines.append(f"{location}: {item.get('detail') or 'violation'}")
                if lines:
                    return lines
            return []
        return []

    def _schema_gate_before_success(self, run_id: str) -> bool:
        """Return False and park the run unfinished when changed pages violate schema."""
        collected = self._collect_run_agent_diff(run_id)
        if collected is None:
            return True
        _run, _diff_id, _baseline, _head, _commits, diff = collected
        report = self._schema_gate_report(diff.files)
        if report is None or int(report.get("error_count") or 0) == 0:
            return True
        self._record_schema_gate_event(run_id, report)
        self._finalize_unfinished(
            run_id,
            AgentErrorType.STRUCTURED_OUTPUT,
            self._schema_gate_message(report),
            data={"schema_gate_errors": self._gate_error_items(report)},
        )
        return False

    def _maybe_publish_pending_diff(
        self, run_id: str, *, version_first: bool = True
    ) -> bool:
        """Collect the run's newest commits into the current pending unit.

        Returns True when a pending diff was published or refreshed. System
        maintenance commits and earlier units' revert commits are excluded from
        both the commit list and the review patch. ``version_first=False`` 供段尾
        兜底发布使用（只读契约，见 :meth:`_collect_run_agent_diff`）。
        """
        run = self.store.get_run(run_id)
        if run is None:
            return False
        if run.status == AgentRunStatus.UNFINISHED and (
            run.error_message or ""
        ).startswith(SCHEMA_GATE_ERROR_PREFIX):
            return False
        collected = self._collect_run_agent_diff(run_id, version_first=version_first)
        if collected is None:
            return False
        run, diff_id, baseline, head, agent_commits, diff = collected
        report = self._schema_gate_report(diff.files)
        if report is not None and int(report.get("error_count") or 0) > 0:
            self._record_schema_gate_event(run_id, report)
            return False
        existing: PendingDiff | None = None
        try:
            candidate = self.store.get_pending_diff(diff_id)
            if candidate.status == PendingDiffStatus.PENDING:
                existing = candidate
        except KeyError:
            pass
        pending = PendingDiff(
            diff_id=diff_id,
            run_id=run.run_id,
            thread_id=run.thread_id,
            project_id=run.project_id,
            snapshot_commit=baseline,
            head_commit=head,
            commits=agent_commits,
            files=diff.files,
            insertions=diff.insertions,
            deletions=diff.deletions,
            # 同一 pending 单元在 question 挂起与续跑之间会被就地刷新多次；
            # data 里此前的维护标记（若有）必须活过刷新，否则重试线索丢失。
            data=existing.data if existing is not None else {},
        )
        # 确定性回退标题在发布时物化（提交 subject 要读 git，渲染时算不了）：
        # LLM 命名失败、无模型或本功能上线前的单元，列表也照旧可读。
        pending = pending.model_copy(
            update={
                "data": {
                    **pending.data,
                    "unit_title_fallback": self._naming.fallback_title(pending),
                }
            }
        )
        self.store.save_pending_diff(pending)
        self.store.set_run_pending_diff(run.run_id, pending.diff_id)
        # 命名是展示性元数据：后台单线程跑，失败只落字段与日志，不阻塞门禁。
        self._queue_unit_naming(pending)
        return True

    # ---- 系统维护（判定时维护 + 系统维护 commit）----
    def _run_maintenance(self, verdict: str, diff: PendingDiff) -> None:
        """Post-verdict maintenance for accept/reject; failures never block it."""
        if self._git_executor() is None:
            return
        with self._maintenance_lock:
            self._run_maintenance_locked(verdict, diff)

    def _run_maintenance_locked(self, verdict: str, diff: PendingDiff) -> None:
        parent_run_id = None
        try:
            run = self.store.get_run(diff.run_id)
            parent_run_id = run.parent_run_id
        except KeyError:
            pass
        try:
            if verdict == "accept":
                outcome = maintain_after_accept(
                    self.project_root,
                    run_id=diff.run_id,
                    parent_run_id=parent_run_id,
                    diff=diff,
                )
            else:
                outcome = maintain_after_reject(
                    self.project_root,
                    run_id=diff.run_id,
                    parent_run_id=parent_run_id,
                    diff=diff,
                )
        except Exception as error:  # noqa: BLE001 - 维护失败必须记录并留待重试
            self._mark_maintenance_failure(diff, verdict, error)
            return
        warning = take_maintenance_warning()
        try:
            marker: dict[str, Any] = {
                "status": "ok",
                "verdict": verdict,
                "commit": outcome.commit_sha,
            }
            if warning:
                # 外来暂存不再中止维护，但必须可见——用户需要知道
                # 自己的 staged 文件没有被系统动过。
                marker["foreign_staged"] = warning[:20]
            self.store.update_pending_diff(
                diff.diff_id,
                status=diff.status,
                resolution=diff.resolution,
                data={"maintenance": marker},
            )
        except Exception:
            pass
        self._record_maintenance_event(
            diff.run_id,
            verdict,
            diff_id=diff.diff_id,
            commit=outcome.commit_sha,
            foreign_staged=warning,
            auto=diff.data.get("resolved_by") == "auto",
        )

    def _mark_maintenance_failure(
        self, diff: PendingDiff, verdict: str, error: Exception
    ) -> None:
        try:
            self.store.update_pending_diff(
                diff.diff_id,
                status=diff.status,
                resolution=diff.resolution,
                data={
                    "maintenance": {
                        "status": "failed",
                        "verdict": verdict,
                        "error": str(error)[:500],
                    }
                },
            )
        except Exception:
            pass
        self._record_maintenance_event(
            diff.run_id, verdict, diff_id=diff.diff_id, error=error
        )

    def _maintain_unfinished(self, run: AgentRun) -> None:
        if self._git_executor() is None:
            return
        with self._maintenance_lock:
            self._maintain_unfinished_locked(run)

    def _maintain_unfinished_locked(self, run: AgentRun) -> None:
        try:
            outcome = maintain_after_unfinished(
                self.project_root,
                run_id=run.run_id,
                parent_run_id=run.parent_run_id,
                reason=str(run.error_message or run.error_type or "unfinished")[:200],
            )
        except Exception as error:  # noqa: BLE001
            self._record_maintenance_event(run.run_id, "unfinished", error=error)
            return
        self._record_maintenance_event(
            run.run_id, "unfinished", commit=outcome.commit_sha
        )

    def _forced_lint_audit(
        self,
        run_id: str,
        *,
        diff_id: str | None = None,
        changed_paths: list[str] | None = None,
    ) -> None:
        """Run-end forced lint snapshot appended to audit_report.md (record only)."""
        if self._git_executor() is None:
            return
        with self._maintenance_lock:
            self._forced_lint_audit_locked(
                run_id, diff_id=diff_id, changed_paths=changed_paths
            )

    def _forced_lint_audit_locked(
        self,
        run_id: str,
        *,
        diff_id: str | None = None,
        changed_paths: list[str] | None = None,
    ) -> None:
        try:
            run = self.store.get_run(run_id)
        except KeyError:
            return
        try:
            resolved_diff_id = diff_id
            resolved_paths = changed_paths
            if resolved_diff_id is None or resolved_paths is None:
                matching_diffs = [
                    item
                    for item in self.store.list_pending_diffs(limit=50)
                    if item.run_id == run_id
                ]
                latest_diff = matching_diffs[0] if matching_diffs else None
                if resolved_diff_id is None and latest_diff is not None:
                    resolved_diff_id = latest_diff.diff_id
                if resolved_paths is None:
                    resolved_paths = (
                        list(latest_diff.files) if latest_diff is not None else []
                    )
            report = inspect_projection(
                self.project_root,
                changed_paths=resolved_paths,
            )
            outcome = maintain_after_lint(
                self.project_root,
                run_id=run_id,
                parent_run_id=run.parent_run_id,
                report=report,
                diff_id=resolved_diff_id,
            )
        except Exception as error:  # noqa: BLE001
            self._record_maintenance_event(run_id, "lint", error=error)
            return
        self._record_maintenance_event(run_id, "lint", commit=outcome.commit_sha)

    def _record_maintenance_event(
        self,
        run_id: str,
        verdict: str,
        *,
        diff_id: str | None = None,
        commit: str | None = None,
        error: Exception | None = None,
        foreign_staged: list[str] | None = None,
        auto: bool = False,
    ) -> None:
        """Append a maintenance outcome event even after the run is terminal."""
        try:
            if error is not None:
                self.store.append_event(
                    run_id,
                    AgentEventType.PROGRESS,
                    message="Workspace maintenance failed; will retry on next run start.",
                    data={
                        "kind": "maintenance_failed",
                        "verdict": verdict,
                        "diff_id": diff_id,
                        "error": str(error)[:500],
                    },
                    allow_terminal=True,
                )
            else:
                message = "Workspace maintenance applied."
                data: dict[str, Any] = {
                    "kind": "maintenance",
                    "verdict": verdict,
                    "diff_id": diff_id,
                    "commit": commit,
                }
                if auto:
                    # 代判可辨：时间线回执据此选用"已自动接受"文案，而不是
                    # 让自动判定读起来像有人点过接受。
                    data["auto"] = True
                if foreign_staged:
                    # 可执行提示：外来暂存文件没有被系统提交，也不会被动过；
                    # 用户若不希望保留，需自行 unstage（系统不代替用户清 index）。
                    listing = ", ".join(sorted(foreign_staged)[:10])
                    suffix = (
                        ""
                        if len(foreign_staged) <= 10
                        else f" (+{len(foreign_staged) - 10} more)"
                    )
                    message = (
                        "Workspace maintenance applied; unrelated staged changes "
                        f"were left out of the system commit: {listing}{suffix}."
                    )
                    data["foreign_staged"] = sorted(foreign_staged)[:20]
                self.store.append_event(
                    run_id,
                    AgentEventType.PROGRESS,
                    message=message,
                    data=data,
                    allow_terminal=True,
                )
        except Exception:
            pass

    def _is_system_maintenance_commit(self, git: GitExecutor, sha: str) -> bool:
        """True when a commit subject matches the system maintenance prefix."""
        try:
            line = git.run("log", "--oneline", "-1", sha).strip()
        except GitCommandError:
            return False
        if " " not in line:
            return False
        return line.split(" ", 1)[1].startswith(MAINTENANCE_COMMIT_PREFIX)

    def _retry_failed_maintenance(self) -> None:
        """Best-effort retry of failed accept/reject maintenance at run start."""
        if self._git_executor() is None:
            return
        for diff in self.store.list_pending_diffs(limit=50):
            marker = diff.data.get("maintenance") if isinstance(diff.data, dict) else None
            if not isinstance(marker, dict) or marker.get("status") != "failed":
                continue
            verdict = marker.get("verdict")
            if verdict not in {"accept", "reject"}:
                continue
            try:
                self._run_maintenance(verdict, diff)
            except Exception:
                continue

    # ---- 内部工具 ----
    def _ensure_single_active_run(self) -> AgentRun | None:
        active_statuses = {
            AgentRunStatus.QUEUED,
            AgentRunStatus.RUNNING,
            AgentRunStatus.RETRYING,
            AgentRunStatus.UNFINISHED,
            AgentRunStatus.CANCELLING,
            AgentRunStatus.WAITING_CONFIRMATION,
            AgentRunStatus.WAITING_JOB,
        }
        for run in self.store.list_runs(limit=10_000):
            if run.status in active_statuses:
                return run
        return None

    def _claim_and_submit(
        self, run_id: str, status: AgentRunStatus, reason: str
    ) -> AgentRun:
        current = self._ensure_single_active_run()
        if current is not None and current.run_id != run_id:
            raise AgentRunInProgressError(
                f"another agent run is active: {current.run_id}"
            )
        if status == AgentRunStatus.RETRYING:
            claimed = self.store.claim_retry(
                run_id, snapshot_commit=self._git_snapshot()
            )
        else:
            raise InvalidRunTransitionError(f"unsupported claim status: {status}")
        with self._thread_lock:
            self._cancellations[run_id] = _CancellationGate()
        self._executor.submit(
            self._execute,
            claimed.run_id,
            claimed.thread_id,
            claimed.input_message,
            self._context_for_run(claimed),
            claimed.budget,
        )
        return claimed

    def _open_stream(
        self,
        adapter: Any,
        thread_id: str,
        messages_in: list[dict[str, Any]],
        context: WikiAgentContext,
        *,
        run_id: str,
    ) -> Any:
        """Normalize adapters: protocol objects (execute) or LangGraph graphs (stream)."""
        if hasattr(adapter, "execute"):
            # 协议型 adapter 没有图状态，继续用会话键。
            return adapter.execute(
                thread_id=thread_id, message=messages_in, context=context
            )
        # build_wiki_agent 返回的编译图：stream_mode=["messages","updates"]，
        # 输出交给 _signals_from_stream_item 归一化；输入必须是 dict 形状。
        # 图状态键是 run 作用域的，add_messages 不再跨 run 叠加。
        graph_input: Any = {"messages": messages_in}
        return adapter.stream(
            graph_input,
            config={
                "configurable": {
                    "thread_id": checkpoint_state_key(thread_id, run_id)
                }
            },
            # build_wiki_agent 声明了 context_schema=WikiAgentContext：图这一侧
            # 也得拿到同一份 run 上下文，否则只有协议型 adapter 看得见它。
            context=context,
            stream_mode=["messages", "updates", "custom"],
            subgraphs=True,
        )

    def _open_stream_continue(
        self,
        adapter: Any,
        thread_id: str,
        message: str,
        context: WikiAgentContext,
        *,
        run_id: str,
    ) -> Any:
        """从该 run 的 checkpoint 续跑，不重放 transcript。

        图 adapter 用 ``None`` 输入在自己的作用域键上继续；协议型 adapter 没有图
        状态，只能按原输入重新执行（调用方已保证不会重复落用户消息）。
        """
        if hasattr(adapter, "execute"):
            return adapter.execute(
                thread_id=thread_id, message=message, context=context
            )
        return adapter.stream(
            None,
            config={
                "configurable": {
                    "thread_id": checkpoint_state_key(thread_id, run_id)
                }
            },
            context=context,
            stream_mode=["messages", "updates", "custom"],
            subgraphs=True,
        )

    def propose_workspace_edit(self, path: str, content: str) -> AgentRun:
        """APP 受控编辑：合成 workspace_edit run，写入文件、提交并生成 pending diff。

        接受后保留提交，拒绝后由现有 revert 语义回滚该次编辑。
        """
        from cellwiki.services.path_guard import PathGuardError, validate_workspace_path

        class _WorkspaceEditSchemaError(ValueError):
            """Schema gate rejected propose_workspace_edit before git commit."""

        if len(content) > 400_000:
            raise ValueError("content exceeds the 400000-char edit limit")
        try:
            target = validate_workspace_path(self.project_root, path)
        except PathGuardError as error:
            raise ValueError(str(error)) from None
        if not target.is_file():
            raise ValueError(f"file does not exist: {path}")
        if target.suffix.lower() not in {".md", ".txt"}:
            raise ValueError("only .md and .txt files can be edited")
        rel_posix = target.relative_to(self.project_root).as_posix()
        if rel_posix in _SYSTEM_MAINTAINED_FILES:
            raise ValueError(
                f"system-maintained file cannot be edited directly: {rel_posix}"
            )
        thread_id = "thread_workspace_edits"
        self.store.create_thread(thread_id)
        run = AgentRun(
            run_id=_new_run_id(),
            thread_id=thread_id,
            project_id="cellwiki",
            status=AgentRunStatus.QUEUED,
            input_message=f"workspace edit: {path}",
            snapshot_commit=self._git_snapshot(),
            task_kind="workspace_edit",
            model_role="system",
            budget=RunBudget(),
            created_at=datetime.now(UTC),
        )
        previous_bytes = target.read_bytes()
        committed = False
        with self._finalize_lock:
            self._admit_run(run, request_id=None)
            self.store.transition(
                run.run_id, AgentRunStatus.RUNNING, message="Applying workspace edit."
            )
            try:
                normalized_content = content.replace("\r\n", "\n").replace("\r", "\n")
                target.write_text(normalized_content, encoding="utf-8", newline="\n")
                report = self._schema_gate_report([rel_posix])
                if report is not None and int(report.get("error_count") or 0) > 0:
                    target.write_bytes(previous_bytes)
                    self._record_schema_gate_event(run.run_id, report)
                    raise _WorkspaceEditSchemaError(self._schema_gate_message(report))
                git = self._git_executor()
                if git is None:
                    raise ValueError("workspace is not a git repository")
                git.run("add", rel_posix)
                git.run("commit", "-m", f"workspace edit: {path}")
                committed = True
                if self._maybe_publish_pending_diff(run.run_id):
                    self._forced_lint_audit(run.run_id)
            except Exception as error:
                if not committed:
                    with suppress(OSError):
                        target.write_bytes(previous_bytes)
                error_type = (
                    AgentErrorType.STRUCTURED_OUTPUT
                    if isinstance(error, _WorkspaceEditSchemaError)
                    else AgentErrorType.SYSTEM
                )
                msg = str(error)
                self.store.finalize_run(
                    run.run_id,
                    AgentRunOutcome(
                        status=AgentRunStatus.FAILED,
                        message=msg[:500],
                        error_type=error_type,
                        error_message=msg[:2000],
                        retryable=outcome_retryable(
                            run, status=AgentRunStatus.FAILED, error_type=error_type
                        ),
                    ),
                )
                raise
        self.store.finalize_run(
            run.run_id,
            AgentRunOutcome(
                status=AgentRunStatus.SUCCEEDED,
                message="Edit staged for approval.",
            ),
        )
        # 该路径的发布（:3986 一带）早于终态落定，代判只能在 finalize 之后。
        self._maybe_auto_accept_pending_diff(run.run_id)
        self._notify_memory_settled(run.run_id)
        return self.store.get_run(run.run_id)

    def _attachment_manifest(self, run: AgentRun) -> list[dict[str, Any]]:
        """Build the run-scoped attachment manifest injected into Layer B."""
        records = {item["attachment_id"]: item for item in self.store.list_attachments(run.thread_id)}
        manifest: list[dict[str, Any]] = []
        for attachment_id in dict.fromkeys(run.attachment_ids):
            record = records.get(attachment_id)
            if not record:
                continue
            manifest.append(
                {
                    "attachment_id": attachment_id,
                    "original_name": record.get("original_name"),
                    "media_type": record.get("media_type"),
                    "size_bytes": record.get("size_bytes"),
                    "text_available": bool(record.get("text_available")),
                    "est_tokens": int(record.get("est_tokens") or 0),
                    "path": record.get("path"),
                    "extracted_path": record.get("extracted_path"),
                    "preview": record.get("preview"),
                }
            )
        return manifest

    def resolve_attachment_path(self, thread_id: str, attachment_id: str) -> Path | None:
        """Resolve one thread-scoped attachment file; None when not owned by the thread."""
        if self.store.get_attachment(thread_id, attachment_id) is None:
            return None
        return AttachmentFileStore(self.project_root).path_for(thread_id, attachment_id)

    def _git_status_text(self) -> str | None:
        """Short git status for Layer B / R1 (guarded; empty workspace tolerated)."""
        if not self.project_root.exists():
            return None
        try:
            from cellwiki.services.workspace import ensure_workspace

            ensure_workspace(self.project_root)
            status = GitExecutor(self.project_root).run("status", "--short")
            return (status or "")[:1_500] or None
        except Exception:
            return None

    def _open_page_snapshot(self, page_id: str | None) -> dict | None:
        """Layer B：打开页面仅取元数据 + 大纲（不注入整页内容）。"""
        if not page_id:
            return None
        try:
            from cellwiki.api.reader import WikiReader

            return WikiReader(self.project_root).read_page(page_id)
        except Exception:
            return None

    def _git_snapshot(self) -> str | None:
        git = self._git_executor()
        if git is None:
            return None
        try:
            return git.current_head() if git.has_commits() else None
        except GitCommandError:
            return None

    def _git_executor(self) -> GitExecutor | None:
        if self._git is None:
            if not (self.project_root / ".git").exists():
                return None
            self._git = GitExecutor(self.project_root)
        return self._git

    def close(self) -> None:
        self._memory_job_stop.set()
        if self._memory_job_thread is not None:
            self._memory_job_thread.join(timeout=2.0)
        # 先让看门狗立刻断开在飞的模型连接：shutdown(wait=True) 要等 worker 退栈，而
        # 挂起的流式读不退栈——不断开就是无限期等待。实测那个停在 cancelling 上 8.5
        # 小时的 run 最后是靠强杀 sidecar 才收敛的，正是因为这里会一直等下去。
        with self._thread_lock:
            running = self._running_run_id
        if running is not None:
            self._watchdog.escalate(running, 0.0)
        self._executor.shutdown(wait=True)
        with suppress(Exception):
            self._unsub_job_events()
        with suppress(Exception):
            self._unsub_job_terminal()
        if self._owns_job_manager:
            with suppress(Exception):
                self.job_manager.close(wait=True, cancel_running=True)
        # 命名任务不做等待：它可能正卡在 20 秒超时的模型调用上，
        # 而关闭路径不能因此被拖住（cancel_futures 只清掉还没开跑的）。
        self._naming_executor.shutdown(wait=False, cancel_futures=True)
        self._watchdog.stop()
        if self.adapter is not None and hasattr(self.adapter, "close"):
            self.adapter.close()


def _new_run_id() -> str:
    return f"run_{datetime.now(UTC).strftime('%Y%m%d%H%M%S')}_{uuid.uuid4().hex[:8]}"
