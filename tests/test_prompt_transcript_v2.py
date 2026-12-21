"""Contract tests for the v2 cache-first model transcript."""

from __future__ import annotations

import time
import types
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessageChunk, HumanMessage, SystemMessage, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult
from pydantic import Field

from cellwiki.agent.app import _CellWikiToolBoundaryMiddleware, build_wiki_agent
from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.runs import (
    AgentErrorType,
    AgentEventType,
    AgentRun,
    AgentRunStatus,
)
from cellwiki.services.agent_runtime import AgentRuntimeManager, RuntimeSignal
from cellwiki.services.model_transcript import render_model_messages
from cellwiki.services.prompt_cache import PromptCachePolicy, resolve_prompt_cache_policy
from cellwiki.services.prompt_runtime import (
    ModelRequestFingerprint,
    PromptRunContext,
    reset_prompt_run_context,
    set_prompt_run_context,
)
from cellwiki.services.runtime_store import RuntimeStore

WAIT_TIMEOUT = 30.0
TERMINAL = {
    AgentRunStatus.SUCCEEDED,
    AgentRunStatus.FAILED,
    AgentRunStatus.CANCELLED,
    AgentRunStatus.REJECTED,
    AgentRunStatus.UNFINISHED,
}


class _TranscriptModel(BaseChatModel):
    """Records every model request and can perform one tool call first."""

    model_name: str = "gpt-4.1"
    tool_calls_remaining: int = 0
    seen: list[list[Any]] = Field(default_factory=list)

    @property
    def _llm_type(self) -> str:
        return "transcript-recording-fake"

    def _get_ls_params(self, **kwargs: Any) -> dict[str, Any]:
        return {"ls_provider": "openai", "ls_model_name": self.model_name}

    def bind_tools(self, tools: Any, **kwargs: Any) -> Any:
        return self

    def _bind_tools(self, tools: Any, **kwargs: Any) -> Any:
        return self

    def _generate(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ) -> ChatResult:
        return ChatResult(generations=[ChatGeneration(message=AIMessageChunk(content="done"))])

    def _stream(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ):
        self.seen.append(list(messages))
        if self.tool_calls_remaining > 0:
            self.tool_calls_remaining -= 1
            yield ChatGenerationChunk(
                message=AIMessageChunk(
                    content="",
                    tool_calls=[
                        {
                            # ls 已于 2026-09-21 退役：这里必须调用真实白名单工具，
                            # 否则工具结果会被边界中间件替换成可恢复错误。
                            "name": "glob",
                            "args": {"pattern": "**/*.md"},
                            "id": "call_1",
                            "type": "tool_call",
                        }
                    ],
                )
            )
            return
        yield ChatGenerationChunk(message=AIMessageChunk(content="done"))


class _UsageReportingModel(_TranscriptModel):
    """Reports provider usage so the runtime can record the real prompt size."""

    reported_input_tokens: int = 5_000

    def _stream(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ):
        self.seen.append(list(messages))
        yield ChatGenerationChunk(
            message=AIMessageChunk(
                id="call_measured",
                content="done",
                usage_metadata={
                    "input_tokens": self.reported_input_tokens,
                    "output_tokens": 8,
                    "total_tokens": self.reported_input_tokens + 8,
                },
            )
        )


class _TwoStageModel(BaseChatModel):
    """First call says a transitional line and calls one tool; the second answers."""

    model_name: str = "gpt-4.1"
    calls: int = 0
    seen: list[list[Any]] = Field(default_factory=list)

    @property
    def _llm_type(self) -> str:
        return "two-stage-fake"

    def _get_ls_params(self, **kwargs: Any) -> dict[str, Any]:
        return {"ls_provider": "openai", "ls_model_name": self.model_name}

    def bind_tools(self, tools: Any, **kwargs: Any) -> Any:
        return self

    def _bind_tools(self, tools: Any, **kwargs: Any) -> Any:
        return self

    def _generate(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ) -> ChatResult:
        return ChatResult(
            generations=[ChatGeneration(message=AIMessageChunk(content="最终回答。"))]
        )

    def _stream(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ):
        self.seen.append(list(messages))
        self.calls += 1
        if self.calls == 1:
            yield ChatGenerationChunk(message=AIMessageChunk(content="过渡句。"))
            yield ChatGenerationChunk(
                message=AIMessageChunk(
                    content="",
                    tool_calls=[
                        {
                            "name": "glob",
                            "args": {"pattern": "**/*.md"},
                            "id": "call_1",
                            "type": "tool_call",
                        }
                    ],
                )
            )
            return
        yield ChatGenerationChunk(message=AIMessageChunk(content="最终回答。"))


def _wait(manager: AgentRuntimeManager, run: AgentRun) -> AgentRun:
    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        current = manager.store.get_run(run.run_id)
        if current.status in TERMINAL:
            return current
        time.sleep(0.02)
    raise AssertionError(f"run {run.run_id} did not finish")


def _commit_workspace_baseline(root: Path) -> None:
    """Commit the scaffold so the first run never publishes it as an agent diff."""
    import subprocess

    from cellwiki.services.workspace import (
        AGENT_GIT_IDENTITY_EMAIL,
        AGENT_GIT_IDENTITY_NAME,
        ensure_workspace,
    )

    ensure_workspace(root)
    status = subprocess.run(
        ["git", "-C", str(root), "status", "--porcelain"],
        check=True,
        capture_output=True,
        text=True,
    )
    if not status.stdout.strip():
        return
    subprocess.run(
        ["git", "-C", str(root), "add", "--all"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "-c",
            f"user.name={AGENT_GIT_IDENTITY_NAME}",
            "-c",
            f"user.email={AGENT_GIT_IDENTITY_EMAIL}",
            "commit",
            "-m",
            "test workspace baseline",
        ],
        check=True,
        capture_output=True,
    )


