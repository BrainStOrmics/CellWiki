# =============================================================================
# 后台任务领域合约 —— 持久化后台任务与进度模型
# =============================================================================
# 定义 BackgroundJobKind、BackgroundJobStatus、BackgroundJobProgress 与
# BackgroundJob 等不可变契约，供后台任务调度器、外部 pdf2md Worker、
# Agent 工具与 API/UI 共享。
# =============================================================================

"""Durable contracts for asynchronous background jobs and conversion progress."""

from __future__ import annotations

import uuid
from datetime import UTC, datetime
from enum import Enum
from typing import Any

from pydantic import Field

from cellwiki.domain.contracts import ContractModel


class BackgroundJobKind(str, Enum):
    """Supported background job types."""

    PDF2MD = "pdf2md"
    PDF2MD_SETUP = "pdf2md_setup"
    LITERATURE_DOWNLOAD = "literature_download"


class BackgroundJobStatus(str, Enum):
    """Lifecycle states of a persisted background job."""

    QUEUED = "queued"
    RUNNING = "running"
    PARTIAL_FAILED = "partial_failed"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"


TERMINAL_JOB_STATUSES: frozenset[BackgroundJobStatus] = frozenset(
    {
        BackgroundJobStatus.SUCCEEDED,
        BackgroundJobStatus.PARTIAL_FAILED,
        BackgroundJobStatus.FAILED,
        BackgroundJobStatus.CANCELLED,
    }
)

ACTIVE_JOB_STATUSES: frozenset[BackgroundJobStatus] = frozenset(
    {
        BackgroundJobStatus.QUEUED,
        BackgroundJobStatus.RUNNING,
    }
)

PDF2MD_STAGES: tuple[str, ...] = (
    "parse",
    "filter",
    "panels",
    "descriptions",
    "tables",
    "prepare",
    "extract",
    "assemble",
)

PDF2MD_SETUP_STAGES: tuple[str, ...] = (
    "check_uv",
    "create_venv",
    "install_deps",
    "download_models",
    "verify",
)


def new_job_id() -> str:
    """Generate a sortable, unique background job identifier."""
    ts = int(datetime.now(UTC).timestamp())
    return f"job_{ts}_{uuid.uuid4().hex[:8]}"


class BackgroundJobProgress(ContractModel):
    """Structured progress snapshot for a running or completed background job."""

    stage: str = "queued"
    stage_index: int = Field(default=0, ge=0)
    stage_total: int = Field(default=len(PDF2MD_STAGES), ge=0)
    panels_done: int = Field(default=0, ge=0)
    panels_total: int = Field(default=0, ge=0)
    failed_panels: list[str] = Field(default_factory=list)
    message: str = ""
    percent: int = Field(default=0, ge=0, le=100)


class BackgroundJob(ContractModel):
    """Persisted record representing one background job."""

    job_id: str = Field(default_factory=new_job_id)
    kind: BackgroundJobKind
    status: BackgroundJobStatus = BackgroundJobStatus.QUEUED
    source_id: str | None = None
    thread_id: str | None = None
    run_id: str | None = None
    stage: str = "queued"
    progress: BackgroundJobProgress = Field(default_factory=BackgroundJobProgress)
    manifest_path: str | None = None
    result: dict[str, Any] = Field(default_factory=dict)
    error_message: str | None = None
    resume: bool = False
    params: dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    started_at: datetime | None = None
    finished_at: datetime | None = None


__all__ = [
    "ACTIVE_JOB_STATUSES",
    "BackgroundJob",
    "BackgroundJobKind",
    "BackgroundJobProgress",
    "BackgroundJobStatus",
    "PDF2MD_SETUP_STAGES",
    "PDF2MD_STAGES",
    "TERMINAL_JOB_STATUSES",
    "new_job_id",
]
