# =============================================================================
# 运行时存储 —— CellWiki 运行状态和桌面事件的 SQLite 存储
# =============================================================================

# ---------------------------------------------------------------------------
# RuntimeStore —— 运行时存储
# CellWiki 运行状态和桌面事件的 SQLite 持久化存储。
# 提供运行记录的创建、查询、状态转换、事件追加等功能。
# 支持按 thread_id 查询运行列表，按 run_id 获取事件流。
# 所有写入操作使用事务确保数据一致性。
# ---------------------------------------------------------------------------

"""SQLite truth for CellWiki run state and stable desktop events."""

from __future__ import annotations

from contextlib import contextmanager
from collections.abc import Iterator
import json
import sqlite3
import threading
import uuid
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, cast

from pydantic import ValidationError

from cellwiki.domain.runs import (
    AgentErrorType,
    AgentEvent,
    AgentEventType,
    AgentRun,
    AgentRunOutcome,
    AgentSpan,
    AgentRunStatus,
    RunUsage,
)
from cellwiki.domain.pending_diff import PendingDiff, PendingDiffStatus
from cellwiki.services.checkpoints import (
    delete_thread_checkpoints,
    has_run_checkpoint,
    latest_run_checkpoint_id,
)


_TRANSITIONS: dict[AgentRunStatus, set[AgentRunStatus]] = {
    AgentRunStatus.QUEUED: {
        AgentRunStatus.RUNNING,
        AgentRunStatus.WAITING_CONFIRMATION,
        AgentRunStatus.CANCELLED,
        AgentRunStatus.UNFINISHED,
        AgentRunStatus.FAILED,
    },
    AgentRunStatus.RUNNING: {
        AgentRunStatus.UNFINISHED,          # 预算/超时进入，可继续/恢复
        AgentRunStatus.WAITING_CONFIRMATION,
        AgentRunStatus.WAITING_JOB,
        AgentRunStatus.WAITING_APPROVAL,
        AgentRunStatus.APPLYING,
        AgentRunStatus.SUCCEEDED,
        AgentRunStatus.REJECTED,
        AgentRunStatus.FAILED,
        AgentRunStatus.CANCELLING,
    },
    AgentRunStatus.WAITING_CONFIRMATION: {
        AgentRunStatus.RUNNING,
        AgentRunStatus.CANCELLED,
        AgentRunStatus.UNFINISHED,  # 问题超时 -> 非终态待续
    },
    AgentRunStatus.WAITING_JOB: {
        AgentRunStatus.RUNNING,
        AgentRunStatus.UNFINISHED,
        AgentRunStatus.CANCELLED,
        AgentRunStatus.FAILED,
    },
    AgentRunStatus.WAITING_APPROVAL: {
        AgentRunStatus.RUNNING,
        AgentRunStatus.REJECTED,
        AgentRunStatus.CANCELLED,
    },
    AgentRunStatus.APPLYING: {
        AgentRunStatus.VERIFYING,
        AgentRunStatus.FAILED,
    },
    AgentRunStatus.VERIFYING: {
        AgentRunStatus.SUCCEEDED,
        AgentRunStatus.FAILED,
    },
    AgentRunStatus.FAILED: {AgentRunStatus.RETRYING},
    AgentRunStatus.RETRYING: {AgentRunStatus.RUNNING, AgentRunStatus.FAILED, AgentRunStatus.UNFINISHED},
    # RETRYING 也在后继里：is_retryable_run 与 run payload 的 retryable 都宣布中断态
    # 可重试，前端更把 retry 当成「继续」撞上 checkpoint_missing 之后的兜底出路。
    # retry 语义（同 run_id、先删状态键、重放 transcript）没钉死"谁能 retry"。
    AgentRunStatus.UNFINISHED: {
        AgentRunStatus.RUNNING,
        AgentRunStatus.FAILED,
        AgentRunStatus.CANCELLED,
        AgentRunStatus.RETRYING,
    },
    # CANCELLING 能落 UNFINISHED：主动停止是暂停而不是销毁（"用户停止后继续"），
    # 图状态还在载体里。CANCELLED 仍是后继——那是"放弃一个已
    # 中断的 run"，也是松开串行门禁的出口。
    AgentRunStatus.CANCELLING: {AgentRunStatus.CANCELLED, AgentRunStatus.FAILED, AgentRunStatus.UNFINISHED},
    AgentRunStatus.SUCCEEDED: set(),
    AgentRunStatus.REJECTED: set(),
    AgentRunStatus.CANCELLED: set(),
}


class InvalidRunTransitionError(RuntimeError):
    pass


class TerminalRunError(RuntimeError):
    """Raised when code attempts to append work after a finalized run."""


class SerialGateViolationError(RuntimeError):
    """在同一个 BEGIN IMMEDIATE 事务里发现已有活动 run。

    检查与建 run 必须同事务，否则两个并发提交都能通过检查、各建一个 run，
    严格串行门禁形同虚设。由 agent_runtime 翻译成对外的 AgentRunInProgressError。
    """


class ThreadDeletionBlockedError(RuntimeError):
    """Raised when deleting a thread would destroy live work or an undecided verdict."""


# 仍占据严格串行闸门、或仍可被推进的 run 状态。删除线程会把这些行连同其
# worker 的写入目标一起抽走，因此删除护栏与闸门共用这一份定义。
# WAITING_APPROVAL 不在 `_ensure_single_active_run` 的集合里（它由"未判定
# 审批单元阻塞新 run"这条独立门禁覆盖），但对删除而言它同样是活动的。
ACTIVE_RUN_STATUSES: frozenset[AgentRunStatus] = frozenset(
    {
        AgentRunStatus.QUEUED,
        AgentRunStatus.RUNNING,
        AgentRunStatus.RETRYING,
        AgentRunStatus.CANCELLING,
        AgentRunStatus.UNFINISHED,
        AgentRunStatus.WAITING_CONFIRMATION,
        AgentRunStatus.WAITING_JOB,
        AgentRunStatus.WAITING_APPROVAL,
    }
)

_UNSET: Any = object()

# 会话标题的确定性派生参数（不接 LLM）：折叠空白后截 40 字符。
_THREAD_TITLE_MAX_CHARS = 40
_THREAD_TITLE_PLACEHOLDER = "新会话"


def _assert_run_transition(
    current: AgentRunStatus,
    target: AgentRunStatus,
    *,
    allowed_sources: frozenset[AgentRunStatus] | None = None,
    action: str = "run transition",
) -> None:
    """Single legality gate for every path that advances a run's status.

    ``allowed_sources`` narrows ``_TRANSITIONS`` for claim-style entry points
    (resume / retry / approval continuation) whose admission must be stricter
    than the table permits; omitting it means "whatever the table allows".
    New code that moves a run forward must call this instead of re-deriving the
    check, so a tightened gate cannot be bypassed by a second, stale copy.
    """

    if allowed_sources is not None:
        if current not in allowed_sources:
            raise InvalidRunTransitionError(
                f"invalid {action}: {current.value} -> {target.value}"
            )
        return
    if target != current and target not in _TRANSITIONS[current]:
        raise InvalidRunTransitionError(
            f"invalid {action}: {current.value} -> {target.value}"
        )


def _derive_thread_title(message: str) -> str:
    """Collapse whitespace, truncate to 40 chars, fall back to the placeholder."""
    collapsed = " ".join(str(message or "").split())
    if not collapsed:
        return _THREAD_TITLE_PLACEHOLDER
    return collapsed[:_THREAD_TITLE_MAX_CHARS]


def runtime_db_path(project_root: Path) -> Path:
    """Return the runtime SQLite database path without initializing or migrating it."""
    return Path(project_root).resolve() / "data" / "runtime" / "cellwiki.db"