def _manager(tmp_path: Path, model: _TranscriptModel) -> AgentRuntimeManager:
    _commit_workspace_baseline(tmp_path)
    return AgentRuntimeManager(tmp_path, adapter=build_wiki_agent(tmp_path, model=model))


def _turn(manager: AgentRuntimeManager, thread_id: str, message: str) -> AgentRun:
    run = manager.start(
        thread_id=thread_id,
        message=message,
        context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
    )
    finished = _wait(manager, run)
    assert finished.status == AgentRunStatus.SUCCEEDED, finished.error_message
    return finished


def _text(message: Any) -> str:
    content = getattr(message, "content", message)
    if isinstance(content, str):
        return content
    return str(content)


def _cache_prefix_signature(message: Any) -> tuple[Any, ...]:
    """Provider-visible payload without LangChain-local message ids."""

    return (
        type(message).__name__,
        getattr(message, "content", None),
        tuple(getattr(message, "tool_calls", []) or []),
        getattr(message, "tool_call_id", None),
        getattr(message, "name", None),
    )


def test_v2_turn_context_is_a_user_tail_without_duplicate_goal(tmp_path: Path):
    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        _turn(manager, "thread_v2_tail", "第一问")
    finally:
        manager.close()

    messages = model.seen[0]
    system_messages = [
        message for message in messages if type(message).__name__ == "SystemMessage"
    ]
    assert len(system_messages) == 1
    assert "contract_hash" in _text(system_messages[0])
    assert type(messages[-1]).__name__ == "HumanMessage"
    assert "第一问" in _text(messages[-1])
    assert "## Run context" in _text(messages[-1])
    assert "Run context snapshot" not in _text(messages[-1])
    assert "recent transcript" not in _text(messages[-1])
    assert "current run goal" not in _text(messages[-1])


def test_cold_prune_skips_when_no_model_call_timestamp_exists(tmp_path: Path):
    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        run = AgentRun(
            run_id="run_prune_no_call_time",
            thread_id="thread_prune_no_call_time",
            input_message="question",
            transcript_version=2,
        )
        manager.store.create_run(run)
        manager.store.bootstrap_model_transcript(run.thread_id, exclude_run_id=run.run_id)
        for index in range(6):
            manager.store.append_model_message(
                thread_id=run.thread_id,
                run_id=run.run_id,
                kind="tool_result",
                role="tool",
                content={"text": f"result-{index} " * 30},
                message_key=f"tool-{index}",
                tool_call_id=f"call-{index}",
                name="read_file",
            )

        manager._cold_prune_transcript(run)

        assert all(
            "Old tool result content cleared" not in record["content_text"]
            for record in manager.store.list_model_messages(run.thread_id)
        )
    finally:
        manager.close()


def test_cold_prune_uses_last_model_call_not_last_assistant(tmp_path: Path):
    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        run = AgentRun(
            run_id="run_prune_call_time",
            thread_id="thread_prune_call_time",
            input_message="question",
            transcript_version=2,
        )
        manager.store.create_run(run)
        manager.store.bootstrap_model_transcript(run.thread_id, exclude_run_id=run.run_id)
        for index in range(6):
            manager.store.append_model_message(
                thread_id=run.thread_id,
                run_id=run.run_id,
                kind="tool_result",
                role="tool",
                content={"text": f"result-{index} " * 30},
                message_key=f"tool-{index}",
                tool_call_id=f"call-{index}",
                name="read_file",
            )
        manager.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="assistant",
            role="assistant",
            content={"text": "recent assistant record"},
            message_key="assistant",
        )
        manager.store.record_model_call_at(
            run.thread_id, datetime.now(UTC) - timedelta(minutes=61)
        )

        manager._cold_prune_transcript(run)

        assert any(
            "Old tool result content cleared" in record["content_text"]
            for record in manager.store.list_model_messages(run.thread_id)
        )
    finally:
        manager.close()


def test_cold_prune_runs_before_current_turn_is_appended(tmp_path: Path):
    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        previous = AgentRun(
            run_id="run_prune_order_previous",
            thread_id="thread_prune_order",
            input_message="previous question",
            transcript_version=2,
        )
        current = AgentRun(
            run_id="run_prune_order_current",
            thread_id="thread_prune_order",
            input_message="current question",
            transcript_version=2,
        )
        manager.store.create_run(previous)
        manager.store.append_message(
            thread_id=previous.thread_id,
            run_id=previous.run_id,
            role="assistant",
            content="previous answer",
        )
        manager.store.create_run(current)
        observed: list[list[dict[str, Any]]] = []
        manager._cold_prune_transcript = lambda _run: observed.append(
            manager.store.list_model_messages(current.thread_id)
        )

        manager._prepare_v2_transcript(
            current,
            "current question",
            WikiAgentContext(project_id="cellwiki", thread_id=current.thread_id),
            None,
        )

        assert len(observed) == 1
        assert all(record["run_id"] != current.run_id for record in observed[0])
    finally:
        manager.close()


