# =============================================================================
# 后台任务管理器 —— SQLite 持久化、单并发 pdf2md 队列、重启自愈与事件推送
# =============================================================================
# 在 <workspace>/data/runtime/cellwiki.db 中以守卫 DDL 维护 background_jobs 表：
# - pdf2md 任务严格单并发（max_workers=1），防止多篇 Docling 同时解析导致 OOM；
# - 文献下载等轻量任务使用独立短线程池，不被慢转换阻塞；
# - 启动时自动清理遗留临时 VLM 配置并扫描孤立 running 任务进行断点自愈；
# - 提供 SSE 订阅（subscribe）与终态唤醒钩子（on_terminal），永不直接执行 git commit。
# =============================================================================

"""Persistent background job queue and single-concurrency pdf2md scheduler."""

from __future__ import annotations

import json
import logging
import sqlite3
import threading
from collections.abc import Callable, Iterator
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from cellwiki.domain.jobs import (
    ACTIVE_JOB_STATUSES,
    BackgroundJob,
    BackgroundJobKind,
    BackgroundJobProgress,
    BackgroundJobStatus,
    PDF2MD_SETUP_STAGES,
    TERMINAL_JOB_STATUSES,
    new_job_id,
)
from cellwiki.services.pdf2md_worker import (
    Pdf2MdConfig,
    Pdf2MdWorker,
    cleanup_stale_temp_configs,
    conversion_dir_for,
    is_valid_run_manifest,
    parse_manifest_progress,
    raw_dir_for,
    validate_source_id,
)

logger = logging.getLogger(__name__)

JobEventCallback = Callable[[dict[str, Any]], None]
TerminalJobCallback = Callable[[BackgroundJob], None]
Pdf2MdConfigProvider = Callable[[], tuple[Pdf2MdConfig | None, dict[str, Any] | None]]
DownloadHandler = Callable[
    [dict[str, Any], Callable[[BackgroundJobProgress], None], threading.Event],
    dict[str, Any],
]
SetupHandler = Callable[
    [Callable[[BackgroundJobProgress], None], threading.Event],
    dict[str, Any],
]


class JobNotFoundError(KeyError):
    """Raised when a requested background job_id does not exist."""


class Pdf2MdNotConfiguredError(RuntimeError):
    """Raised when a pdf2md job is submitted without a configured converter."""


@dataclass(slots=True)
class _JobRuntimeState:
    cancel_event: threading.Event = field(default_factory=threading.Event)
    done_event: threading.Event = field(default_factory=threading.Event)
    started: bool = False
    cancelled_before_start: bool = False
    future: Future[None] | None = None
    vlm_override: dict[str, Any] | None = None


def ensure_background_jobs_schema(connection: sqlite3.Connection) -> None:
    """Create background_jobs table and indexes idempotently on cellwiki.db."""
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS background_jobs (
            job_id TEXT PRIMARY KEY,
            kind TEXT NOT NULL,
            status TEXT NOT NULL,
            source_id TEXT,
            thread_id TEXT,
            run_id TEXT,
            stage TEXT NOT NULL DEFAULT 'queued',
            progress_json TEXT NOT NULL DEFAULT '{}',
            manifest_path TEXT,
            result_json TEXT NOT NULL DEFAULT '{}',
            error_message TEXT,
            resume INTEGER NOT NULL DEFAULT 0,
            params_json TEXT NOT NULL DEFAULT '{}',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            started_at TEXT,
            finished_at TEXT
        )
        """
    )
    columns = {
        row[1] for row in connection.execute("PRAGMA table_info(background_jobs)")
    }
    if "resume" not in columns:
        connection.execute(
            "ALTER TABLE background_jobs ADD COLUMN resume INTEGER NOT NULL DEFAULT 0"
        )
    if "params_json" not in columns:
        connection.execute(
            "ALTER TABLE background_jobs ADD COLUMN params_json TEXT NOT NULL DEFAULT '{}'"
        )
    connection.execute(
        "CREATE INDEX IF NOT EXISTS ix_background_jobs_status "
        "ON background_jobs(status, created_at)"
    )
    connection.execute(
        "CREATE INDEX IF NOT EXISTS ix_background_jobs_source "
        "ON background_jobs(source_id, created_at)"
    )
    connection.execute(
        "CREATE INDEX IF NOT EXISTS ix_background_jobs_run "
        "ON background_jobs(run_id, created_at)"
    )


def _discover_source_pdf(workspace: Path, source_id: str) -> Path:
    raw_dir = raw_dir_for(workspace, source_id)
    if not raw_dir.is_dir():
        raise FileNotFoundError(f"source directory not found: {raw_dir}")
    meta_path = raw_dir / "meta.json"
    if meta_path.is_file():
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, ValueError):
            meta = {}
        if isinstance(meta, dict):
            original_name = meta.get("original_name")
            if isinstance(original_name, str) and original_name.lower().endswith(".pdf"):
                candidate = (raw_dir / original_name).resolve()
                if candidate.parent == raw_dir and candidate.is_file():
                    return candidate
    pdfs = sorted(raw_dir.glob("*.pdf"))
    if not pdfs:
        raise FileNotFoundError(f"no PDF file found in {raw_dir}")
    return pdfs[0].resolve()


def _parse_iso_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    return datetime.fromisoformat(value)


def _row_to_job(row: tuple[Any, ...]) -> BackgroundJob:
    progress_raw: dict[str, Any] = {}
    if row[7]:
        try:
            parsed = json.loads(row[7])
            if isinstance(parsed, dict):
                progress_raw = parsed
        except (TypeError, json.JSONDecodeError):
            progress_raw = {}

    result_raw: dict[str, Any] = {}
    if row[9]:
        try:
            parsed = json.loads(row[9])
            if isinstance(parsed, dict):
                result_raw = parsed
        except (TypeError, json.JSONDecodeError):
            result_raw = {}

    params_raw: dict[str, Any] = {}
    if row[12]:
        try:
            parsed = json.loads(row[12])
            if isinstance(parsed, dict):
                params_raw = parsed
        except (TypeError, json.JSONDecodeError):
            params_raw = {}

    progress = (
        BackgroundJobProgress.model_validate(progress_raw)
        if progress_raw
        else BackgroundJobProgress(stage=str(row[6] or "queued"))
    )
    created_at = _parse_iso_datetime(row[13]) or datetime.now(UTC)
    updated_at = _parse_iso_datetime(row[14]) or created_at
    return BackgroundJob(
        job_id=str(row[0]),
        kind=BackgroundJobKind(str(row[1])),
        status=BackgroundJobStatus(str(row[2])),
        source_id=str(row[3]) if row[3] is not None else None,
        thread_id=str(row[4]) if row[4] is not None else None,
        run_id=str(row[5]) if row[5] is not None else None,
        stage=str(row[6] or "queued"),
        progress=progress,
        manifest_path=str(row[8]) if row[8] is not None else None,
        result=result_raw,
        error_message=str(row[10]) if row[10] is not None else None,
        resume=bool(row[11]),
        params=params_raw,
        created_at=created_at,
        updated_at=updated_at,
        started_at=_parse_iso_datetime(row[15]),
        finished_at=_parse_iso_datetime(row[16]),
    )


_SELECT_JOB_COLUMNS = """
    job_id, kind, status, source_id, thread_id, run_id,
    stage, progress_json, manifest_path, result_json, error_message,
    resume, params_json, created_at, updated_at, started_at, finished_at
