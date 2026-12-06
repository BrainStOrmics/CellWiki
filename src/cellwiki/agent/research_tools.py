# =============================================================================
# 外部生物医学文献检索与获取 Agent 工具 —— search_literature / acquire_literature
# =============================================================================
# 仅在 enable_external_research=True 时注册进协调器工具面。
# search_literature 聚合免费 OA 生物医学数据库；acquire_literature 仅安全下载
# 开放获取 PDF 到 raw/<source_id>/，遇到付费墙优雅降级并引导用户手动上传。
# =============================================================================

"""Conditional coordinator tools for external biomedical literature search and OA acquisition."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from langchain_core.tools import BaseTool, tool
from langgraph.types import interrupt
from pydantic import BaseModel, Field

from cellwiki.agent.job_tools import check_pdf2md_availability
from cellwiki.services.background_jobs import (
    BackgroundJobManager,
    Pdf2MdNotConfiguredError,
)
from cellwiki.services.literature_acquire import LiteratureAcquireService
from cellwiki.services.literature_search import LiteratureSearchService
from cellwiki.services.run_scope import consume_resuming_job_id, current_run_scope
from cellwiki.services.settings_store import SettingsStore


def _tool_json(payload: Any) -> str:
    return json.dumps(payload, ensure_ascii=False, default=str)


def _build_live_search_service(
    settings_store: SettingsStore | None,
) -> LiteratureSearchService:
    if settings_store is None:
        return LiteratureSearchService()
    research_cfg = settings_store.resolve_effective().effective.research
    return LiteratureSearchService(
        unpaywall_email=research_cfg.unpaywall_email or None,
        semantic_scholar_api_key_env=(
            research_cfg.semantic_scholar_api_key_env or "SEMANTIC_SCHOLAR_API_KEY"
        ),
        default_max_results=research_cfg.default_max_results,
    )


class _SearchLiteratureArgs(BaseModel):
    """Parameters for search_literature."""

    query: str = Field(
        min_length=1,
        max_length=500,
        description="Biomedical literature search query (keywords, author, title, or DOI).",
    )
    max_results: int = Field(
        default=10,
        ge=1,
        le=50,
        description="Maximum number of deduplicated candidates to return.",
    )
    year_from: int | None = Field(
        default=None,
        ge=1800,
        le=2100,
        description="Optional earliest publication year filter (inclusive).",
    )
    open_access_only: bool = Field(
        default=False,
        description="When true, return only candidates with open-access availability.",
    )


class _AcquireLiteratureArgs(BaseModel):
    """Parameters for acquire_literature."""

    identifier: str = Field(
        min_length=1,
        max_length=2000,
        description="DOI, PMID, PMCID, or direct HTTPS open-access PDF URL.",
    )
    source_id: str | None = Field(
        default=None,
        max_length=128,
        description="Optional readable ASCII slug for raw/<source_id>/.",
    )
    convert: bool = Field(
        default=True,
        description="When true and pdf2md is configured, submit a pdf2md background conversion job.",
    )
    wait: bool = Field(
        default=False,
        description=(
            "When true (and convert=True), suspend the run in WAITING_JOB until conversion completes."
        ),
    )


def build_research_tools(
    project_root: Path,
    job_manager: BackgroundJobManager | None = None,
    settings_store: SettingsStore | None = None,
    *,
    search_service: LiteratureSearchService | None = None,
    acquire_service: LiteratureAcquireService | None = None,
) -> list[BaseTool]:
    """Provide external biomedical literature search and OA PDF acquisition tools."""

    root = Path(project_root).resolve()

    def _resolve_search_service() -> LiteratureSearchService:
        if search_service is not None:
            return search_service
        return _build_live_search_service(settings_store)

    def _resolve_acquire_service() -> LiteratureAcquireService:
        if acquire_service is not None:
            return acquire_service
        return LiteratureAcquireService(search_service=_resolve_search_service())

    @tool("search_literature", args_schema=_SearchLiteratureArgs)
    def search_literature(
        query: str,
        max_results: int = 10,
        year_from: int | None = None,
        open_access_only: bool = False,
    ) -> str:
        """Search open-access biomedical literature across Europe PMC, bioRxiv/medRxiv, Crossref, and optional providers.

        Always confirm with the user via ask_user_question before batch downloading search results.
        """
        try:
            service = _resolve_search_service()
            result = service.search(
                query,
                max_results=max_results,
                year_from=year_from,
                open_access_only=open_access_only,
            )
            return _tool_json(result.to_payload())
        except Exception as error:  # noqa: BLE001
            return _tool_json({"error": str(error), "query": query})

    @tool("acquire_literature", args_schema=_AcquireLiteratureArgs)
    def acquire_literature(
        identifier: str,
        source_id: str | None = None,
        convert: bool = True,
        wait: bool = False,
    ) -> str:
        """Download an open-access biomedical PDF by DOI/PMID/PMCID/HTTPS URL into raw/<source_id>/.

        Never bypasses paywalls; returns paywall_or_unavailable metadata when no OA PDF is available.
        When convert=True and pdf2md is configured, submits a background pdf2md job (suspending
        via WAITING_JOB if wait=True).
        """
        if convert and wait:
            resuming_job_id = consume_resuming_job_id()
            if resuming_job_id is not None:
                resumed = interrupt(
                    {
                        "kind": "waiting_job",
                        "job_id": resuming_job_id,
                        "source_id": source_id or "",
                        "stage": "resumed",
                    }
                )
                return resumed if isinstance(resumed, str) else _tool_json(resumed)

        try:
            svc = _resolve_acquire_service()
            acquired = svc.acquire(root, identifier=identifier, source_id=source_id)
        except Exception as error:  # noqa: BLE001
            return _tool_json(
                {
                    "status": "error",
                    "identifier": identifier,
                    "message": str(error),
                }
            )

        payload = acquired.to_payload()
        if acquired.status != "downloaded" or not acquired.source_id or not convert:
            return _tool_json(payload)

        unavailable = check_pdf2md_availability(job_manager, settings_store)
        if unavailable is not None:
            payload["conversion"] = unavailable
            return _tool_json(payload)

        assert job_manager is not None
        scope = current_run_scope()
        try:
            job = job_manager.submit_pdf2md(
                acquired.source_id,
                thread_id=scope.thread_id if scope else None,
                run_id=scope.run_id if scope else None,
                resume=False,
            )
        except (Pdf2MdNotConfiguredError, FileNotFoundError, ValueError, RuntimeError) as error:
            payload["conversion"] = {
                "status": "error",
                "message": str(error),
            }
            return _tool_json(payload)

        if wait:
            resumed = interrupt(
                {
                    "kind": "waiting_job",
                    "job_id": job.job_id,
                    "source_id": acquired.source_id,
                    "stage": job.stage,
                }
            )
            return resumed if isinstance(resumed, str) else _tool_json(resumed)

        payload["job_id"] = job.job_id
        payload["conversion"] = {
            "job_id": job.job_id,
            "status": job.status.value,
            "stage": job.stage,
        }
        return _tool_json(payload)

    return [search_literature, acquire_literature]


__all__ = ["build_research_tools"]