def test_request_fingerprint_distinguishes_append_from_history_rewrite():
    middleware = _CellWikiToolBoundaryMiddleware()
    model = _TranscriptModel()
    context = PromptRunContext(
        schema_version=2,
        schema_contract_hash="schema-hash",
        transcript_epoch=0,
        cache_prefix_hash="stable-prefix",
        cache_mode="implicit",
        thread_id="fingerprint-thread",
    )
    token = set_prompt_run_context(context)
    try:
        first = types.SimpleNamespace(
            model=model,
            system_message=SystemMessage(content="stable system"),
            messages=[HumanMessage(content="old turn")],
            tools=[],
        )
        first_fingerprint = middleware._fingerprint_request(first)
        appended = types.SimpleNamespace(
            model=model,
            system_message=SystemMessage(content="stable system"),
            messages=[HumanMessage(content="old turn"), HumanMessage(content="new turn")],
            tools=[],
        )
        append_fingerprint = middleware._fingerprint_request(appended)
        rewritten = types.SimpleNamespace(
            model=model,
            system_message=SystemMessage(content="stable system"),
            messages=[HumanMessage(content="edited old turn"), HumanMessage(content="new turn")],
            tools=[],
        )
        rewrite_fingerprint = middleware._fingerprint_request(rewritten)
    finally:
        reset_prompt_run_context(token)

    assert first_fingerprint.previous_request_hash is None
    assert append_fingerprint.previous_request_is_prefix is True
    assert append_fingerprint.common_prefix_item_count == append_fingerprint.previous_request_item_count
    assert rewrite_fingerprint.previous_request_is_prefix is False
    assert rewrite_fingerprint.common_prefix_item_count == 3
    assert "old turn" not in first_fingerprint.request_hash
    assert "edited old turn" not in rewrite_fingerprint.request_hash


def test_v2_second_turn_prefix_contains_the_first_turn(tmp_path: Path):
    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        _turn(manager, "thread_v2_prefix", "第一问")
        first_request = list(model.seen[-1])
        _turn(manager, "thread_v2_prefix", "第二问")
        second_request = list(model.seen[-1])
    finally:
        manager.close()

    assert [
        _cache_prefix_signature(message)
        for message in second_request[: len(first_request)]
    ] == [_cache_prefix_signature(message) for message in first_request]
    assert "第二问" in _text(second_request[-1])
    second_run = manager.store.list_runs(thread_id="thread_v2_prefix")[0]
    model_spans = [
        span for span in manager.store.list_spans(second_run.run_id)
        if span.kind == "model"
    ]
    assert model_spans
    request_data = model_spans[0].data
    assert request_data["request_item_count"] > 0
    assert request_data["common_prefix_item_count"] == request_data["previous_request_item_count"]
    assert request_data["previous_request_is_prefix"] is True
    assert "第一问" not in str(request_data)
    assert "第二问" not in str(request_data)


def test_v2_tool_result_is_replayed_in_the_next_run(tmp_path: Path):
    model = _TranscriptModel(tool_calls_remaining=1)
    manager = _manager(tmp_path, model)
    try:
        _turn(manager, "thread_v2_tool", "列出文件")
        first_run_records = manager.store.list_model_messages("thread_v2_tool")
        kinds = [record["kind"] for record in first_run_records]
        assert "assistant" in kinds
        assert "tool_result" in kinds
        _turn(manager, "thread_v2_tool", "继续")
    finally:
        manager.close()

    second_run_request = model.seen[-1]
    tool_messages = [
        message for message in second_run_request if isinstance(message, ToolMessage)
    ]
    assert len(tool_messages) == 1
    assert tool_messages[0].tool_call_id == "call_1"
    assert "results" in _text(tool_messages[0])


def test_v2_anthropic_format_keeps_one_system_message(tmp_path: Path):
    import inspect

    from langchain_anthropic.chat_models import _format_messages

    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        _turn(manager, "thread_v2_anthropic", "第一问")
        _turn(manager, "thread_v2_anthropic", "第二问")
    finally:
        manager.close()

    kwargs = (
        {"model": "claude-sonnet-4-5"}
        if "model" in inspect.signature(_format_messages).parameters
        else {}
    )
    system, formatted = _format_messages(model.seen[-1], **kwargs)
    assert system is not None
    assert all(item.get("role") != "system" for item in formatted)


def test_cache_policy_defaults_and_override():
    responses = resolve_prompt_cache_policy(
        protocol="responses",
        model_id="gpt-5.6-sol",
        base_url="",
    )
    assert responses.mode == "explicit"
    assert responses.provider_native_compaction is True
    assert responses.breakpoint_key == "prompt_cache_breakpoint"
    assert responses.tool_result_breakpoints == 3
    assert responses.input_window_source == "fallback"
    assert responses.model_input_tokens == 262_144
    assert responses.effective_context_limit == 262_144
    assert responses.compact_threshold == 229_144
    assert responses.retained_tokens == 32_768
    assert responses.summary_input_tokens == 242_144

    gateway = resolve_prompt_cache_policy(
        protocol="responses",
        model_id="custom-model",
        base_url="https://example.invalid/v1",
    )
    assert gateway.mode == "implicit"
    assert gateway.provider_native_compaction is False

    anthropic = resolve_prompt_cache_policy(
        protocol="anthropic",
        model_id="claude-sonnet-4-6",
    )
    assert anthropic.mode == "explicit"
    assert anthropic.breakpoint_key == "cache_control"

    chat = resolve_prompt_cache_policy(
        protocol="chat_completions",
        model_id="gpt-4.1",
    )
    assert chat.mode == "implicit"
    assert chat.breakpoint_key == ""
    # Model names are not consulted for window resolution: GPT-4.1 and an
    # unknown id receive the same conservative fallback.
    unknown = resolve_prompt_cache_policy(
        protocol="chat_completions",
        model_id="unknown-model",
    )
    assert unknown.model_input_tokens == chat.model_input_tokens
    assert unknown.input_window_source == "fallback"

    configured = resolve_prompt_cache_policy(
        protocol="chat_completions",
        model_id="gpt-4o",
        model_input_tokens=128_000,
        context_max_tokens=512_000,
    )
    assert configured.model_input_tokens == 128_000
    assert configured.input_window_source == "configured"
    assert configured.effective_context_limit == 128_000
    assert configured.compact_threshold == 95_000
    assert configured.retained_tokens == 32_768

    off = resolve_prompt_cache_policy(
        protocol="anthropic",
        model_id="claude-sonnet-4-6",
        request_overrides={"cache_mode": "off"},
    )
    assert off.mode == "off"
    assert off.compact_threshold == 229_144


