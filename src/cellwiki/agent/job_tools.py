# =============================================================================
# 后台任务与 PDF 转换 Agent 工具 —— convert_source_to_markdown / background_jobs
# =============================================================================
# 为协调器提供受控的 pdf2md 转换提交（支持 wait=True 经 LangGraph interrupt
# 零消耗挂起至 WAITING_JOB，或 wait=False 立即返回 job_id）以及后台任务查询、
# 重试、部分发布与取消操作。
# =============================================================================

"""Coordinator tools for pdf2md conversion submission and background job management."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Literal

from langchain_core.tools import BaseTool, tool
from langgraph.types import interrupt
from pydantic import BaseModel, Field

from cellwiki.services.background_jobs import (
    BackgroundJobManager,
    JobNotFoundError,
    Pdf2MdNotConfiguredError,
    _discover_source_pdf,
)
from cellwiki.services.pdf2md_env import resolve_pdf2md_paths
from cellwiki.services.pdf2md_worker import validate_source_id
from cellwiki.services.run_scope import consume_resuming_job_id, current_run_scope
from cellwiki.services.settings_store import SettingsStore


def _tool_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, default=str)


def check_pdf2md_availability(
    job_manager: BackgroundJobManager | None,
    settings_store: SettingsStore | None,
) -> dict[str, Any] | None:
    """Return a structured fallback payload if pdf2md cannot run, or None when ready."""
    if job_manager is None:
        return {
            "status": "converter_unavailable",
            "configured": False,
            "message": "Background job manager is not available in this context.",
            "fallback": "Use read_file on existing extracted text if available.",
        }

    if settings_store is not None:
        pdf2md_cfg = settings_store.resolve_effective().effective.converters.pdf2md
        if not pdf2md_cfg.enabled:
            return {
                "status": "converter_disabled",
                "configured": False,
                "message": (
                    "External pdf2md converter is disabled in settings "
                    "(converters.pdf2md.enabled=false). Enable and configure it in Settings, "
                    "or use existing plain-text extraction."
                ),
                "fallback": (
                    "Read existing *.extracted.txt with read_file if present, "
                    "or ask the user to enable converters.pdf2md in Settings."
                ),
            }
        resolved = resolve_pdf2md_paths(
            pdf2md_cfg, config_dir=settings_store.config_dir
        )
        has_paths = bool(resolved.python_path and resolved.pipeline_path)
        if not has_paths and not job_manager._has_pdf2md_runtime():
            return {
                "status": "converter_unconfigured",
                "configured": False,
                "message": (
                    "pdf2md converter is enabled, but neither the managed pdf2md environment "
                    "nor a custom pythonPath is installed/configured."
                ),
                "fallback": (
                    "Install the managed pdf2md environment in Settings (or run "
                    "`cellwiki converter install`), configure a custom pythonPath, "
                    "or fall back to plain-text extraction."
                ),
            }
    elif not job_manager._has_pdf2md_runtime():
        return {
            "status": "converter_unconfigured",
            "configured": False,
            "message": "External pdf2md converter is not configured.",
            "fallback": (
                "Configure converters.pdf2md in Settings or use existing plain-text extraction."
            ),
        }
    return None


class _ConvertSourceArgs(BaseModel):
    """Parameters for convert_source_to_markdown."""

    source_id: str = Field(
        min_length=1,
        max_length=128,
        description="Registered raw source directory name under raw/<source_id>/.",
    )
    wait: bool = Field(
        default=True,
        description=(
            "When true, suspend the run in WAITING_JOB until conversion completes "
            "(zero wall-clock or model budget consumed while waiting). "
            "When false, return the job_id immediately."
        ),
    )
    resume: bool = Field(
        default=False,
        description="Resume an interrupted pdf2md conversion from its existing run_manifest.json.",
    )


class _BackgroundJobsArgs(BaseModel):
    """Parameters for background_jobs."""

    action: Literal["list", "status", "retry", "publish_partial", "cancel"] = Field(
        description="Action to perform on background jobs.",
    )
    job_id: str | None = Field(
        default=None,
        description="Target job_id (required for status, retry, publish_partial, cancel).",
    )


def build_job_tools(
    project_root: Path,
    job_manager: BackgroundJobManager | None = None,
    settings_store: SettingsStore | None = None,
) -> list[BaseTool]:
    """Provide pdf2md conversion and background job inspection/control tools."""

    root = Path(project_root).resolve()

    @tool("convert_source_to_markdown", args_schema=_ConvertSourceArgs)
    def convert_source_to_markdown(
        source_id: str,
        wait: bool = True,
        resume: bool = False,
    ) -> str:
        """Convert a PDF inside raw/<source_id>/ into structured Markdown via external pdf2md.

        When wait=True, suspends the run checkpoint until the background job finishes
        (or the user detaches the wait), then returns the completion JSON payload.
        When wait=False, submits the background job and immediately returns {job_id, status}.
        """
        try:
            safe_id = validate_source_id(source_id)
        except ValueError as error:
            return _tool_json({"error": str(error), "source_id": source_id})

        if wait:
            resuming_job_id = consume_resuming_job_id()
            if resuming_job_id is not None:
                resumed = interrupt(
                    {
                        "kind": "waiting_job",
                        "job_id": resuming_job_id,
                        "source_id": safe_id,
                        "stage": "resumed",
                    }
                )
                return resumed if isinstance(resumed, str) else _tool_json(resumed)

        try:
            _discover_source_pdf(root, safe_id)
        except FileNotFoundError as error:
            return _tool_json(
                {
                    "error": str(error),
                    "source_id": safe_id,
                }
            )

        unavailable = check_pdf2md_availability(job_manager, settings_store)
        if unavailable is not None:
            return _tool_json({"source_id": safe_id, **unavailable})

        assert job_manager is not None
        scope = current_run_scope()
        try:
            job = job_manager.submit_pdf2md(
                safe_id,
                thread_id=scope.thread_id if scope else None,
                run_id=scope.run_id if scope else None,
                resume=bool(resume),
            )
        except (Pdf2MdNotConfiguredError, FileNotFoundError, ValueError, RuntimeError) as error:
            return _tool_json({"error": str(error), "source_id": safe_id})

        if not wait:
            return _tool_json(
                {
                    "job_id": job.job_id,
                    "status": job.status.value,
                    "kind": job.kind.value,
                    "source_id": job.source_id,
                    "stage": job.stage,
                }
            )

        resumed = interrupt(
            {
                "kind": "waiting_job",
                "job_id": job.job_id,
                "source_id": safe_id,
                "stage": job.stage,
            }
        )
        return resumed if isinstance(resumed, str) else _tool_json(resumed)

    @tool("background_jobs", args_schema=_BackgroundJobsArgs)
    def background_jobs(
        action: Literal["list", "status", "retry", "publish_partial", "cancel"],
        job_id: str | None = None,
    ) -> str:
        """Inspect or manage persistent background jobs (list, status, retry, publish_partial, cancel)."""
        if job_manager is None:
            return _tool_json({"error": "background job manager is not available"})

        if action == "list":
            jobs = job_manager.list_jobs(limit=50)
            return _tool_json(
                {
                    "jobs": [job.model_dump(mode="json") for job in jobs],
                    "count": len(jobs),
                }
            )

        cleaned_id = (job_id or "").strip()
        if not cleaned_id:
            return _tool_json({"error": f"job_id is required for action '{action}'"})

        try:
            if action == "status":
                job = job_manager.get_job(cleaned_id)
            elif action == "retry":
                job = job_manager.retry_job(cleaned_id)
            elif action == "publish_partial":
                job = job_manager.publish_partial(cleaned_id)
            elif action == "cancel":
                job = job_manager.cancel_job(cleaned_id)
            else:
                return _tool_json({"error": f"unsupported action: {action}"})
        except (
            JobNotFoundError,
            Pdf2MdNotConfiguredError,
            FileNotFoundError,
            ValueError,
            RuntimeError,
        ) as error:
            return _tool_json({"error": str(error), "job_id": cleaned_id})

        return _tool_json(job.model_dump(mode="json"))

    return [convert_source_to_markdown, background_jobs]


__all__ = ["build_job_tools", "check_pdf2md_availability"]
