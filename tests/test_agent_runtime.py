# =============================================================================
# 智能体运行时测试 —— 工作区版运行的契约测试
# =============================================================================
# 覆盖：run 生命周期（成功/失败/重试/取消）、预算门控、事件与用量持久化、
# 会话上下文注入、线程删除、流信号解析，以及 unfinished / 继续 /
# 超时预算与严格串行门禁的契约测试。
# =============================================================================

from __future__ import annotations

import threading
import time
from dataclasses import replace
from pathlib import Path
from typing import Any, Iterable
import pytest
from datetime import UTC, datetime

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import (
    AIMessage,
    AIMessageChunk,
    ToolMessage,
)
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult

from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.model_providers import ResolvedModelSpec
from cellwiki.domain.pending_diff import PendingDiffStatus
from tests.schema_helpers import (
    invalid_cell_type_page,
    minimal_schema_contract,
    valid_cell_type_page,
)
from cellwiki.services.git_executor import GitExecutor
from cellwiki.domain.runs import (
    AgentErrorType,
    AgentEventType,
    AgentRun,
    AgentRunStatus,
    RunBudget,
)
from cellwiki.services.agent_runtime import (
    AgentRunInProgressError,
    InvalidRunTransitionError,
    AgentRuntimeManager,
    RuntimeSignal,
    _ConsumeOutcome,
    _signals_from_stream_item,
    _new_run_id,
    classify_agent_error,
    is_retryable_run,
)


class ScriptedAdapter:
    """Small framework-free adapter used to verify CellWiki's own runtime contract."""

    def __init__(self, scripts: list[list[RuntimeSignal] | Exception]):
        self.scripts = scripts
        self.calls: list[object] = []
        self.thread_ids: list[str] = []
        self.contexts: list[WikiAgentContext] = []

    def execute(self, *, thread_id: str, message, context) -> Iterable[RuntimeSignal]:
        self.thread_ids.append(thread_id)
        self.calls.append(message)
        self.contexts.append(context)
        script = self.scripts.pop(0)
        if isinstance(script, Exception):
            raise script
        yield from script

    def close(self) -> None:
        return None


class BlockingAdapter:
    def __init__(self):
        self.release = threading.Event()

    def execute(self, *, thread_id: str, message, context) -> Iterable[RuntimeSignal]:
        self.release.wait(timeout=2)
        yield RuntimeSignal(type=AgentEventType.PROGRESS, progress=50)
        yield RuntimeSignal(type=AgentEventType.MESSAGE_DELTA, message="完成")

    def close(self) -> None:
        self.release.set()


def _context(thread_id: str = "thread_test") -> WikiAgentContext:
    return WikiAgentContext(project_id="cellwiki", thread_id=thread_id)


# 这些等待跨后台线程做真实的 git/SQLite/图执行工作。桌面同时跑 dev server + sidecar
# 时，WAITING_CONFIRMATION 一类状态转移实测要 5-11s，写死的 5s 墙会误报失败
# （HEAD 上同样复现），统一放宽到同一个常量。
WAIT_TIMEOUT = 20.0


def _wait_for_status(
    manager: AgentRuntimeManager,
    run_id: str,
    statuses: set[AgentRunStatus],
    timeout: float = WAIT_TIMEOUT,
):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        run = manager.store.get_run(run_id)
        if run.status in statuses:
            return run
        time.sleep(0.02)
    raise AssertionError(f"run {run_id} did not reach {statuses}")


def test_successful_run_persists_events_message_and_usage(tmp_path: Path):
    adapter = ScriptedAdapter([[
        RuntimeSignal(
            type=AgentEventType.TOOL_STARTED,
            message="read_wiki_page started.",
            data={"tool_name": "read_wiki_page", "tool_call_id": "call_1"},
            model_call_id="model_call_1",
            input_tokens=100,
            output_tokens=20,
            tool_calls=1,
        ),
        RuntimeSignal(
            type=AgentEventType.TOOL_COMPLETED,
            message="read_wiki_page completed.",
            data={"tool_name": "read_wiki_page", "tool_call_id": "call_1"},
        ),
        RuntimeSignal(
            type=AgentEventType.FINAL_RESPONSE,
            message="Done.",
            data={"answer": "Done.", "file_paths": ["wiki/cell_types/foo.md"]},
        ),
    ]])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_test",
            message="引用了哪些工具？",
            context=_context(),
        )
        completed = _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})

        assert completed.status == AgentRunStatus.SUCCEEDED
        assert completed.usage.tool_calls_started == 1
        assert completed.usage.tool_calls_completed == 1
        assert completed.usage.model_calls >= 1
        assert completed.usage.input_tokens >= 100
        events = manager.store.list_events(started.run_id)
        types = [event.type for event in events]
        assert AgentEventType.TOOL_STARTED in types
        assert AgentEventType.TOOL_COMPLETED in types
        assert AgentEventType.FINAL_RESPONSE in types
        messages = manager.store.list_messages(started.thread_id)
        assert messages[-1]["role"] == "assistant"
        assert "Done." in messages[-1]["content"]
        # 会话上下文把当前用户消息注入为 list 输入
        assert isinstance(adapter.calls[0], list)
    finally:
        manager.close()


def test_failed_run_is_marked_failed_and_retryable(tmp_path: Path):
    adapter = ScriptedAdapter([RuntimeError("provider exploded")])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_fail",
            message="会失败吗？",
            context=_context("thread_fail"),
        )
        failed = _wait_for_status(manager, started.run_id, {AgentRunStatus.FAILED})
        assert failed.error_type == AgentErrorType.SYSTEM
        assert is_retryable_run(failed) is True
        assert "provider exploded" in (failed.error_message or "")
        error_events = [
            event
            for event in manager.store.list_events(started.run_id)
            if event.type == AgentEventType.ERROR
        ]
        # 实时会话靠事件里的 retryable 点亮「重试」；曾恒为默认假，与刷新后的
        # run 视图（走 is_retryable_run）打架。
        assert error_events[-1].data["retryable"] is True
    finally:
        manager.close()


def test_timeout_failure_event_is_retryable(tmp_path: Path):
    """超时失败必须带 retryable=True：否则实时会话的失败卡片点不亮「重试」，
    只有刷新后（run 视图走 is_retryable_run）才显示，两处打架。"""
    adapter = ScriptedAdapter([TimeoutError("Request timed out.")])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_timeout",
            message="会超时吗？",
            context=_context("thread_timeout"),
        )
        failed = _wait_for_status(manager, started.run_id, {AgentRunStatus.FAILED})
        assert failed.error_type == AgentErrorType.TIMEOUT
        assert is_retryable_run(failed) is True
        error_events = [
            event
            for event in manager.store.list_events(started.run_id)
            if event.type == AgentEventType.ERROR
        ]
        assert error_events[-1].data["retryable"] is True
    finally:
        manager.close()


def test_retry_submits_another_execution(tmp_path: Path):
    adapter = ScriptedAdapter([
        RuntimeError("provider exploded"),
        [
            RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE,
                message="Retried OK.",
                data={"answer": "Retried OK.", "file_paths": []},
            )
        ],
    ])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_retry",
            message="失败后重试",
            context=_context("thread_retry"),
        )
        failed = _wait_for_status(manager, started.run_id, {AgentRunStatus.FAILED})
        retried = manager.retry(failed.run_id)
        assert retried.status == AgentRunStatus.RETRYING
        completed = _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        assert completed.retry_count == 1
        assert len(adapter.calls) == 2
    finally:
        manager.close()


def test_cancel_waits_for_safe_event_boundary(tmp_path: Path):
    adapter = BlockingAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_cancel",
            message="取消我",
            context=_context("thread_cancel"),
        )
        running = _wait_for_status(manager, started.run_id, {AgentRunStatus.RUNNING})
        cancelling = manager.cancel(running.run_id)
        assert cancelling.status == AgentRunStatus.CANCELLING
        # 释放适配器，让运行在安全事件边界落地
        adapter.release.set()
        stopped = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert stopped.status == AgentRunStatus.UNFINISHED
    finally:
        manager.close()


def test_a_user_stop_pauses_the_run_instead_of_destroying_it(tmp_path: Path):
    """"用户停止后继续"本应是从 checkpoint 续跑的中断三态之一，
    实现却一直把主动停止送进 ``CANCELLED`` —— 而 ``_TRANSITIONS[CANCELLED]`` 是空集，
    图状态明明还在载体里（取消路径不删 checkpoint），状态机却没有任何出路。

    ``error_type`` 为空是有意的：``is_retryable_run`` 因此返回假，主动停止只给
    「继续」不给「重试」——重试会删掉状态键从头重放，那不是按下停止的人想要的。
    被动中断（TIMEOUT/BUDGET）带 error_type，两个出路都还在。
    """
    adapter = BlockingAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_stop_resume",
            message="停下来，我还要接着跑",
            context=_context("thread_stop_resume"),
        )
        running = _wait_for_status(manager, started.run_id, {AgentRunStatus.RUNNING})
        manager.cancel(running.run_id)
        adapter.release.set()
        stopped = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})

        assert stopped.error_type is None
        assert is_retryable_run(stopped) is False
        pause_events = [
            event
            for event in manager.store.list_events(started.run_id)
            if event.type == AgentEventType.RUN_STATUS
            and (event.data or {}).get("reason") == "user_stopped"
        ]
        # 事件与 run 视图同口径：主动停止不给「重试」。
        assert pause_events and pause_events[-1].data.get("retryable") is False

        resumed = manager.resume(started.run_id)
        assert resumed.status == AgentRunStatus.RUNNING
        completed = _wait_for_status(
            manager, started.run_id, {AgentRunStatus.SUCCEEDED}
        )
        assert completed.status == AgentRunStatus.SUCCEEDED
    finally:
        manager.close()


def test_a_stop_after_the_final_answer_keeps_the_answer_in_the_thread(tmp_path: Path):
    """实测（2026-09-08 真机）：用户在模型说完最后一句时按停止，run 正确落
    ``unfinished``，但那段最终回答只流到了界面、没落库——之后无论续跑还是放弃，
    会话里都再也看不到它。停止是暂停，不是把已经说出口的话抹掉。
    """
    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        store = manager.store
        store.create_run(
            AgentRun(run_id="run_stop_late", thread_id="t_late", input_message="x")
        )
        store.transition("run_stop_late", AgentRunStatus.RUNNING, message="Started.")
        store.transition("run_stop_late", AgentRunStatus.CANCELLING, message="Stopping.")

        manager._finalize_stream_outcome(
            "run_stop_late",
            "t_late",
            _ConsumeOutcome(final_answer="这是最终答案。", cancelled=True),
        )

        assert store.get_run("run_stop_late").status == AgentRunStatus.UNFINISHED
        texts = [
            message["content"]
            for message in store.list_messages("t_late")
            if message["role"] == "assistant"
        ]
        assert "这是最终答案。" in texts
    finally:
        manager.close()


def test_finalize_persists_every_streamed_segment_not_just_the_last(tmp_path: Path):
    """实测（2026-09-08 真机，run 6fbd4609）：run 被提问打断又答完续跑后，落库的
    assistant 消息只有打断后的 1481 字，打断前说出的三段（含一张诊断表）只活在事件
    流里——模型历史丢掉了它自己在 run 中途说过的话。落库必须以 message_delta 回放
    为准，而不是只含最后一段流累积的 final_answer。
    """
    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        store = manager.store
        store.create_run(AgentRun(run_id="run_seg", thread_id="t_seg", input_message="x"))
        store.transition("run_seg", AgentRunStatus.RUNNING, message="Started.")
        store.append_event("run_seg", AgentEventType.MESSAGE_DELTA, message="诊断表在此。")
        store.append_event(
            "run_seg",
            AgentEventType.TASK_CONFIRMATION_REQUIRED,
            data={"question": "继续吗？"},
        )
        store.append_event("run_seg", AgentEventType.MESSAGE_DELTA, message="收尾段。")

        manager._finalize_stream_outcome(
            "run_seg",
            "t_seg",
            _ConsumeOutcome(final_answer="收尾段。"),
        )

        texts = [
            message["content"]
            for message in store.list_messages("t_seg")
            if message["role"] == "assistant"
        ]
        assert texts == ["诊断表在此。收尾段。"]
    finally:
        manager.close()


def test_finalize_persists_streamed_reasoning_with_the_answer(tmp_path: Path):
    """思考块回归（2026-09-11）：重开会话只回放最新一条 run 的事件，更早的 run 只读
    消息记录——思考只活在事件流里时，历史 run 一被重开就只剩工具行和答案。思考必须
    随回答一起落库。
    """
    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        store = manager.store
        store.create_run(AgentRun(run_id="run_think", thread_id="t_think", input_message="x"))
        store.transition("run_think", AgentRunStatus.RUNNING, message="Started.")
        store.append_event("run_think", AgentEventType.REASONING_DELTA, message="先查台账。")
        store.append_event(
            "run_think", AgentEventType.REASONING_DELTA, message="路径不对，改读 index.md。"
        )
        store.append_event("run_think", AgentEventType.MESSAGE_DELTA, message="答案在此。")

        manager._finalize_stream_outcome(
            "run_think",
            "t_think",
            _ConsumeOutcome(final_answer="答案在此。"),
        )

        assistant = [
            message
            for message in store.list_messages("t_think")
            if message["role"] == "assistant"
        ]
        assert assistant[0]["data"]["reasoning"] == "先查台账。路径不对，改读 index.md。"
    finally:
        manager.close()


def test_resuming_an_already_finished_graph_is_a_completion_not_a_system_error(
    tmp_path: Path,
):
    """实测（2026-09-08 真机）：停止落在答案流完之后，用户点「继续」→ 续跑段从终态
    checkpoint 起图，``stream(None)`` 什么都不产出 → 被记成 FAILED/system
    "Agent completed without a textual answer."，界面上是一条吓人的红字。

    零产出的**续跑**段不是错误：图已经走完，工作本来就做完了，答案在首段就落库。
    """
    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        store = manager.store
        store.create_run(
            AgentRun(run_id="run_already_done", thread_id="t_done", input_message="x")
        )
        store.transition("run_already_done", AgentRunStatus.RUNNING, message="Started.")
        store.transition("run_already_done", AgentRunStatus.UNFINISHED, message="Paused.")
        store.transition("run_already_done", AgentRunStatus.RUNNING, message="Resumed.")

        manager._finalize_stream_outcome(
            "run_already_done",
            "t_done",
            _ConsumeOutcome(final_answer=None, cancelled=False, saw_any_signal=False),
            continued=True,
        )

        run = store.get_run("run_already_done")
        assert run.status == AgentRunStatus.SUCCEEDED
        assert run.error_type is None
    finally:
        manager.close()