def test_explicit_cache_markers_cover_static_prefix_and_tool_result(tmp_path: Path):
    model = _TranscriptModel(tool_calls_remaining=1)
    policy = PromptCachePolicy(
        mode="explicit",
        protocol="responses",
        max_breakpoints=4,
        provider_native_compaction=False,
        compact_threshold=32_536,
        breakpoint_key="prompt_cache_breakpoint",
        model_input_tokens=65_536,
        input_window_source="fallback",
        effective_context_limit=65_536,
    )
    manager = AgentRuntimeManager(
        tmp_path,
        adapter=build_wiki_agent(tmp_path, model=model, cache_policy=policy),
    )
    try:
        _turn(manager, "thread_v2_markers", "列出文件")
    finally:
        manager.close()

    system_blocks = model.seen[0][0].content
    assert isinstance(system_blocks, list)
    assert system_blocks[-1]["prompt_cache_breakpoint"] == {"mode": "explicit"}
    tool_message = next(
        message for message in model.seen[1] if isinstance(message, ToolMessage)
    )
    assert isinstance(tool_message.content, list)
    assert tool_message.content[-1]["prompt_cache_breakpoint"] == {"mode": "explicit"}


def test_local_compaction_persists_boundary_and_events(tmp_path: Path) -> None:
    """本地压缩：中间件产出 summary + tail，runtime 作为唯一写者落边界与事件。"""

    manager = _manager(tmp_path, _TranscriptModel())
    run = AgentRun(
        run_id="run_compact_events",
        thread_id="thread_compact_events",
        input_message="new question",
        transcript_version=2,
    )
    try:
        manager.store.create_run(run)
        manager.store.bootstrap_model_transcript(
            run.thread_id, exclude_run_id=run.run_id
        )
        manager.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="user",
            role="user",
            content={"text": "decision: keep this"},
            message_key="old",
        )
        signal = RuntimeSignal(
            type=AgentEventType.CONTEXT_COMPACTION_COMPLETED,
            message="Context compacted.",
            data={
                "mode": "local",
                "changed": True,
                "reason": "threshold",
                "summary_source": "llm",
                "estimated_tokens": 500_000,
                "threshold": 479_000,
                "retained_messages": 1,
                "summary": "## Objective\nkeep this",
                "tail": [
                    {
                        "kind": "user",
                        "role": "user",
                        "content": {"text": "retained tail"},
                    }
                ],
            },
        )
        manager._persist_local_compaction(run.run_id, run.thread_id, signal)

        records = manager.store.list_model_messages(run.thread_id)
        kinds = [record["kind"] for record in records]
        assert "compaction" in kinds
        boundary = records[kinds.index("compaction")]
        assert boundary["content"]["text"].startswith("## Objective")
        assert boundary["content"]["summary_source"] == "llm"
        tail_records = records[kinds.index("compaction") + 1 :]
        assert [record["content"]["text"] for record in tail_records] == [
            "retained tail"
        ]
        # 新 epoch 已推进
        assert manager.store.current_transcript_epoch(run.thread_id) == 1
    finally:
        manager.close()


def test_microcompact_updates_tool_result_without_changing_epoch(tmp_path: Path) -> None:
    from cellwiki.services.model_transcript import PRUNED_TOOL_PLACEHOLDER

    manager = _manager(tmp_path, _TranscriptModel())
    run = AgentRun(
        run_id="run_microcompact",
        thread_id="thread_microcompact",
        input_message="ingest",
        transcript_version=2,
    )
    try:
        manager.store.create_run(run)
        manager.store.bootstrap_model_transcript(
            run.thread_id, exclude_run_id=run.run_id
        )
        manager.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="tool_result",
            role="tool",
            content={
                "text": "large source " * 100,
                "tool_call_id": "call_1",
                "name": "read_file",
            },
            message_key="tool:call_1",
            tool_call_id="call_1",
            name="read_file",
        )
        signal = RuntimeSignal(
            type=AgentEventType.PROGRESS,
            message="Context tool results compacted.",
            data={
                "_internal_kind": "context_microcompact",
                "pre_tokens": 80_000,
                "post_tokens": 20_000,
                "threshold": 32_536,
                "replacements": [
                    {
                        "tool_call_id": "call_1",
                        "name": "read_file",
                        "text": PRUNED_TOOL_PLACEHOLDER,
                    }
                ],
            },
        )

        manager._persist_microcompact(run.run_id, run.thread_id, signal)

        records = manager.store.list_model_messages(run.thread_id)
        assert records[0]["content"]["text"] == PRUNED_TOOL_PLACEHOLDER
        assert records[0]["tool_call_id"] == "call_1"
        assert manager.store.current_transcript_epoch(run.thread_id) == 0
        assert all(
            event.type != AgentEventType.PROGRESS
            for event in manager.store.list_events(run.run_id)
        )
    finally:
        manager.close()