class RuntimeStore:
    """Deep persistence module: schema, transitions, sequencing, and atomic event append live here."""

    def __init__(self, project_root: Path, *, backfill: bool = True):
        # checkpoint 载体与运行库同在 data/runtime 下，
        # 删线程时要按 run 作用域键级联删掉它，因此这里记住工作区根。
        self.project_root = Path(project_root).resolve()
        self.path = runtime_db_path(self.project_root)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self._schema_lock = threading.Lock()
        self._ensure_schema()
        if backfill:
            self._backfill_messages()
            self._backfill_message_reasoning()

    def create_run(
        self,
        run: AgentRun,
        *,
        user_message_data: dict[str, Any] | None = None,
    ) -> AgentRun:
        message_data = user_message_data if user_message_data is not None else {}
        if user_message_data is None and run.attachment_ids:
            # Keep direct RuntimeStore callers and pre-message records compatible.
            message_data = {
                "attachments": [
                    {"attachment_id": attachment_id}
                    for attachment_id in dict.fromkeys(run.attachment_ids)
                ]
            }
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            self._insert_run(connection, run, message_data=message_data)
        return run

    def create_run_if_idle(
        self,
        run: AgentRun,
        *,
        request_id: str | None = None,
        active_statuses: frozenset[AgentRunStatus] = ACTIVE_RUN_STATUSES,
        user_message_data: dict[str, Any] | None = None,
    ) -> tuple[AgentRun, bool]:
        """把"查无活动 run + 建 run"合并进同一 ``BEGIN IMMEDIATE``。

        返回 ``(run, replayed)``。检查与写入同事务是关键：分开做的话两个并发提交
        都能通过检查、各建一个 run，严格串行门禁与幂等门同时失效。命中已有
        ``request_id`` 时返回既有 run 且 ``replayed=True``，调用方仍应回 202。
        """
        message_data = user_message_data if user_message_data is not None else {}
        if user_message_data is None and run.attachment_ids:
            message_data = {
                "attachments": [
                    {"attachment_id": attachment_id}
                    for attachment_id in dict.fromkeys(run.attachment_ids)
                ]
            }
        active_values = sorted(status.value for status in active_statuses)
        placeholders = ", ".join("?" for _ in active_values)
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            if request_id:
                existing = connection.execute(
                    "SELECT payload FROM agent_runs WHERE request_id = ?", (request_id,)
                ).fetchone()
                if existing is not None:
                    return AgentRun.model_validate_json(existing[0]), True
            blocker = connection.execute(
                f"SELECT run_id, status FROM agent_runs WHERE status IN ({placeholders}) "
                "ORDER BY updated_at DESC LIMIT 1",
                active_values,
            ).fetchone()
            if blocker is not None:
                raise SerialGateViolationError(
                    f"another agent run is active: {blocker[0]} ({blocker[1]})"
                )
            self._insert_run(
                connection, run, message_data=message_data, request_id=request_id
            )
        return run, False

    def _insert_run(
        self,
        connection: sqlite3.Connection,
        run: AgentRun,
        *,
        message_data: dict[str, Any],
        request_id: str | None = None,
    ) -> None:
        """Write one run row plus its queued event and user message, in the open transaction."""
        # Keep the registry complete at the storage boundary: the history list
        # reads agent_threads, so a run whose thread was never registered would
        # make that conversation invisible and unreachable again.
        connection.execute(
            "INSERT OR IGNORE INTO agent_threads(thread_id, created_at) VALUES (?, ?)",
            (run.thread_id, run.created_at.isoformat()),
        )
        connection.execute(
            """
            INSERT INTO agent_runs(run_id, thread_id, status, payload, updated_at, request_id)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                run.run_id,
                run.thread_id,
                run.status.value,
                run.model_dump_json(),
                run.updated_at.isoformat(),
                request_id if request_id is not None else run.request_id,
            ),
        )
        self._insert_event(
            connection,
            run,
            AgentEventType.RUN_STATUS,
            message="Run queued.",
            progress=0,
            data={"status": run.status.value},
        )
        self._insert_message(
            connection,
            thread_id=run.thread_id,
            run_id=run.run_id,
            role="user",
            content=run.input_message,
            data=message_data,
        )

    def append_message(
        self,
        *,
        thread_id: str,
        run_id: str,
        role: str,
        content: str,
        data: dict | None = None,
    ) -> dict:
        """Persist one user or assistant message in the durable thread transcript."""
        if role not in {"user", "assistant"}:
            raise ValueError("message role must be user or assistant")
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            self._insert_message(
                connection,
                thread_id=thread_id,
                run_id=run_id,
                role=role,
                content=content,
                data=data or {},
            )
            row = connection.execute(
                """
                SELECT message_id, thread_id, run_id, sequence, role, content, data, created_at
                FROM agent_messages WHERE thread_id = ? AND run_id = ? AND role = ?
                """,
                (thread_id, run_id, role),
            ).fetchone()
        return self._message_payload(row)

    def list_messages(self, thread_id: str) -> list[dict]:
        """Return the complete ordered transcript for a durable thread."""
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT message_id, thread_id, run_id, sequence, role, content, data, created_at
                FROM agent_messages WHERE thread_id = ? ORDER BY sequence
                """,
                (thread_id,),
            ).fetchall()
            process_by_run = {
                run_id: self._list_process_steps(connection, run_id)
                for run_id in {row[2] for row in rows if row[4] == "assistant"}
            }
        return [
            self._message_payload(row, process=process_by_run.get(row[2], []))
            for row in rows
        ]

    def list_context_messages(self, thread_id: str) -> list[dict[str, str]]:
        """Return only observable transcript fields used for later model context."""

        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT run_id, role, content
                FROM agent_messages
                WHERE thread_id = ?
                ORDER BY sequence
                """,
                (thread_id,),
            ).fetchall()
        return [
            {"run_id": str(row[0]), "role": str(row[1]), "content": str(row[2])}
            for row in rows
            if str(row[2]).strip()
        ]

    @staticmethod
    def _model_content_text(content: Any) -> str:
        if isinstance(content, dict):
            text = content.get("text")
            if isinstance(text, str):
                return text
        if isinstance(content, str):
            return content
        return json.dumps(content, ensure_ascii=False, default=str)

    @staticmethod
    def _ensure_transcript_state_locked(
        connection: sqlite3.Connection, thread_id: str
    ) -> tuple[int, str | None]:
        row = connection.execute(
            "SELECT current_epoch, bootstrapped_at FROM agent_transcript_state "
            "WHERE thread_id = ?",
            (thread_id,),
        ).fetchone()
        if row is not None:
            return int(row[0]), cast(str | None, row[1])
        now = datetime.now(UTC).isoformat()
        connection.execute(
            "INSERT INTO agent_transcript_state"
            "(thread_id, current_epoch, bootstrapped_at, updated_at) "
            "VALUES (?, 0, NULL, ?)",
            (thread_id, now),
        )
        return 0, None

    def bootstrap_model_transcript(
        self, thread_id: str, *, exclude_run_id: str | None = None
    ) -> int:
        """Seed a v2 transcript from existing UI messages once per thread."""

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            epoch, bootstrapped_at = self._ensure_transcript_state_locked(
                connection, thread_id
            )
            if bootstrapped_at:
                return epoch
            query = (
                "SELECT message_id, run_id, role, content, data, created_at "
                "FROM agent_messages WHERE thread_id = ?"
            )
            parameters: list[Any] = [thread_id]
            if exclude_run_id is not None:
                query += " AND run_id != ?"
                parameters.append(exclude_run_id)
            query += " ORDER BY sequence"
            rows = connection.execute(query, tuple(parameters)).fetchall()
            sequence = connection.execute(
                "SELECT COALESCE(MAX(sequence), 0) FROM agent_model_messages "
                "WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()[0]
            for row in rows:
                sequence += 1
                content = {"text": str(row[3])}
                connection.execute(
                    """
                    INSERT OR IGNORE INTO agent_model_messages(
                        message_id, thread_id, run_id, cache_epoch, sequence,
                        message_key, kind, role, content_json, content_text,
                        tool_call_id, name, created_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL, NULL, ?)
                    """,
                    (
                        f"model_{uuid.uuid4().hex}",
                        thread_id,
                        str(row[1]),
                        epoch,
                        sequence,
                        f"legacy:{row[0]}",
                        str(row[2]),
                        str(row[2]),
                        json.dumps(content, ensure_ascii=False, default=str),
                        str(row[3]),
                        str(row[5]),
                    ),
                )
            now = datetime.now(UTC).isoformat()
            connection.execute(
                "UPDATE agent_transcript_state SET bootstrapped_at = ?, updated_at = ? "
                "WHERE thread_id = ?",
                (now, now, thread_id),
            )
        return epoch

    def current_transcript_epoch(self, thread_id: str) -> int:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT current_epoch FROM agent_transcript_state WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
        return int(row[0]) if row is not None else 0

    def record_prompt_tokens(self, thread_id: str, tokens: int) -> None:
        """记住 provider 回报的 prompt 真实大小，供下一轮压缩判定当基线。

        覆盖写而不是取最大值：同一 run 内 prompt 追加式增长，最后一次调用即最大
        值；压缩后（epoch 变化）prompt 缩小，也必须落账，否则基线下不来会连环触发。
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            self._ensure_transcript_state_locked(connection, thread_id)
            connection.execute(
                "UPDATE agent_transcript_state SET last_prompt_tokens = ?, "
                "updated_at = ? WHERE thread_id = ?",
                (int(tokens), datetime.now(UTC).isoformat(), thread_id),
            )

    def last_prompt_tokens(self, thread_id: str) -> int | None:
        """最近一次模型调用回报的 prompt 大小；无记录时 None（判定退回估算）。"""

        with self._connect() as connection:
            row = connection.execute(
                "SELECT last_prompt_tokens FROM agent_transcript_state "
                "WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
        if row is None or row[0] is None:
            return None
        return int(row[0])

    def record_completion_tokens(self, thread_id: str, tokens: int) -> None:
        """记住最近一次模型调用生成的输出大小。

        它和 ``last_prompt_tokens`` 合成"当前上下文占用"：那条输出下一轮会被连同
        prompt 一起重发，只报输入会让占用看起来少一块。同样是覆盖写。
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            self._ensure_transcript_state_locked(connection, thread_id)
            connection.execute(
                "UPDATE agent_transcript_state SET last_completion_tokens = ?, "
                "updated_at = ? WHERE thread_id = ?",
                (int(tokens), datetime.now(UTC).isoformat(), thread_id),
            )

    def record_model_call_at(
        self, thread_id: str, when: datetime | None = None
    ) -> None:
        """Persist the latest observed model invocation time for cold-prune gating."""

        timestamp_value = when or datetime.now(UTC)
        if timestamp_value.tzinfo is None:
            timestamp_value = timestamp_value.replace(tzinfo=UTC)
        timestamp = timestamp_value.astimezone(UTC).isoformat()
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            self._ensure_transcript_state_locked(connection, thread_id)
            connection.execute(
                "UPDATE agent_transcript_state SET last_model_call_at = ?, "
                "updated_at = ? WHERE thread_id = ?",
                (timestamp, timestamp, thread_id),
            )

    def last_model_call_at(self, thread_id: str) -> datetime | None:
        """Return the most recently observed model invocation time, if recorded."""

        with self._connect() as connection:
            row = connection.execute(
                "SELECT last_model_call_at FROM agent_transcript_state "
                "WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
        if row is None or row[0] is None:
            return None
        try:
            value = datetime.fromisoformat(str(row[0]))
        except (TypeError, ValueError):
            return None
        return value.replace(tzinfo=UTC) if value.tzinfo is None else value

    def last_completion_tokens(self, thread_id: str) -> int | None:
        """最近一次模型调用的输出大小；无记录时 None。"""

        with self._connect() as connection:
            row = connection.execute(
                "SELECT last_completion_tokens FROM agent_transcript_state "
                "WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
        if row is None or row[0] is None:
            return None
        return int(row[0])

    def append_model_message(
        self,
        *,
        thread_id: str,
        run_id: str,
        kind: str,
        role: str,
        content: Any,
        message_key: str,
        tool_call_id: str | None = None,
        name: str | None = None,
        new_epoch: bool = False,
    ) -> dict[str, Any]:
        """Append or idempotently replace one model-visible message."""

        content_text = self._model_content_text(content)
        content_json = json.dumps(content, ensure_ascii=False, default=str)
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            epoch, _ = self._ensure_transcript_state_locked(connection, thread_id)
            if new_epoch:
                epoch += 1
                connection.execute(
                    "UPDATE agent_transcript_state SET current_epoch = ?, updated_at = ? "
                    "WHERE thread_id = ?",
                    (epoch, datetime.now(UTC).isoformat(), thread_id),
                )
            existing = connection.execute(
                "SELECT message_id, sequence, created_at FROM agent_model_messages "
                "WHERE run_id = ? AND message_key = ?",
                (run_id, message_key),
            ).fetchone()
            if existing is not None:
                connection.execute(
                    """
                    UPDATE agent_model_messages
                    SET cache_epoch = ?, kind = ?, role = ?, content_json = ?,
                        content_text = ?, tool_call_id = ?, name = ?
                    WHERE message_id = ?
                    """,
                    (
                        epoch,
                        kind,
                        role,
                        content_json,
                        content_text,
                        tool_call_id,
                        name,
                        existing[0],
                    ),
                )
                return {
                    "message_id": str(existing[0]),
                    "sequence": int(existing[1]),
                    "cache_epoch": epoch,
                }
            sequence = connection.execute(
                "SELECT COALESCE(MAX(sequence), 0) + 1 FROM agent_model_messages "
                "WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()[0]
            message_id = f"model_{uuid.uuid4().hex}"
            connection.execute(
                """
                INSERT INTO agent_model_messages(
                    message_id, thread_id, run_id, cache_epoch, sequence,
                    message_key, kind, role, content_json, content_text,
                    tool_call_id, name, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    message_id,
                    thread_id,
                    run_id,
                    epoch,
                    sequence,
                    message_key,
                    kind,
                    role,
                    content_json,
                    content_text,
                    tool_call_id,
                    name,
                    datetime.now(UTC).isoformat(),
                ),
            )
        return {
            "message_id": message_id,
            "sequence": int(sequence),
            "cache_epoch": epoch,
        }

    def replace_thread_model_messages(
        self,
        thread_id: str,
        records: list[dict[str, Any]],
    ) -> int:
        """Rewrite content of existing model messages in place (pruning support).

        Only ``content_json`` / ``content_text`` are updated, matched by
        ``message_id``; sequence, kind, role and tool pairing are never touched,
        so the append-only ordering contract and cache-first prefix semantics
        stay intact. Placeholders are monotone: callers must never restore
        pruned text. Returns the number of rows updated.
        """

        updated = 0
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            for record in records:
                message_id = str(record.get("message_id") or "")
                content = record.get("content")
                if not message_id or content is None:
                    continue
                content_json = json.dumps(content, ensure_ascii=False, default=str)
                content_text = self._model_content_text(content)
                cursor = connection.execute(
                    "UPDATE agent_model_messages SET content_json = ?, "
                    "content_text = ? WHERE message_id = ?",
                    (content_json, content_text, message_id),
                )
                updated += cursor.rowcount if cursor.rowcount and cursor.rowcount > 0 else 0
        return updated

    def thread_has_run_context(
        self, thread_id: str, *, exclude_run_id: str | None = None
    ) -> bool:
        """Whether any run in this thread already carries a persisted run_context.

        工作区记忆摘要按线程钉住：只有第一个注入它的 run 才能写 run_context，
        同线程后续 run 复用该快照，不再重读最新的 memory_summary.md。
        """

        query = (
            "SELECT 1 FROM agent_model_messages "
            "WHERE thread_id = ? AND kind = 'run_context'"
        )
        parameters: list[Any] = [thread_id]
        if exclude_run_id is not None:
            query += " AND run_id != ?"
            parameters.append(exclude_run_id)
        query += " LIMIT 1"
        with self._connect() as connection:
            return connection.execute(query, tuple(parameters)).fetchone() is not None

    def list_model_messages(self, thread_id: str) -> list[dict[str, Any]]:
        """Return the active append-only transcript for one thread."""

        with self._connect() as connection:
            state = connection.execute(
                "SELECT current_epoch FROM agent_transcript_state WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
            if state is None:
                return []
            boundary = connection.execute(
                "SELECT sequence FROM agent_model_messages "
                "WHERE thread_id = ? AND kind = 'compaction' "
                "ORDER BY sequence DESC LIMIT 1",
                (thread_id,),
            ).fetchone()
            if boundary is None:
                rows = connection.execute(
                    """
                    SELECT message_id, run_id, cache_epoch, sequence, message_key,
                           kind, role, content_json, content_text, tool_call_id,
                           name, created_at
                    FROM agent_model_messages
                    WHERE thread_id = ?
                    ORDER BY sequence
                    """,
                    (thread_id,),
                ).fetchall()
            else:
                rows = connection.execute(
                    """
                    SELECT message_id, run_id, cache_epoch, sequence, message_key,
                           kind, role, content_json, content_text, tool_call_id,
                           name, created_at
                    FROM agent_model_messages
                    WHERE thread_id = ? AND sequence >= ?
                    ORDER BY sequence
                    """,
                    (thread_id, int(boundary[0])),
                ).fetchall()
        records: list[dict[str, Any]] = []
        for row in rows:
            try:
                content = json.loads(row[7])
            except (TypeError, ValueError):
                content = {"text": str(row[8])}
            records.append(
                {
                    "message_id": str(row[0]),
                    "run_id": str(row[1]),
                    "cache_epoch": int(row[2]),
                    "sequence": int(row[3]),
                    "message_key": str(row[4]),
                    "kind": str(row[5]),
                    "role": str(row[6]),
                    "content": content,
                    "content_text": str(row[8]),
                    "tool_call_id": str(row[9]) if row[9] is not None else None,
                    "name": str(row[10]) if row[10] is not None else None,
                    "created_at": str(row[11]),
                }
            )
        return records

    def delete_run_model_messages(self, run_id: str) -> int:
        """Remove one run's model transcript rows before retry replay."""

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT thread_id FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                return 0
            thread_id = str(row[0])
            deleted = connection.execute(
                "DELETE FROM agent_model_messages WHERE run_id = ?", (run_id,)
            ).rowcount
            latest = connection.execute(
                "SELECT MAX(cache_epoch) FROM agent_model_messages "
                "WHERE thread_id = ? AND kind = 'compaction'",
                (thread_id,),
            ).fetchone()[0]
            if latest is None:
                latest = connection.execute(
                    "SELECT MAX(cache_epoch) FROM agent_model_messages WHERE thread_id = ?",
                    (thread_id,),
                ).fetchone()[0]
            connection.execute(
                "UPDATE agent_transcript_state SET current_epoch = ?, updated_at = ? "
                "WHERE thread_id = ?",
                (int(latest or 0), datetime.now(UTC).isoformat(), thread_id),
            )
        return int(deleted)

    def list_thread_attachment_ids(self, thread_id: str) -> list[str]:
        """Recover the attachments available to later runs in this thread.

        Message-level references are authoritative for new runs. Run payloads are
        also checked so installations upgraded from the old Run-only attachment
        model remain usable.
        """

        with self._connect() as connection:
            message_rows = connection.execute(
                "SELECT data FROM agent_messages WHERE thread_id = ? ORDER BY sequence",
                (thread_id,),
            ).fetchall()
            run_rows = connection.execute(
                "SELECT payload FROM agent_runs WHERE thread_id = ? ORDER BY updated_at",
                (thread_id,),
            ).fetchall()

        attachment_ids: list[str] = []
        seen: set[str] = set()

        def add(value: object) -> None:
            if not isinstance(value, str) or not value or value in seen:
                return
            seen.add(value)
            attachment_ids.append(value)

        for row in message_rows:
            try:
                data = json.loads(row[0])
            except (TypeError, json.JSONDecodeError):
                continue
            references = data.get("attachments", []) if isinstance(data, dict) else []
            if not isinstance(references, list):
                continue
            for reference in references:
                if isinstance(reference, dict):
                    add(reference.get("attachment_id"))

        for row in run_rows:
            try:
                run = AgentRun.model_validate_json(row[0])
            except (TypeError, ValueError):
                continue
            for attachment_id in run.attachment_ids:
                add(attachment_id)
        return attachment_ids

    # ---- 挂起问题（ask_user_question）----
    def save_pending_question(self, question: Any) -> dict:
        """Persist one open question bound to a run + tool call."""
        from cellwiki.domain.questions import PendingQuestion

        if not isinstance(question, PendingQuestion):
            question = PendingQuestion.model_validate(question)
        payload = question.model_dump_json()
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                """
                INSERT OR REPLACE INTO agent_questions(
                    question_id, run_id, thread_id, payload, status, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    question.question_id,
                    question.run_id,
                    question.thread_id,
                    payload,
                    question.status,
                    question.created_at.isoformat(),
                ),
            )
        return question.to_payload()

    def save_pending_question_and_transition(
        self,
        question: Any,
        *,
        message: str,
        data: dict | None = None,
    ) -> dict:
        """Atomically expose a question and move its run to WAITING_CONFIRMATION."""
        from cellwiki.domain.questions import PendingQuestion

        if not isinstance(question, PendingQuestion):
            question = PendingQuestion.model_validate(question)
        payload = question.model_dump_json()
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (question.run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(question.run_id)
            current = AgentRun.model_validate_json(row[0])
            target = AgentRunStatus.WAITING_CONFIRMATION
            _assert_run_transition(current.status, target)
            connection.execute(
                """
                INSERT OR REPLACE INTO agent_questions(
                    question_id, run_id, thread_id, payload, status, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    question.question_id,
                    question.run_id,
                    question.thread_id,
                    payload,
                    question.status,
                    question.created_at.isoformat(),
                ),
            )
            now = datetime.now(UTC)
            updated = current.model_copy(update={"status": target, "updated_at": now})
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (target.value, updated.model_dump_json(), now.isoformat(), question.run_id),
            )
            if target != current.status:
                self._insert_event(
                    connection,
                    updated,
                    AgentEventType.RUN_STATUS,
                    message=message,
                    data={"status": target.value, **(data or {})},
                )
        return question.to_payload()

    def get_open_question(self, run_id: str) -> dict | None:
        """Return the newest pending question for a run, if any."""
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT payload FROM agent_questions
                WHERE run_id = ? AND status = 'pending'
                ORDER BY created_at DESC, question_id LIMIT 1
                """,
                (run_id,),
            ).fetchone()
        if row is None:
            return None
        return self._normalize_question_payload(json.loads(row[0]))

    def answer_question(
        self,
        run_id: str,
        answers: list[Any],
        *,
        timed_out: bool = False,
    ) -> dict | None:
        """Close an open question with the user's answers; returns the record."""
        question_id: str | None = None
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT question_id, payload FROM agent_questions
                WHERE run_id = ? AND status = 'pending'
                ORDER BY created_at DESC, question_id LIMIT 1
                """,
                (run_id,),
            ).fetchone()
            if row is None:
                return None
            question_id, payload = row
            question = json.loads(payload)
            question["status"] = "timed_out" if timed_out else "answered"
            question["answers"] = answers
            question["answered_at"] = datetime.now(UTC).isoformat()
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                """
                UPDATE agent_questions SET payload = ?, status = ?
                WHERE question_id = ?
                """,
                (json.dumps(question, ensure_ascii=False), question["status"], question_id),
            )
        return question

    def list_questions(self, run_id: str) -> list[dict]:
        """Return every question asked in a run, newest first."""
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT payload FROM agent_questions
                WHERE run_id = ? ORDER BY created_at DESC, question_id
                """,
                (run_id,),
            ).fetchall()
        return [self._normalize_question_payload(json.loads(row[0])) for row in rows]

    @staticmethod
    def _normalize_question_payload(payload: dict) -> dict:
        """升级前落库的选项是字符串列表（新前端读 label 会渲染成空行），读回时归一化。"""
        from cellwiki.domain.questions import normalize_question_options

        payload["options"] = [
            option.model_dump()
            for option in normalize_question_options(payload.get("options"))
        ]
        return payload

    # ---- 线程身份 ----
    def create_thread(self, thread_id: str) -> None:
        """Persist one durable conversation identity."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                "INSERT OR IGNORE INTO agent_threads(thread_id, created_at) VALUES (?, ?)",
                (thread_id, datetime.now(UTC).isoformat()),
            )

    def thread_exists(self, thread_id: str) -> bool:
        """Whether a conversation identity was previously allocated."""
        with self._connect() as connection:
            row = connection.execute(
                "SELECT 1 FROM agent_threads WHERE thread_id = ?", (thread_id,)
            ).fetchone()
        return row is not None

    def list_threads(self, *, limit: int = 50) -> list[dict]:
        """Return registry entries, most recently active first.

        Zero-run threads are included on purpose: a conversation allocated by the
        desktop "+" button must stay selectable before its first run exists, which
        is exactly the case the run-derived history list could not represent.
        Recency is derived from the newest run instead of a registry counter, so no
        run write path has to maintain session bookkeeping.
        """

        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT
                    t.thread_id,
                    t.title,
                    t.created_at,
                    (SELECT COUNT(*) FROM agent_runs r
                      WHERE r.thread_id = t.thread_id) AS run_count,
                    (SELECT r.run_id FROM agent_runs r
                      WHERE r.thread_id = t.thread_id
                      ORDER BY r.updated_at DESC, r.run_id LIMIT 1) AS latest_run_id,
                    (SELECT r.status FROM agent_runs r
                      WHERE r.thread_id = t.thread_id
                      ORDER BY r.updated_at DESC, r.run_id LIMIT 1) AS latest_status,
                    MAX(t.created_at, COALESCE(
                        (SELECT MAX(r.updated_at) FROM agent_runs r
                          WHERE r.thread_id = t.thread_id),
                        t.created_at
                    )) AS updated_at
                FROM agent_threads t
                ORDER BY updated_at DESC, t.thread_id
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
        return [
            {
                "thread_id": row[0],
                "title": row[1],
                "created_at": row[2],
                "updated_at": row[6],
                "run_count": int(row[3]),
                "latest_run_id": row[4],
                "latest_status": row[5],
            }
            for row in rows
        ]

    def get_thread_title_state(self, thread_id: str) -> tuple[str | None, str] | None:
        """Return ``(title, title_source)``; None when the thread is unknown.

        旧库或未命名会话的 ``title_source`` 为空 -> ``"derived"``：LLM 命名只对
        仍然派生自首条消息的会话触发一次（见 ``unit_naming``）。
        """
        with self._connect() as connection:
            row = connection.execute(
                "SELECT title, title_source FROM agent_threads WHERE thread_id = ?",
                (thread_id,),
            ).fetchone()
        if row is None:
            return None
        return row[0], row[1] or "derived"

    def set_thread_title(self, thread_id: str, title: str, *, source: str) -> None:
        """Write a conversation title together with its source (derived / llm)."""
        with self._connect() as connection:
            connection.execute(
                "UPDATE agent_threads SET title = ?, title_source = ? WHERE thread_id = ?",
                (title, source, thread_id),
            )

    def _ensure_thread_registry(self, connection: sqlite3.Connection) -> None:
        """Upgrade the two-column ``agent_threads`` table into a real registry.

        SQLite has no ``ADD COLUMN IF NOT EXISTS``, so the live column list decides.
        Databases created before the registry existed can hold runs without an
        identity row; re-registering them keeps the history list complete. The
        backfilled ``created_at`` uses the earliest known run activity because
        ``agent_runs`` stores its creation time inside the payload, and ordering
        already prefers the newest run. Both steps run on every start and must
        stay idempotent.
        """

        columns = {
            row[1]
            for row in connection.execute("PRAGMA table_info(agent_threads)")
        }
        if "title" not in columns:
            connection.execute("ALTER TABLE agent_threads ADD COLUMN title TEXT")
        if "title_source" not in columns:
            # 命名来源：derived（首条消息确定性派生，默认）/ llm（一次性 LLM 命名）。
            # 旧库留空按 derived 解释——LLM 命名只对 derived 的会话触发一次。
            connection.execute(
                "ALTER TABLE agent_threads ADD COLUMN title_source TEXT"
            )
        connection.execute(
            """
            INSERT OR IGNORE INTO agent_threads(thread_id, created_at)
            SELECT r.thread_id, MIN(r.updated_at) FROM agent_runs r
            WHERE NOT EXISTS (
                SELECT 1 FROM agent_threads t WHERE t.thread_id = r.thread_id
            )
            GROUP BY r.thread_id
            """
        )

    def _ensure_run_idempotency_schema(self, connection: sqlite3.Connection) -> None:
        """幂等键落在内联守卫 ALTER，不走 Alembic。

        直连建库路径（测试与 ``scripts/serve_e2e.py``）不会跑 Alembic，只补 revision
        会让这些库静默缺列，幂等门形同虚设。SQLite 的 ``ADD COLUMN`` 不能带 UNIQUE，
        唯一性由紧随其后的部分唯一索引承担；NULL 不参与唯一性判定，因此升级前的
        既有 run 可以全部留空。
        """

        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(agent_runs)")
        }
        if "request_id" not in columns:
            connection.execute("ALTER TABLE agent_runs ADD COLUMN request_id TEXT")
        connection.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS ux_agent_runs_request_id "
            "ON agent_runs(request_id) WHERE request_id IS NOT NULL"
        )

    def _scrub_retired_payload_fields(self, connection: sqlite3.Connection) -> None:
        """Drop retired contract fields from persisted payloads.

        ``ContractModel`` validates stored payloads with ``extra="forbid"``, so a
        field removed from a domain model turns every old row that carries it into
        a ``ValidationError``; the store then fails to open at all. Retired fields
        have no readers, so removing them is lossless. Idempotent: only rows whose
        stored JSON still contains the key are rewritten, in place, once.
        """

        for table, column, path in _RETIRED_PAYLOAD_PATHS:
            rows = connection.execute(
                f"SELECT rowid, {column} FROM {table} WHERE {column} LIKE ?",
                (f'%"{path[-1]}"%',),
            ).fetchall()
            for row_id, raw in rows:
                try:
                    payload = json.loads(raw)
                except (TypeError, json.JSONDecodeError):
                    continue
                if _drop_json_path(payload, path):
                    connection.execute(
                        f"UPDATE {table} SET {column} = ? WHERE rowid = ?",
                        (json.dumps(payload, ensure_ascii=False), row_id),
                    )

    # ---- 线程附件记录 ----
    def save_attachment(self, attachment: Any) -> dict:
        """Persist one thread-scoped attachment record (files live in AttachmentFileStore)."""
        from cellwiki.domain.attachments import ThreadAttachment

        if not isinstance(attachment, ThreadAttachment):
            attachment = ThreadAttachment.model_validate(attachment)
        payload = attachment.model_dump_json()
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                """
                INSERT OR REPLACE INTO agent_attachments(attachment_id, thread_id, payload, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (attachment.attachment_id, attachment.thread_id, payload, attachment.created_at.isoformat()),
            )
        return attachment.to_payload()

    def list_attachments(self, thread_id: str) -> list[dict]:
        """Return the attachment records owned by one thread, newest first."""
        with self._connect() as connection:
            rows = connection.execute(
                """
                SELECT payload FROM agent_attachments
                WHERE thread_id = ? ORDER BY created_at DESC, attachment_id
                """,
                (thread_id,),
            ).fetchall()
        return [json.loads(row[0]) for row in rows]

    def get_attachment(self, thread_id: str, attachment_id: str) -> dict | None:
        """Return one attachment record only when it belongs to the given thread."""
        with self._connect() as connection:
            row = connection.execute(
                """
                SELECT payload FROM agent_attachments
                WHERE thread_id = ? AND attachment_id = ?
                """,
                (thread_id, attachment_id),
            ).fetchone()
        if row is None:
            return None
        return json.loads(row[0])

    def mark_attachment_promoted(
        self,
        thread_id: str,
        attachment_id: str,
        source_id: str,
    ) -> dict | None:
        """Record that an attachment was promoted into raw/<source_id>/."""
        record = self.get_attachment(thread_id, attachment_id)
        if record is None:
            return None
        from cellwiki.domain.attachments import ThreadAttachment

        record["promoted_source_id"] = source_id
        attachment = ThreadAttachment.model_validate(record)
        self.save_attachment(attachment)
        return attachment.to_payload()

    def delete_attachments_for_thread(self, thread_id: str) -> int:
        """Delete every attachment record for a thread; returns the count removed."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            cursor = connection.execute(
                "DELETE FROM agent_attachments WHERE thread_id = ?", (thread_id,)
            )
        return cursor.rowcount

    def delete_attachment(self, thread_id: str, attachment_id: str) -> bool:
        """Delete one thread-scoped attachment record; False when it is not owned."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            cursor = connection.execute(
                "DELETE FROM agent_attachments WHERE thread_id = ? AND attachment_id = ?",
                (thread_id, attachment_id),
            )
        return cursor.rowcount > 0

    def attachment_was_sent(self, thread_id: str, attachment_id: str) -> bool:
        """Whether a run in this thread already consumed the attachment.

        已随消息发出的附件不可"撤回"：composer 的删除动作必须报冲突，而不是
        悄悄把 run 记录里的引用变成悬空 ID。
        """
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT payload FROM agent_runs WHERE thread_id = ?", (thread_id,)
            ).fetchall()
        for row in rows:
            try:
                run = AgentRun.model_validate_json(row[0])
            except (TypeError, ValueError):
                continue
            if attachment_id in run.attachment_ids:
                return True
        return False

    def delete_thread(self, thread_id: str) -> int:
        """Delete all product records for a thread and return its run count.

        护栏：存在活动 run 或未判定审批单元时拒绝删除。没有它，删线程就是绕过
        阻断式审批的后门（待确认 diff 直接消失），也会把正在执行的 worker 的
        写入目标一起抽走。错误里点名每个阻塞者，调用方据此给出可操作提示。
        """
        active_values = frozenset(status.value for status in ACTIVE_RUN_STATUSES)
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            run_rows = connection.execute(
                "SELECT run_id, status FROM agent_runs WHERE thread_id = ?",
                (thread_id,),
            ).fetchall()
            blockers = [
                f"run {row[0]} is {row[1]}"
                for row in run_rows
                if str(row[1]) in active_values
            ]
            blockers.extend(
                f"pending diff {row[0]} is undecided"
                for row in connection.execute(
                    "SELECT diff_id FROM pending_diffs WHERE thread_id = ? AND status = ?",
                    (thread_id, PendingDiffStatus.PENDING.value),
                ).fetchall()
            )
            if blockers:
                raise ThreadDeletionBlockedError(
                    f"thread {thread_id} cannot be deleted: " + "; ".join(blockers)
                )
            run_count = len(run_rows)
            connection.execute("DELETE FROM agent_messages WHERE thread_id = ?", (thread_id,))
            connection.execute(
                "DELETE FROM agent_model_messages WHERE thread_id = ?", (thread_id,)
            )
            connection.execute(
                "DELETE FROM agent_transcript_state WHERE thread_id = ?", (thread_id,)
            )
            connection.execute(
                "DELETE FROM agent_events WHERE run_id IN "
                "(SELECT run_id FROM agent_runs WHERE thread_id = ?)",
                (thread_id,),
            )
            connection.execute("DELETE FROM agent_runs WHERE thread_id = ?", (thread_id,))
            # B3 审计留存：已判定审批单元先迁入 tombstone 再级联删除。
            # 只留摘要（commits/files/revert 范围），patch 全文随删除消失——
            # 回看依赖 git 历史，符合"git 承载版本"约定。坏 payload 行尽力而为，
            # 不阻塞删除。
            decided_rows = connection.execute(
                "SELECT payload, status FROM pending_diffs "
                "WHERE thread_id = ? AND status != ?",
                (thread_id, PendingDiffStatus.PENDING.value),
            ).fetchall()
            recorded_at = datetime.now(UTC).isoformat()
            for payload, status in decided_rows:
                try:
                    diff = PendingDiff.model_validate_json(payload)
                except (TypeError, ValidationError):
                    continue
                revert_commits = diff.data.get("revert_commits")
                connection.execute(
                    """
                    INSERT OR REPLACE INTO pending_diff_tombstones (
                        diff_id, run_id, thread_id, verdict, resolved_by, created_at,
                        resolved_at, head_commit, commits, files_count, files_summary,
                        revert_commits, recorded_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        diff.diff_id,
                        diff.run_id,
                        diff.thread_id,
                        status,
                        diff.data.get("resolved_by"),
                        diff.created_at.isoformat(),
                        diff.resolved_at.isoformat() if diff.resolved_at else None,
                        diff.head_commit,
                        json.dumps(diff.commits[-200:]),
                        len(diff.files),
                        json.dumps(diff.files[:200]),
                        json.dumps(revert_commits if isinstance(revert_commits, list) else []),
                        recorded_at,
                    ),
                )
            connection.execute(
                "DELETE FROM pending_diffs WHERE thread_id = ?", (thread_id,)
            )
            connection.execute(
                "DELETE FROM agent_questions WHERE thread_id = ?", (thread_id,)
            )
            connection.execute(
                "DELETE FROM agent_attachments WHERE thread_id = ?", (thread_id,)
            )
            connection.execute("DELETE FROM agent_threads WHERE thread_id = ?", (thread_id,))
        # 图状态是不可重建的持久数据，删线程必须级联删掉它，
        # 否则删除承诺只覆盖了运行库。放在闸门之后、事务之外：载体是独立文件。
        delete_thread_checkpoints(self.project_root, thread_id)
        return int(run_count)

    # ---- 待确认 diff 持久化（审批单元 = 一行一次判定）----
    def save_pending_diff(self, diff: PendingDiff) -> PendingDiff:
        """Insert a new approval unit, or refresh one that is still pending.

        已判定（accepted/rejected）的行是只写一次的历史：任何复用同一 diff_id 的
        重发布都必须失败，而不是静默把判定结果覆盖回 pending。未判定行的就地刷新
        保留原 created_at，使单元顺序（按 created_at 排序）稳定。
        """
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT status, payload FROM pending_diffs WHERE diff_id = ?",
                (diff.diff_id,),
            ).fetchone()
            if row is not None:
                if row[0] != PendingDiffStatus.PENDING.value:
                    raise InvalidRunTransitionError(
                        f"diff {diff.diff_id} is already {row[0]} and cannot be republished"
                    )
                diff = diff.model_copy(
                    update={
                        "created_at": PendingDiff.model_validate_json(row[1]).created_at
                    }
                )
            connection.execute(
                """
                INSERT INTO pending_diffs (diff_id, run_id, thread_id, status, payload, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                ON CONFLICT(diff_id) DO UPDATE SET
                    run_id = excluded.run_id,
                    thread_id = excluded.thread_id,
                    status = excluded.status,
                    payload = excluded.payload,
                    updated_at = excluded.updated_at
                """,
                (
                    diff.diff_id,
                    diff.run_id,
                    diff.thread_id,
                    diff.status.value,
                    diff.model_dump_json(),
                    diff.created_at.isoformat(),
                    datetime.now(UTC).isoformat(),
                ),
            )
        return diff

    def get_pending_diff(self, diff_id: str) -> PendingDiff:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT payload FROM pending_diffs WHERE diff_id = ?", (diff_id,)
            ).fetchone()
        if row is None:
            raise KeyError(diff_id)
        return PendingDiff.model_validate_json(row[0])

    def list_pending_diffs(
        self, *, run_id: str | None = None, limit: int = 200
    ) -> list[PendingDiff]:
        query = "SELECT payload FROM pending_diffs"
        parameters: tuple = ()
        if run_id:
            query += " WHERE run_id = ?"
            parameters = (run_id,)
        query += " ORDER BY created_at DESC LIMIT ?"
        parameters += (limit,)
        with self._connect() as connection:
            rows = connection.execute(query, parameters).fetchall()
        return [PendingDiff.model_validate_json(row[0]) for row in rows]

    def patch_pending_diff_data(
        self, diff_id: str, data: dict[str, Any]
    ) -> PendingDiff:
        """Merge ``data`` into one unit **without touching its verdict fields**.

        命名等判定后的展示性元数据必须走这条路：``update_pending_diff`` 会把
        调用方读过的 status/resolution 一起写回，而单元在模型调用期间常已被
        人工或代判接受（自动接受开启时是常态）——那条"不能回退为 pending"的
        守卫会直接抛错，命名结果就此丢失。
        """
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM pending_diffs WHERE diff_id = ?", (diff_id,)
            ).fetchone()
            if row is None:
                raise KeyError(diff_id)
            current = PendingDiff.model_validate_json(row[0])
            updated = current.model_copy(
                update={"data": {**(current.data or {}), **data}}
            )
            connection.execute(
                "UPDATE pending_diffs SET payload = ?, updated_at = ? WHERE diff_id = ?",
                (
                    updated.model_dump_json(),
                    datetime.now(UTC).isoformat(),
                    diff_id,
                ),
            )
        return updated

    def update_pending_diff(
        self,
        diff_id: str,
        *,
        status: PendingDiffStatus,
        resolution: str | None = None,
        data: dict[str, Any] | None = None,
    ) -> PendingDiff:
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM pending_diffs WHERE diff_id = ?", (diff_id,)
            ).fetchone()
            if row is None:
                raise KeyError(diff_id)
            current = PendingDiff.model_validate_json(row[0])
            if (
                current.status != PendingDiffStatus.PENDING
                and status == PendingDiffStatus.PENDING
            ):
                # 已判定记录只写一次：不存在"重新打开回 pending"的状态回退。
                raise InvalidRunTransitionError(
                    f"diff {diff_id} is already {current.status.value} and cannot be reopened"
                )
            resolved_at = current.resolved_at
            if (
                status in (PendingDiffStatus.ACCEPTED, PendingDiffStatus.REJECTED)
                and resolved_at is None
            ):
                resolved_at = datetime.now(UTC)
            updates: dict[str, Any] = {
                "status": status,
                "resolution": resolution,
                "resolved_at": resolved_at,
            }
            if data is not None:
                updates["data"] = {**(current.data or {}), **data}
            updated = current.model_copy(update=updates)
            connection.execute(
                "UPDATE pending_diffs SET status = ?, payload = ?, updated_at = ? WHERE diff_id = ?",
                (status.value, updated.model_dump_json(), datetime.now(UTC).isoformat(), diff_id),
            )
        return updated

    def update_run(self, run: AgentRun) -> AgentRun:
        """Persist the full run payload (used for snapshot/diff bookkeeping)."""
        with self._connect() as connection:
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (run.status.value, run.model_dump_json(), datetime.now(UTC).isoformat(), run.run_id),
            )
        return run

    def set_run_pending_diff(self, run_id: str, pending_diff_id: str) -> AgentRun:
        """Record the current approval unit without clobbering lifecycle fields."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            updated = current.model_copy(
                update={
                    "pending_diff_id": pending_diff_id,
                    "updated_at": datetime.now(UTC),
                }
            )
            connection.execute(
                "UPDATE agent_runs SET payload = ?, updated_at = ? WHERE run_id = ?",
                (updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
        return updated

    def claim_resume_unfinished(self, run_id: str) -> AgentRun:
        """Transition an unfinished run back to running (resume from checkpoint).

        准入只接受 ``UNFINISHED``。这里曾按 ``RUNNING in _TRANSITIONS[current]``
        判定，而 ``QUEUED`` / ``WAITING_CONFIRMATION`` / ``WAITING_APPROVAL`` 三者
        的后继集合都含 ``RUNNING``，于是"待确认 diff 尚未判定"也能被 resume 拉回
        RUNNING —— 审批门禁的绕过路径。挂起问题的续跑走 ``answer_question``，
        审批续跑走 ``claim_resume``，两者都不经过这里。
        刻意**不**重锚 ``snapshot_commit``（B1 只重锚 retry）：resume 是同一
        run 从 checkpoint 续跑，挂起段未判定的提交与工程侧修复（schema gate
        修复流程）必须留在审批视野内；代价是跨会话隔离在 resume 侧靠
        ``_newer_unit_baseline`` 的单元链覆盖，无单元时留已知残留。
        """
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.RUNNING,
                allowed_sources=frozenset({AgentRunStatus.UNFINISHED}),
                action="resume",
            )
            updated = current.model_copy(
                update={
                    "status": AgentRunStatus.RUNNING,
                    "finished_at": None,
                    "error_type": None,
                    "error_message": None,
                    "updated_at": datetime.now(UTC),
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (AgentRunStatus.RUNNING.value, updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message="Run resumed from the unfinished checkpoint.",
                data={"status": AgentRunStatus.RUNNING.value},
            )
        return updated

    def get_run(self, run_id: str) -> AgentRun:
        with self._connect() as connection:
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
        if row is None:
            raise KeyError(run_id)
        return AgentRun.model_validate_json(row[0])

    def list_runs(self, *, thread_id: str | None = None, limit: int = 100) -> list[AgentRun]:
        query = "SELECT payload FROM agent_runs"
        parameters: tuple = ()
        if thread_id:
            query += " WHERE thread_id = ?"
            parameters = (thread_id,)
        query += " ORDER BY updated_at DESC LIMIT ?"
        parameters += (limit,)
        with self._connect() as connection:
            rows = connection.execute(query, parameters).fetchall()
        return [AgentRun.model_validate_json(row[0]) for row in rows]

    def thread_usage_summary(self, thread_id: str) -> dict[str, int | float]:
        """Aggregate durable run usage for one thread (read-only account book)."""
        runs = self.list_runs(thread_id=thread_id, limit=1000)
        total_input = sum(run.usage.input_tokens for run in runs)
        total_output = sum(run.usage.output_tokens for run in runs)
        total_cached = sum(run.usage.cached_input_tokens for run in runs)
        return {
            "run_count": len(runs),
            "total_input_tokens": total_input,
            "total_output_tokens": total_output,
            "total_cached_input_tokens": total_cached,
            "avg_cache_hit_rate": round(total_cached / total_input, 4) if total_input > 0 else 0.0,
        }

    def recover_stale_runs(self, *, graph_state_durable: bool = True) -> list[AgentRun]:
        """服务启动时收敛"孤儿"运行：RUNNING/RETRYING -> UNFINISHED(TIMEOUT)、
        CANCELLING -> CANCELLED、QUEUED -> UNFINISHED。worker 随进程消亡，
        任何 active 运行在重启后都无法继续推进，必须恢复后再手动继续。

        ``graph_state_durable`` 为假（协议型 adapter，没有图状态）时不动
        WAITING_CONFIRMATION：它的挂起状态归外部服务，本库无从判断是否还在。
        """
        recovered: list[AgentRun] = []
        now = datetime.now(UTC)
        for run in self.list_runs(limit=10_000):
            if run.status == AgentRunStatus.CANCELLING:
                recovered.append(
                    self.transition(
                        run.run_id,
                        AgentRunStatus.CANCELLED,
                        message="Cancelled after restart.",
                        finished_at=now,
                    )
                )
            elif run.status == AgentRunStatus.QUEUED:
                recovered.append(
                    self.transition(
                        run.run_id,
                        AgentRunStatus.UNFINISHED,
                        error_type=AgentErrorType.TIMEOUT,
                        error_message="Interrupted before starting (restart).",
                        message="Run paused before execution (restart). Resume to continue.",
                        finished_at=now,
                    )
                )
            elif run.status in {
                AgentRunStatus.RUNNING,
                AgentRunStatus.RETRYING,
            }:
                converged = self.transition(
                    run.run_id,
                    AgentRunStatus.UNFINISHED,
                    error_type=AgentErrorType.TIMEOUT,
                    error_message="Interrupted by restart while running.",
                    message="Run paused (restart). Resume to continue.",
                    finished_at=now,
                )
                # 字段回写只发生在流关闭/分段边界，进程被
                # 硬杀时钩子没机会跑，于是字段停在 NULL 而载体里图状态完好。启动收敛是
                # 唯一无竞争的回填时机——manager 在构造执行器之前就调本方法。续跑闸门
                # 只问存在性、不读该字段，回填是为了兑现"成为可查询字段"的承诺。
                if not converged.checkpoint_id:
                    backfilled = latest_run_checkpoint_id(
                        self.project_root, converged.thread_id, converged.run_id
                    )
                    if backfilled:
                        converged = self.set_run_checkpoint(converged.run_id, backfilled)
                recovered.append(converged)
            elif run.status == AgentRunStatus.WAITING_CONFIRMATION and graph_state_durable:
                # 挂在提问上的 run 重启后仍停在 WAITING_CONFIRMATION。
                # checkpoint 还在就原样留着，用户直接作答即可续跑；丢了就关掉未回答
                # 的问题并落到 UNFINISHED，让"继续"明确拒绝并要求重发，
                # 而不是在空图上静默 Command(resume=...)。
                # 判定只看载体，不再以字段为空短路——硬杀
                # 同样会让这里的字段停在 NULL，短路会白白关掉一个其实还能作答的问题。
                if has_run_checkpoint(self.project_root, run.thread_id, run.run_id):
                    if not run.checkpoint_id:
                        backfilled = latest_run_checkpoint_id(
                            self.project_root, run.thread_id, run.run_id
                        )
                        if backfilled:
                            self.set_run_checkpoint(run.run_id, backfilled)
                    continue
                self.answer_question(run.run_id, [], timed_out=True)
                recovered.append(
                    self.transition(
                        run.run_id,
                        AgentRunStatus.UNFINISHED,
                        error_type=AgentErrorType.TIMEOUT,
                        error_message=(
                            "Question state was lost across a restart; "
                            "resend the message to start a new run."
                        ),
                        message="Question lost on restart. Resend the message to continue.",
                        finished_at=now,
                    )
                )
            elif run.status == AgentRunStatus.WAITING_JOB and graph_state_durable:
                if has_run_checkpoint(self.project_root, run.thread_id, run.run_id):
                    if not run.checkpoint_id:
                        backfilled = latest_run_checkpoint_id(
                            self.project_root, run.thread_id, run.run_id
                        )
                        if backfilled:
                            self.set_run_checkpoint(run.run_id, backfilled)
                    continue
                recovered.append(
                    self.transition(
                        run.run_id,
                        AgentRunStatus.UNFINISHED,
                        waiting_job_id=None,
                        error_type=AgentErrorType.TIMEOUT,
                        error_message=(
                            "Background-job wait state was lost across a restart; "
                            "resend the message to start a new run."
                        ),
                        message="Job wait checkpoint lost on restart. Resend the message to continue.",
                        finished_at=now,
                    )
                )
        return recovered

    def transition(
        self,
        run_id: str,
        status: AgentRunStatus,
        *,
        error_type: AgentErrorType | None = None,
        error_message: str | None = None,
        message: str | None = None,
        progress: int | None = None,
        data: dict | None = None,
        finished_at: datetime | None = None,
        waiting_job_id: Any = _UNSET,
    ) -> AgentRun:
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(current.status, status)
            update_fields: dict = {
                "status": status,
                "error_type": error_type,
                "error_message": error_message,
                "updated_at": datetime.now(UTC),
            }
            if waiting_job_id is not _UNSET:
                update_fields["waiting_job_id"] = waiting_job_id
            elif status != AgentRunStatus.WAITING_JOB and current.waiting_job_id is not None:
                update_fields["waiting_job_id"] = None
            if finished_at is not None:
                update_fields["finished_at"] = finished_at
            updated = current.model_copy(update=update_fields)
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (status.value, updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
            if status != current.status:
                # Persist the transition in the same transaction as the run row so the
                # desktop never has to infer lifecycle state from conversational text.
                self._insert_event(
                    connection,
                    updated,
                    AgentEventType.RUN_STATUS,
                    message=message or f"Run status changed to {status.value}.",
                    progress=progress,
                    data={"status": status.value, **(data or {})},
                )
        return updated

    def enter_waiting_job(
        self,
        run_id: str,
        job_id: str,
        *,
        message: str,
        data: dict[str, Any] | None = None,
    ) -> AgentRun:
        """Atomically move a RUNNING run to WAITING_JOB and emit job_wait_started."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.WAITING_JOB,
                action="enter waiting_job",
            )
            now = datetime.now(UTC)
            updated = current.model_copy(
                update={
                    "status": AgentRunStatus.WAITING_JOB,
                    "waiting_job_id": job_id,
                    "updated_at": now,
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (
                    AgentRunStatus.WAITING_JOB.value,
                    updated.model_dump_json(),
                    now.isoformat(),
                    run_id,
                ),
            )
            event_data = {"job_id": job_id, **(data or {})}
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message=message,
                data={"status": AgentRunStatus.WAITING_JOB.value, "waiting_job_id": job_id, **event_data},
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.JOB_WAIT_STARTED,
                message=message,
                data=event_data,
            )
        return updated

    def claim_resume_waiting_job(
        self,
        run_id: str,
        *,
        expected_job_id: str | None = None,
        message: str = "Background job completed. Resuming run.",
        data: dict[str, Any] | None = None,
    ) -> AgentRun:
        """Atomically claim a WAITING_JOB run back to RUNNING (CAS on waiting_job_id)."""
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.RUNNING,
                allowed_sources=frozenset({AgentRunStatus.WAITING_JOB}),
                action="waiting_job resume",
            )
            if expected_job_id is not None and current.waiting_job_id != expected_job_id:
                raise InvalidRunTransitionError(
                    f"run {run_id} is waiting on {current.waiting_job_id!r}, not {expected_job_id!r}"
                )
            now = datetime.now(UTC)
            previous_job_id = current.waiting_job_id
            updated = current.model_copy(
                update={
                    "status": AgentRunStatus.RUNNING,
                    "waiting_job_id": None,
                    "finished_at": None,
                    "updated_at": now,
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? "
                "WHERE run_id = ? AND status = ?",
                (
                    AgentRunStatus.RUNNING.value,
                    updated.model_dump_json(),
                    now.isoformat(),
                    run_id,
                    AgentRunStatus.WAITING_JOB.value,
                ),
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message=message,
                data={
                    "status": AgentRunStatus.RUNNING.value,
                    "job_id": previous_job_id,
                    **(data or {}),
                },
            )
        return updated

    def find_runs_waiting_for_job(self, job_id: str) -> list[AgentRun]:
        """Return all runs currently in WAITING_JOB waiting on the specified job_id."""
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT payload FROM agent_runs WHERE status = ? ORDER BY updated_at ASC",
                (AgentRunStatus.WAITING_JOB.value,),
            ).fetchall()
        matched: list[AgentRun] = []
        for row in rows:
            run = AgentRun.model_validate_json(row[0])
            if run.waiting_job_id == job_id:
                matched.append(run)
        return matched

    def set_run_checkpoint(self, run_id: str, checkpoint_id: str | None) -> AgentRun:
        """每段流结束时写回最新 checkpoint 标识。

        这是字段回写而不是生命周期推进，因此不走 ``_assert_run_transition``、
        也不产生事件。写回后 ``checkpoint_id`` 成为可查询字段：为空的 run
        在可恢复态下走显式失败，禁止在空图上静默续跑。
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            updated = current.model_copy(
                update={"checkpoint_id": checkpoint_id, "updated_at": datetime.now(UTC)}
            )
            connection.execute(
                "UPDATE agent_runs SET payload = ?, updated_at = ? WHERE run_id = ?",
                (updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
        return updated

    def update_usage(
        self, run_id: str, usage: RunUsage, *, accumulate: bool = False
    ) -> AgentRun:
        """Persist run usage; ``accumulate`` sums it into the lifetime totals.

        Every stream segment (initial submit, budget resume, retry) reports only
        its own counters, so overwriting would drop all but the last segment.
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            merged = _merge_usage(current.usage, usage) if accumulate else usage
            updated = current.model_copy(
                update={"usage": merged, "updated_at": datetime.now(UTC)}
            )
            connection.execute(
                "UPDATE agent_runs SET payload = ?, updated_at = ? WHERE run_id = ?",
                (updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
        return updated

    def update_run_cache_metadata(
        self,
        run_id: str,
        *,
        cache_prefix_hash: str,
        transcript_epoch: int,
        cache_mode: str,
    ) -> AgentRun:
        """Atomically update cache metadata without clobbering lifecycle fields."""

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            updated = current.model_copy(
                update={
                    "cache_prefix_hash": cache_prefix_hash,
                    "transcript_epoch": transcript_epoch,
                    "cache_mode": cache_mode,
                    "updated_at": datetime.now(UTC),
                }
            )
            connection.execute(
                "UPDATE agent_runs SET payload = ?, updated_at = ? WHERE run_id = ?",
                (updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
        return updated

    def increment_retry(self, run_id: str) -> AgentRun:
        """Advance retry accounting atomically before scheduling the resumed checkpoint."""

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            updated = current.model_copy(
                update={"retry_count": current.retry_count + 1, "updated_at": datetime.now(UTC)}
            )
            connection.execute(
                "UPDATE agent_runs SET payload = ?, updated_at = ? WHERE run_id = ?",
                (updated.model_dump_json(), updated.updated_at.isoformat(), run_id),
            )
        return updated

    def finalize_run(self, run_id: str, outcome: AgentRunOutcome) -> AgentRun:
        """Persist a self-contained terminal outcome as the last lifecycle event."""

        terminal_statuses = {
            AgentRunStatus.WAITING_CONFIRMATION,
            AgentRunStatus.WAITING_APPROVAL,
            AgentRunStatus.SUCCEEDED,
            AgentRunStatus.REJECTED,
            AgentRunStatus.FAILED,
            AgentRunStatus.CANCELLED,
        }
        if outcome.status not in terminal_statuses:
            raise ValueError(f"{outcome.status.value} is not a terminal run outcome")

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            if current.finished_at is not None:
                if current.status == outcome.status:
                    return current
                # finished_at 非空不等于"真终态"：预算/超时暂停写成 unfinished 的 run
                # 之后仍可 resume，也必须仍可 cancel（否则松开串行门的唯一入口会 500）。
                # 真终态（succeeded/rejected/cancelled）的后继集合为空，交给下面的
                # _TRANSITIONS 合法性检查拦截。
                if not _TRANSITIONS[current.status]:
                    raise InvalidRunTransitionError(
                        f"run already finalized as {current.status.value}"
                    )
            if outcome.status != current.status:
                _assert_run_transition(current.status, outcome.status)

            updated = current.model_copy(
                update={
                    "status": outcome.status,
                    "waiting_job_id": None,
                    "error_type": outcome.error_type,
                    "error_message": outcome.error_message,
                    "finished_at": outcome.finished_at,
                    "updated_at": outcome.finished_at,
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? WHERE run_id = ?",
                (
                    updated.status.value,
                    updated.model_dump_json(),
                    updated.updated_at.isoformat(),
                    run_id,
                ),
            )
            error_type = outcome.error_type.value if outcome.error_type else None
            if outcome.status == AgentRunStatus.FAILED:
                self._insert_event(
                    connection,
                    updated,
                    AgentEventType.ERROR,
                    message=outcome.error_message or outcome.message,
                    data={
                        "status": outcome.status.value,
                        "error_type": error_type,
                        "retryable": outcome.retryable,
                    },
                )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message=outcome.message,
                progress=outcome.progress,
                data={
                    "status": outcome.status.value,
                    "terminal": True,
                    "error_type": error_type,
                    "error_message": outcome.error_message,
                    "retryable": outcome.retryable,
                    "finished_at": outcome.finished_at.isoformat(),
                },
            )
        return updated

    def claim_resume(self, run_id: str, *, decision: str) -> AgentRun:
        """Claim one approval continuation with a compare-and-set transition.

        与 claim_resume_unfinished 同理**不**重锚 ``snapshot_commit``：审批续跑
        仍是同一 run 的延续，未判定工作必须留在审批视野内。
        """

        if decision not in {"approve", "reject"}:
            raise ValueError("decision must be approve or reject")
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.RUNNING,
                allowed_sources=frozenset({AgentRunStatus.WAITING_APPROVAL}),
                action="approval continuation",
            )
            updated = current.model_copy(
                update={
                    "status": AgentRunStatus.RUNNING,
                    "finished_at": None,
                    "updated_at": datetime.now(UTC),
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? "
                "WHERE run_id = ? AND status = ?",
                (
                    AgentRunStatus.RUNNING.value,
                    updated.model_dump_json(),
                    updated.updated_at.isoformat(),
                    run_id,
                    AgentRunStatus.WAITING_APPROVAL.value,
                ),
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message="Approval continuation claimed.",
                data={"status": AgentRunStatus.RUNNING.value, "decision": decision},
            )
        return updated

    def claim_task_confirmation(self, run_id: str, *, decision: str) -> AgentRun:
        """Reopen one confirmed task proposal without replaying natural language."""

        if decision not in {"execute", "cancel"}:
            raise ValueError("decision must be execute or cancel")
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.RUNNING,
                allowed_sources=frozenset({AgentRunStatus.WAITING_CONFIRMATION}),
                action="task confirmation",
            )
            updated = current.model_copy(
                update={
                    "status": AgentRunStatus.RUNNING,
                    "finished_at": None,
                    "updated_at": datetime.now(UTC),
                }
            )
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? "
                "WHERE run_id = ? AND status = ?",
                (
                    AgentRunStatus.RUNNING.value,
                    updated.model_dump_json(),
                    updated.updated_at.isoformat(),
                    run_id,
                    AgentRunStatus.WAITING_CONFIRMATION.value,
                ),
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message="Task confirmation resolved.",
                data={"status": AgentRunStatus.RUNNING.value, "decision": decision},
            )
        return updated

    def claim_retry(
        self, run_id: str, *, snapshot_commit: str | None = None
    ) -> AgentRun:
        """Atomically increment retry accounting and claim the retry slot.

        准入是 ``FAILED`` 与 ``UNFINISHED``。后者不是放松安全，是与既有意图对齐：
        ``is_retryable_run`` 对 unfinished+{system,rate_limit,timeout} 返回真、run
        payload 因此给 ``retryable: true``，前端更把 retry 当成「继续」撞上
        ``checkpoint_missing`` 之后唯一的兜底出路。只放行 FAILED 时那条出路是死的
        ——用户点「重试」必然 409，等于没有兜底。retry 的语义
        （同 run_id、先删状态键、从有界 transcript 重放）没有钉死"谁能 retry"。
        ``snapshot_commit`` 提供时重锚段基线（B1，语义同 claim_resume_unfinished）。
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            current = AgentRun.model_validate_json(row[0])
            _assert_run_transition(
                current.status,
                AgentRunStatus.RETRYING,
                allowed_sources=frozenset(
                    {AgentRunStatus.FAILED, AgentRunStatus.UNFINISHED}
                ),
                action="retry",
            )
            update: dict[str, Any] = {
                "status": AgentRunStatus.RETRYING,
                "retry_count": current.retry_count + 1,
                "finished_at": None,
                "updated_at": datetime.now(UTC),
            }
            if snapshot_commit is not None:
                update["snapshot_commit"] = snapshot_commit
            updated = current.model_copy(update=update)
            connection.execute(
                "UPDATE agent_runs SET status = ?, payload = ?, updated_at = ? "
                "WHERE run_id = ? AND status IN (?, ?)",
                (
                    AgentRunStatus.RETRYING.value,
                    updated.model_dump_json(),
                    updated.updated_at.isoformat(),
                    run_id,
                    AgentRunStatus.FAILED.value,
                    AgentRunStatus.UNFINISHED.value,
                ),
            )
            self._insert_event(
                connection,
                updated,
                AgentEventType.RUN_STATUS,
                message="Retry claimed from the latest durable checkpoint.",
                data={"status": AgentRunStatus.RETRYING.value},
            )
        return updated

    def append_event(
        self,
        run_id: str,
        event_type: AgentEventType,
        *,
        message: str = "",
        progress: int | None = None,
        data: dict | None = None,
        allow_terminal: bool = False,
    ) -> AgentEvent:
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            row = connection.execute(
                "SELECT payload FROM agent_runs WHERE run_id = ?", (run_id,)
            ).fetchone()
            if row is None:
                raise KeyError(run_id)
            run = AgentRun.model_validate_json(row[0])
            if run.finished_at is not None and not allow_terminal:
                raise TerminalRunError(
                    f"cannot append {event_type.value} after run finalized as {run.status.value}"
                )
            event = self._insert_event(
                connection,
                run,
                event_type,
                message=message,
                progress=progress,
                data=data,
            )
        return event

    def list_events(self, run_id: str, *, after: int = 0) -> list[AgentEvent]:
        self.get_run(run_id)
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT payload FROM agent_events WHERE run_id = ? AND sequence > ? ORDER BY sequence",
                (run_id, after),
            ).fetchall()
        events: list[AgentEvent] = []
        for row in rows:
            event = self._parse_known_event(row[0])
            if event is not None:
                events.append(event)
        return events

    @staticmethod
    def _parse_known_event(payload: str) -> AgentEvent | None:
        """Ignore retired event types while preserving their raw audit rows."""

        try:
            return AgentEvent.model_validate_json(payload)
        except ValidationError:
            return None

    def upsert_span(self, span: AgentSpan) -> AgentSpan:
        """Persist redacted diagnostics without storing prompts or credentials."""

        safe_span = span.model_copy(update={"data": _redact_span_data(span.data)})
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            if connection.execute(
                "SELECT 1 FROM agent_runs WHERE run_id = ?",
                (safe_span.run_id,),
            ).fetchone() is None:
                raise KeyError(safe_span.run_id)
            connection.execute(
                """
                INSERT INTO agent_spans(span_id, run_id, payload, started_at)
                VALUES (?, ?, ?, ?)
                ON CONFLICT(span_id) DO UPDATE SET payload = excluded.payload
                """,
                (
                    safe_span.span_id,
                    safe_span.run_id,
                    safe_span.model_dump_json(),
                    safe_span.started_at.isoformat(),
                ),
            )
        return safe_span

    def list_spans(self, run_id: str) -> list[AgentSpan]:
        """Return every span of a run, oldest first.

        按插入顺序（rowid）而不是 started_at 排序：落盘顺序就是调用顺序，而
        started_at 在 2026-09-21 之前是"落盘时刻 − 观测窗口"倒推的——三轮调用共享
        同一个终点，按它排序会退化成按窗口长短排，诊断表的轮次整列倒过来。
        """
        self.get_run(run_id)
        with self._connect() as connection:
            rows = connection.execute(
                "SELECT payload FROM agent_spans WHERE run_id = ? ORDER BY rowid",
                (run_id,),
            ).fetchall()
        return [AgentSpan.model_validate_json(row[0]) for row in rows]

    def _ensure_schema(self) -> None:
        with self._schema_lock, self._connect() as connection:
            connection.executescript(
                """
                PRAGMA journal_mode=WAL;
                PRAGMA foreign_keys=ON;
                CREATE TABLE IF NOT EXISTS agent_runs (
                    run_id TEXT PRIMARY KEY,
                    thread_id TEXT NOT NULL,
                    status TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS ix_agent_runs_thread ON agent_runs(thread_id, updated_at);
                CREATE TABLE IF NOT EXISTS agent_events (
                    run_id TEXT NOT NULL,
                    sequence INTEGER NOT NULL,
                    event_id TEXT NOT NULL UNIQUE,
                    payload TEXT NOT NULL,
                    PRIMARY KEY(run_id, sequence),
                    FOREIGN KEY(run_id) REFERENCES agent_runs(run_id) ON DELETE CASCADE
                );
                CREATE TABLE IF NOT EXISTS agent_messages (
                    message_id TEXT PRIMARY KEY,
                    thread_id TEXT NOT NULL,
                    run_id TEXT NOT NULL,
                    sequence INTEGER NOT NULL,
                    role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
                    content TEXT NOT NULL,
                    data TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    UNIQUE(thread_id, sequence),
                    UNIQUE(run_id, role),
                    FOREIGN KEY(run_id) REFERENCES agent_runs(run_id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS ix_agent_messages_thread
                    ON agent_messages(thread_id, sequence);
                CREATE TABLE IF NOT EXISTS agent_model_messages (
                    message_id TEXT PRIMARY KEY,
                    thread_id TEXT NOT NULL,
                    run_id TEXT NOT NULL,
                    cache_epoch INTEGER NOT NULL,
                    sequence INTEGER NOT NULL,
                    message_key TEXT NOT NULL,
                    kind TEXT NOT NULL,
                    role TEXT NOT NULL,
                    content_json TEXT NOT NULL,
                    content_text TEXT NOT NULL,
                    tool_call_id TEXT,
                    name TEXT,
                    created_at TEXT NOT NULL,
                    UNIQUE(thread_id, sequence),
                    UNIQUE(run_id, message_key),
                    FOREIGN KEY(run_id) REFERENCES agent_runs(run_id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS ix_agent_model_messages_thread
                    ON agent_model_messages(thread_id, cache_epoch, sequence);
                CREATE TABLE IF NOT EXISTS agent_transcript_state (
                    thread_id TEXT PRIMARY KEY,
                    current_epoch INTEGER NOT NULL,
                    bootstrapped_at TEXT,
                    last_prompt_tokens INTEGER,
                    last_completion_tokens INTEGER,
                    last_model_call_at TEXT,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS agent_spans (
                    span_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    started_at TEXT NOT NULL,
                    FOREIGN KEY(run_id) REFERENCES agent_runs(run_id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS ix_agent_spans_run
                    ON agent_spans(run_id, started_at);
                CREATE TABLE IF NOT EXISTS pending_diffs (
                    diff_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    thread_id TEXT NOT NULL,
                    status TEXT NOT NULL,
                    payload TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS pending_diff_tombstones (
                    diff_id TEXT PRIMARY KEY,
                    run_id TEXT NOT NULL,
                    thread_id TEXT NOT NULL,
                    verdict TEXT NOT NULL,
                    resolved_by TEXT,
                    created_at TEXT NOT NULL,
                    resolved_at TEXT,
                    head_commit TEXT,
                    commits TEXT NOT NULL,
                    files_count INTEGER NOT NULL,
                    files_summary TEXT NOT NULL,
                    revert_commits TEXT NOT NULL,
                    recorded_at TEXT NOT NULL
                );
                CREATE TABLE IF NOT EXISTS agent_attachments (
        attachment_id TEXT PRIMARY KEY,
        thread_id TEXT NOT NULL,
        payload TEXT NOT NULL,
        created_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS ix_agent_attachments_thread
        ON agent_attachments(thread_id, created_at);
    CREATE TABLE IF NOT EXISTS agent_threads (
        thread_id TEXT PRIMARY KEY,
        created_at TEXT NOT NULL,
        title TEXT,
        title_source TEXT
    );
    CREATE TABLE IF NOT EXISTS agent_questions (
        question_id TEXT PRIMARY KEY,
        run_id TEXT NOT NULL,
        thread_id TEXT NOT NULL,
        payload TEXT NOT NULL,
        status TEXT NOT NULL,
        created_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS ix_agent_questions_run
        ON agent_questions(run_id, status, created_at);
    CREATE TABLE IF NOT EXISTS memory_candidates (
        memory_id TEXT PRIMARY KEY,
        workspace TEXT NOT NULL,
        kind TEXT NOT NULL,
        topic_family TEXT NOT NULL,
        title TEXT NOT NULL,
        body TEXT NOT NULL,
        source_refs TEXT NOT NULL,
        origin_run_id TEXT NOT NULL,
        origin_thread_id TEXT NOT NULL,
        status TEXT NOT NULL,
        derived_hash TEXT NOT NULL,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    );
    CREATE INDEX IF NOT EXISTS ix_memory_candidates_workspace
        ON memory_candidates(workspace, status, created_at);
    CREATE TABLE IF NOT EXISTS memory_entries (
        memory_id TEXT PRIMARY KEY,
        workspace TEXT NOT NULL,
        kind TEXT NOT NULL,
        topic_family TEXT NOT NULL,
        title TEXT NOT NULL,
        file_name TEXT NOT NULL,
        origin_thread_id TEXT NOT NULL DEFAULT '',
        origin_run_id TEXT NOT NULL DEFAULT '',
        source_refs TEXT NOT NULL DEFAULT '[]',
        derived_hash TEXT NOT NULL,
        user_edited INTEGER NOT NULL DEFAULT 0,
        auto_update INTEGER NOT NULL DEFAULT 1,
        usage_count INTEGER NOT NULL DEFAULT 0,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        last_used_at TEXT
    );
    CREATE INDEX IF NOT EXISTS ix_memory_entries_workspace
        ON memory_entries(workspace, topic_family, updated_at);
    CREATE TABLE IF NOT EXISTS memory_extraction_counters (
        workspace TEXT NOT NULL,
        day TEXT NOT NULL,
        count INTEGER NOT NULL DEFAULT 0,
        PRIMARY KEY (workspace, day)
    );
    CREATE TABLE IF NOT EXISTS memory_jobs (
        job_id TEXT PRIMARY KEY,
        workspace TEXT NOT NULL,
        thread_id TEXT NOT NULL DEFAULT '',
        kind TEXT NOT NULL,
        status TEXT NOT NULL,
        priority INTEGER NOT NULL DEFAULT 0,
        available_at TEXT NOT NULL,
        worker_id TEXT,
        lease_until TEXT,
        retry_at TEXT,
        retry_count INTEGER NOT NULL DEFAULT 0,
        input_watermark TEXT NOT NULL DEFAULT '',
        last_success_watermark TEXT NOT NULL DEFAULT '',
        last_error TEXT NOT NULL DEFAULT '',
        payload TEXT NOT NULL DEFAULT '{}',
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL,
        UNIQUE(workspace, thread_id, kind)
    );
    CREATE INDEX IF NOT EXISTS ix_memory_jobs_due
        ON memory_jobs(workspace, kind, status, available_at);
    PRAGMA user_version=12;
                """
            )
            self._ensure_thread_registry(connection)
            self._ensure_run_idempotency_schema(connection)
            self._ensure_transcript_state_schema(connection)
            self._ensure_tombstone_schema(connection)
            self._ensure_memory_schema(connection)
            self._scrub_retired_payload_fields(connection)

    def _ensure_memory_schema(self, connection: sqlite3.Connection) -> None:
        """Workspace-memory candidate queue and active-entry index (ADR-0016).

        Tables are created by the executescript above for fresh databases; this
        guard keeps older runtime databases usable by adding the tables and any
        later columns in place, mirroring the other guarded migrations.
        """

        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_candidates (
                memory_id TEXT PRIMARY KEY,
                workspace TEXT NOT NULL,
                kind TEXT NOT NULL,
                topic_family TEXT NOT NULL,
                title TEXT NOT NULL,
                body TEXT NOT NULL,
                source_refs TEXT NOT NULL,
                origin_run_id TEXT NOT NULL,
                origin_thread_id TEXT NOT NULL,
                status TEXT NOT NULL,
                derived_hash TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
            """
        )
        connection.execute(
            "CREATE INDEX IF NOT EXISTS ix_memory_candidates_workspace "
            "ON memory_candidates(workspace, status, created_at)"
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_entries (
                memory_id TEXT PRIMARY KEY,
                workspace TEXT NOT NULL,
                kind TEXT NOT NULL,
                topic_family TEXT NOT NULL,
                title TEXT NOT NULL,
                file_name TEXT NOT NULL,
                origin_thread_id TEXT NOT NULL DEFAULT '',
                origin_run_id TEXT NOT NULL DEFAULT '',
                source_refs TEXT NOT NULL DEFAULT '[]',
                derived_hash TEXT NOT NULL,
                user_edited INTEGER NOT NULL DEFAULT 0,
                auto_update INTEGER NOT NULL DEFAULT 1,
                usage_count INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                last_used_at TEXT
            )
            """
        )
        connection.execute(
            "CREATE INDEX IF NOT EXISTS ix_memory_entries_workspace "
            "ON memory_entries(workspace, topic_family, updated_at)"
        )
        columns = {
            row[1] for row in connection.execute("PRAGMA table_info(memory_entries)")
        }
        if "origin_thread_id" not in columns:
            connection.execute(
                "ALTER TABLE memory_entries ADD COLUMN "
                "origin_thread_id TEXT NOT NULL DEFAULT ''"
            )
        if "origin_run_id" not in columns:
            connection.execute(
                "ALTER TABLE memory_entries ADD COLUMN "
                "origin_run_id TEXT NOT NULL DEFAULT ''"
            )
        if "source_refs" not in columns:
            connection.execute(
                "ALTER TABLE memory_entries ADD COLUMN "
                "source_refs TEXT NOT NULL DEFAULT '[]'"
            )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_extraction_counters (
                workspace TEXT NOT NULL,
                day TEXT NOT NULL,
                count INTEGER NOT NULL DEFAULT 0,
                PRIMARY KEY (workspace, day)
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS memory_jobs (
                job_id TEXT PRIMARY KEY,
                workspace TEXT NOT NULL,
                thread_id TEXT NOT NULL DEFAULT '',
                kind TEXT NOT NULL,
                status TEXT NOT NULL,
                priority INTEGER NOT NULL DEFAULT 0,
                available_at TEXT NOT NULL,
                worker_id TEXT,
                lease_until TEXT,
                retry_at TEXT,
                retry_count INTEGER NOT NULL DEFAULT 0,
                input_watermark TEXT NOT NULL DEFAULT '',
                last_success_watermark TEXT NOT NULL DEFAULT '',
                last_error TEXT NOT NULL DEFAULT '',
                payload TEXT NOT NULL DEFAULT '{}',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                UNIQUE(workspace, thread_id, kind)
            )
            """
        )
        connection.execute(
            "CREATE INDEX IF NOT EXISTS ix_memory_jobs_due "
            "ON memory_jobs(workspace, kind, status, available_at)"
        )

    def _ensure_tombstone_schema(self, connection: sqlite3.Connection) -> None:
        """判定来源列：代判（auto）与人工判定必须在 tombstone 上可辨。

        删会话后仍要能区分"人看过"与"策略代发"；旧库的
        既有行留空，按人工判定解释，不回填。
        """

        columns = {
            row[1]
            for row in connection.execute("PRAGMA table_info(pending_diff_tombstones)")
        }
        if "resolved_by" not in columns:
            connection.execute(
                "ALTER TABLE pending_diff_tombstones ADD COLUMN resolved_by TEXT"
            )

    def _ensure_transcript_state_schema(self, connection: sqlite3.Connection) -> None:
        """Keep v2 transcript usage and model-call timestamp columns available."""

        columns = {
            row[1]
            for row in connection.execute("PRAGMA table_info(agent_transcript_state)")
        }
        if "last_prompt_tokens" not in columns:
            connection.execute(
                "ALTER TABLE agent_transcript_state "
                "ADD COLUMN last_prompt_tokens INTEGER"
            )
        if "last_completion_tokens" not in columns:
            # 上下文占用的另一半：这次调用生成的输出，下一轮请求会连同 prompt 一起重发。
            connection.execute(
                "ALTER TABLE agent_transcript_state "
                "ADD COLUMN last_completion_tokens INTEGER"
            )
        if "last_model_call_at" not in columns:
            connection.execute(
                "ALTER TABLE agent_transcript_state "
                "ADD COLUMN last_model_call_at TEXT"
            )


    def _backfill_messages(self) -> None:
        """Backfill transcripts created before the durable message table existed.

        Older installations persisted the user prompt in ``AgentRun`` and the final
        answer only in ``agent_events``. Reconstruct those two observable messages
        once at startup so upgrading the application does not make old sessions
        appear empty. The operation is idempotent because ``_insert_message``
        checks the unique ``(run_id, role)`` constraint before inserting.
        """
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            rows = connection.execute(
                "SELECT payload FROM agent_runs ORDER BY updated_at ASC"
            ).fetchall()
            runs = sorted(
                (AgentRun.model_validate_json(row[0]) for row in rows),
                key=lambda run: run.created_at,
            )
            for run in runs:
                fallback_data = {
                    "attachments": [
                        {"attachment_id": attachment_id}
                        for attachment_id in dict.fromkeys(run.attachment_ids)
                    ]
                } if run.attachment_ids else {}
                existing_message = connection.execute(
                    "SELECT message_id, data FROM agent_messages WHERE run_id = ? AND role = ?",
                    (run.run_id, "user"),
                ).fetchone()
                if existing_message is None:
                    self._insert_message(
                        connection,
                        thread_id=run.thread_id,
                        run_id=run.run_id,
                        role="user",
                        content=run.input_message,
                        data=fallback_data,
                        update_existing=False,
                    )
                elif fallback_data:
                    try:
                        existing_data = json.loads(existing_message[1])
                    except (TypeError, json.JSONDecodeError):
                        existing_data = {}
                    if not isinstance(existing_data, dict):
                        existing_data = {}
                    existing_references = existing_data.get("attachments")
                    if not isinstance(existing_references, list):
                        existing_references = []
                    existing_ids = {
                        reference.get("attachment_id")
                        for reference in existing_references
                        if isinstance(reference, dict) and reference.get("attachment_id")
                    }
                    merged_references = list(existing_references)
                    merged_references.extend(
                        reference
                        for reference in fallback_data["attachments"]
                        if reference["attachment_id"] not in existing_ids
                    )
                    if merged_references != existing_references:
                        existing_data["attachments"] = merged_references
                        connection.execute(
                            "UPDATE agent_messages SET data = ? WHERE message_id = ?",
                            (json.dumps(existing_data, ensure_ascii=False), existing_message[0]),
                        )
                event_rows = connection.execute(
                    """
                    SELECT payload FROM agent_events
                    WHERE run_id = ?
                    ORDER BY sequence DESC
                    """,
                    (run.run_id,),
                ).fetchall()
                for event_row in event_rows:
                    event = self._parse_known_event(event_row[0])
                    if event is None:
                        continue
                    if event.type != AgentEventType.FINAL_RESPONSE:
                        continue
                    answer = event.message or str(event.data.get("answer", ""))
                    if answer:
                        self._insert_message(
                            connection,
                            thread_id=run.thread_id,
                            run_id=run.run_id,
                            role="assistant",
                            content=answer,
                            data=event.data,
                        )
                    break

    def _backfill_message_reasoning(self) -> None:
        """Attach each run's streamed reasoning to its assistant message.

        Opening a conversation replays events for the newest run only; every older run is
        rendered from ``agent_messages`` alone. Reasoning lived only in the event log, so
        reopened transcripts lost their thinking blocks for all but the last run. Messages
        written before reasoning was persisted are repaired here from their own run's
        ``reasoning_delta`` events. Idempotent: rows that already carry reasoning are
        skipped, so the event scan only happens for runs that still need it.
        """

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            rows = connection.execute(
                """
                SELECT message_id, run_id, data FROM agent_messages
                WHERE role = 'assistant' AND run_id IS NOT NULL
                """
            ).fetchall()
            for message_id, run_id, raw in rows:
                try:
                    message_data = json.loads(raw)
                except (TypeError, json.JSONDecodeError):
                    continue
                if not isinstance(message_data, dict) or message_data.get("reasoning"):
                    continue
                reasoning = self._list_run_reasoning(connection, run_id)
                if not reasoning:
                    continue
                message_data["reasoning"] = reasoning
                connection.execute(
                    "UPDATE agent_messages SET data = ? WHERE message_id = ?",
                    (json.dumps(message_data, ensure_ascii=False), message_id),
                )

    @staticmethod
    def _list_run_reasoning(connection: sqlite3.Connection, run_id: str) -> str:
        """Concat one run's reasoning_delta events in sequence order (the thought stream)."""

        parts: list[str] = []
        for (payload,) in connection.execute(
            "SELECT payload FROM agent_events WHERE run_id = ? ORDER BY sequence",
            (run_id,),
        ):
            event = RuntimeStore._parse_known_event(payload)
            if event is None:
                continue
            if event.type == AgentEventType.REASONING_DELTA:
                parts.append(event.message or "")
        return "".join(parts)

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        """Open one transaction-scoped connection and always release its handle.

        ``sqlite3.Connection`` commits or rolls back when used as a context
        manager, but it does not close itself. Explicitly closing here matters
        on Windows, where an uncollected connection keeps ``cellwiki.db`` locked.
        """

        connection = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            connection.execute("PRAGMA busy_timeout=30000")
            connection.execute("PRAGMA foreign_keys=ON")
            with connection:
                yield connection
        finally:
            connection.close()

    @staticmethod
    def _insert_event(
        connection: sqlite3.Connection,
        run: AgentRun,
        event_type: AgentEventType,
        *,
        message: str = "",
        progress: int | None = None,
        data: dict | None = None,
    ) -> AgentEvent:
        """Append one event while the caller holds the run's write transaction."""

        sequence = connection.execute(
            "SELECT COALESCE(MAX(sequence), 0) + 1 FROM agent_events WHERE run_id = ?",
            (run.run_id,),
        ).fetchone()[0]
        event = AgentEvent(
            event_id=f"aevt_{uuid.uuid4().hex}",
            run_id=run.run_id,
            thread_id=run.thread_id,
            sequence=sequence,
            type=event_type,
            message=message,
            progress=progress,
            data=data or {},
        )
        connection.execute(
            "INSERT INTO agent_events(run_id, sequence, event_id, payload) VALUES (?, ?, ?, ?)",
            (run.run_id, sequence, event.event_id, event.model_dump_json()),
        )
        return event

    @staticmethod
    def _apply_thread_title(
        connection: sqlite3.Connection, thread_id: str, content: str
    ) -> None:
        """Set the conversation title once, deterministically, from its first user message.

        只在标题为空时写入：历史列表的标签不能随对话漂移，也不能被后续消息改名。
        """
        connection.execute(
            "UPDATE agent_threads SET title = ?, title_source = 'derived' "
            "WHERE thread_id = ? AND (title IS NULL OR title = '')",
            (_derive_thread_title(content), thread_id),
        )

    @staticmethod
    def _insert_message(
        connection: sqlite3.Connection,
        *,
        thread_id: str,
        run_id: str,
        role: str,
        content: str,
        data: dict,
        update_existing: bool = True,
    ) -> None:
        if role == "user":
            RuntimeStore._apply_thread_title(connection, thread_id, content)
        existing = connection.execute(
            "SELECT message_id FROM agent_messages WHERE run_id = ? AND role = ?",
            (run_id, role),
        ).fetchone()
        serialized_data = json.dumps(data, ensure_ascii=False, default=str)
        if existing and update_existing:
            connection.execute(
                "UPDATE agent_messages SET content = ?, data = ? WHERE message_id = ?",
                (content, serialized_data, existing[0]),
            )
            return
        if existing:
            return
        sequence = connection.execute(
            "SELECT COALESCE(MAX(sequence), 0) + 1 FROM agent_messages WHERE thread_id = ?",
            (thread_id,),
        ).fetchone()[0]
        connection.execute(
            """
            INSERT INTO agent_messages(
                message_id, thread_id, run_id, sequence, role, content, data, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                f"message_{uuid.uuid4().hex}",
                thread_id,
                run_id,
                sequence,
                role,
                content,
                serialized_data,
                datetime.now(UTC).isoformat(),
            ),
        )

    @staticmethod
    def _list_process_steps(connection: sqlite3.Connection, run_id: str) -> list[dict]:
        """Project durable runtime events into the concise trace shown in chat bubbles."""
        displayable_types = {
            AgentEventType.TOOL_STARTED,
            AgentEventType.TOOL_COMPLETED,
            AgentEventType.TOOL_FAILED,
            AgentEventType.SUBAGENT_STARTED,
            AgentEventType.SUBAGENT_COMPLETED,
            AgentEventType.PROGRESS,
            AgentEventType.CONTEXT_COMPACTION_STARTED,
            AgentEventType.CONTEXT_COMPACTION_COMPLETED,
            AgentEventType.REVIEW_REQUIRED,
            AgentEventType.CHANGESET_READY,
            AgentEventType.VERIFICATION,
            AgentEventType.ERROR,
        }
        rows = connection.execute(
            "SELECT payload FROM agent_events WHERE run_id = ? ORDER BY sequence",
            (run_id,),
        ).fetchall()
        steps: list[dict] = []
        for row in rows:
            event = RuntimeStore._parse_known_event(row[0])
            if event is None:
                continue
            if event.type not in displayable_types:
                continue
            phase = (
                "failed"
                if event.type in {AgentEventType.TOOL_FAILED, AgentEventType.ERROR}
                else "running"
                if event.type in {
                    AgentEventType.TOOL_STARTED,
                    AgentEventType.SUBAGENT_STARTED,
                    AgentEventType.CONTEXT_COMPACTION_STARTED,
                }
                else "completed"
            )
            steps.append(
                {
                    "event_id": event.event_id,
                    "run_id": event.run_id,
                    "thread_id": event.thread_id,
                    "sequence": event.sequence,
                    "type": event.type.value,
                    "message": event.message,
                    "progress": event.progress,
                    "data": event.data,
                    "created_at": event.created_at.isoformat(),
                    "phase": phase,
                }
            )
        run_row = connection.execute(
            "SELECT status FROM agent_runs WHERE run_id = ?",
            (run_id,),
        ).fetchone()
        terminal_phase = {
            AgentRunStatus.FAILED.value: "failed",
            AgentRunStatus.CANCELLED.value: "cancelled",
            AgentRunStatus.SUCCEEDED.value: "completed",
            AgentRunStatus.REJECTED.value: "completed",
            AgentRunStatus.WAITING_CONFIRMATION.value: "completed",
            AgentRunStatus.WAITING_JOB.value: "completed",
            AgentRunStatus.WAITING_APPROVAL.value: "completed",
        }.get(str(run_row[0]) if run_row else "")
        if terminal_phase:
            for step in steps:
                if step["phase"] == "running":
                    step["phase"] = terminal_phase
        return steps

    @staticmethod
    def _message_payload(row: tuple, *, process: list[dict] | None = None) -> dict:
        data = json.loads(row[6])
        if row[4] == "assistant" and process:
            data["process"] = process
        return {
            "message_id": row[0],
            "thread_id": row[1],
            "run_id": row[2],
            "sequence": row[3],
            "role": row[4],
            "content": row[5],
            "data": data,
            "created_at": row[7],
        }


_SENSITIVE_SPAN_KEYS = {
    "api_key",
    "authorization",
    "bearer",
    "token",
    "prompt",
    "reasoning_content",
    "chain_of_thought",
    "raw_request",
    "raw_response",
}


# ---- 已退役 payload 字段 ----
# 严格契约（extra="forbid"）让"删字段"变成一次数据迁移：含已删字段的旧 payload
# 会让整张表的读取路径（含启动时的 _backfill_messages）抛 ValidationError，运行库
# 直接打不开。退役字段没有读取方，删它不损失信息，所以在启动守卫里幂等清理。
# 值为 (表, 列, JSON 路径)；事件表不在清单内，因为它的 data 是宽松字典、不参与校验。
_RETIRED_PAYLOAD_PATHS: tuple[tuple[str, str, tuple[str, ...]], ...] = (
    ("agent_runs", "payload", ("usage", "ttft_ms")),
    ("agent_spans", "payload", ("ttft_ms",)),
)


def _drop_json_path(payload: Any, path: tuple[str, ...]) -> bool:
    """Pop one nested key from a decoded payload; True when it was present."""

    cursor: Any = payload
    for key in path[:-1]:
        if not isinstance(cursor, dict):
            return False
        cursor = cursor.get(key)
    if isinstance(cursor, dict) and path[-1] in cursor:
        cursor.pop(path[-1])
        return True
    return False


def _merge_usage(base: RunUsage, add: RunUsage) -> RunUsage:
    """Sum one stream segment's usage into the run's lifetime totals."""

    return RunUsage(
        model_calls=base.model_calls + add.model_calls,
        input_tokens=base.input_tokens + add.input_tokens,
        output_tokens=base.output_tokens + add.output_tokens,
        cached_input_tokens=base.cached_input_tokens + add.cached_input_tokens,
        cache_creation_input_tokens=base.cache_creation_input_tokens
        + add.cache_creation_input_tokens,
        estimated_cost_usd=base.estimated_cost_usd + add.estimated_cost_usd,
        tool_calls=base.tool_calls + add.tool_calls,
        tool_calls_started=base.tool_calls_started + add.tool_calls_started,
        tool_calls_completed=base.tool_calls_completed + add.tool_calls_completed,
        tool_calls_failed=base.tool_calls_failed + add.tool_calls_failed,
        tool_calls_cancelled=base.tool_calls_cancelled + add.tool_calls_cancelled,
        elapsed_seconds=base.elapsed_seconds + add.elapsed_seconds,
        read_chars=base.read_chars + add.read_chars,
        read_tokens=base.read_tokens + add.read_tokens,
    )


def _redact_span_data(value):
    if isinstance(value, dict):
        return {
            str(key): _redact_span_data(item)
            for key, item in value.items()
            if str(key).lower() not in _SENSITIVE_SPAN_KEYS
        }
    if isinstance(value, list):
        return [_redact_span_data(item) for item in value]
    if isinstance(value, str):
        return value[:1000]
    return value