def test_a_first_segment_with_no_answer_is_still_a_failure(tmp_path: Path):
    """对照锁：首段零产出仍然是真错误，不能被续跑那条豁免吞掉。"""
    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        store = manager.store
        store.create_run(
            AgentRun(run_id="run_empty_first", thread_id="t_empty", input_message="x")
        )
        store.transition("run_empty_first", AgentRunStatus.RUNNING, message="Started.")

        manager._finalize_stream_outcome(
            "run_empty_first",
            "t_empty",
            _ConsumeOutcome(final_answer=None, cancelled=False, saw_any_signal=False),
            continued=False,
        )

        run = store.get_run("run_empty_first")
        assert run.status == AgentRunStatus.FAILED
        assert run.error_type == AgentErrorType.SYSTEM
    finally:
        manager.close()


def test_budget_gate_marks_run_as_unfinished_and_resume_advances(tmp_path: Path):
    # 预算耗尽进入 unfinished（非 failed），可继续/恢复推进会话
    signals = [
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="token",
            data={},
            model_call_id=f"model_call_{index}",
            input_tokens=10,
            output_tokens=10,
        )
        for index in range(6)
    ]
    adapter = ScriptedAdapter([signals, [RuntimeSignal(type=AgentEventType.MESSAGE_DELTA, message="继续完成", model_call_id="resume_model")]])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_budget",
            message="超预算",
            context=_context("thread_budget"),
            budget=RunBudget(max_model_calls=3),
        )
        unfinished = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert unfinished.error_type == AgentErrorType.BUDGET
        assert is_retryable_run(unfinished) is False
        pause_events = [
            event
            for event in manager.store.list_events(started.run_id)
            if event.type == AgentEventType.RUN_STATUS
            and (event.data or {}).get("status") == "unfinished"
        ]
        # 预算暂停按 is_retryable_run 不可重试：事件里也必须是假，别把「重试」点亮。
        assert pause_events and pause_events[-1].data.get("retryable") is False
        # 继续/恢复推进会话：unfinished -> running -> succeeded
        resumed = manager.resume(started.run_id)
        assert resumed.status == AgentRunStatus.RUNNING
        completed = _wait_for_status(
            manager, started.run_id, {AgentRunStatus.SUCCEEDED}
        )
        assert completed.status == AgentRunStatus.SUCCEEDED
    finally:
        manager.close()


def test_budget_abort_still_records_usage_and_model_spans(tmp_path: Path):
    """中止段落的记账必须落盘，且跨 resume 累加而不是覆盖。

    回归：预算/墙钟异常从消费循环内部抛出，循环之后的 model spans 与
    ``update_usage`` 因此被整段跳过 —— 实测一个跑了几百次模型调用的 run 最终
    ``model_calls=0``、一条 model span 都没有，观测面板与成本统计全盲。
    """
    signals = [
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="token",
            data={},
            model_call_id=f"model_call_{index}",
            input_tokens=10,
            output_tokens=10,
        )
        for index in range(6)
    ]
    adapter = ScriptedAdapter(
        [
            signals,
            [
                RuntimeSignal(
                    type=AgentEventType.MESSAGE_DELTA,
                    message="继续完成",
                    model_call_id="resume_model",
                    input_tokens=10,
                    output_tokens=10,
                )
            ],
        ]
    )
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_accounting",
            message="超预算",
            context=_context("thread_accounting"),
            budget=RunBudget(max_model_calls=3),
        )
        _wait_for_status(
            manager, started.run_id, {AgentRunStatus.UNFINISHED}
        )
        paused = manager.store.get_run(started.run_id)
        assert paused is not None
        # 被中止的 3 次调用全部记账，第 4 次从未开始所以不计。
        assert paused.usage.model_calls == 3
        assert paused.usage.input_tokens == 30
        assert paused.usage.output_tokens == 30
        assert any(
            span.kind == "model" for span in manager.store.list_spans(started.run_id)
        )

        manager.resume(started.run_id)
        completed = _wait_for_status(
            manager, started.run_id, {AgentRunStatus.SUCCEEDED}
        )
        # 累加而非覆盖：中止段 3 次 + 恢复段 1 次。
        assert completed.usage.model_calls == 4
        assert completed.usage.input_tokens == 40
        assert completed.usage.output_tokens == 40
    finally:
        manager.close()


def test_cancel_releases_gate_for_budget_parked_run(tmp_path: Path):
    """预算暂停的 run 必须仍可取消，否则严格串行门永远解不开。

    回归：finalize_run 见 finished_at 非空就抛 InvalidRunTransitionError，而暂停态
    本身已写过 finished_at，于是取消 parked run 的唯一入口恒失败（实测 POST
    /cancel 返回 500，工作区被永久卡住，只剩"继续"一条路）。
    """
    adapter = ScriptedAdapter(
        [
            [
                RuntimeSignal(
                    type=AgentEventType.MESSAGE_DELTA,
                    message="token",
                    model_call_id=f"model_call_{index}",
                )
                for index in range(6)
            ],
            [
                RuntimeSignal(
                    type=AgentEventType.FINAL_RESPONSE,
                    message="Done.",
                    data={"answer": "Done.", "file_paths": []},
                )
            ],
        ]
    )
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_parked",
            message="超预算",
            context=_context("thread_parked"),
            budget=RunBudget(max_model_calls=3),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})

        cancelled = manager.cancel(started.run_id)
        assert cancelled.status == AgentRunStatus.CANCELLED
        assert cancelled.finished_at is not None

        # 门确实开了：同一工作区再起一个 run 能跑完，而不是撞 AgentRunInProgressError。
        follow_up = manager.start(
            thread_id="thread_after_park",
            message="暂停之后继续用",
            context=_context("thread_after_park"),
        )
        completed = _wait_for_status(
            manager, follow_up.run_id, {AgentRunStatus.SUCCEEDED}
        )
        assert completed.status == AgentRunStatus.SUCCEEDED
    finally:
        manager.close()


def test_delete_thread_removes_complete_conversation(tmp_path: Path):
    adapter = ScriptedAdapter([[
        RuntimeSignal(
            type=AgentEventType.FINAL_RESPONSE,
            message="Done.",
            data={"answer": "Done.", "file_paths": []},
        )
    ]])
    manager = AgentRuntimeManager(_prepared_workspace(tmp_path), adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_delete",
            message="删除我",
            context=_context("thread_delete"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        deleted = manager.delete_thread("thread_delete")
        assert deleted >= 1
        assert manager.store.list_runs(thread_id="thread_delete", limit=100) == []
    finally:
        manager.close()


def test_signals_from_stream_item_emits_tool_lifecycle_and_text_chunks():
    messages = [
        AIMessage(content="", tool_calls=[{"name": "read_wiki_page", "args": {}, "id": "call_x", "type": "tool_call"}]),
        ToolMessage(content='{"results": ["wiki/a.md"]}', tool_call_id="call_x", name="ls"),
    ]
    signals = list(_signals_from_stream_item(("messages", (messages[0], {}))))
    signals += list(_signals_from_stream_item(("messages", (messages[1], {}))))
    types = [signal.type for signal in signals]
    assert AgentEventType.TOOL_STARTED in types
    assert AgentEventType.TOOL_COMPLETED in types
    completed = next(signal for signal in signals if signal.type == AgentEventType.TOOL_COMPLETED)
    # 工具结果按设计只保留一行人类可读摘要，原始输出不落事件
    assert "1 results" in completed.message
    assert "wiki/a.md" not in completed.message

    text_signals = list(_signals_from_stream_item((
        "messages",
        (AIMessageChunk(content="普通回答"), {"thread_id": "t"}),
    )))
    assert len(text_signals) == 1
    assert text_signals[0].type == AgentEventType.MESSAGE_DELTA
    assert text_signals[0].message == "普通回答"


def test_streamed_text_is_preserved_as_final_response(tmp_path: Path):
    adapter = ScriptedAdapter([[
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="第一段 ",
            model_call_id="model_1",
        ),
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="最终答案",
            model_call_id="model_1",
        ),
    ]])
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_text_answer",
            message="直接回答",
            context=_context("thread_text_answer"),
        )
        completed = _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        assert completed.usage.model_calls == 1
        messages = manager.store.list_context_messages("thread_text_answer")
        assert messages[-1]["role"] == "assistant"
        assert messages[-1]["content"] == "第一段 最终答案"
        events = manager.store.list_events(started.run_id)
        assert [event.type for event in events].count(AgentEventType.MESSAGE_DELTA) == 2
        final = next(event for event in events if event.type == AgentEventType.FINAL_RESPONSE)
        assert final.message == "第一段 最终答案"
        assert final.data["label_args"]["answer"] == "第一段 最终答案"
    finally:
        manager.close()


def test_run_without_textual_answer_is_failed(tmp_path: Path):
    manager = AgentRuntimeManager(
        tmp_path,
        adapter=ScriptedAdapter([[RuntimeSignal(type=AgentEventType.PROGRESS, progress=100)]]),
    )
    try:
        started = manager.start(
            thread_id="thread_empty_answer",
            message="没有答案",
            context=_context("thread_empty_answer"),
        )
        failed = _wait_for_status(manager, started.run_id, {AgentRunStatus.FAILED})
        assert failed.error_type == AgentErrorType.SYSTEM
        assert failed.error_message == "Agent completed without a textual answer."
        assert not any(
            item["role"] == "assistant"
            for item in manager.store.list_context_messages("thread_empty_answer")
        )
    finally:
        manager.close()


def test_classify_agent_error_maps_timeout_and_rate_limit():
    assert classify_agent_error(TimeoutError("timed out")) == AgentErrorType.TIMEOUT
    assert classify_agent_error(RuntimeError("429 rate limit")) == AgentErrorType.RATE_LIMIT


def test_classify_agent_error_ignores_numbers_that_merely_contain_status_codes():
    """2026-10-14 事故回归：422 报错里的 "column 401482" 曾被裸子串匹配成认证错误。"""

    missing_thinking = (
        "Error code: 422 - {'error': {'message': 'Failed to deserialize the JSON "
        "body into the target type: messages[75].content: missing field `thinking` "
        "at line 1 column 401482 (request_id: 96fc8753)'}}"
    )
    assert classify_agent_error(RuntimeError(missing_thinking)) == AgentErrorType.SYSTEM
    assert (
        classify_agent_error(RuntimeError("HTTP 401 Unauthorized"))
        == AgentErrorType.AUTHENTICATION
    )
    assert (
        classify_agent_error(RuntimeError("HTTP 429 Too Many Requests"))
        == AgentErrorType.RATE_LIMIT
    )


def _resolved_spec(**overrides: Any) -> ResolvedModelSpec:
    values: dict[str, Any] = {
        "provider_id": "deepseek",
        "model_id": "deepseek-flash",
        "base_url": "https://api.deepseek.com/anthropic",
        "protocol": "anthropic",
        "api_key": "sk-one",
        "request_overrides": {},
        "max_input_tokens": 1_000_000,
    }
    values.update(overrides)
    return ResolvedModelSpec(**values)


def test_adapter_cache_key_tracks_config_that_shapes_the_model(tmp_path: Path):
    """同一 (provider, model) 下改协议/base_url/覆盖/密钥/窗口都必须换键。

    2026-10-14 事故：协议从 anthropic 改成 responses 后缓存键不变，run 继续复用
    旧协议客户端，设置形同未改。
    """

    manager = AgentRuntimeManager(tmp_path)
    try:
        key = manager._adapter_cache_key(_resolved_spec())
        assert manager._adapter_cache_key(_resolved_spec()) == key
        for changed in (
            replace(_resolved_spec(), protocol="responses"),
            replace(_resolved_spec(), base_url="https://api.deepseek.com"),
            replace(_resolved_spec(), request_overrides={"max_tokens": 4096}),
            replace(_resolved_spec(), api_key="sk-two"),
            replace(_resolved_spec(), max_input_tokens=200_000),
            replace(_resolved_spec(), model_id="deepseek-pro"),
            replace(_resolved_spec(), provider_id="dcs-cloud"),
        ):
            assert manager._adapter_cache_key(changed) != key
    finally:
        manager.close()


def test_adapter_rebuilds_when_only_the_protocol_changes(tmp_path: Path):
    """只改协议（provider/model 不变）也要重编译，而不是复用旧协议的客户端。"""

    manager = AgentRuntimeManager(tmp_path)
    try:
        current: dict[str, ResolvedModelSpec] = {"spec": _resolved_spec()}
        builds: list[Any] = []

        def fake_build(model_spec: Any) -> Any:
            builds.append(model_spec)
            return object()

        manager._model_spec_for_run = lambda run: current["spec"]  # type: ignore[method-assign]
        manager._build_agent = fake_build  # type: ignore[method-assign]

        first = manager._ensure_adapter_for_run(object())  # type: ignore[arg-type]
        second = manager._ensure_adapter_for_run(object())  # type: ignore[arg-type]
        assert first is second
        assert len(builds) == 1

        current["spec"] = replace(_resolved_spec(), protocol="responses")
        third = manager._ensure_adapter_for_run(object())  # type: ignore[arg-type]
        assert third is not first
        assert len(builds) == 2
    finally:
        manager.close()

# =============================================================================
# 严格串行门禁 + pending diff 生命周期契约（真实 git 工作区）
# =============================================================================
def test_strict_serial_gate_rejects_second_active_run(tmp_path: Path):
    adapter = BlockingAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        started = manager.start(
            thread_id="thread_gate",
            message="第一个运行",
            context=_context("thread_gate"),
        )
        running = _wait_for_status(manager, started.run_id, {AgentRunStatus.RUNNING})
        assert running.status == AgentRunStatus.RUNNING
        with pytest.raises(AgentRunInProgressError):
            manager.start(
                thread_id="thread_gate",
                message="第二个运行",
                context=_context("thread_gate"),
            )
        adapter.release.set()
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
    finally:
        adapter.release.set()
        manager.close()