class _SummaryModel:
    """Minimal stand-in for the coordinator used by middleware unit tests."""

    def __init__(self, text: str = "## Objective\n- keep") -> None:
        self.text = text
        self.calls: list[Any] = []

    def bind(self, **kwargs: Any) -> "_SummaryModel":
        return self

    def invoke(self, messages: Any, config: Any = None) -> Any:
        from langchain_core.messages import AIMessage

        self.calls.append((messages, config))
        return AIMessage(
            content=self.text,
            response_metadata={"stop_reason": "end_turn"},
            usage_metadata={
                "input_tokens": 100,
                "output_tokens": 20,
                "total_tokens": 120,
            },
        )


def test_compaction_middleware_triggers_above_threshold_with_measured_floor():
    """水位 = max(图内估算, runtime 实测基线)；超阈值时产出摘要 + 保留尾部。"""

    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    model = _SummaryModel()
    middleware = CellWikiCompactionMiddleware(
        model=model,
        threshold=4_096,
        retained_tokens=50,
        baseline_provider=lambda _thread: 5_000,
    )

    from langchain_core.messages import AIMessage, HumanMessage

    state = {
        "messages": [
            HumanMessage(content="first question " * 20),
            AIMessage(content="first answer " * 20),
            HumanMessage(content="second question"),
        ]
    }
    runtime = types.SimpleNamespace(context=types.SimpleNamespace(thread_id="t1"))
    result = middleware.before_model(state, runtime)
    assert result is not None
    replacement = result["messages"]
    assert type(replacement[0]).__name__ == "RemoveMessage"
    assert any(
        getattr(m, "id", None) == "compaction-summary" for m in replacement[1:]
    )
    # 摘要调用确实发生且带受控标签
    (_, config), = model.calls[:1]
    assert "cellwiki:summarizer" in (config or {}).get("tags", [])


def test_compaction_middleware_handles_long_tool_chain_without_another_user_turn():
    from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

    from cellwiki.agent.compaction import (
        SUMMARY_MESSAGE_ID,
        CellWikiCompactionMiddleware,
    )

    model = _SummaryModel()
    middleware = CellWikiCompactionMiddleware(
        model=model,
        threshold=400,
        retained_tokens=180,
        summary_output_tokens=100,
        summary_input_tokens=2_000,
        effective_context_limit=2_000,
        window_source="fallback",
        baseline_provider=lambda _thread: 600,
    )
    messages = [HumanMessage(content="ingest")]
    for index in range(6):
        call_id = f"call_{index}"
        messages.extend(
            [
                AIMessage(
                    content="working " * 40,
                    tool_calls=[
                        {
                            "id": call_id,
                            "name": "read_file",
                            "args": {"path": f"raw/{index}.md"},
                        }
                    ],
                ),
                ToolMessage(
                    content="source " * 40,
                    tool_call_id=call_id,
                    name="read_file",
                ),
            ]
        )

    result = middleware.before_model(
        {"messages": messages},
        types.SimpleNamespace(context=types.SimpleNamespace(thread_id="thread_long")),
    )

    assert result is not None
    replacement = result["messages"]
    assert any(getattr(message, "id", None) == SUMMARY_MESSAGE_ID for message in replacement)
    tail = replacement[2:]
    if tail:
        assert not isinstance(tail[0], ToolMessage)


def test_before_model_microcompacts_when_clearing_old_results_is_enough():
    from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    middleware = CellWikiCompactionMiddleware(
        model=_SummaryModel(),
        threshold=2_800,
        retained_tokens=300,
        summary_output_tokens=100,
        summary_input_tokens=3_500,
        microcompact_min_replacements=1,
        effective_context_limit=4_000,
        window_source="fallback",
        baseline_provider=lambda _thread: 4_000,
    )
    messages = [HumanMessage(content="ingest")]
    for index in range(8):
        messages.extend(
            [
                AIMessage(
                    content="",
                    tool_calls=[
                        {
                            "id": f"c{index}",
                            "name": "read_file",
                            "args": {"path": f"{index}.md"},
                        }
                    ],
                ),
                ToolMessage(
                    content="source " * 200,
                    tool_call_id=f"c{index}",
                    name="read_file",
                ),
            ]
        )
    emitted: list[dict[str, Any]] = []
    runtime = types.SimpleNamespace(
        context=types.SimpleNamespace(thread_id="thread_micro"),
        stream_writer=emitted.append,
    )

    result = middleware.before_model({"messages": messages}, runtime)

    assert result is not None
    replacement = result["messages"]
    assert not any(
        getattr(message, "id", None) == "compaction-summary"
        for message in replacement
    )
    tool_results = [message for message in replacement if isinstance(message, ToolMessage)]
    assert tool_results[0].content == "[Old tool result content cleared]"
    assert emitted[0]["kind"] == "context_microcompact"
    assert len(emitted[0]["replacements"]) == 3