"""


class BackgroundJobManager:
    """Manages persisted background jobs with strict concurrency=1 for pdf2md."""

    def __init__(
        self,
        project_root: Path,
        *,
        pdf2md_config_provider: Pdf2MdConfigProvider | None = None,
        pdf2md_config: Pdf2MdConfig | None = None,
        vlm_config: dict[str, Any] | None = None,
        pdf2md_worker: Pdf2MdWorker | None = None,
        download_handler: DownloadHandler | None = None,
        download_max_workers: int = 4,
        auto_recover: bool = True,
        dispatch_recovered: bool = True,
    ) -> None:
        self.project_root = Path(project_root).resolve()
        self.db_path = self.project_root / "data" / "runtime" / "cellwiki.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        self._pdf2md_config_provider = pdf2md_config_provider
        self._pdf2md_config = pdf2md_config
        self._vlm_config = dict(vlm_config) if vlm_config is not None else None
        self._pdf2md_worker = pdf2md_worker
        self._download_handler = download_handler

        self._lock = threading.RLock()
        self._closed = False
        self._runtime_states: dict[str, _JobRuntimeState] = {}
        self._download_runners: dict[str, DownloadHandler] = {}
        self._setup_runners: dict[str, SetupHandler] = {}
        self._subscribers: list[JobEventCallback] = []
        self._terminal_callbacks: list[TerminalJobCallback] = []

        self._ensure_schema()
        cleanup_stale_temp_configs(self.project_root)

        # Strict max_workers=1 for pdf2md to prevent ~16GB OOM under concurrent Docling runs.
        self._pdf2md_executor = ThreadPoolExecutor(
            max_workers=1,
            thread_name_prefix="cellwiki-pdf2md",
        )
        # Separate lightweight pool for literature downloads so they never queue behind pdf2md.
        self._download_executor = ThreadPoolExecutor(
            max_workers=max(1, int(download_max_workers)),
            thread_name_prefix="cellwiki-download",
        )

        if auto_recover:
            self.recover_orphaned_jobs(dispatch=dispatch_recovered)

    def __enter__(self) -> BackgroundJobManager:
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> None:
        self.close(wait=True, cancel_running=False)

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        connection = sqlite3.connect(self.db_path, timeout=30, isolation_level=None)
        try:
            connection.execute("PRAGMA busy_timeout=30000")
            connection.execute("PRAGMA journal_mode=WAL")
            connection.execute("PRAGMA foreign_keys=ON")
            with connection:
                yield connection
        finally:
            connection.close()

    def _ensure_schema(self) -> None:
        with self._connect() as connection:
            ensure_background_jobs_schema(connection)

    def _resolve_pdf2md_runtime(
        self,
        vlm_override: dict[str, Any] | None = None,
    ) -> tuple[Pdf2MdWorker, dict[str, Any] | None]:
        if self._pdf2md_worker is not None:
            effective_vlm = vlm_override if vlm_override is not None else self._pdf2md_worker.vlm_config
            return self._pdf2md_worker, effective_vlm

        config: Pdf2MdConfig | None = self._pdf2md_config
        vlm_cfg: dict[str, Any] | None = self._vlm_config
        if self._pdf2md_config_provider is not None:
            config, provider_vlm = self._pdf2md_config_provider()
            if provider_vlm is not None:
                vlm_cfg = provider_vlm

        if config is None:
            raise Pdf2MdNotConfiguredError("pdf2md converter is not configured")

        effective_vlm = vlm_override if vlm_override is not None else vlm_cfg
        return Pdf2MdWorker(config, vlm_config=effective_vlm), effective_vlm

    def _has_pdf2md_runtime(self) -> bool:
        if self._pdf2md_worker is not None or self._pdf2md_config is not None:
            return True
        if self._pdf2md_config_provider is not None:
            try:
                cfg, _ = self._pdf2md_config_provider()
                return cfg is not None
            except Exception:
                return False
        return False

    def recover_orphaned_jobs(self, *, dispatch: bool = True) -> list[BackgroundJob]:
        """Recover running jobs left behind by an unexpected process restart."""
        now_iso = datetime.now(UTC).isoformat()
        recovered_to_dispatch: list[BackgroundJob] = []
        failed_jobs: list[BackgroundJob] = []

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            active_values = tuple(status.value for status in ACTIVE_JOB_STATUSES)
            placeholders = ", ".join("?" for _ in active_values)
            rows = connection.execute(
                f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs "
                f"WHERE status IN ({placeholders}) ORDER BY created_at ASC, rowid ASC",
                active_values,
            ).fetchall()

            for row in rows:
                job = _row_to_job(row)
                if job.kind == BackgroundJobKind.PDF2MD_SETUP:
                    connection.execute(
                        """
                        UPDATE background_jobs
                        SET status = ?, stage = ?, error_message = ?,
                            updated_at = ?, finished_at = ?
                        WHERE job_id = ?
                        """,
                        (
                            BackgroundJobStatus.FAILED.value,
                            "failed",
                            "PDF2MD environment setup was interrupted by restart; please retry.",
                            now_iso,
                            now_iso,
                            job.job_id,
                        ),
                    )
                    updated_row = connection.execute(
                        f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs WHERE job_id = ?",
                        (job.job_id,),
                    ).fetchone()
                    if updated_row is not None:
                        failed_jobs.append(_row_to_job(updated_row))
                    continue

                if job.status != BackgroundJobStatus.RUNNING:
                    continue

                if job.kind == BackgroundJobKind.PDF2MD:
                    manifest_candidate: Path | None = None
                    if job.manifest_path:
                        manifest_candidate = Path(job.manifest_path)
                    elif job.source_id:
                        try:
                            manifest_candidate = (
                                conversion_dir_for(self.project_root, job.source_id)
                                / "run_manifest.json"
                            )
                        except ValueError:
                            manifest_candidate = None

                    if manifest_candidate is not None and is_valid_run_manifest(manifest_candidate):
                        try:
                            manifest_data = json.loads(
                                manifest_candidate.read_text(encoding="utf-8")
                            )
                            progress = parse_manifest_progress(manifest_data).model_copy(
                                update={"message": "Recovered after restart; queued to resume"}
                            )
                        except Exception:
                            progress = BackgroundJobProgress(
                                stage="queued",
                                message="Recovered after restart; queued to resume",
                            )
                        connection.execute(
                            """
                            UPDATE background_jobs
                            SET status = ?, stage = ?, progress_json = ?,
                                manifest_path = ?, error_message = NULL,
                                resume = 1, updated_at = ?, finished_at = NULL
                            WHERE job_id = ?
                            """,
                            (
                                BackgroundJobStatus.QUEUED.value,
                                "queued",
                                progress.model_dump_json(),
                                str(manifest_candidate),
                                now_iso,
                                job.job_id,
                            ),
                        )
                        updated_row = connection.execute(
                            f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs WHERE job_id = ?",
                            (job.job_id,),
                        ).fetchone()
                        if updated_row is not None:
                            recovered_to_dispatch.append(_row_to_job(updated_row))
                        continue

                connection.execute(
                    """
                    UPDATE background_jobs
                    SET status = ?, stage = ?, error_message = ?,
                        updated_at = ?, finished_at = ?
                    WHERE job_id = ?
                    """,
                    (
                        BackgroundJobStatus.FAILED.value,
                        "failed",
                        "interrupted by server restart",
                        now_iso,
                        now_iso,
                        job.job_id,
                    ),
                )
                updated_row = connection.execute(
                    f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs WHERE job_id = ?",
                    (job.job_id,),
                ).fetchone()
                if updated_row is not None:
                    failed_jobs.append(_row_to_job(updated_row))

        for job in recovered_to_dispatch:
            self._emit_event(job)
            if dispatch and self._has_pdf2md_runtime():
                self._enqueue_pdf2md(job.job_id)

        for job in failed_jobs:
            self._emit_event(job)

        return [*recovered_to_dispatch, *failed_jobs]

    def has_active_job(
        self,
        kind: BackgroundJobKind | tuple[BackgroundJobKind, ...] | None = None,
    ) -> BackgroundJob | None:
        """Return the newest active (queued/running) job matching kind, if any."""
        kinds: tuple[str, ...] | None = None
        if isinstance(kind, BackgroundJobKind):
            kinds = (kind.value,)
        elif kind is not None:
            kinds = tuple(item.value for item in kind)

        active_values = tuple(status.value for status in ACTIVE_JOB_STATUSES)
        status_placeholders = ", ".join("?" for _ in active_values)
        clauses = [f"status IN ({status_placeholders})"]
        args: list[Any] = list(active_values)
        if kinds:
            kind_placeholders = ", ".join("?" for _ in kinds)
            clauses.append(f"kind IN ({kind_placeholders})")
            args.extend(kinds)

        where = "WHERE " + " AND ".join(clauses)
        with self._connect() as connection:
            row = connection.execute(
                f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs "
                f"{where} ORDER BY created_at DESC, rowid DESC LIMIT 1",
                tuple(args),
            ).fetchone()
        return _row_to_job(row) if row is not None else None

    def submit_pdf2md(
        self,
        source_id: str,
        *,
        pdf_path: str | Path | None = None,
        thread_id: str | None = None,
        run_id: str | None = None,
        resume: bool = False,
        filter_size_kb: int | None = None,
        vlm_config: dict[str, Any] | None = None,
    ) -> BackgroundJob:
        """Persist and enqueue a single-concurrency pdf2md conversion job."""
        self._assert_open()
        active_setup = self.has_active_job(BackgroundJobKind.PDF2MD_SETUP)
        if active_setup is not None:
            raise RuntimeError(
                f"PDF2MD environment setup job {active_setup.job_id} is currently active; "
                "wait for setup to finish before starting conversions."
            )
        safe_id = validate_source_id(source_id)

        # Ensure converter configuration is available before creating a job.
        self._resolve_pdf2md_runtime(vlm_override=vlm_config)

        resolved_pdf = (
            Path(pdf_path).expanduser().resolve()
            if pdf_path is not None
            else _discover_source_pdf(self.project_root, safe_id)
        )
        if not resolved_pdf.is_file():
            raise FileNotFoundError(f"PDF file not found: {resolved_pdf}")

        conv_dir = conversion_dir_for(self.project_root, safe_id)
        manifest_path = conv_dir / "run_manifest.json"

        # Never persist secrets (e.g. api_key in vlm_config) into SQLite params_json.
        params: dict[str, Any] = {"pdf_path": str(resolved_pdf)}
        if filter_size_kb is not None:
            params["filter_size_kb"] = int(filter_size_kb)

        now = datetime.now(UTC)
        job = BackgroundJob(
            job_id=new_job_id(),
            kind=BackgroundJobKind.PDF2MD,
            status=BackgroundJobStatus.QUEUED,
            source_id=safe_id,
            thread_id=thread_id,
            run_id=run_id,
            stage="queued",
            progress=BackgroundJobProgress(stage="queued", message="Queued for conversion"),
            manifest_path=str(manifest_path),
            result={},
            error_message=None,
            resume=bool(resume),
            params=params,
            created_at=now,
            updated_at=now,
        )
        self._insert_job(job)
        self._emit_event(job)
        self._enqueue_pdf2md(job.job_id, vlm_override=vlm_config)
        return job

    def submit_download(
        self,
        runner: DownloadHandler | None = None,
        *,
        source_id: str | None = None,
        thread_id: str | None = None,
        run_id: str | None = None,
        params: dict[str, Any] | None = None,
    ) -> BackgroundJob:
        """Persist and enqueue a lightweight literature download job on the separate pool."""
        self._assert_open()
        effective_runner = runner or self._download_handler
        if effective_runner is None:
            raise ValueError("download runner or default download_handler is required")

        safe_id = validate_source_id(source_id) if source_id else None
        now = datetime.now(UTC)
        job = BackgroundJob(
            job_id=new_job_id(),
            kind=BackgroundJobKind.LITERATURE_DOWNLOAD,
            status=BackgroundJobStatus.QUEUED,
            source_id=safe_id,
            thread_id=thread_id,
            run_id=run_id,
            stage="queued",
            progress=BackgroundJobProgress(
                stage="queued",
                stage_index=0,
                stage_total=1,
                message="Queued for download",
            ),
            manifest_path=None,
            result={},
            error_message=None,
            resume=False,
            params=dict(params or {}),
            created_at=now,
            updated_at=now,
        )
        self._insert_job(job)
        with self._lock:
            self._download_runners[job.job_id] = effective_runner
        self._emit_event(job)
        self._enqueue_download(job.job_id)
        return job

    def submit_pdf2md_setup(
        self,
        runner: SetupHandler,
        *,
        params: dict[str, Any] | None = None,
    ) -> BackgroundJob:
        """Persist and enqueue a pdf2md environment setup job mutually exclusive with pdf2md runs."""
        self._assert_open()
        with self._lock:
            conflict = self.has_active_job(
                (BackgroundJobKind.PDF2MD, BackgroundJobKind.PDF2MD_SETUP)
            )
            if conflict is not None:
                raise RuntimeError(
                    f"Cannot start PDF2MD setup while background job {conflict.job_id} "
                    f"({conflict.kind.value}, {conflict.status.value}) is active."
                )

            now = datetime.now(UTC)
            job = BackgroundJob(
                job_id=new_job_id(),
                kind=BackgroundJobKind.PDF2MD_SETUP,
                status=BackgroundJobStatus.QUEUED,
                source_id=None,
                thread_id=None,
                run_id=None,
                stage="queued",
                progress=BackgroundJobProgress(
                    stage="queued",
                    stage_index=0,
                    stage_total=len(PDF2MD_SETUP_STAGES),
                    message="Queued for PDF2MD environment setup",
                ),
                manifest_path=None,
                result={},
                error_message=None,
                resume=False,
                params=dict(params or {}),
                created_at=now,
                updated_at=now,
            )
            self._insert_job(job)
            self._setup_runners[job.job_id] = runner
            state = _JobRuntimeState()
            self._runtime_states[job.job_id] = state
            future = self._pdf2md_executor.submit(
                self._run_pdf2md_setup_job, job.job_id, state
            )
            state.future = future
        self._emit_event(job)
        return job

    def list_jobs(
        self,
        *,
        status: BackgroundJobStatus | str | None = None,
        kind: BackgroundJobKind | str | None = None,
        source_id: str | None = None,
        run_id: str | None = None,
        limit: int = 50,
    ) -> list[BackgroundJob]:
        """List persisted background jobs newest first with optional filters."""
        clauses: list[str] = []
        args: list[Any] = []
        if status is not None:
            status_val = status.value if isinstance(status, BackgroundJobStatus) else str(status)
            clauses.append("status = ?")
            args.append(status_val)
        if kind is not None:
            kind_val = kind.value if isinstance(kind, BackgroundJobKind) else str(kind)
            clauses.append("kind = ?")
            args.append(kind_val)
        if source_id is not None:
            clauses.append("source_id = ?")
            args.append(source_id)
        if run_id is not None:
            clauses.append("run_id = ?")
            args.append(run_id)

        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        safe_limit = max(1, min(500, int(limit)))
        args.append(safe_limit)

        with self._connect() as connection:
            rows = connection.execute(
                f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs "
                f"{where} ORDER BY created_at DESC, rowid DESC LIMIT ?",
                tuple(args),
            ).fetchall()
        return [_row_to_job(row) for row in rows]

    def get_job(self, job_id: str) -> BackgroundJob:
        """Fetch a single persisted background job by ID."""
        with self._connect() as connection:
            row = connection.execute(
                f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs WHERE job_id = ?",
                (job_id,),
            ).fetchone()
        if row is None:
            raise JobNotFoundError(f"background job not found: {job_id}")
        return _row_to_job(row)

    def retry_job(self, job_id: str) -> BackgroundJob:
        """Re-queue a failed, partial_failed, or cancelled job (resuming manifest when valid)."""
        self._assert_open()
        job = self.get_job(job_id)
        retryable = {
            BackgroundJobStatus.FAILED,
            BackgroundJobStatus.PARTIAL_FAILED,
            BackgroundJobStatus.CANCELLED,
        }
        if job.status not in retryable:
            raise ValueError(
                f"cannot retry job {job_id} in status '{job.status.value}'"
            )

        if job.kind == BackgroundJobKind.PDF2MD_SETUP:
            raise ValueError(
                f"pdf2md_setup job {job_id} cannot be retried directly; start a new setup install"
            )

        if job.kind == BackgroundJobKind.PDF2MD:
            self._resolve_pdf2md_runtime()
            if not job.source_id:
                raise ValueError(f"pdf2md job {job_id} has no source_id")
            conv_dir = conversion_dir_for(self.project_root, job.source_id)
            manifest_path = conv_dir / "run_manifest.json"
            can_resume = is_valid_run_manifest(manifest_path)

            updated = self._update_job(
                job_id,
                status=BackgroundJobStatus.QUEUED,
                stage="queued",
                progress=BackgroundJobProgress(
                    stage="queued",
                    message="Queued for retry" + (" (resume)" if can_resume else ""),
                ),
                manifest_path=str(manifest_path),
                error_message=None,
                clear_error=True,
                resume=can_resume,
                clear_finished=True,
            )
            self._emit_event(updated)
            self._enqueue_pdf2md(job_id)
            return updated

        with self._lock:
            runner = self._download_runners.get(job_id) or self._download_handler
        if runner is None:
            raise ValueError(f"no download handler available to retry job {job_id}")
        with self._lock:
            self._download_runners[job_id] = runner

        updated = self._update_job(
            job_id,
            status=BackgroundJobStatus.QUEUED,
            stage="queued",
            progress=BackgroundJobProgress(
                stage="queued",
                stage_index=0,
                stage_total=1,
                message="Queued for download retry",
            ),
            error_message=None,
            clear_error=True,
            clear_finished=True,
        )
        self._emit_event(updated)
        self._enqueue_download(job_id)
        return updated

    def publish_partial(self, job_id: str) -> BackgroundJob:
        """Explicitly publish a partial_failed pdf2md conversion and mark job succeeded."""
        job = self.get_job(job_id)
        if job.kind != BackgroundJobKind.PDF2MD:
            raise ValueError(f"publish_partial only applies to pdf2md jobs, got {job.kind.value}")
        if job.status != BackgroundJobStatus.PARTIAL_FAILED:
            raise ValueError(
                f"publish_partial requires status 'partial_failed', got '{job.status.value}'"
            )
        if not job.source_id:
            raise ValueError(f"pdf2md job {job_id} has no source_id")

        conv_dir = conversion_dir_for(self.project_root, job.source_id)
        published = Pdf2MdWorker.publish_partial(
            self.project_root,
            job.source_id,
            conv_dir,
        )
        merged_result = dict(job.result)
        merged_result.update(published)
        now = datetime.now(UTC)
        done_progress = job.progress.model_copy(
            update={
                "stage": "published_partial",
                "message": "Published with partial quality status",
                "percent": 100,
                "failed_panels": list(published.get("failed_panels", [])),
            }
        )
        updated = self._update_job(
            job_id,
            status=BackgroundJobStatus.SUCCEEDED,
            stage="published_partial",
            progress=done_progress,
            result=merged_result,
            error_message=None,
            clear_error=True,
            finished_at=now,
        )
        self._emit_event(updated)
        self._notify_terminal(updated)
        return updated

    def cancel_job(self, job_id: str, *, wait_timeout: float = 5.0) -> BackgroundJob:
        """Cancel a queued or running job, terminating its subprocess tree cleanly."""
        job = self.get_job(job_id)
        if job.status == BackgroundJobStatus.CANCELLED:
            return job
        if job.status in TERMINAL_JOB_STATUSES:
            raise ValueError(
                f"cannot cancel job {job_id} in terminal status '{job.status.value}'"
            )

        cancelled_immediately = False
        done_event: threading.Event | None = None

        with self._lock:
            state = self._runtime_states.get(job_id)
            if state is None:
                # Job is queued in DB without an active executor future (e.g. recovered without dispatch).
                cancelled_immediately = True
            else:
                state.cancel_event.set()
                done_event = state.done_event
                if not state.started:
                    state.cancelled_before_start = True
                    if state.future is not None:
                        state.future.cancel()
                    state.done_event.set()
                    cancelled_immediately = True

        if cancelled_immediately:
            now = datetime.now(UTC)
            updated = self._update_job(
                job_id,
                status=BackgroundJobStatus.CANCELLED,
                stage="cancelled",
                progress=job.progress.model_copy(
                    update={"stage": "cancelled", "message": "Cancelled"}
                ),
                finished_at=now,
            )
            self._emit_event(updated)
            self._notify_terminal(updated)
            return updated

        if done_event is not None and wait_timeout > 0:
            done_event.wait(timeout=wait_timeout)

        return self.get_job(job_id)

    def subscribe(self, callback: JobEventCallback) -> Callable[[], None]:
        """Register an SSE/event subscriber callback; returns an unsubscribe function."""
        with self._lock:
            self._subscribers.append(callback)

        def _unsubscribe() -> None:
            with self._lock:
                try:
                    self._subscribers.remove(callback)
                except ValueError:
                    pass

        return _unsubscribe

    def on_terminal(self, callback: TerminalJobCallback) -> Callable[[], None]:
        """Register a callback invoked whenever a job reaches a terminal status."""
        with self._lock:
            self._terminal_callbacks.append(callback)

        def _unsubscribe() -> None:
            with self._lock:
                try:
                    self._terminal_callbacks.remove(callback)
                except ValueError:
                    pass

        return _unsubscribe

    def close(self, *, wait: bool = True, cancel_running: bool = False) -> None:
        """Shut down worker pools cleanly."""
        with self._lock:
            if self._closed:
                return
            self._closed = True
            states = list(self._runtime_states.values())

        if cancel_running:
            for state in states:
                state.cancel_event.set()

        self._pdf2md_executor.shutdown(wait=wait, cancel_futures=True)
        self._download_executor.shutdown(wait=wait, cancel_futures=True)

    def _assert_open(self) -> None:
        with self._lock:
            if self._closed:
                raise RuntimeError("BackgroundJobManager is closed")

    def _enqueue_pdf2md(
        self,
        job_id: str,
        *,
        vlm_override: dict[str, Any] | None = None,
    ) -> None:
        state = _JobRuntimeState(
            vlm_override=dict(vlm_override) if vlm_override is not None else None
        )
        with self._lock:
            self._runtime_states[job_id] = state
            future = self._pdf2md_executor.submit(self._run_pdf2md_job, job_id, state)
            state.future = future

    def _enqueue_download(self, job_id: str) -> None:
        state = _JobRuntimeState()
        with self._lock:
            self._runtime_states[job_id] = state
            future = self._download_executor.submit(self._run_download_job, job_id, state)
            state.future = future

    def _run_pdf2md_job(self, job_id: str, state: _JobRuntimeState) -> None:
        try:
            with self._lock:
                if state.cancelled_before_start or state.cancel_event.is_set():
                    return
                state.started = True

            job = self.get_job(job_id)
            if job.status != BackgroundJobStatus.QUEUED:
                return

            now = datetime.now(UTC)
            running_progress = job.progress.model_copy(
                update={"stage": "parse", "stage_index": 1, "message": "Starting pdf2md"}
            )
            running_job = self._update_job(
                job_id,
                status=BackgroundJobStatus.RUNNING,
                stage="parse",
                progress=running_progress,
                started_at=now,
            )
            self._emit_event(running_job)

            worker, effective_vlm = self._resolve_pdf2md_runtime(vlm_override=state.vlm_override)
            if not running_job.source_id:
                raise ValueError(f"pdf2md job {job_id} has no source_id")

            pdf_path_raw = running_job.params.get("pdf_path")
            pdf_path = (
                Path(str(pdf_path_raw))
                if pdf_path_raw
                else _discover_source_pdf(self.project_root, running_job.source_id)
            )
            filter_size_kb = running_job.params.get("filter_size_kb")

            def _on_progress(progress: BackgroundJobProgress) -> None:
                updated = self._update_job(
                    job_id,
                    stage=progress.stage,
                    progress=progress,
                )
                self._emit_event(updated)

            run_result = worker.run(
                self.project_root,
                running_job.source_id,
                pdf_path,
                resume=running_job.resume,
                filter_size_kb=int(filter_size_kb) if filter_size_kb is not None else None,
                vlm_config=effective_vlm,
                progress_callback=_on_progress,
                cancel_event=state.cancel_event,
            )

            finished_at = datetime.now(UTC)
            final_stage = (
                "cancelled"
                if run_result.status == BackgroundJobStatus.CANCELLED
                else run_result.progress.stage
            )
            final_job = self._update_job(
                job_id,
                status=run_result.status,
                stage=final_stage,
                progress=run_result.progress,
                manifest_path=run_result.manifest_path,
                result=run_result.result,
                error_message=run_result.error_message,
                clear_error=run_result.error_message is None,
                finished_at=finished_at,
            )
            self._emit_event(final_job)
            self._notify_terminal(final_job)
        except Exception as exc:
            logger.exception("Unhandled error in pdf2md job %s", job_id)
            try:
                failed_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.FAILED,
                    stage="failed",
                    progress=BackgroundJobProgress(stage="failed", message="Worker error"),
                    error_message=str(exc)[:1000],
                    finished_at=datetime.now(UTC),
                )
                self._emit_event(failed_job)
                self._notify_terminal(failed_job)
            except Exception:
                logger.exception("Failed to persist failure state for job %s", job_id)
        finally:
            state.vlm_override = None
            state.done_event.set()
            with self._lock:
                if self._runtime_states.get(job_id) is state:
                    self._runtime_states.pop(job_id, None)

    def _run_download_job(self, job_id: str, state: _JobRuntimeState) -> None:
        try:
            with self._lock:
                if state.cancelled_before_start or state.cancel_event.is_set():
                    return
                state.started = True
                runner = self._download_runners.get(job_id) or self._download_handler

            if runner is None:
                raise RuntimeError("download handler is unavailable")

            job = self.get_job(job_id)
            if job.status != BackgroundJobStatus.QUEUED:
                return

            now = datetime.now(UTC)
            running_job = self._update_job(
                job_id,
                status=BackgroundJobStatus.RUNNING,
                stage="downloading",
                progress=BackgroundJobProgress(
                    stage="downloading",
                    stage_index=1,
                    stage_total=1,
                    message="Downloading literature",
                    percent=10,
                ),
                started_at=now,
            )
            self._emit_event(running_job)

            def _on_progress(progress: BackgroundJobProgress) -> None:
                updated = self._update_job(
                    job_id,
                    stage=progress.stage,
                    progress=progress,
                )
                self._emit_event(updated)

            result = runner(dict(running_job.params), _on_progress, state.cancel_event)

            if state.cancel_event.is_set():
                cancelled_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.CANCELLED,
                    stage="cancelled",
                    progress=BackgroundJobProgress(
                        stage="cancelled",
                        stage_index=1,
                        stage_total=1,
                        message="Cancelled",
                    ),
                    finished_at=datetime.now(UTC),
                )
                self._emit_event(cancelled_job)
                self._notify_terminal(cancelled_job)
                return

            result_dict = dict(result) if isinstance(result, dict) else {"value": result}
            result_source_id = result_dict.get("source_id")
            effective_source_id = (
                str(result_source_id)
                if isinstance(result_source_id, str) and result_source_id.strip()
                else running_job.source_id
            )
            if result_dict.get("status") == "error":
                final_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.FAILED,
                    source_id=effective_source_id,
                    stage="failed",
                    progress=BackgroundJobProgress(
                        stage="failed",
                        stage_index=1,
                        stage_total=1,
                        message=str(result_dict.get("message") or "Download failed"),
                    ),
                    result=result_dict,
                    error_message=str(result_dict.get("message") or "Download failed")[:1000],
                    finished_at=datetime.now(UTC),
                )
            else:
                final_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.SUCCEEDED,
                    source_id=effective_source_id,
                    stage="completed",
                    progress=BackgroundJobProgress(
                        stage="completed",
                        stage_index=1,
                        stage_total=1,
                        message=str(result_dict.get("message") or "Download completed"),
                        percent=100,
                    ),
                    result=result_dict,
                    error_message=None,
                    clear_error=True,
                    finished_at=datetime.now(UTC),
                )
            self._emit_event(final_job)
            self._notify_terminal(final_job)
        except Exception as exc:
            logger.exception("Unhandled error in download job %s", job_id)
            try:
                failed_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.FAILED,
                    stage="failed",
                    progress=BackgroundJobProgress(
                        stage="failed",
                        stage_index=1,
                        stage_total=1,
                        message="Download failed",
                    ),
                    error_message=str(exc)[:1000],
                    finished_at=datetime.now(UTC),
                )
                self._emit_event(failed_job)
                self._notify_terminal(failed_job)
            except Exception:
                logger.exception("Failed to persist failure state for download job %s", job_id)
        finally:
            state.done_event.set()
            with self._lock:
                self._download_runners.pop(job_id, None)
                if self._runtime_states.get(job_id) is state:
                    self._runtime_states.pop(job_id, None)

    def _run_pdf2md_setup_job(self, job_id: str, state: _JobRuntimeState) -> None:
        try:
            with self._lock:
                if state.cancelled_before_start or state.cancel_event.is_set():
                    return
                state.started = True
                runner = self._setup_runners.get(job_id)

            if runner is None:
                raise RuntimeError("pdf2md setup runner is unavailable")

            job = self.get_job(job_id)
            if job.status != BackgroundJobStatus.QUEUED:
                return

            now = datetime.now(UTC)
            running_job = self._update_job(
                job_id,
                status=BackgroundJobStatus.RUNNING,
                stage="check_uv",
                progress=BackgroundJobProgress(
                    stage="check_uv",
                    stage_index=1,
                    stage_total=len(PDF2MD_SETUP_STAGES),
                    message="Starting PDF2MD environment setup",
                    percent=2,
                ),
                started_at=now,
            )
            self._emit_event(running_job)

            def _on_progress(progress: BackgroundJobProgress) -> None:
                updated = self._update_job(
                    job_id,
                    stage=progress.stage,
                    progress=progress,
                )
                self._emit_event(updated)

            result = runner(_on_progress, state.cancel_event)

            if state.cancel_event.is_set():
                cancelled_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.CANCELLED,
                    stage="cancelled",
                    progress=BackgroundJobProgress(
                        stage="cancelled",
                        stage_index=len(PDF2MD_SETUP_STAGES),
                        stage_total=len(PDF2MD_SETUP_STAGES),
                        message="Cancelled",
                    ),
                    finished_at=datetime.now(UTC),
                )
                self._emit_event(cancelled_job)
                self._notify_terminal(cancelled_job)
                return

            result_dict = dict(result) if isinstance(result, dict) else {"status": result}
            final_job = self._update_job(
                job_id,
                status=BackgroundJobStatus.SUCCEEDED,
                stage="verify",
                progress=BackgroundJobProgress(
                    stage="verify",
                    stage_index=len(PDF2MD_SETUP_STAGES),
                    stage_total=len(PDF2MD_SETUP_STAGES),
                    message="PDF2MD environment ready",
                    percent=100,
                ),
                result=result_dict,
                error_message=None,
                clear_error=True,
                finished_at=datetime.now(UTC),
            )
            self._emit_event(final_job)
            self._notify_terminal(final_job)
        except Exception as exc:
            if state.cancel_event.is_set() or "cancelled" in str(exc).lower():
                try:
                    cancelled_job = self._update_job(
                        job_id,
                        status=BackgroundJobStatus.CANCELLED,
                        stage="cancelled",
                        progress=BackgroundJobProgress(
                            stage="cancelled",
                            stage_index=len(PDF2MD_SETUP_STAGES),
                            stage_total=len(PDF2MD_SETUP_STAGES),
                            message="Cancelled",
                        ),
                        finished_at=datetime.now(UTC),
                    )
                    self._emit_event(cancelled_job)
                    self._notify_terminal(cancelled_job)
                except Exception:
                    logger.exception("Failed to persist cancellation for setup job %s", job_id)
                return
            logger.exception("PDF2MD environment setup job %s failed", job_id)
            try:
                failed_job = self._update_job(
                    job_id,
                    status=BackgroundJobStatus.FAILED,
                    stage="failed",
                    progress=BackgroundJobProgress(
                        stage="failed",
                        stage_index=len(PDF2MD_SETUP_STAGES),
                        stage_total=len(PDF2MD_SETUP_STAGES),
                        message="PDF2MD setup failed",
                    ),
                    error_message=str(exc)[:1000],
                    finished_at=datetime.now(UTC),
                )
                self._emit_event(failed_job)
                self._notify_terminal(failed_job)
            except Exception:
                logger.exception("Failed to persist failure state for setup job %s", job_id)
        finally:
            state.done_event.set()
            with self._lock:
                self._setup_runners.pop(job_id, None)
                if self._runtime_states.get(job_id) is state:
                    self._runtime_states.pop(job_id, None)

    def _insert_job(self, job: BackgroundJob) -> None:
        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                """
                INSERT INTO background_jobs (
                    job_id, kind, status, source_id, thread_id, run_id,
                    stage, progress_json, manifest_path, result_json, error_message,
                    resume, params_json, created_at, updated_at, started_at, finished_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    job.job_id,
                    job.kind.value,
                    job.status.value,
                    job.source_id,
                    job.thread_id,
                    job.run_id,
                    job.stage,
                    job.progress.model_dump_json(),
                    job.manifest_path,
                    json.dumps(job.result, ensure_ascii=False),
                    job.error_message,
                    1 if job.resume else 0,
                    json.dumps(job.params, ensure_ascii=False),
                    job.created_at.isoformat(),
                    job.updated_at.isoformat(),
                    job.started_at.isoformat() if job.started_at else None,
                    job.finished_at.isoformat() if job.finished_at else None,
                ),
            )

    def _update_job(
        self,
        job_id: str,
        *,
        status: BackgroundJobStatus | None = None,
        source_id: str | None = None,
        stage: str | None = None,
        progress: BackgroundJobProgress | None = None,
        manifest_path: str | None = None,
        result: dict[str, Any] | None = None,
        error_message: str | None = None,
        clear_error: bool = False,
        resume: bool | None = None,
        started_at: datetime | None = None,
        finished_at: datetime | None = None,
        clear_finished: bool = False,
    ) -> BackgroundJob:
        updates: list[str] = ["updated_at = ?"]
        values: list[Any] = [datetime.now(UTC).isoformat()]

        if status is not None:
            updates.append("status = ?")
            values.append(status.value)
        if source_id is not None:
            updates.append("source_id = ?")
            values.append(source_id)
        if stage is not None:
            updates.append("stage = ?")
            values.append(stage)
        if progress is not None:
            updates.append("progress_json = ?")
            values.append(progress.model_dump_json())
        if manifest_path is not None:
            updates.append("manifest_path = ?")
            values.append(manifest_path)
        if result is not None:
            updates.append("result_json = ?")
            values.append(json.dumps(result, ensure_ascii=False))
        if clear_error:
            updates.append("error_message = NULL")
        elif error_message is not None:
            updates.append("error_message = ?")
            values.append(error_message)
        if resume is not None:
            updates.append("resume = ?")
            values.append(1 if resume else 0)
        if started_at is not None:
            updates.append("started_at = ?")
            values.append(started_at.isoformat())
        if clear_finished:
            updates.append("finished_at = NULL")
        elif finished_at is not None:
            updates.append("finished_at = ?")
            values.append(finished_at.isoformat())

        values.append(job_id)

        with self._connect() as connection:
            connection.execute("BEGIN IMMEDIATE")
            connection.execute(
                f"UPDATE background_jobs SET {', '.join(updates)} WHERE job_id = ?",
                tuple(values),
            )
            row = connection.execute(
                f"SELECT {_SELECT_JOB_COLUMNS} FROM background_jobs WHERE job_id = ?",
                (job_id,),
            ).fetchone()
        if row is None:
            raise JobNotFoundError(f"background job not found: {job_id}")
        return _row_to_job(row)

    def _emit_event(self, job: BackgroundJob) -> None:
        event: dict[str, Any] = {
            "type": "background_job_updated",
            "job_id": job.job_id,
            "kind": job.kind.value,
            "status": job.status.value,
            "source_id": job.source_id,
            "thread_id": job.thread_id,
            "run_id": job.run_id,
            "stage": job.stage,
            "progress": job.progress.model_dump(mode="json"),
            "error_message": job.error_message,
            "job": job.model_dump(mode="json"),
            "timestamp": datetime.now(UTC).isoformat(),
        }
        with self._lock:
            subscribers = list(self._subscribers)
        for callback in subscribers:
            try:
                callback(event)
            except Exception:
                logger.exception("BackgroundJobManager subscriber raised an error")

    def _notify_terminal(self, job: BackgroundJob) -> None:
        if job.status not in TERMINAL_JOB_STATUSES:
            return
        with self._lock:
            callbacks = list(self._terminal_callbacks)
        for callback in callbacks:
            try:
                callback(job)
            except Exception:
                logger.exception("BackgroundJobManager on_terminal callback raised an error")


__all__ = [
    "BackgroundJobManager",
    "DownloadHandler",
    "JobEventCallback",
    "JobNotFoundError",
    "Pdf2MdConfigProvider",
    "Pdf2MdNotConfiguredError",
    "TerminalJobCallback",
    "ensure_background_jobs_schema",
]