def _init_git_repo(repo: Path) -> None:
    import subprocess

    subprocess.run(["git", "-C", str(repo), "init"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(repo), "config", "user.email", "tests@cellwiki.local"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(repo), "config", "user.name", "CellWiki Tests"],
        check=True,
        capture_output=True,
    )
    (repo / "readme.md").write_text("base", encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(repo), "add", "--all"], check=True, capture_output=True
    )
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "initial"], check=True, capture_output=True
    )


def test_pending_diff_lifecycle_accept_reject_are_irreversible(tmp_path: Path):
    """一个 run 一份判定：接受与拒绝各自终结自己的单元，判定之后不可回退。"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    counter = {"n": 0}

    class WritingAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            counter["n"] += 1
            name = f"note_{counter['n']}.md"
            (repo / name).write_text(f"agent note {counter['n']}", encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", name)
            git.run("commit", "-m", f"agent change {counter['n']}")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="done", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=WritingAdapter())
    try:
        started = manager.start(thread_id="t_diff", message="写笔记", context=_context("t_diff"))
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        # pending diff 在运行终结后的收尾中发布，稍候片刻
        diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        for _ in range(100):
            if diffs:
                break
            time.sleep(0.02)
            diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        assert len(diffs) == 1, diffs
        diff = diffs[0]
        assert diff.diff_id == f"diff_{started.run_id}_1"
        assert diff.status == PendingDiffStatus.PENDING
        assert diff.commits, "运行产出的 commit 应被收集"
        patch = manager.pending_diff_patch(diff.diff_id)
        assert "note_1.md" in patch and "agent note 1" in patch
        assert (repo / "note_1.md").exists()
        # accept：commit 保留，审计生效；判定不可回退（reopen / reject 都拒绝）
        accepted = manager.accept_pending_diff(diff.diff_id)
        assert accepted.status == PendingDiffStatus.ACCEPTED
        assert (repo / "note_1.md").exists()
        with pytest.raises(InvalidRunTransitionError):
            manager.reopen_pending_diff(diff.diff_id)
        with pytest.raises(InvalidRunTransitionError):
            manager.reject_pending_diff(diff.diff_id)
        with pytest.raises(InvalidRunTransitionError):
            manager.accept_pending_diff(diff.diff_id)
        assert manager.store.get_pending_diff(diff.diff_id).status == (
            PendingDiffStatus.ACCEPTED
        )

        # 第二个 run 产生自己独立的单元；reject 逐个 revert 本单元 commit。
        second = manager.start(thread_id="t_diff", message="再写一篇", context=_context("t_diff"))
        _wait_for_status(manager, second.run_id, {AgentRunStatus.SUCCEEDED})
        second_diff = _wait_for_diff(manager, second.run_id)[0]
        assert second_diff.diff_id == f"diff_{second.run_id}_1"
        rejected = manager.reject_pending_diff(second_diff.diff_id)
        assert rejected.status == PendingDiffStatus.REJECTED
        assert not (repo / "note_2.md").exists(), "reject 后 note_2.md 应被回滚删除"
        assert (repo / "note_1.md").exists(), "reject 只撤销本单元，不伤已批准内容"
        with pytest.raises(InvalidRunTransitionError):
            manager.reject_pending_diff(second_diff.diff_id)
        with pytest.raises(InvalidRunTransitionError):
            manager.reopen_pending_diff(second_diff.diff_id)
    finally:
        manager.close()


def test_budget_park_publishes_one_approval_unit_per_verdict(tmp_path: Path):
    """预算暂停的 run 每段一个审批单元：已批准的提交不再出现在后续单元里。

    回归：diff 固定一行、基线停在 run 起点，于是"暂停 -> 接受 -> 继续"的 run
    第二次发布的 diff 仍包含第一段已批准的 commit（实测 4 段 run 的待判 diff
    列出 7 个 commit、其中 5 个已批准过），点"拒绝"连带回滚已批准页面。
    每次判定后的重发布生成 `diff_<run_id>_<n+1>` 新行，基线 = 上一单元
    head；拒绝严格限定在自己的提交上。
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)

    class SegmentWriter:
        """每段写一个新页面，段内超出模型调用预算而被中止（模拟批量 ingest）。"""

        def __init__(self) -> None:
            self.segment = 0

        def execute(self, *, thread_id, message, context) -> Any:
            self.segment += 1
            name = f"note_{self.segment}.md"
            (repo / name).write_text(f"segment {self.segment}", encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", name)
            git.run("commit", "-m", f"agent change {self.segment}")
            # 3 次调用 > 预算 2：第 3 次前中止，保证两段都以 unfinished 结束。
            for index in range(3):
                yield RuntimeSignal(
                    type=AgentEventType.MESSAGE_DELTA,
                    message="token",
                    data={},
                    model_call_id=f"seg{self.segment}_call{index}",
                    input_tokens=5,
                    output_tokens=5,
                )

    manager = AgentRuntimeManager(repo, adapter=SegmentWriter())
    try:
        started = manager.start(
            thread_id="thread_units",
            message="逐段导入",
            context=_context("thread_units"),
            budget=RunBudget(max_model_calls=2),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        first = _wait_for_diff(manager, started.run_id)[0]
        assert first.diff_id == f"diff_{started.run_id}_1"
        assert len(first.commits) == 1, first.commits

        accepted = manager.accept_pending_diff(first.diff_id)
        assert accepted.status == PendingDiffStatus.ACCEPTED
        # 接受必须幂等：重复接受不得再产生一次判定与维护记录。
        with pytest.raises(InvalidRunTransitionError):
            manager.accept_pending_diff(first.diff_id)

        manager.resume(started.run_id)
        _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        # 第二单元是独立新行；等待的是"出现序号 2 的行"，不是旧行内容被换掉。
        deadline = time.monotonic() + WAIT_TIMEOUT
        units = manager.store.list_pending_diffs(run_id=started.run_id)
        while time.monotonic() < deadline and len(units) < 2:
            time.sleep(0.05)
            units = manager.store.list_pending_diffs(run_id=started.run_id)
        assert len(units) == 2, units
        second = manager.store.get_pending_diff(f"diff_{started.run_id}_2")
        assert second.status == PendingDiffStatus.PENDING
        assert second.diff_id != first.diff_id
        # 上一单元保持 accepted，不被重发布改写。
        assert manager.store.get_pending_diff(first.diff_id).status == (
            PendingDiffStatus.ACCEPTED
        )
        assert len(second.commits) == 1, second.commits
        assert second.commits != first.commits
        assert second.snapshot_commit == first.head_commit
        # 用结构化 files 断言：补丁文本里维护日志可能提到已批准的文件名。
        assert any(path.endswith("note_2.md") for path in second.files)
        assert not any(path.endswith("note_1.md") for path in second.files), (
            "已批准内容不得重新进入待判 diff"
        )
        # 任一时刻最多一个未判定单元（严格串行不变量）。
        current_units = manager.store.list_pending_diffs(run_id=started.run_id)
        pending_now = [d for d in current_units if d.status == PendingDiffStatus.PENDING]
        assert [d.diff_id for d in pending_now] == [second.diff_id]

        # 拒绝单元 2 只撤销单元 2：单元 1（已批准）必须活下来。
        manager.reject_pending_diff(second.diff_id)
        assert (repo / "note_1.md").exists(), "拒绝不应回滚已批准内容"
        assert not (repo / "note_2.md").exists()
        # 拒绝生成的 revert 提交记入单元行，供后续单元排除。
        rejected_second = manager.store.get_pending_diff(second.diff_id)
        revert_shas = rejected_second.data.get("revert_commits")
        assert revert_shas, rejected_second.data

        # 继续第三段：单元 3 不得装入单元 2 的 revert 提交，否则"拒绝单元 3"
        # 会把"单元 2 的回滚"再次回滚（note_2.md 复活 = 撤销已判定内容）。
        manager.resume(started.run_id)
        _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        # 发布在状态落库之后的 finally 里（还要跑 git），轮询等单元 3 出现。
        deadline = time.monotonic() + WAIT_TIMEOUT
        third_id = f"diff_{started.run_id}_3"
        while True:
            try:
                third = manager.store.get_pending_diff(third_id)
                break
            except KeyError:
                if time.monotonic() >= deadline:
                    raise
                time.sleep(0.05)
        assert third.status == PendingDiffStatus.PENDING
        assert third.snapshot_commit == second.head_commit
        assert len(third.commits) == 1, third.commits
        assert set(third.commits).isdisjoint(revert_shas)
        assert any(path.endswith("note_3.md") for path in third.files)
        manager.reject_pending_diff(third.diff_id)
        assert not (repo / "note_3.md").exists()
        assert not (repo / "note_2.md").exists(), "拒绝单元 3 不得回滚单元 2 的撤销"
        assert (repo / "note_1.md").exists()
    finally:
        manager.close()


def test_recover_stale_runs_on_start_marks_orphans_unfinished(tmp_path: Path):
    # 第一次启动：阻塞运行（模拟真实 agent 未结束就崩溃）
    adapter = BlockingAdapter()
    first = AgentRuntimeManager(tmp_path, adapter=adapter)
    started = first.start(
        thread_id="thread_orphan",
        message="正在运行的任务",
        context=_context("thread_orphan"),
    )
    _wait_for_status(first, started.run_id, {AgentRunStatus.RUNNING})
    # 不释放、不关闭：模拟进程崩溃（worker 卡在适配器内）。
    # 第二次启动（同一工作区）：孤儿运行被恢复为 unfinished（可继续/恢复）。
    second = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        orphan = second.store.get_run(started.run_id)
        assert orphan.status == AgentRunStatus.UNFINISHED
        assert orphan.error_type == AgentErrorType.TIMEOUT
        # TIMEOUT 属瞬时错误：未完成运行既可继续（resume）也可重试（retry）
        assert is_retryable_run(second.store.get_run(started.run_id)) is True
    finally:
        second.close()
    # 释放旧 worker：僵尸 finalize 不得改写已恢复的运行
    adapter.release.set()
    time.sleep(1.0)
    final = first.store.get_run(started.run_id)
    assert final.status == AgentRunStatus.UNFINISHED, final.status
    first.close()


def test_pending_diff_patch_not_truncated_for_large_diff(tmp_path: Path):
    """审查 UI 的 patch 使用独立 executor，不被 Agent 默认 200KB 输出上限截断。"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)

    class BulkAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            lines = [f"line {i:08d} payload" for i in range(20_000)]
            (repo / "large.md").write_text("\n".join(lines), encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "large.md")
            git.run("commit", "-m", "bulk change")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="done", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=BulkAdapter())
    try:
        started = manager.start(thread_id="t_bulk", message="写入大文件", context=_context("t_bulk"))
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        for _ in range(100):
            if diffs:
                break
            time.sleep(0.02)
            diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        assert len(diffs) == 1, diffs
        patch = manager.pending_diff_patch(diffs[0].diff_id)
        # 补丁超过默认 200KB 上限仍应完整返回（含尾部内容，证明未被截断）
        assert len(patch) > 200_000
        assert "line 00019999 payload" in patch
    finally:
        manager.close()


def test_recover_stale_runs_handles_cancelling_and_queued(tmp_path: Path):
    """重启收敛：孤儿 CANCELLING -> CANCELLED；孤儿 QUEUED -> UNFINISHED。

    两个孤儿都直接写库、不挂 worker。改之前这条测试先 start 一个真 run 再 cancel，
    靠 ``manager.close()``（它会 ``adapter.close()`` -> ``release.set()``）让旧 worker
    自己把状态落地——那测的是**关停**收敛，``recover_stale_runs`` 压根看不到
    CANCELLING 行。现在主动停止落 ``unfinished``（可续跑的暂停，见
    ``_finalize_stopped_by_user``），那条路给出的不再是 ``cancelled``，与本测试要钉
    的重启语义无关；重启时停止没跑完的 run 仍按终态收敛，这是有意的保守读法。
    """
    adapter = BlockingAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        manager.store.create_thread("thread_recover_2")
        cancelling = AgentRun(
            run_id=_new_run_id(),
            thread_id="thread_recover_2",
            project_id="cellwiki",
            status=AgentRunStatus.CANCELLING,
            input_message="取消中的任务",
            budget=RunBudget(max_model_calls=5, max_runtime_seconds=30),
            created_at=datetime.now(UTC),
        )
        queued = AgentRun(
            run_id=_new_run_id(),
            thread_id="thread_recover_2",
            project_id="cellwiki",
            status=AgentRunStatus.QUEUED,
            input_message="排队未开始的任务",
            budget=RunBudget(max_model_calls=5, max_runtime_seconds=30),
            created_at=datetime.now(UTC),
        )
        manager.store.create_run(cancelling)
        manager.store.create_run(queued)
    finally:
        manager.close()
    recovered = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        assert recovered.store.get_run(cancelling.run_id).status == AgentRunStatus.CANCELLED
        assert recovered.store.get_run(queued.run_id).status == AgentRunStatus.UNFINISHED
    finally:
        recovered.close()


class QuestionCapableAdapter:
    """ScriptedAdapter + ask_user_question resume 支持（协议层 resume= 参数）。"""

    def __init__(
        self, scripts: list[list[RuntimeSignal]], resume_script: list[RuntimeSignal]
    ):
        self.scripts = scripts
        self.resume_script = resume_script
        self.calls: list[tuple[object | None, object | None]] = []

    def execute(
        self, *, thread_id: str, message, context, resume: object | None = None
    ) -> Iterable[RuntimeSignal]:
        self.calls.append((message, resume))
        if resume is not None:
            yield from self.resume_script
            return
        script = self.scripts.pop(0)
        yield from script

    def close(self) -> None:
        return None


def test_ask_user_question_pauses_waits_and_resumes(tmp_path: Path):
    # 5+1 契约 —— interrupt 挂起 -> WAITING_CONFIRMATION -> 回复 -> 续跑到成功
    adapter = QuestionCapableAdapter(
        scripts=[
            [
                RuntimeSignal(type=AgentEventType.TOOL_STARTED, message="ask_user_question"),
                RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="Waiting for the user: 继续吗？",
                    data={
                        "interrupt": {
                            "question": "继续吗？",
                            "options": [
                                {"label": "是"},
                                {"label": "否", "description": "先停在这里", "recommended": True},
                            ],
                            "required": True,
                        }
                    },
                ),
            ],
        ],
        resume_script=[
            RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="已完成"),
        ],
    )
    runtime = AgentRuntimeManager(_prepared_workspace(tmp_path), adapter=adapter)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    started = runtime.start(
        thread_id=thread_id,
        message="开始",
        context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
    )

    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        current = runtime.store.get_run(started.run_id)
        assert current is not None
        if current.status == AgentRunStatus.WAITING_CONFIRMATION:
            break
        time.sleep(0.02)
    assert runtime.store.get_run(started.run_id).status == AgentRunStatus.WAITING_CONFIRMATION

    question = runtime.store.get_open_question(started.run_id)
    assert question is not None
    assert question["run_id"] == started.run_id
    assert question["question"] == "继续吗？"
    assert question["options"] == [
        {"label": "是", "description": "", "recommended": False},
        {"label": "否", "description": "先停在这里", "recommended": True},
    ]
    assert question["required"] is True

    # 必答问题空回复必须拒绝
    with pytest.raises(ValueError, match="required"):
        runtime.answer_question(started.run_id, [])

    result = runtime.answer_question(started.run_id, ["是"])
    # 答题只登记答案并把 run 转回 RUNNING 就返回，续跑在执行器线程上跑完。
    assert result["status"] == AgentRunStatus.RUNNING.value
    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        if runtime.store.get_run(started.run_id).status == AgentRunStatus.SUCCEEDED:
            break
        time.sleep(0.02)
    final = runtime.store.get_run(started.run_id)
    assert final.status == AgentRunStatus.SUCCEEDED, [
        (event.type.value, event.message)
        for event in runtime.store.list_events(started.run_id)
    ]
    assert adapter.calls[-1] == (None, ["是"])
    answered = runtime.store.list_questions(started.run_id)[0]
    assert answered["status"] == "answered"
    assert answered["answers"] == ["是"]
    # 挂起问题已清空，可再次启动新 run（严格串行门禁解除）
    assert runtime.store.get_open_question(started.run_id) is None
    messages = runtime.store.list_context_messages(thread_id)
    assert any("已完成" == item["content"] for item in messages)


def test_open_question_read_normalizes_legacy_string_options(tmp_path: Path):
    import json
    import sqlite3

    from cellwiki.services.runtime_store import RuntimeStore

    # 升级前落库的挂起问题里选项是字符串列表，而新前端按 option.label 渲染；
    # 读路径必须归一化，否则卡片只剩序号（2026-09-20 真机实测）。
    store = RuntimeStore(tmp_path)
    store.create_run(AgentRun(run_id="run_legacy_q", thread_id="t_legacy_q", input_message="x"))
    legacy = {
        "question_id": "q_legacy",
        "run_id": "run_legacy_q",
        "thread_id": "t_legacy_q",
        "question": "继续吗？",
        "options": ["是", "否"],
        "required": True,
        "status": "pending",
        "answers": None,
        "created_at": "2026-09-20T00:00:00Z",
        "answered_at": None,
    }
    with sqlite3.connect(store.path) as connection:
        connection.execute(
            "INSERT INTO agent_questions(question_id, run_id, thread_id, payload, status, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (
                "q_legacy",
                "run_legacy_q",
                "t_legacy_q",
                json.dumps(legacy, ensure_ascii=False),
                "pending",
                "2026-09-20T00:00:00Z",
            ),
        )

    question = store.get_open_question("run_legacy_q")
    assert question["options"] == [
        {"label": "是", "description": "", "recommended": False},
        {"label": "否", "description": "", "recommended": False},
    ]
    assert store.list_questions("run_legacy_q")[0]["options"] == question["options"]


def test_answer_question_rejects_non_waiting_run(tmp_path: Path):
    from cellwiki.domain.contracts import WikiAgentContext

    adapter = ScriptedAdapter(
        scripts=[[RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="ok")]]
    )
    runtime = AgentRuntimeManager(tmp_path, adapter=adapter)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    run = runtime.start(
        thread_id=thread_id,
        message="hi",
        context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
    )
    _wait_for_status(runtime, run.run_id, AgentRunStatus.SUCCEEDED)
    with pytest.raises(InvalidRunTransitionError):
        runtime.answer_question(run.run_id, "x")


def test_question_timeout_finalizes_unfinished(tmp_path: Path):
    adapter = QuestionCapableAdapter(
        scripts=[
            [
                RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="Waiting for the user: 是否继续？",
                    data={
                        "interrupt": {
                            "question": "是否继续？",
                            "options": [],
                            "required": False,
                        }
                    },
                ),
            ],
        ],
        resume_script=[],
    )
    runtime = AgentRuntimeManager(tmp_path, adapter=adapter)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    try:
        run = runtime.start(
            thread_id=thread_id,
            message="开始",
            context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
        )
        # 等待态和问题行在同一事务落盘；统一走等待器，CI 慢时前置条件失败
        # 会给出明确断言，而不是带着错误状态继续执行。
        _wait_for_status(runtime, run.run_id, {AgentRunStatus.WAITING_CONFIRMATION})
        result = runtime.answer_question(run.run_id, [], timed_out=True)
        assert result["status"] == AgentRunStatus.UNFINISHED.value
        assert runtime.store.get_run(run.run_id).status == AgentRunStatus.UNFINISHED
        question = runtime.store.list_questions(run.run_id)[0]
        assert question["status"] == "timed_out"
    finally:
        runtime.close()


def test_question_timeout_survives_pending_diff_bookkeeping_race(
    tmp_path: Path, monkeypatch
):
    """Regression: pending-diff bookkeeping must not revive a finalized run.

    2026-10-14: _maybe_publish_pending_diff wrote a run payload captured before
    answer_question(timed_out=True); on slow Linux CI the stale write landed
    after finalization and reverted the run to WAITING_CONFIRMATION.
    """
    adapter = QuestionCapableAdapter(
        scripts=[
            [
                RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="Waiting for the user: 是否继续？",
                    data={
                        "interrupt": {
                            "question": "是否继续？",
                            "options": [],
                            "required": False,
                        }
                    },
                ),
            ],
        ],
        resume_script=[],
    )
    runtime = AgentRuntimeManager(tmp_path, adapter=adapter)
    collected = threading.Event()
    release = threading.Event()
    original = runtime._collect_run_agent_diff

    def slow_collect(run_id: str, *, version_first: bool = True):
        result = original(run_id, version_first=version_first)
        collected.set()
        release.wait(timeout=WAIT_TIMEOUT)
        return result

    monkeypatch.setattr(runtime, "_collect_run_agent_diff", slow_collect)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    stale_publish_thread: threading.Thread | None = None
    try:
        run = runtime.start(
            thread_id=thread_id,
            message="开始",
            context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
        )
        _wait_for_status(runtime, run.run_id, {AgentRunStatus.WAITING_CONFIRMATION})
        # 挂起时不提前发布 pending diff；随后模拟并发迟到的 _maybe_publish_pending_diff
        # 捕获到挂起态快照并在 timed_out 终结之后才完成写入，确认不会把终态回写成 WAITING_CONFIRMATION。
        stale_publish_thread = threading.Thread(
            target=runtime._maybe_publish_pending_diff,
            args=(run.run_id,),
            daemon=True,
        )
        stale_publish_thread.start()
        assert collected.wait(timeout=WAIT_TIMEOUT), (
            "worker never collected the pending diff"
        )
        result = runtime.answer_question(run.run_id, [], timed_out=True)
        assert result["status"] == AgentRunStatus.UNFINISHED.value
        release.set()
        stale_publish_thread.join(timeout=WAIT_TIMEOUT)
        deadline = time.monotonic() + WAIT_TIMEOUT
        while time.monotonic() < deadline:
            if runtime.store.get_run(run.run_id).pending_diff_id:
                break
            time.sleep(0.02)
        assert runtime.store.get_run(run.run_id).status == AgentRunStatus.UNFINISHED
    finally:
        release.set()
        if stale_publish_thread is not None:
            stale_publish_thread.join(timeout=2.0)
        runtime.close()


def test_skip_required_question_finalizes_unfinished(tmp_path: Path):
    # 必答问题的「跳过本题」也必须是合法出口：放弃回答不触发必答校验
    # （2026-09-20 实测：校验排在跳过前面，跳过永远 422）。
    adapter = QuestionCapableAdapter(
        scripts=[
            [
                RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="Waiting for the user: 是否继续？",
                    data={
                        "interrupt": {
                            "question": "是否继续？",
                            "options": [],
                            "required": True,
                        }
                    },
                ),
            ],
        ],
        resume_script=[],
    )
    runtime = AgentRuntimeManager(tmp_path, adapter=adapter)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    run = runtime.start(
        thread_id=thread_id,
        message="开始",
        context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
    )
    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        current = runtime.store.get_run(run.run_id)
        if current is not None and current.status == AgentRunStatus.WAITING_CONFIRMATION:
            break
        time.sleep(0.02)
    result = runtime.answer_question(run.run_id, None, timed_out=True)
    assert result["status"] == AgentRunStatus.UNFINISHED.value
    assert runtime.store.get_run(run.run_id).status == AgentRunStatus.UNFINISHED
    question = runtime.store.list_questions(run.run_id)[0]
    assert question["status"] == "timed_out"


def test_cancel_waiting_confirmation_closes_question_and_releases_gate(tmp_path: Path):
    # 用户主动取消等待回答的 run：问题关闭、run 直接终结为 CANCELLED，串行闸门释放
    adapter = QuestionCapableAdapter(
        scripts=[
            [
                RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="Waiting for the user: 是否继续？",
                    data={
                        "interrupt": {
                            "question": "是否继续？",
                            "options": ["是", "否"],
                            "required": True,
                        }
                    },
                ),
            ],
            [RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="ok")],
        ],
        resume_script=[],
    )
    runtime = AgentRuntimeManager(tmp_path, adapter=adapter)
    thread_id = f"thread_q_{abs(hash(tmp_path)) & 0xFFFF}"
    try:
        started = runtime.start(
            thread_id=thread_id,
            message="开始",
            context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
        )
        deadline = time.monotonic() + WAIT_TIMEOUT
        while time.monotonic() < deadline:
            current = runtime.store.get_run(started.run_id)
            if current is not None and current.status == AgentRunStatus.WAITING_CONFIRMATION:
                break
            time.sleep(0.02)
        assert runtime.store.get_run(started.run_id).status == AgentRunStatus.WAITING_CONFIRMATION

        cancelled = runtime.cancel(started.run_id)
        assert cancelled.status == AgentRunStatus.CANCELLED
        assert runtime.store.get_run(started.run_id).status == AgentRunStatus.CANCELLED
        # 未回答的问题被关闭，不再作为 open question 阻塞
        assert runtime.store.get_open_question(started.run_id) is None

        # 串行闸门释放：可再次启动新 run 并正常结束
        again = runtime.start(
            thread_id=thread_id,
            message="再来",
            context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
        )
        _wait_for_status(runtime, again.run_id, {AgentRunStatus.SUCCEEDED})
    finally:
        runtime.close()


def test_interrupt_signal_parsing_translates_to_confirmation():
    # langgraph Interrupt 对象（含 value 包装）转 TASK_CONFIRMATION_REQUIRED 信号
    from cellwiki.services.agent_runtime import _signals_from_interrupt

    class FakeInterrupt:
        def __init__(self, value):
            self.value = value

    signals = _signals_from_interrupt(
        FakeInterrupt(
            {"type": "ask_user_question", "question": "继续吗？", "options": ["是", "否"], "required": True}
        )
    )
    assert len(signals) == 1
    assert signals[0].type == AgentEventType.TASK_CONFIRMATION_REQUIRED
    # 升级前的载荷里选项是字符串列表，且会随 checkpoint 落盘：读回时必须归一化成
    # 选项对象，而不是 str(dict) 或 ValidationError。
    assert signals[0].data["interrupt"]["options"] == [
        {"label": "是", "description": "", "recommended": False},
        {"label": "否", "description": "", "recommended": False},
    ]
    # 截断与清洗
    signals2 = _signals_from_interrupt(
        FakeInterrupt({"question": "x" * 2_500})
    )
    assert len(signals2[0].data["interrupt"]["question"]) <= 2_000


class _InterruptFakeModel(BaseChatModel):
    """真实 langgraph 图所用的假模型：第一次只发 ask_user_question 工具调用，续跑后发最终回答。"""

    calls: int = 0

    @property
    def _llm_type(self) -> str:
        return "interrupt-fake"

    def bind_tools(self, tools, **kwargs):
        return self

    def _bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content="done"))])

    def _stream(self, messages, stop=None, run_manager=None, **kwargs):
        self.calls += 1
        if self.calls == 1:
            yield ChatGenerationChunk(
                message=AIMessageChunk(
                    content="",
                    tool_calls=[
                        {
                            "name": "ask_user_question",
                            "args": {
                                "question": "继续吗？",
                                # 工具入参是选项对象（严格 schema），标签才是答案回传值。
                                "options": [{"label": "是"}, {"label": "否"}],
                            },
                            "id": "call_interrupt",
                            "type": "tool_call",
                        }
                    ],
                )
            )
        else:
            yield ChatGenerationChunk(
                message=AIMessageChunk(content="已按你的选择完成")
            )


def test_real_graph_interrupt_pause_and_command_resume(tmp_path: Path):
    # 端到端：生产路径 —— 真实 langgraph 图 + 工具 interrupt + Command(resume) 续跑
    from cellwiki.agent.app import build_wiki_agent

    (tmp_path / "schema.md").write_text(_maintenance_schema_contract(), encoding="utf-8")
    (tmp_path / "wiki" / "cell_types").mkdir(parents=True, exist_ok=True)
    (tmp_path / "wiki" / "cell_types" / "a.md").write_text(
        valid_cell_type_page(standard_name="a", display_name="Alpha cell"),
        encoding="utf-8",
    )
    graph = build_wiki_agent(tmp_path, model=_InterruptFakeModel())
    runtime = AgentRuntimeManager(tmp_path, adapter=graph)
    thread_id = f"thread_graph_{abs(hash(str(tmp_path))) & 0xFFFF}"

    run = runtime.start(
        thread_id=thread_id,
        message="分析 alpha cell 后问我是否继续",
        context=WikiAgentContext(project_id="cellwiki", thread_id=thread_id),
    )
    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        current = runtime.store.get_run(run.run_id)
        if current is not None and current.status == AgentRunStatus.WAITING_CONFIRMATION:
            break
        time.sleep(0.02)
    assert runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_CONFIRMATION
    question = runtime.store.get_open_question(run.run_id)
    assert question is not None and question["question"] == "继续吗？"

    result = runtime.answer_question(run.run_id, "是")
    # 答题立即返回，续跑段在执行器线程上跑完。
    assert result["status"] == AgentRunStatus.RUNNING.value
    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        if runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED:
            break
        time.sleep(0.02)
    assert runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
    messages = runtime.store.list_context_messages(thread_id)
    assert any("已按你的选择完成" in item["content"] for item in messages)

def test_pending_diff_published_when_workspace_had_no_commits(tmp_path: Path):
    """Bug 回归：fresh 工作区（无初始 commit）的首个 Agent 提交也必须发布待确认 diff。"""
    from cellwiki.services.workspace import ensure_workspace

    repo = tmp_path / "repo"
    repo.mkdir()
    ensure_workspace(repo)  # 初始化但无初始 commit -> run 快照为 None

    class FirstWritingAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "note.md").write_text("agent first change", encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "note.md")
            git.run("commit", "-m", "first agent change")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="done", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=FirstWritingAdapter())
    try:
        started = manager.start(
            thread_id="t_first", message="写笔记", context=_context("t_first")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        for _ in range(100):
            if diffs:
                break
            time.sleep(0.02)
            diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        assert len(diffs) == 1, diffs
        diff = diffs[0]
        assert diff.snapshot_commit is None
        assert diff.commits, "首个 commit 应被收集"
        assert (repo / "note.md").exists()
        accepted = manager.accept_pending_diff(diff.diff_id)
        assert accepted.status == PendingDiffStatus.ACCEPTED
    finally:
        manager.close()

def test_pending_diff_blocks_new_run_until_resolved(tmp_path: Path):
    """pending diff 门禁：存在未审 PENDING diff 时，新 run（含只读）被拒绝；
    接受 diff 后可以继续。"""
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)

    class WritingAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "note.md").write_text("agent note", encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "note.md")
            git.run("commit", "-m", "agent change")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="done", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=WritingAdapter())
    try:
        started = manager.start(
            thread_id="t_gate_diff", message="写笔记", context=_context("t_gate_diff")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        for _ in range(100):
            if diffs:
                break
            time.sleep(0.02)
            diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        assert len(diffs) == 1
        # PENDING diff 阻塞新 run
        with pytest.raises(AgentRunInProgressError):
            manager.start(
                thread_id="t_gate_diff2", message="只读", context=_context("t_gate_diff2")
            )
        # 接受后放行
        manager.accept_pending_diff(diffs[0].diff_id)
        read_only = manager.start(
            thread_id="t_gate_diff3", message="只读", context=_context("t_gate_diff3")
        )
        assert read_only.status in (AgentRunStatus.QUEUED, AgentRunStatus.RUNNING)
    finally:
        manager.close()


# ---------------------------------------------------------------------------


# ---------------------------------------------------------------------------
# 判定时维护 + 系统维护 commit
# ---------------------------------------------------------------------------


def _wait_for_diff(manager: AgentRuntimeManager, run_id: str):
    diffs = manager.store.list_pending_diffs(run_id=run_id)
    for _ in range(int(WAIT_TIMEOUT / 0.02)):
        if diffs:
            return diffs
        time.sleep(0.02)
        diffs = manager.store.list_pending_diffs(run_id=run_id)
    return diffs


def _wait_for_segment_finish(manager: AgentRuntimeManager, run_id: str) -> None:
    """等这一段真正收尾，而不只是等状态与 pending diff 落库。

    两者都写在 ``_forced_lint_audit`` **之前**，而后者还要 ``git add`` + ``commit``
    审计快照。``_finish_run_segment`` 先清 ``_running_run_id``，再在 ``_finalize_lock``
    内执行 ``_publish_segment_unit_locked``，最后才清 ``_run_settings_snapshots``。
    等三者都收口，测试紧接着动 git 才不会撞上未释放的 ``index.lock``。
    """
    suspended_statuses = {
        AgentRunStatus.WAITING_CONFIRMATION,
        AgentRunStatus.WAITING_JOB,
    }
    index_lock = manager.project_root / ".git" / "index.lock"
    for _ in range(int(WAIT_TIMEOUT / 0.02)):
        if manager._running_run_id is None and not index_lock.exists():
            run = manager.store.get_run(run_id)
            is_suspended = run is not None and run.status in suspended_statuses
            if is_suspended or run_id not in manager._run_settings_snapshots:
                with manager._finalize_lock:
                    if not index_lock.exists():
                        return
        time.sleep(0.02)
    raise AssertionError(f"run {run_id} never released the serial gate")


def _wait_for_file_text(path: Path, fragment: str) -> str:
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    for _ in range(int(WAIT_TIMEOUT / 0.02)):
        if fragment in text:
            return text
        time.sleep(0.02)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
    return text


def _wait_for_maintenance_subject(repo: Path, fragment: str) -> list[str]:
    subjects: list[str] = []
    # 每轮都要跑一次 git log，用 0.1s 间隔凑满同一个等待上限，避免空转打满 CPU。
    for _ in range(int(WAIT_TIMEOUT / 0.1)):
        subjects = [
            line.split(" ", 1)[-1]
            for line in GitExecutor(repo).run("log", "--oneline").splitlines()
            if line.split(" ", 1)[-1].startswith("chore(system): maintenance")
        ]
        if any(fragment in line for line in subjects):
            return subjects
        time.sleep(0.1)
    return subjects


def _maintenance_schema_contract() -> str:
    return minimal_schema_contract()


class _MaintenanceWritingAdapter:
    """Write one schema-valid wiki page with distinct content per call, then finish."""

    def __init__(self, repo: Path):
        self.repo = repo
        self.calls = 0

    def execute(self, *, thread_id, message, context) -> Any:
        self.calls += 1
        schema = self.repo / "schema.md"
        if self.calls == 1:
            schema.write_text(_maintenance_schema_contract(), encoding="utf-8")
        wiki = self.repo / "wiki" / "cell_types"
        wiki.mkdir(parents=True, exist_ok=True)
        (wiki / "alpha_cell.md").write_text(
            valid_cell_type_page(
                standard_name="alpha_cell",
                display_name="Alpha Cell",
                body_suffix=f"body-{self.calls}\n",
            ),
            encoding="utf-8",
        )
        git = GitExecutor(self.repo)
        git.run("add", "schema.md", "wiki/cell_types/alpha_cell.md")
        git.run("commit", "-m", f"agent change {self.calls}")
        yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})


def test_accept_publishes_pending_diff_without_system_files_and_runs_maintenance(
    tmp_path: Path,
):
    repo = _prepared_workspace(tmp_path)
    manager = AgentRuntimeManager(repo, adapter=_MaintenanceWritingAdapter(repo))
    try:
        started = manager.start(
            thread_id="t_maint", message="写条目", context=_context("t_maint")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1, diffs
        diff = diffs[0]
        # 待审补丁不含任何系统维护文件
        patch = manager.pending_diff_patch(diff.diff_id)
        for name in ("overview.md", "statistics.md", "log.md", "audit_report.md"):
            assert name not in patch, name
        assert "alpha_cell.md" in patch
        # 强制 lint 快照已追加到 audit_report.md（run 收尾线程异步，轮询等待）
        audit = _wait_for_file_text(
            repo / "audit_report.md", started.run_id
        )
        assert "Audit snapshot" in audit
        # 接受 -> 派生重建 + log 记录 + 系统维护 commit
        accepted = manager.accept_pending_diff(diff.diff_id)
        assert accepted.status == PendingDiffStatus.ACCEPTED
        assert "知识条目总数" in (repo / "overview.md").read_text(encoding="utf-8")
        assert "| **总计** |" in (repo / "statistics.md").read_text(encoding="utf-8")
        assert f"accepted | run {started.run_id}" in (repo / "log.md").read_text(encoding="utf-8")
        subjects = _wait_for_maintenance_subject(repo, "(accepted)")
        assert any("run " + started.run_id in line for line in subjects)
        events = manager.store.list_events(started.run_id)
        assert any(ev.data.get("kind") == "maintenance" for ev in events)
    finally:
        manager.close()


def test_reject_reverts_agent_commits_and_keeps_audit_record(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    manager = AgentRuntimeManager(repo, adapter=_MaintenanceWritingAdapter(repo))
    try:
        started = manager.start(
            thread_id="t_rej", message="写条目", context=_context("t_rej")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1, diffs
        diff = diffs[0]
        # 等审计快照落盘后再读基线
        _wait_for_file_text(repo / "audit_report.md", started.run_id)
        audit_before = (repo / "audit_report.md").read_text(encoding="utf-8")
        rejected = manager.reject_pending_diff(diff.diff_id)
        assert rejected.status == PendingDiffStatus.REJECTED
        # Agent 内容被回滚，审计记录与 log 拒绝记录保留
        assert not (repo / "wiki" / "cell_types" / "alpha-cell.md").exists()
        assert (repo / "audit_report.md").read_text(encoding="utf-8") == audit_before
        assert f"rejected | run {started.run_id}" in (repo / "log.md").read_text(encoding="utf-8")
    finally:
        manager.close()


def test_unfinished_run_appends_pause_log(tmp_path: Path):
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    signals = [
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="token",
            data={},
            model_call_id=f"model_call_{index}",
            input_tokens=10,
            output_tokens=10,
        )
        for index in range(6)
    ]
    adapter = ScriptedAdapter([signals])
    manager = AgentRuntimeManager(repo, adapter=adapter)
    try:
        started = manager.start(
            thread_id="t_uf",
            message="超预算",
            context=_context("t_uf"),
            budget=RunBudget(max_model_calls=3),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        log = _wait_for_file_text(repo / "log.md", f"unfinished | run {started.run_id}")
        assert "unfinished" in log
    finally:
        manager.close()


def test_maintenance_failure_does_not_block_verdict_and_retries_at_next_start(
    tmp_path: Path,
    monkeypatch,
):
    from cellwiki.services import agent_runtime as runtime_mod

    original = runtime_mod.maintain_after_accept
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    manager = AgentRuntimeManager(repo, adapter=_MaintenanceWritingAdapter(repo))
    try:
        started = manager.start(
            thread_id="t_fail", message="写条目", context=_context("t_fail")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1, diffs
        diff = diffs[0]

        def boom(*args, **kwargs):
            raise RuntimeError("simulated maintenance failure")

        monkeypatch.setattr(runtime_mod, "maintain_after_accept", boom)
        accepted = manager.accept_pending_diff(diff.diff_id)
        # 判定不被维护失败阻塞
        assert accepted.status == PendingDiffStatus.ACCEPTED
        marked = manager.store.get_pending_diff(diff.diff_id)
        assert marked.data["maintenance"]["status"] == "failed"
        events = manager.store.list_events(started.run_id)
        assert any(ev.data.get("kind") == "maintenance_failed" for ev in events)
        # 六根文件存在但仅模板：维护重建标记未写入
        overview = (repo / "overview.md").read_text(encoding="utf-8")
        assert "知识条目总数" not in overview

        # 恢复维护函数，下一次 run 启动自动重试成功
        monkeypatch.setattr(runtime_mod, "maintain_after_accept", original)
        resumed = manager.start(
            thread_id="t_retry", message="触发重试", context=_context("t_retry")
        )
        _wait_for_file_text(repo / "overview.md", "知识条目总数")
        assert f"accepted | run {started.run_id}" in (repo / "log.md").read_text(encoding="utf-8")
        marked = manager.store.get_pending_diff(diff.diff_id)
        assert marked.data["maintenance"]["status"] == "ok"
        _wait_for_status(manager, resumed.run_id, {AgentRunStatus.SUCCEEDED})
    finally:
        manager.close()

def test_foreign_staged_does_not_block_accept_and_warning_is_actionable(
    tmp_path: Path,
):
    """现场回归：中止 run 留下的外来暂存不再卡死接受判定与维护。

    实测：批量 ingest 预算中止时 index 里留有 staged 文件，之后每次接受都
    maintenance_failed（"unexpected staged changes"），派生文件永久过期。
    现在维护提交路径限定：自己的派生文件照常 commit，stray 原样留在暂存区，
    事件里带文件清单（可执行提示），而不是笼统的 "will retry"。
    """
    repo = tmp_path / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    manager = AgentRuntimeManager(repo, adapter=_MaintenanceWritingAdapter(repo))
    try:
        started = manager.start(
            thread_id="t_foreign", message="写条目", context=_context("t_foreign")
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        # 本段的写侧 git（含强制 lint 审计提交）必须结束，下面自己 add 才不撞锁。
        _wait_for_segment_finish(manager, started.run_id)

        git = GitExecutor(repo)
        (repo / "stray.md").write_text("user staged", encoding="utf-8")
        git.run("add", "stray.md")

        accepted = manager.accept_pending_diff(diff.diff_id)
        assert accepted.status == PendingDiffStatus.ACCEPTED
        marked = manager.store.get_pending_diff(diff.diff_id)
        marker = marked.data["maintenance"]
        assert marker["status"] == "ok", marker
        assert "stray.md" in marker.get("foreign_staged", []), marker
        # 派生文件真的被维护重建并提交了。
        assert "知识条目总数" in (repo / "overview.md").read_text(encoding="utf-8")
        # stray 没有被系统提交，也仍留在暂存区。
        status = git.run("status", "--short")
        assert any(
            line.startswith("A ") and line[3:] == "stray.md"
            for line in status.splitlines()
        ), status
        events = manager.store.list_events(started.run_id)
        maintenance_events = [
            ev for ev in events if ev.data.get("kind") == "maintenance"
        ]
        assert any("stray.md" in ev.message for ev in maintenance_events), [
            ev.message for ev in maintenance_events
        ]
    finally:
        manager.close()


class _TypewriterFakeModel(BaseChatModel):
    """逐 token 流式回归样板：每次调用按多个 chunk 吐出正文。

    模拟流式打开后的真实行为：chunk 共享同一消息 id（聚合与去重依赖它），
    运行时必须把每个 chunk 落成独立的 message_delta 事件。
    """

    @property
    def _llm_type(self) -> str:
        return "typewriter-fake"

    def bind_tools(self, tools, **kwargs):
        return self

    def _bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        return ChatResult(
            generations=[
                ChatGeneration(
                    message=AIMessage(content="第一句第二句第三句", id="call_typewriter")
                )
            ]
        )

    def _stream(self, messages, stop=None, run_manager=None, **kwargs):
        for token in ("第一句", "第二句", "第三句"):
            yield ChatGenerationChunk(
                message=AIMessageChunk(content=token, id="call_typewriter")
            )


def test_real_graph_streams_multiple_message_deltas(tmp_path: Path):
    """逐 token 流式契约：
    模型按多 chunk 流式输出时，事件表必须出现多条 message_delta，
    而不是旧行为里每次调用一条聚合块。"""
    from cellwiki.agent.app import build_wiki_agent

    (tmp_path / "wiki").mkdir(parents=True, exist_ok=True)
    graph = build_wiki_agent(tmp_path, model=_TypewriterFakeModel())
    runtime = AgentRuntimeManager(tmp_path, adapter=graph)
    try:
        thread_id = "thread_typewriter"
        run = runtime.start(
            thread_id=thread_id,
            message="流式说一句",
            context=_context(thread_id),
        )
        _wait_for_status(runtime, run.run_id, {AgentRunStatus.SUCCEEDED})
        events = runtime.store.list_events(run.run_id)
        deltas = [event for event in events if event.type == AgentEventType.MESSAGE_DELTA]
        assert len(deltas) >= 3, [event.message for event in deltas]
        assert "".join(event.message for event in deltas) == "第一句第二句第三句"
    finally:
        runtime.close()


# ---- 不变式 1 收口（run 收尾强制版本化） ----


def _wait_for_event(manager: AgentRuntimeManager, run_id: str, event_type: AgentEventType):
    events = manager.store.list_events(run_id)
    for _ in range(int(WAIT_TIMEOUT / 0.02)):
        matched = [event for event in events if event.type == event_type]
        if matched:
            return matched
        time.sleep(0.02)
        events = manager.store.list_events(run_id)
    return [event for event in events if event.type == event_type]


def _prepared_workspace(tmp: Path) -> Path:
    """带已提交脚手架的干净工作区：模拟新工作区完成首轮系统初始化后的稳定基线。

    产品里脚手架由 ensure_workspace 惰性创建且不落 commit（被既有测试钉住的
    snapshot=None 语义）；收口 sweep 会把脚手架一并收进首个审批单元（提案已
    记录该取舍）。这里的测试只关心 run 自身的改动，所以先把基线清干净。
    """
    import subprocess

    from cellwiki.services.workspace import ensure_workspace

    repo = tmp / "repo"
    repo.mkdir()
    _init_git_repo(repo)
    ensure_workspace(repo)
    subprocess.run(["git", "-C", str(repo), "add", "--all"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "workspace scaffold"],
        check=True,
        capture_output=True,
    )
    return repo


def test_run_finishing_with_uncommitted_changes_is_auto_versioned(tmp_path: Path):
    """回归（P0-1）：模型写文件但不 commit 时，收尾系统代为版本化并进审批。

    修复前：run 落 SUCCEEDED、无 pending diff，改动以脏工作区直接生效。
    """
    repo = _prepared_workspace(tmp_path)

    class WriterWithoutCommit:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "uncommitted.md").write_text("dirty note", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="写好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=WriterWithoutCommit())
    try:
        started = manager.start(
            thread_id="t_autoversion",
            message="写但不提交",
            context=_context("t_autoversion"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert diff.status == PendingDiffStatus.PENDING
        assert "uncommitted.md" in diff.files
        patch = manager.pending_diff_patch(diff.diff_id)
        assert "dirty note" in patch
        # 自动收口 commit 的 message 可辨识为系统代提交
        log = GitExecutor(repo).run("log", "--oneline")
        assert f"wip(agent): auto-version uncommitted changes from run {started.run_id}" in log
        # 收口动作在时间线上留有 progress 事件
        progress = _wait_for_event(manager, started.run_id, AgentEventType.PROGRESS)
        assert any("自动提交" in event.message for event in progress)
        assert (repo / "uncommitted.md").read_text(encoding="utf-8") == "dirty note"
    finally:
        manager.close()


def test_question_park_defers_versioning_until_run_settles(tmp_path: Path):
    """挂起（ask_user_question）不提前版本化或发布半成品 diff；答题续跑完成后统一收口为单个审批单元。"""
    repo = _prepared_workspace(tmp_path)

    class ParkThenFinishWriter:
        def execute(
            self, *, thread_id, message, context, resume=None
        ) -> Any:
            if resume is None:
                (repo / "parked.md").write_text("parked note", encoding="utf-8")
                yield RuntimeSignal(
                    type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                    message="继续吗？",
                    data={
                        "interrupt": {
                            "question": "继续吗？",
                            "options": ["是", "否"],
                            "required": True,
                        }
                    },
                )
                return
            (repo / "resumed.md").write_text("resumed note", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE,
                message="已完成全部写入",
                data={},
            )

    manager = AgentRuntimeManager(repo, adapter=ParkThenFinishWriter())
    try:
        started = manager.start(
            thread_id="t_park_dirty",
            message="写完问我",
            context=_context("t_park_dirty"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.WAITING_CONFIRMATION})
        # 等段尾清理完成后确认：挂起态不触发自动提交，不提前发布 pending diff
        time.sleep(0.15)
        assert manager.store.list_pending_diffs(run_id=started.run_id) == []
        log_while_waiting = GitExecutor(repo).run("log", "--oneline")
        assert f"wip(agent): auto-version uncommitted changes from run {started.run_id}" not in log_while_waiting

        # 用户作答续跑 -> 最终收口一次性打包挂起前后的全部变更
        manager.answer_question(started.run_id, "是")
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1
        assert "parked.md" in diffs[0].files
        assert "resumed.md" in diffs[0].files
        log_after = GitExecutor(repo).run("log", "--oneline")
        assert f"wip(agent): auto-version uncommitted changes from run {started.run_id}" in log_after
    finally:
        manager.close()


def test_question_timeout_versions_and_publishes_dirty_changes(tmp_path: Path):
    """挂起提问超时跳过转入 UNFINISHED 时，挂起前的未提交变更仍按不变式 1 收口进待审 diff。"""
    repo = _prepared_workspace(tmp_path)

    class ParkWriter:
        def execute(self, *, thread_id, message, context, resume=None) -> Any:
            (repo / "parked_timeout.md").write_text("timeout note", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
                message="继续吗？",
                data={
                    "interrupt": {
                        "question": "继续吗？",
                        "options": ["是", "否"],
                        "required": True,
                    }
                },
            )

    manager = AgentRuntimeManager(repo, adapter=ParkWriter())
    try:
        started = manager.start(
            thread_id="t_park_timeout",
            message="写完问我",
            context=_context("t_park_timeout"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.WAITING_CONFIRMATION})
        assert manager.store.list_pending_diffs(run_id=started.run_id) == []

        manager.answer_question(started.run_id, None, timed_out=True)
        assert manager.store.get_run(started.run_id).status == AgentRunStatus.UNFINISHED
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1
        assert "parked_timeout.md" in diffs[0].files
    finally:
        manager.close()


def test_auto_version_excludes_local_credentials(tmp_path: Path):
    """本地 .env 凭据不得进入自动收口 commit 或审批 diff。"""

    repo = _prepared_workspace(tmp_path)
    # 模拟旧工作区：.gitignore 还没有 .env 规则，收口必须自己兜底。
    (repo / ".gitignore").write_text("data/runtime/\n", encoding="utf-8")
    (repo / ".env").write_text(
        "OPENAI_API_KEY=sk-secret-test\n", encoding="utf-8"
    )

    class WriterWithoutCommit:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "note.md").write_text("note", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="写好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=WriterWithoutCommit())
    try:
        started = manager.start(
            thread_id="t_autoversion_env",
            message="写但不提交",
            context=_context("t_autoversion_env"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert "note.md" in diff.files
        assert ".env" not in diff.files
        patch = manager.pending_diff_patch(diff.diff_id)
        assert "sk-secret-test" not in patch
        wip_sha = _wip_commit_sha(repo, started.run_id)
        import subprocess

        changed = subprocess.run(
            ["git", "-C", str(repo), "show", "--name-only", "--format=", wip_sha],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        assert ".env" not in changed.stdout
        assert (repo / ".env").read_text(encoding="utf-8") == (
            "OPENAI_API_KEY=sk-secret-test\n"
        )
    finally:
        manager.close()


class _StubRootClient:
    def __init__(self) -> None:
        self.closed = False

    def close(self) -> None:
        self.closed = True


class _StubAgentModel:
    """只提供看门狗要断的那条连接，用于在测试里观察断连与轮换。"""

    def __init__(self) -> None:
        self.root_client = _StubRootClient()


def test_forced_close_at_segment_end_rotates_built_agent(tmp_path: Path):
    """回归：看门狗断连后流"正常结束"时，段尾也必须轮换已断的图。

    取消升级到看门狗断连后，这段流可能正常结束（取消门在安全事件边界命中时，
    ``_execute_bound`` 的兜底 except 轮不到），``_take_forced_close`` 就没人调用。
    不轮换的话 ``_built_adapter`` 继续缓存挂着已 close() client 的图，后续每个 run
    都拿旧图发请求、以 APIConnectionError 失败，直到 daemon 重启（2026-10-19 实测）。
    """

    repo = _prepared_workspace(tmp_path)
    adapter = BlockingAdapter()
    manager = AgentRuntimeManager(repo, adapter=adapter)
    try:
        started = manager.start(
            thread_id="t_forced_close_rotate",
            message="写点东西",
            context=_context("t_forced_close_rotate"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.RUNNING})
        # 模拟图路径：缓存图与模型句柄都在，随后看门狗断开这条连接。
        manager._built_adapter = object()
        manager._built_adapter_key = ("default", "deepseek-flash")
        model = _StubAgentModel()
        manager._agent_model = model
        manager._on_stream_watchdog_expire(started.run_id, escalated=True)
        assert model.root_client.closed is True

        adapter.release.set()  # 让这段流正常结束，而不是抛错
        _wait_for_status(
            manager,
            started.run_id,
            {
                AgentRunStatus.SUCCEEDED,
                AgentRunStatus.FAILED,
                AgentRunStatus.UNFINISHED,
                AgentRunStatus.CANCELLED,
            },
        )
        deadline = time.monotonic() + WAIT_TIMEOUT
        while time.monotonic() < deadline and manager._built_adapter is not None:
            time.sleep(0.02)

        assert manager._built_adapter is None, "段尾必须丢掉已断连的图"
        assert manager._built_adapter_key is None
    finally:
        manager.close()


def test_auto_version_survives_ignored_local_credentials(tmp_path: Path):
    """回归：工作区脚手架忽略 .env 时，自动收口不得被 ignored 检查打回。

    新工作区的 .gitignore 自带 ``.env`` 规则（workspace.py 的脚手架内容）。
    字面量排除项 ``:(exclude).env`` 会命中 ``git add`` 对显式点名 ignored 文件
    的检查，让整条 add fatal、收口失败、run 落 unfinished。排除项必须是
    ``:(exclude,glob)**/.env`` 这类 glob 形态。
    """

    repo = _prepared_workspace(tmp_path)
    (repo / ".env").write_text("OPENAI_API_KEY=sk-secret-test\n", encoding="utf-8")

    class WriterWithoutCommit:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "note.md").write_text("note", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="写好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=WriterWithoutCommit())
    try:
        started = manager.start(
            thread_id="t_autoversion_ignored_env",
            message="写但不提交",
            context=_context("t_autoversion_ignored_env"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert "note.md" in diff.files
        assert ".env" not in diff.files
        assert "sk-secret-test" not in manager.pending_diff_patch(diff.diff_id)
    finally:
        manager.close()


def test_auto_version_failure_marks_run_unfinished(tmp_path: Path):
    """自动收口不可行（index 被锁）时 run 落 unfinished，而不是 SUCCEEDED 带脏区。"""
    repo = _prepared_workspace(tmp_path)

    class WriterWithoutCommit:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "locked.md").write_text("will stay dirty", encoding="utf-8")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="写好了", data={}
            )

    lock = repo / ".git" / "index.lock"
    lock.write_bytes(b"")
    manager = AgentRuntimeManager(repo, adapter=WriterWithoutCommit())
    try:
        started = manager.start(
            thread_id="t_lock",
            message="写但不提交",
            context=_context("t_lock"),
        )
        run = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert run.error_type == AgentErrorType.SYSTEM
        assert "could not be auto-committed" in (run.error_message or "")
        assert (repo / "locked.md").exists(), "改动保留在工作区等待续跑"
        diffs = manager.store.list_pending_diffs(run_id=started.run_id)
        assert not diffs, "收口失败时不得发布审批单元"
    finally:
        manager.close()


# ---- 自动收口脏状态矩阵（2026-09-18 事故回归）----
# 逐路径 add 对"已暂存的删除/改名旧路径"必现 fatal（pathspec 已不匹配任何
# 文件）：88 页删除悬在已暂存态后，所有 run 的收口重复失败、全部落
# unfinished。自动收口因此改为整树排除式 add + commit --only（与 add 圈
# 同一范围）。取舍：index 里预暂存的系统维护文件改动（外来暂存）不卷入
# wip commit，留在 index 等用户处置，见 test_auto_version_staged_system_files。
# 页面走 schema 契约（wiki/cell_types/<id>.md 有效页）：删除页离开工作树
# 后 lint 天然跳过，修改/新增页保持 lint 干净，schema gate 不会拦截收口。


def _commit_pages(repo: Path, *standard_names: str) -> None:
    """在基线里提交若干有效 wiki 页，供后续制造删除/修改类脏状态。"""
    import subprocess

    for name in standard_names:
        path = repo / "wiki" / "cell_types" / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            valid_cell_type_page(standard_name=name, display_name=name),
            encoding="utf-8",
        )
    subprocess.run(["git", "-C", str(repo), "add", "wiki"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "seed pages"],
        check=True,
        capture_output=True,
    )


def _stage_paths(repo: Path, *paths: str) -> None:
    import subprocess

    subprocess.run(
        ["git", "-C", str(repo), "add", *paths], check=True, capture_output=True
    )


def _wip_commit_sha(repo: Path, run_id: str) -> str:
    """返回该 run 的自动收口 commit sha（message 含确定性 run 标识）。"""
    import subprocess

    result = subprocess.run(
        ["git", "-C", str(repo), "log", "--format=%H %s"],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    wanted = f"wip(agent): auto-version uncommitted changes from run {run_id}"
    for line in result.stdout.splitlines():
        sha, _, subject = line.partition(" ")
        if subject == wanted:
            return sha
    raise AssertionError(f"no auto-version commit for run {run_id}")


def _wait_for_commit_subject(repo: Path, marker: str) -> None:
    """Wait until a commit subject containing marker exists."""
    import subprocess

    deadline = time.monotonic() + WAIT_TIMEOUT
    while time.monotonic() < deadline:
        result = subprocess.run(
            ["git", "-C", str(repo), "log", "--format=%s", "-20"],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if marker in result.stdout:
            return
        time.sleep(0.02)
    raise AssertionError(f"no commit subject containing {marker!r}")


def _name_status(repo: Path, sha: str) -> dict[str, str]:
    import subprocess

    result = subprocess.run(
        # --no-renames：git 默认 rename 检测会把"删除 + 新文件"配对成一条
        # R 记录，按文件断言时需要无歧义的 D/M/A 行
        ["git", "-C", str(repo), "show", "--name-status", "--no-renames", "--format=", sha],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    rows: dict[str, str] = {}
    for line in result.stdout.splitlines():
        parts = line.split("\t")
        if len(parts) >= 2:
            rows[parts[-1]] = parts[0]
    return rows


_SYSTEM_MAINTAINED = {"overview.md", "statistics.md", "log.md", "audit_report.md"}


def _dirty_paths(repo: Path) -> set[str]:
    raw = GitExecutor(repo).run("status", "--porcelain")
    paths: set[str] = set()
    for line in raw.splitlines():
        if len(line) < 4:
            continue
        path = line[3:]
        if " -> " in path:
            paths.update(part for part in path.split(" -> ") if part)
        else:
            paths.add(path)
    return paths


def _assert_clean_except_system(repo: Path) -> None:
    """收口后除系统维护文件外工作区必须干净（系统文件按设计留在脏区）。"""
    leftover = _dirty_paths(repo) - _SYSTEM_MAINTAINED
    assert not leftover, f"non-system paths left dirty: {sorted(leftover)}"


def test_auto_version_unstaged_deletion(tmp_path: Path):
    """脏状态 (a) 未暂存删除：收口把删除带进 wip commit 与审批单元。"""
    repo = _prepare_schema_workspace(tmp_path)
    _commit_pages(repo, "gone_cell")

    class UnstagedDeleter:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "wiki" / "cell_types" / "gone_cell.md").unlink()
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="删好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=UnstagedDeleter())
    try:
        started = manager.start(
            thread_id="t_dirty_a",
            message="删页不提交",
            context=_context("t_dirty_a"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert "wiki/cell_types/gone_cell.md" in diff.files
        rows = _name_status(repo, _wip_commit_sha(repo, started.run_id))
        assert rows["wiki/cell_types/gone_cell.md"] == "D"
        _assert_clean_except_system(repo)
    finally:
        manager.close()


def test_auto_version_staged_deletion(tmp_path: Path):
    """脏状态 (b) 已暂存删除（事故形态）：收口不再 fatal，run 正常成功。

    修复前：``git add wiki/cell_types/gone_cell.md`` 对已暂存删除 fatal，
    run 落 unfinished，且每次重试收口重复失败。
    """
    repo = _prepare_schema_workspace(tmp_path)
    _commit_pages(repo, "gone_cell")

    class StagedDeleter:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "wiki" / "cell_types" / "gone_cell.md").unlink()
            _stage_paths(repo, "wiki/cell_types/gone_cell.md")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="删好并暂存", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=StagedDeleter())
    try:
        started = manager.start(
            thread_id="t_dirty_b",
            message="删页暂存不提交",
            context=_context("t_dirty_b"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert "wiki/cell_types/gone_cell.md" in diff.files
        rows = _name_status(repo, _wip_commit_sha(repo, started.run_id))
        assert rows["wiki/cell_types/gone_cell.md"] == "D"
        _assert_clean_except_system(repo)
        # 幂等：重复收口不产生新 wip commit（run 结束后的异步系统维护
        # commit 会动 HEAD，比对该 run 的 wip sha 才不受竞态干扰）
        wip_before = _wip_commit_sha(repo, started.run_id)
        manager._ensure_run_versioned(started.run_id)
        assert _wip_commit_sha(repo, started.run_id) == wip_before
    finally:
        manager.close()


def test_auto_version_tracked_modification(tmp_path: Path):
    """脏状态 (c) 已跟踪文件修改：收口进 wip commit 与审批单元。"""
    repo = _prepare_schema_workspace(tmp_path)
    _commit_pages(repo, "edited_cell")

    class Modifier:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "wiki" / "cell_types" / "edited_cell.md").write_text(
                valid_cell_type_page(
                    standard_name="edited_cell", display_name="Edited Cell V2"
                ),
                encoding="utf-8",
            )
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="改好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=Modifier())
    try:
        started = manager.start(
            thread_id="t_dirty_c",
            message="改页不提交",
            context=_context("t_dirty_c"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        assert "wiki/cell_types/edited_cell.md" in diff.files
        rows = _name_status(repo, _wip_commit_sha(repo, started.run_id))
        assert rows["wiki/cell_types/edited_cell.md"] == "M"
        _assert_clean_except_system(repo)
    finally:
        manager.close()


def test_auto_version_mixed_dirty_states(tmp_path: Path):
    """脏状态 (d) 混合：已暂存删除 + 未暂存删除 + 修改 + 新文件 + 四个系统
    维护文件的外部改动——一次收口全收，系统文件一个不卷。"""
    repo = _prepare_schema_workspace(tmp_path)
    _commit_pages(repo, "staged_gone_cell", "plain_gone_cell", "edited_cell")

    class MixedWriter:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "wiki" / "cell_types" / "staged_gone_cell.md").unlink()
            _stage_paths(repo, "wiki/cell_types/staged_gone_cell.md")
            (repo / "wiki" / "cell_types" / "plain_gone_cell.md").unlink()
            (repo / "wiki" / "cell_types" / "edited_cell.md").write_text(
                valid_cell_type_page(
                    standard_name="edited_cell", display_name="Edited Cell V2"
                ),
                encoding="utf-8",
            )
            (repo / "wiki" / "cell_types" / "fresh_cell.md").write_text(
                valid_cell_type_page(
                    standard_name="fresh_cell", display_name="Fresh Cell"
                ),
                encoding="utf-8",
            )
            for name in ("overview.md", "statistics.md", "log.md", "audit_report.md"):
                path = repo / name
                path.write_text(
                    path.read_text(encoding="utf-8") + "\nexternal touch\n",
                    encoding="utf-8",
                )
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="都改好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=MixedWriter())
    try:
        started = manager.start(
            thread_id="t_dirty_d",
            message="混合脏状态",
            context=_context("t_dirty_d"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diff = _wait_for_diff(manager, started.run_id)[0]
        # git 默认 rename 检测可能把"未暂存删除 + 新文件"配对成一条
        # {old => new} numstat 记录：展开成两端路径后再断言审批单元内容
        expanded = set(diff.files)
        for entry in diff.files:
            if "{" in entry and " => " in entry and "}" in entry:
                prefix, rest = entry.split("{", 1)
                inner, _, suffix = rest.rpartition("}")
                old, _, new = inner.partition(" => ")
                expanded.update({prefix + old + suffix, prefix + new + suffix})
        assert {
            "wiki/cell_types/staged_gone_cell.md",
            "wiki/cell_types/plain_gone_cell.md",
            "wiki/cell_types/edited_cell.md",
            "wiki/cell_types/fresh_cell.md",
        } <= expanded
        system_files = {"overview.md", "statistics.md", "log.md", "audit_report.md"}
        assert not system_files & set(diff.files)
        rows = _name_status(repo, _wip_commit_sha(repo, started.run_id))
        assert rows["wiki/cell_types/staged_gone_cell.md"] == "D"
        assert rows["wiki/cell_types/plain_gone_cell.md"] == "D"
        assert rows["wiki/cell_types/edited_cell.md"] == "M"
        assert rows["wiki/cell_types/fresh_cell.md"] == "A"
        for name in system_files:
            assert name not in rows, "系统维护文件不得卷入 wip commit"
        # run 结束的强制 lint 快照会追加并提交 audit_report.md；先等该维护提交
        # 落定，避免断言与后台维护线程竞态。
        _wait_for_commit_subject(
            repo, f"maintenance after run {started.run_id} (lint)"
        )
        dirty = _dirty_paths(repo)
        assert "audit_report.md" not in dirty, "audit_report 由 lint 维护提交接管"
        assert "external touch" in (repo / "audit_report.md").read_text(
            encoding="utf-8"
        )
        for name in ("overview.md", "statistics.md", "log.md"):
            assert name in dirty, "未被维护接管的系统文件保持脏区等用户处置"
        # 幂等：重复收口不产生新 wip commit（竞态说明同上）
        wip_before = _wip_commit_sha(repo, started.run_id)
        manager._ensure_run_versioned(started.run_id)
        assert _wip_commit_sha(repo, started.run_id) == wip_before
    finally:
        manager.close()


def test_auto_version_staged_system_files(tmp_path: Path):
    """取舍固化：index 里预暂存的系统维护文件改动（外来暂存）不卷入 wip
    commit——commit 用 --only 与 add 圈同一范围，改动留在 index 等用户处置。"""
    repo = _prepare_schema_workspace(tmp_path)
    _commit_pages(repo, "edited_cell")

    class ForeignStager:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "wiki" / "cell_types" / "edited_cell.md").write_text(
                valid_cell_type_page(
                    standard_name="edited_cell", display_name="Edited Cell V2"
                ),
                encoding="utf-8",
            )
            (repo / "log.md").write_text(
                (repo / "log.md").read_text(encoding="utf-8") + "\nforeign entry\n",
                encoding="utf-8",
            )
            _stage_paths(repo, "log.md")
            yield RuntimeSignal(
                type=AgentEventType.MESSAGE_DELTA, message="改好了", data={}
            )

    manager = AgentRuntimeManager(repo, adapter=ForeignStager())
    try:
        started = manager.start(
            thread_id="t_dirty_sys",
            message="改页并预暂存 log",
            context=_context("t_dirty_sys"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        rows = _name_status(repo, _wip_commit_sha(repo, started.run_id))
        assert rows["wiki/cell_types/edited_cell.md"] == "M"
        assert "log.md" not in rows, "外来暂存的 log.md 改动不得进 wip commit"
        status = GitExecutor(repo).run("status", "--porcelain")
        assert "log.md" in status, "预暂存的 log.md 改动留在 index"
        wip_before = _wip_commit_sha(repo, started.run_id)
        manager._ensure_run_versioned(started.run_id)
        assert _wip_commit_sha(repo, started.run_id) == wip_before
    finally:
        manager.close()


def _schema_gate_contract() -> str:
    return minimal_schema_contract()


def _schema_gate_page(*, valid: bool) -> str:
    if valid:
        return valid_cell_type_page(
            standard_name="cd8_t_cell", display_name="CD8 T Cell"
        )
    return invalid_cell_type_page()


def _prepare_schema_workspace(tmp_path: Path) -> Path:
    import subprocess

    repo = _prepared_workspace(tmp_path)
    (repo / "schema.md").write_text(_schema_gate_contract(), encoding="utf-8")
    (repo / "raw" / "paper_one").mkdir(parents=True)
    (repo / "raw" / "paper_one" / "paper.extracted.txt").write_text(
        "CD8 T cells express CD3D.", encoding="utf-8"
    )
    subprocess.run(["git", "-C", str(repo), "add", "schema.md", "raw"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(repo), "commit", "-m", "schema and source"],
        check=True,
        capture_output=True,
    )
    return repo


def test_schema_gate_blocks_invalid_wiki_change_before_pending_diff(tmp_path: Path):
    repo = _prepare_schema_workspace(tmp_path)

    class InvalidPageAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(_schema_gate_page(valid=False), encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "wiki/cell_types/cd8_t_cell.md")
            git.run("commit", "-m", "add invalid page")
            yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=InvalidPageAdapter())
    try:
        started = manager.start(
            thread_id="t_schema_invalid",
            message="ingest paper_one",
            context=_context("t_schema_invalid"),
        )
        run = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert run.error_type == AgentErrorType.STRUCTURED_OUTPUT
        assert (run.error_message or "").startswith("schema_contract_failed:")
        assert not manager.store.list_pending_diffs(run_id=started.run_id)
        assert _wait_for_event(manager, started.run_id, AgentEventType.REVIEW_REQUIRED)
        gate_rows = [
            event.data.get("schema_gate_errors")
            for event in manager.store.list_events(started.run_id)
            if isinstance(event.data.get("schema_gate_errors"), list)
        ]
        assert gate_rows and gate_rows[0], "run data must carry the gate error list"
    finally:
        manager.close()


def test_schema_gate_allows_valid_wiki_change_and_publishes_pending_diff(tmp_path: Path):
    repo = _prepare_schema_workspace(tmp_path)

    class ValidPageAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(_schema_gate_page(valid=True), encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "wiki/cell_types/cd8_t_cell.md")
            git.run("commit", "-m", "add valid page")
            yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=ValidPageAdapter())
    try:
        started = manager.start(
            thread_id="t_schema_valid",
            message="ingest paper_one",
            context=_context("t_schema_valid"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1
        assert "wiki/cell_types/cd8_t_cell.md" in diffs[0].files
    finally:
        manager.close()


def test_schema_gate_failure_can_be_repaired_then_resumed(tmp_path: Path):
    """After an engineering-side repair, resume re-checks the gate and publishes."""
    repo = _prepare_schema_workspace(tmp_path)
    calls = {"count": 0}

    class RepairThenResumeAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            calls["count"] += 1
            if calls["count"] == 1:
                target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(_schema_gate_page(valid=False), encoding="utf-8")
                git = GitExecutor(repo)
                git.run("add", "wiki/cell_types/cd8_t_cell.md")
                git.run("commit", "-m", "add invalid page")
            yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=RepairThenResumeAdapter())
    try:
        started = manager.start(
            thread_id="t_gate_repair",
            message="ingest paper_one",
            context=_context("t_gate_repair"),
        )
        parked = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert (parked.error_message or "").startswith("schema_contract_failed:")
        assert not manager.store.list_pending_diffs(run_id=started.run_id)
        _wait_for_segment_finish(manager, started.run_id)

        target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
        target.write_text(_schema_gate_page(valid=True), encoding="utf-8")
        git = GitExecutor(repo)
        git.run("add", "wiki/cell_types/cd8_t_cell.md")
        git.run("commit", "-m", "repair page")

        resumed = manager.resume(started.run_id)
        assert resumed.run_id == started.run_id
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        _wait_for_segment_finish(manager, started.run_id)
        diffs = _wait_for_diff(manager, started.run_id)
        assert len(diffs) == 1
        assert "wiki/cell_types/cd8_t_cell.md" in diffs[0].files
    finally:
        manager.close()


def test_previous_gate_issues_are_exposed_to_the_next_run(tmp_path: Path):
    repo = _prepare_schema_workspace(tmp_path)

    class InvalidPageAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(_schema_gate_page(valid=False), encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "wiki/cell_types/cd8_t_cell.md")
            git.run("commit", "-m", "add invalid page")
            yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=InvalidPageAdapter())
    try:
        started = manager.start(
            thread_id="t_gate_context",
            message="ingest paper_one",
            context=_context("t_gate_context"),
        )
        run = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        follow_up = run.model_copy(update={"run_id": "run_follow_up"})
        issues = manager._previous_gate_issues(follow_up)
        assert issues, "next run must see the previous gate issues"
        assert any("cd8_t_cell" in line for line in issues)
    finally:
        manager.close()


def test_schema_gate_blocks_pages_with_undefined_references(tmp_path: Path):
    repo = _prepare_schema_workspace(tmp_path)

    class UndefinedRefAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
            target.parent.mkdir(parents=True, exist_ok=True)
            page = valid_cell_type_page(
                standard_name="cd8_t_cell",
                display_name="CD8 T Cell",
                body_suffix="\n## Notes\n\n- Unsupported claim [r99].\n",
            )
            target.write_text(page, encoding="utf-8")
            git = GitExecutor(repo)
            git.run("add", "wiki/cell_types/cd8_t_cell.md")
            git.run("commit", "-m", "add page with undefined reference")
            yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=UndefinedRefAdapter())
    try:
        started = manager.start(
            thread_id="t_gate_undef_ref",
            message="ingest paper_one",
            context=_context("t_gate_undef_ref"),
        )
        run = _wait_for_status(manager, started.run_id, {AgentRunStatus.UNFINISHED})
        assert (run.error_message or "").startswith("schema_contract_failed:")
        assert "r99" in (run.error_message or "")
        assert not manager.store.list_pending_diffs(run_id=started.run_id)
    finally:
        manager.close()


def test_delete_thread_also_removes_agent_questions(tmp_path: Path):
    import sqlite3
    from cellwiki.domain.questions import PendingQuestion

    manager = AgentRuntimeManager(_prepared_workspace(tmp_path), adapter=ScriptedAdapter([]))
    try:
        thread_id = "thread_q_del"
        manager.store.create_thread(thread_id)
        run = AgentRun(
            run_id="run_q_del",
            thread_id=thread_id,
            status=AgentRunStatus.SUCCEEDED,
            input_message="hi",
        )
        manager.store.create_run(run)
        manager.store.save_pending_question(
            PendingQuestion(
                question_id="q_del",
                run_id="run_q_del",
                thread_id=thread_id,
                question="Which species?",
            )
        )
        deleted = manager.delete_thread(thread_id)
        assert deleted == 1
        with sqlite3.connect(manager.store.path) as conn:
            remaining = conn.execute(
                "SELECT COUNT(*) FROM agent_questions WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()[0]
        assert remaining == 0
    finally:
        manager.close()


def test_propose_workspace_edit_schema_failure_leaves_head_and_file_clean(tmp_path: Path):
    repo = _prepare_schema_workspace(tmp_path)
    target = repo / "wiki" / "cell_types" / "alpha_cell.md"
    target.parent.mkdir(parents=True, exist_ok=True)
    valid_text = valid_cell_type_page()
    target.write_text(valid_text, encoding="utf-8", newline="\n")
    git = GitExecutor(repo)
    git.run("add", "wiki/cell_types/alpha_cell.md")
    git.run("commit", "-m", "add valid alpha page")
    head_before = git.current_head()

    manager = AgentRuntimeManager(repo, adapter=ScriptedAdapter([]))
    try:
        bad_text = invalid_cell_type_page()
        with pytest.raises(ValueError, match="schema_contract_failed"):
            manager.propose_workspace_edit("wiki/cell_types/alpha_cell.md", bad_text)
        assert git.current_head() == head_before
        assert target.read_text(encoding="utf-8") == valid_text
        assert not manager.store.list_pending_diffs()
        runs = manager.store.list_runs(thread_id="thread_workspace_edits", limit=10)
        assert len(runs) == 1
        assert runs[0].status == AgentRunStatus.FAILED
        assert runs[0].error_type == AgentErrorType.STRUCTURED_OUTPUT
    finally:
        manager.close()


def test_changed_paths_for_scope_includes_untracked_wiki_on_unborn_repo(tmp_path: Path):
    """P1 回归：空仓尚无首次 commit（HEAD 不存在）时，lint 范围必须包含未提交的 wiki/ 页面并忽略 gitignore 二进制。"""
    import json

    from cellwiki.agent.tools import build_lint_tools
    from cellwiki.services.run_scope import (
        changed_paths_for_scope,
        clear_run_scope,
        set_run_scope,
    )
    from cellwiki.services.workspace import ensure_workspace

    repo = tmp_path / "unborn_ws"
    ensure_workspace(repo)
    assert not GitExecutor(repo).has_commits()

    bad_page = repo / "wiki" / "cell_types" / "cd14_monocyte.md"
    bad_page.parent.mkdir(parents=True, exist_ok=True)
    bad_page.write_text(_schema_gate_page(valid=False), encoding="utf-8")

    # gitignored binaries under raw/ must not leak into changed paths
    ignored_pdf = repo / "raw" / "paper_one" / "paper_one.pdf"
    ignored_png = repo / "raw" / "paper_one" / "images" / "fig1.png"
    meta = repo / "raw" / "paper_one" / "meta.json"
    ignored_pdf.parent.mkdir(parents=True, exist_ok=True)
    ignored_png.parent.mkdir(parents=True, exist_ok=True)
    ignored_pdf.write_bytes(b"%PDF-1.4\n")
    ignored_png.write_bytes(b"\x89PNG\r\n")
    meta.write_text("{}", encoding="utf-8")

    set_run_scope("run_unborn", None, thread_id="t_unborn")
    try:
        changed = changed_paths_for_scope(repo)
        assert changed is not None
        assert "wiki/cell_types/cd14_monocyte.md" in changed
        assert "raw/paper_one/meta.json" in changed
        assert "raw/paper_one/paper_one.pdf" not in changed
        assert "raw/paper_one/images/fig1.png" not in changed

        lint_tool = build_lint_tools(repo)[0]
        report = json.loads(lint_tool.invoke({}))
        assert report["status"] == "failed"
        assert report["error_count"] > 0
    finally:
        clear_run_scope()


def test_repair_run_after_cancelled_schema_gate_carries_forward_baseline_and_issues(
    tmp_path: Path,
):
    """P2 回归：门禁阻断后用户取消旧 run 并发送修复指令，新 run 承接前序错误列表与未审批基线。"""
    import json

    from cellwiki.services.workspace import ensure_workspace

    repo = tmp_path / "carryover_ws"
    ensure_workspace(repo)
    (repo / "schema.md").write_text(_schema_gate_contract(), encoding="utf-8")
    (repo / "raw" / "paper_one").mkdir(parents=True, exist_ok=True)
    (repo / "raw" / "paper_one" / "meta.json").write_text(
        json.dumps({"source_id": "paper_one"}), encoding="utf-8"
    )
    (repo / "raw" / "paper_one" / "paper_one_complete.md").write_text(
        "# Paper One\n", encoding="utf-8"
    )

    step = {"count": 0}

    class ThreeStepAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            step["count"] += 1
            if step["count"] == 1:
                target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(_schema_gate_page(valid=False), encoding="utf-8")
                git = GitExecutor(repo)
                git.run("add", "wiki/cell_types/cd8_t_cell.md", "raw/paper_one/meta.json")
                git.run("commit", "-m", "initial ingest with schema violation")
                yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="ingested", data={})
            elif step["count"] == 2:
                # Read-only Q&A turn after cancel must NOT trigger schema gate or publish a diff.
                yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="explained", data={})
            else:
                target = repo / "wiki" / "cell_types" / "cd8_t_cell.md"
                target.write_text(_schema_gate_page(valid=True), encoding="utf-8")
                git = GitExecutor(repo)
                git.run("add", "wiki/cell_types/cd8_t_cell.md")
                git.run("commit", "-m", "repair schema violation")
                yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="repaired", data={})

    manager = AgentRuntimeManager(repo, adapter=ThreeStepAdapter())
    try:
        run1 = manager.start(
            thread_id="t_carryover",
            message="ingest paper_one",
            context=_context("t_carryover"),
        )
        parked = _wait_for_status(manager, run1.run_id, {AgentRunStatus.UNFINISHED})
        assert (parked.error_message or "").startswith("schema_contract_failed:")
        _wait_for_segment_finish(manager, run1.run_id)
        assert not manager.store.list_pending_diffs(run_id=run1.run_id)

        # User sends a follow-up message -> frontend cancels unfinished run1 first.
        cancelled = manager.cancel(run1.run_id)
        assert cancelled.status == AgentRunStatus.CANCELLED

        # Intervening read-only Q&A still sees previous gate issues and stays diff-free.
        qa_run = manager.start(
            thread_id="t_carryover",
            message="why did it fail?",
            context=_context("t_carryover"),
        )
        assert manager._previous_gate_issues(qa_run), "cancelled gate-blocked issues must remain visible"
        _wait_for_status(manager, qa_run.run_id, {AgentRunStatus.SUCCEEDED})
        _wait_for_segment_finish(manager, qa_run.run_id)
        assert not manager.store.list_pending_diffs(run_id=qa_run.run_id)

        # Repair run fixes the invalid page -> unified pending diff covers BOTH run1 and repair commits.
        repair_run = manager.start(
            thread_id="t_carryover",
            message="fix the schema errors",
            context=_context("t_carryover"),
        )
        assert manager._previous_gate_issues(repair_run)
        _wait_for_status(manager, repair_run.run_id, {AgentRunStatus.SUCCEEDED})
        _wait_for_segment_finish(manager, repair_run.run_id)

        diffs = _wait_for_diff(manager, repair_run.run_id)
        assert len(diffs) == 1
        assert len(diffs[0].commits) >= 2
        assert "wiki/cell_types/cd8_t_cell.md" in diffs[0].files
        assert "raw/paper_one/meta.json" in diffs[0].files
    finally:
        manager.close()


def test_auto_version_reports_only_non_ignored_committed_files(tmp_path: Path):
    """P2 回归：不变式 1 自动收口事件计数与路径清单必须排除 .gitignore 忽略的二进制文件。"""
    repo = _prepared_workspace(tmp_path)

    class WriterWithIgnoredBinaries:
        def execute(self, *, thread_id, message, context) -> Any:
            (repo / "raw" / "paper_x" / "images").mkdir(parents=True, exist_ok=True)
            (repo / "raw" / "paper_x" / "paper_x.pdf").write_bytes(b"%PDF-1.4\n")
            (repo / "raw" / "paper_x" / "images" / "fig1.png").write_bytes(b"\x89PNG\r\n")
            (repo / "raw" / "paper_x" / "meta.json").write_text("{}", encoding="utf-8")
            (repo / "note.md").write_text("hello\n", encoding="utf-8")
            yield RuntimeSignal(type=AgentEventType.MESSAGE_DELTA, message="done", data={})

    manager = AgentRuntimeManager(repo, adapter=WriterWithIgnoredBinaries())
    try:
        started = manager.start(
            thread_id="t_autoversion_count",
            message="write files",
            context=_context("t_autoversion_count"),
        )
        _wait_for_status(manager, started.run_id, {AgentRunStatus.SUCCEEDED})
        _wait_for_segment_finish(manager, started.run_id)

        events = manager.store.list_events(started.run_id)
        auto_events = [
            ev for ev in events
            if isinstance(ev.data, dict) and "auto_versioned_paths" in ev.data
        ]
        assert auto_events, "expected auto-version progress event"
        reported = auto_events[-1].data["auto_versioned_paths"]
        assert sorted(reported) == ["note.md", "raw/paper_x/meta.json"]
        assert "2 个未提交文件" in auto_events[-1].message
    finally:
        manager.close()