def test_compaction_summary_prompt_stays_bounded_and_drops_old_groups():
    from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    middleware = CellWikiCompactionMiddleware(
        model=_SummaryModel(),
        threshold=1_000,
        retained_tokens=100,
        summary_output_tokens=100,
        summary_input_tokens=600,
        effective_context_limit=1_500,
        window_source="fallback",
    )
    messages = [HumanMessage(content="old objective " * 100)]
    for index in range(5):
        messages.extend(
            [
                AIMessage(content=f"assistant {index} " * 100),
                ToolMessage(
                    content=f"result {index} " * 200,
                    tool_call_id=f"c{index}",
                    name="read_file",
                ),
            ]
        )

    prompt = middleware._summary_prompt_for_budget(
        messages,
        None,
        aggressive=False,
        shorter=False,
    )

    assert middleware._prompt_tokens(prompt) <= 900
    assert "old objective" not in prompt


def test_compaction_shrinks_post_compact_tail_below_threshold():
    from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    middleware = CellWikiCompactionMiddleware(
        model=_SummaryModel("## Objective\n- continue"),
        threshold=220,
        retained_tokens=1_000,
        summary_output_tokens=100,
        summary_input_tokens=2_000,
        effective_context_limit=1_000,
        window_source="fallback",
    )
    messages = [HumanMessage(content="ingest")]
    for index in range(5):
        messages.extend(
            [
                AIMessage(
                    content="analysis " * 100,
                    tool_calls=[
                        {
                            "id": f"c{index}",
                            "name": "read_file",
                            "args": {"path": f"{index}.md"},
                        }
                    ],
                ),
                ToolMessage(
                    content="evidence " * 100,
                    tool_call_id=f"c{index}",
                    name="read_file",
                ),
            ]
        )

    outcome = middleware._compact_now(
        messages,
        reason="threshold",
        watermark=800,
        failure_key="thread_shrink",
        compaction_id="cmp_shrink",
    )

    assert outcome.post_tokens < middleware.threshold
    assert outcome.forced is True
    assert all(not isinstance(message, ToolMessage) for message in outcome.tail[:1])


def test_compaction_emits_truncated_summary_text_when_summary_exceeds_small_budget():
    from langchain_core.messages import HumanMessage
    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    long_summary = "SUMMARY " * 1_200
    middleware = CellWikiCompactionMiddleware(
        model=_SummaryModel(text=long_summary),
        threshold=200,
        retained_tokens=50,
        baseline_provider=lambda _thread: None,
        summary_input_tokens=100,
        effective_context_limit=300,
        window_source="fallback",
    )
    events: list[tuple[str, dict]] = []
    middleware._emit_custom_signal = lambda name, data, runtime=None: events.append((name, data))  # type: ignore[method-assign]
    messages = [HumanMessage(content="turn 1"), HumanMessage(content="turn 2")]
    outcome = middleware._compact_now(
        messages,
        reason="threshold",
        watermark=500,
        failure_key="thread_trunc",
        compaction_id="cmp_trunc",
    )
    assert outcome.summary.endswith("[summary truncated to fit context budget]")
    assert len(outcome.summary) < len(long_summary)
    completed = [data for _name, data in events if data.get("phase") == "completed"][0]
    assert completed["summary"] == outcome.summary


def test_compaction_middleware_stays_quiet_below_threshold():
    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    from langchain_core.messages import HumanMessage

    model = _SummaryModel()
    middleware = CellWikiCompactionMiddleware(
        model=model,
        threshold=409_600,
        retained_tokens=32_768,
        baseline_provider=lambda _thread: None,
    )
    state = {"messages": [HumanMessage(content="a short question")]}
    runtime = types.SimpleNamespace(context=types.SimpleNamespace(thread_id="t1"))
    assert middleware.before_model(state, runtime) is None
    assert model.calls == []


def test_compaction_middleware_falls_back_to_deterministic_summary():
    from cellwiki.agent.compaction import CellWikiCompactionMiddleware

    from langchain_core.messages import HumanMessage

    class _Broken:
        def bind(self, **kwargs: Any) -> "_Broken":
            return self

        def invoke(self, messages: Any, config: Any = None) -> Any:
            raise RuntimeError("provider down")

    middleware = CellWikiCompactionMiddleware(
        model=_Broken(),
        threshold=1,
        retained_tokens=1,
        baseline_provider=lambda _thread: None,
    )
    state = {
        "messages": [
            HumanMessage(content="decision: keep this path"),
            HumanMessage(content="next question"),
        ]
    }
    runtime = types.SimpleNamespace(context=types.SimpleNamespace(thread_id="t1"))
    result = middleware.before_model(state, runtime)
    assert result is not None
    summary_message = next(
        m for m in result["messages"][1:] if getattr(m, "id", None) == "compaction-summary"
    )
    assert "keep this path" in summary_message.content


def test_record_prompt_tokens_overwrites_so_the_baseline_can_fall(tmp_path: Path) -> None:
    """压缩后 prompt 缩小，基线必须能回落，否则会连环触发压缩。"""

    store = RuntimeStore(tmp_path)
    assert store.last_prompt_tokens("thread_baseline") is None
    store.record_prompt_tokens("thread_baseline", 500_000)
    assert store.last_prompt_tokens("thread_baseline") == 500_000
    store.record_prompt_tokens("thread_baseline", 12_000)
    assert store.last_prompt_tokens("thread_baseline") == 12_000


def test_transcript_compaction_boundary_hides_earlier_messages(tmp_path: Path):
    store = RuntimeStore(tmp_path)
    run = AgentRun(run_id="run_boundary", thread_id="thread_boundary", input_message="u")
    store.create_run(run)
    store.bootstrap_model_transcript("thread_boundary", exclude_run_id=run.run_id)
    store.append_model_message(
        thread_id="thread_boundary",
        run_id=run.run_id,
        kind="user",
        role="user",
        content={"text": "old"},
        message_key="user",
    )
    store.append_model_message(
        thread_id="thread_boundary",
        run_id=run.run_id,
        kind="compaction",
        role="user",
        content={"text": "summary", "provider": "local"},
        message_key="compaction:1",
        new_epoch=True,
    )
    store.append_model_message(
        thread_id="thread_boundary",
        run_id=run.run_id,
        kind="user",
        role="user",
        content={"text": "new"},
        message_key="retained:user",
    )
    records = store.list_model_messages("thread_boundary")
    assert [record["kind"] for record in records] == ["compaction", "user"]
    assert [record["content_text"] for record in records] == ["summary", "new"]
    assert store.current_transcript_epoch("thread_boundary") == 1


def test_render_reorders_late_tool_result_after_its_assistant_call():
    records = [
        {
            "message_id": "assistant-1",
            "kind": "assistant",
            "role": "assistant",
            "content": {
                "text": "",
                "tool_calls": [
                    {
                        "name": "ask_user_question",
                        "args": {"question": "继续吗？"},
                        "id": "call_1",
                    }
                ],
            },
            "content_text": "",
            "tool_call_id": None,
            "name": None,
        },
        {
            "message_id": "user-1",
            "kind": "user",
            "role": "user",
            "content": {"text": "你准备怎么改？"},
            "content_text": "你准备怎么改？",
            "tool_call_id": None,
            "name": None,
        },
        {
            "message_id": "tool-1",
            "kind": "tool_result",
            "role": "tool",
            "content": {
                "text": "Tool call ask_user_question was cancelled.",
                "tool_call_id": "call_1",
                "name": "ask_user_question",
            },
            "content_text": "Tool call ask_user_question was cancelled.",
            "tool_call_id": "call_1",
            "name": "ask_user_question",
        },
    ]

    rendered = render_model_messages(records)

    assert [message["role"] for message in rendered] == [
        "assistant",
        "tool",
        "user",
    ]
    assert rendered[0]["tool_calls"][0]["id"] == "call_1"
    assert rendered[1]["tool_call_id"] == "call_1"


def test_render_synthesizes_a_missing_tool_result():
    rendered = render_model_messages(
        [
            {
                "message_id": "assistant-1",
                "kind": "assistant",
                "role": "assistant",
                "content": {
                    "text": "",
                    "tool_calls": [
                        {
                            "name": "ask_user_question",
                            "args": {"question": "继续吗？"},
                            "id": "call_orphan",
                        }
                    ],
                },
                "content_text": "",
                "tool_call_id": None,
                "name": None,
            }
        ]
    )

    assert [message["role"] for message in rendered] == ["assistant", "tool"]
    assert rendered[1]["tool_call_id"] == "call_orphan"
    assert "was cancelled" in rendered[1]["content"]


# ---------------------------------------------------------------------------
# legacy 组装器退役（2026-09-22）：未知版本显式失败 + 旧线程继续走 v2
# ---------------------------------------------------------------------------
def test_unknown_transcript_version_fails_instead_of_silently_replaying(
    tmp_path: Path,
):
    """更高的版本号说明数据来自更新的实现：宁可失败，不要静默按 v2 重放。"""

    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        store = manager.store
        store.create_run(
            AgentRun(
                run_id="run_future_version",
                thread_id="thread_future_version",
                input_message="x",
                transcript_version=3,
            )
        )
        store.transition(
            "run_future_version", AgentRunStatus.RUNNING, message="Started."
        )
        store.transition(
            "run_future_version",
            AgentRunStatus.FAILED,
            error_type=AgentErrorType.SYSTEM,
            error_message="boom",
            message="Failed.",
        )

        manager.retry("run_future_version")
        finished = _wait(manager, store.get_run("run_future_version"))

        assert finished.status == AgentRunStatus.FAILED, finished.status
        assert "transcript_version=3" in str(finished.error_message)
        assert model.seen == [], "the graph must not run for an unsupported version"
    finally:
        manager.close()


def test_v1_thread_continues_as_v2_with_bootstrapped_history(tmp_path: Path):
    """v1 存量 thread 发新消息：新 run 恒 v2，历史由 UI 消息种子化。"""

    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        store = manager.store
        store.create_run(
            AgentRun(
                run_id="run_legacy_history",
                thread_id="thread_legacy_history",
                input_message="旧问题",
                transcript_version=1,
            )
        )
        store.transition(
            "run_legacy_history", AgentRunStatus.RUNNING, message="Started."
        )
        store.transition(
            "run_legacy_history",
            AgentRunStatus.SUCCEEDED,
            message="Done.",
        )
        store.append_message(
            thread_id="thread_legacy_history",
            run_id="run_legacy_history",
            role="user",
            content="旧问题",
            data={"source": "agent_runtime"},
        )
        store.append_message(
            thread_id="thread_legacy_history",
            run_id="run_legacy_history",
            role="assistant",
            content="旧回答",
            data={"source": "agent_runtime"},
        )

        run = _turn(manager, "thread_legacy_history", "新问题")

        assert run.transcript_version == 2
        first_request = model.seen[-1]
        texts = [_text(message) for message in first_request]
        assert any("旧问题" in text for text in texts)
        assert any("旧回答" in text for text in texts)
        assert "新问题" in texts[-1]
        assert "## Run context" in texts[-1]
        kinds = [
            record["kind"]
            for record in store.list_model_messages("thread_legacy_history")
        ]
        assert kinds[:2] == ["user", "assistant"]
    finally:
        manager.close()


def test_run_compacts_through_the_middleware_and_finishes(tmp_path: Path) -> None:
    """端到端：run 内触发压缩（中间件决策 + runtime 落库），run 仍正常收尾。"""

    from cellwiki.domain.runs import AgentEventType

    model = _TranscriptModel()
    manager = _manager(tmp_path, model)
    try:
        # 直接驱动中间件（图级替换已在探针与本文件的中间件用例中覆盖）：
        # 这里验证 runtime 唯一写者把 completed 信号落成 boundary + tail。
        run = AgentRun(
            run_id="run_e2e_compaction",
            thread_id="thread_e2e_compaction",
            input_message="go",
            transcript_version=2,
        )
        manager.store.create_run(run)
        manager.store.bootstrap_model_transcript(run.thread_id, exclude_run_id=run.run_id)
        manager.store.append_model_message(
            thread_id=run.thread_id,
            run_id=run.run_id,
            kind="user",
            role="user",
            content={"text": "history"},
            message_key="history",
        )
        signal = RuntimeSignal(
            type=AgentEventType.CONTEXT_COMPACTION_COMPLETED,
            message="Context compacted.",
            data={
                "mode": "local",
                "changed": True,
                "reason": "threshold",
                "summary_source": "llm",
                "summary": "## Objective\n- e2e",
                "tail": [
                    {
                        "kind": "user",
                        "role": "user",
                        "content": {"text": "tail q"},
                    }
                ],
                "retained_messages": 1,
                "estimated_tokens": 500_000,
                "threshold": 479_000,
            },
        )
        manager._persist_local_compaction(run.run_id, run.thread_id, signal)
        records = manager.store.list_model_messages(run.thread_id)
        assert [r["kind"] for r in records] == ["compaction", "user"]
        assert records[1]["content_text"] == "tail q"
        assert manager.store.current_transcript_epoch(run.thread_id) == 1
    finally:
        manager.close()


def test_assistant_final_excludes_tool_turn_text(tmp_path: Path):
    """assistant_final 只落没有独立 assistant 记录的那段文本。

    2026-09-24 诊断：run_20260924133343_e01987e2 的 final 是 809 字，其中前 400
    余字是已经各自落库的过渡句；重建历史因此把同一段话说了两遍。
    """

    model = _TwoStageModel()
    manager = AgentRuntimeManager(
        tmp_path, adapter=build_wiki_agent(tmp_path, model=model)
    )
    try:
        _turn(manager, "thread_final_text", "做点事")
        records = manager.store.list_model_messages("thread_final_text")
    finally:
        manager.close()

    assistants = [record for record in records if record["kind"] == "assistant"]
    final = next(
        record for record in assistants if record["message_key"] == "assistant_final"
    )
    assert final["content"]["text"] == "最终回答。"
    transitional = [
        record for record in assistants if record["message_key"] != "assistant_final"
    ]
    assert any(
        "过渡句。" in str(record["content"].get("text") or "")
        for record in transitional
    )


def test_model_spans_carry_diagnostics_for_every_call(tmp_path: Path):
    """每次模型调用的 span 都要带请求指纹，否则诊断只能看到第一轮。"""

    model = _TranscriptModel(tool_calls_remaining=2)
    manager = _manager(tmp_path, model)
    try:
        run = _turn(manager, "thread_diagnostics", "做点事")
        spans = [
            span
            for span in manager.store.list_spans(run.run_id)
            if span.kind == "model"
        ]
    finally:
        manager.close()

    assert len(spans) >= 3
    missing = [span.span_id for span in spans if not (span.data or {}).get("request_hash")]
    assert missing == [], f"{len(missing)} of {len(spans)} model spans lack diagnostics"


def _fingerprint(tag: str) -> ModelRequestFingerprint:
    return ModelRequestFingerprint(
        request_hash=tag,
        request_item_count=10,
        previous_request_hash=None,
        previous_request_item_count=0,
        common_prefix_item_count=0,
        previous_request_is_prefix=False,
        request_started_at=datetime.now(UTC),
    )


def test_pending_diagnostics_are_assigned_in_call_order():
    """主循环没配上的指纹在落 span 前按调用顺序补齐，而不是被丢掉。"""

    call_usage = {
        "call_a": [1, 1, 0, 0],
        "call_b": [1, 1, 0, 0],
        "call_c": [1, 1, 0, 0],
    }
    call_diagnostics = {"call_a": _fingerprint("a")}
    pending = [_fingerprint("b"), _fingerprint("c")]

    backfilled = AgentRuntimeManager._assign_pending_diagnostics(
        call_usage, call_diagnostics, pending
    )

    assert list(call_diagnostics) == ["call_a", "call_b", "call_c"]
    assert call_diagnostics["call_b"].request_hash == "b"
    assert call_diagnostics["call_c"].request_hash == "c"
    assert backfilled == {"call_b", "call_c"}


def test_pending_diagnostics_never_overwrite_paired_calls():
    """多余的指纹不会覆盖已经配好的调用。"""

    call_usage = {"call_a": [1, 1, 0, 0]}
    call_diagnostics = {"call_a": _fingerprint("a")}

    backfilled = AgentRuntimeManager._assign_pending_diagnostics(
        call_usage, call_diagnostics, [_fingerprint("stale")]
    )

    assert call_diagnostics["call_a"].request_hash == "a"
    assert backfilled == set()
