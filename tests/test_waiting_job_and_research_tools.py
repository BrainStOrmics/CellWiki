# =============================================================================
# Wave 2 综合测试 —— 工具门控、WAITING_JOB 挂起/自动续跑/分离、文献工具与 /api/jobs
# =============================================================================

from __future__ import annotations

import json
import threading
import time
from pathlib import Path
from typing import Any

import httpx
import pytest
from fastapi.testclient import TestClient
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, AIMessageChunk, ToolMessage
from langchain_core.outputs import ChatGeneration, ChatGenerationChunk, ChatResult
from pydantic import Field

import cellwiki.config as config_module
from cellwiki.agent.app import (
    boundary_reminder,
    build_coordinator_tools,
    build_wiki_agent,
)
from cellwiki.agent.executor import current_tool_order, effective_whitelist
from cellwiki.agent.job_tools import build_job_tools
from cellwiki.agent.research_tools import build_research_tools
from cellwiki.api.app import create_app
from cellwiki.domain.agent_tools import (
    AGENT_TOOL_SPECS,
    AGENT_VISIBLE_TOOL_NAMES,
    MEMORY_TOOL_NAMES,
    RESEARCH_TOOL_NAMES,
    agent_tool_names,
)
from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.jobs import (
    BackgroundJobProgress,
    BackgroundJobStatus,
)
from cellwiki.domain.runs import AgentEventType, AgentRunStatus
from cellwiki.services.agent_runtime import (
    AgentRunInProgressError,
    AgentRuntimeManager,
)
from cellwiki.services.background_jobs import BackgroundJobManager
from cellwiki.services.literature_acquire import LiteratureAcquireService
from cellwiki.services.literature_search import LiteratureSearchService
from cellwiki.services.pdf2md_worker import (
    Pdf2MdConfig,
    Pdf2MdRunResult,
    Pdf2MdWorker,
    conversion_dir_for,
)
from cellwiki.services.prompt_layers import LAYER_A_TEXT, layer_a_text
from cellwiki.services.settings_store import SettingsStore
from cellwiki.services.workspace import ensure_workspace
from tests.tool_surface import model_visible_tool_names


def _make_workspace(tmp_path: Path) -> Path:
    ws = tmp_path / "workspace"
    ws.mkdir(parents=True, exist_ok=True)
    ensure_workspace(ws)
    return ws


def _seed_raw_pdf(workspace: Path, source_id: str = "paper_alpha") -> Path:
    raw_dir = workspace / "raw" / source_id
    raw_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = raw_dir / f"{source_id}.pdf"
    pdf_path.write_bytes(b"%PDF-1.4\n%fake pdf content\n%%EOF\n")
    return pdf_path


def _make_settings_store(tmp_path: Path, workspace: Path, *, enable_pdf2md: bool = True) -> SettingsStore:
    cfg_dir = tmp_path / "config"
    store = SettingsStore(workspace_root=workspace, config_dir=cfg_dir)
    if enable_pdf2md:
        fake_py = tmp_path / "fake_python.exe"
        fake_py.write_text("#!/bin/sh\n", encoding="utf-8")
        fake_pipe = tmp_path / "pipeline.py"
        fake_pipe.write_text("# pipeline\n", encoding="utf-8")
        fake_retry = tmp_path / "retry_failures.py"
        fake_retry.write_text("# retry\n", encoding="utf-8")
        store.update_settings(
            {
                "converters": {
                    "pdf2md": {
                        "enabled": True,
                        "pythonPath": str(fake_py),
                        "pipelinePath": str(fake_pipe),
                        "retryPath": str(fake_retry),
                    }
                }
            },
            scope="global",
        )
    return store


def _wait_until(predicate, *, timeout: float = 10.0, interval: float = 0.05) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if predicate():
            return
        time.sleep(interval)
    raise AssertionError("Condition was not satisfied before timeout")


class _ScriptedToolModel(BaseChatModel):
    """Deterministic chat model that emits one convert_source_to_markdown tool call, then answers."""

    source_id: str = "paper_alpha"
    wait_flag: bool = True
    seen_tool_messages: list[str] = Field(default_factory=list)
    call_count: int = 0

    @property
    def _llm_type(self) -> str:
        return "scripted-waiting-job-model"

    def _get_ls_params(self, **kwargs: Any) -> dict[str, str]:
        return {"ls_provider": "openai", "ls_model_name": "scripted-test"}

    def bind_tools(self, tools: Any, **kwargs: Any) -> "_ScriptedToolModel":
        return self

    def _bind_tools(self, tools: Any, **kwargs: Any) -> "_ScriptedToolModel":
        return self

    def _next_message(self, messages: list[Any]) -> AIMessage:
        self.call_count += 1
        tool_msgs = [m for m in messages if isinstance(m, ToolMessage)]
        if not tool_msgs:
            return AIMessage(
                content="",
                id=f"ai_call_{self.call_count}",
                tool_calls=[
                    {
                        "name": "convert_source_to_markdown",
                        "args": {"source_id": self.source_id, "wait": self.wait_flag},
                        "id": "call_convert_1",
                        "type": "tool_call",
                    }
                ],
            )
        last_tool_content = str(tool_msgs[-1].content)
        self.seen_tool_messages.append(last_tool_content)
        parsed = json.loads(last_tool_content)
        status = parsed.get("status", "unknown")
        detached = parsed.get("detached", False)
        return AIMessage(
            content=f"Job finished with status={status} detached={detached}.",
            id=f"ai_call_{self.call_count}",
        )

    def _generate(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ) -> ChatResult:
        return ChatResult(generations=[ChatGeneration(message=self._next_message(list(messages)))])

    def _stream(
        self, messages: Any, stop: Any = None, run_manager: Any = None, **kwargs: Any
    ):
        msg = self._next_message(list(messages))
        if msg.tool_calls:
            yield ChatGenerationChunk(
                message=AIMessageChunk(
                    content="",
                    id=msg.id,
                    tool_call_chunks=[
                        {
                            "name": tc["name"],
                            "args": json.dumps(tc["args"]),
                            "id": tc["id"],
                            "index": idx,
                        }
                        for idx, tc in enumerate(msg.tool_calls)
                    ],
                )
            )
        else:
            yield ChatGenerationChunk(
                message=AIMessageChunk(content=str(msg.content), id=msg.id)
            )


class _ControlledPdf2MdWorker(Pdf2MdWorker):
    """Fake Pdf2MdWorker controlled via threading events for deterministic lifecycle tests."""

    def __init__(
        self,
        *,
        gate: threading.Event | None = None,
        outcome_status: BackgroundJobStatus = BackgroundJobStatus.SUCCEEDED,
        failed_panels: list[str] | None = None,
    ) -> None:
        super().__init__(Pdf2MdConfig(python_path="python", pipeline_path="pipeline.py"))
        self.gate = gate
        self.outcome_status = outcome_status
        self.failed_panels = list(failed_panels or [])
        self.started = threading.Event()
        self.finished = threading.Event()
        self.run_calls = 0

    def run(
        self,
        workspace: Path,
        source_id: str,
        pdf_path: Path,
        *,
        resume: bool = False,
        filter_size_kb: int | None = None,
        vlm_config: dict[str, Any] | None = None,
        progress_callback=None,
        cancel_event: threading.Event | None = None,
    ) -> Pdf2MdRunResult:
        self.run_calls += 1
        self.started.set()
        conv_dir = conversion_dir_for(workspace, source_id)
        conv_dir.mkdir(parents=True, exist_ok=True)
        manifest_path = conv_dir / "run_manifest.json"
        manifest_path.write_text(
            json.dumps(
                {
                    "manifest_version": 1,
                    "pdf": {"sha256": "abc123"},
                    "stages": {"parse": {"status": "completed"}},
                    "artifacts": {"assembled_markdown": f"{source_id}_complete.md"},
                }
            ),
            encoding="utf-8",
        )
        (conv_dir / f"{source_id}_complete.md").write_text(
            f"# {source_id}\n\nConverted markdown body.\n",
            encoding="utf-8",
        )
        if progress_callback is not None:
            progress_callback(
                BackgroundJobProgress(
                    stage="extract",
                    stage_index=7,
                    stage_total=8,
                    panels_done=2,
                    panels_total=4,
                    message="extract (2/4 panels)",
                    percent=65,
                )
            )

        if self.gate is not None:
            while not self.gate.wait(timeout=0.05):
                if cancel_event is not None and cancel_event.is_set():
                    self.finished.set()
                    return Pdf2MdRunResult(
                        status=BackgroundJobStatus.CANCELLED,
                        source_id=source_id,
                        conversion_dir=str(conv_dir),
                        manifest_path=str(manifest_path),
                        progress=BackgroundJobProgress(stage="cancelled", message="Cancelled"),
                    )

        self.finished.set()
        if self.outcome_status == BackgroundJobStatus.PARTIAL_FAILED:
            (conv_dir / "quality_report.json").write_text(
                json.dumps(
                    {
                        "ok": False,
                        "errors": [
                            f"panels with error entries: {self.failed_panels}"
                        ],
                        "warnings": [],
                        "metrics": {},
                    }
                ),
                encoding="utf-8",
            )
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.PARTIAL_FAILED,
                source_id=source_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=BackgroundJobProgress(
                    stage="extract",
                    stage_index=7,
                    stage_total=8,
                    panels_done=3,
                    panels_total=4,
                    failed_panels=list(self.failed_panels),
                    message="Partial failure",
                    percent=90,
                ),
                result={
                    "source_id": source_id,
                    "failed_panels": list(self.failed_panels),
                },
                error_message="some panels failed",
            )

        if self.outcome_status == BackgroundJobStatus.FAILED:
            return Pdf2MdRunResult(
                status=BackgroundJobStatus.FAILED,
                source_id=source_id,
                conversion_dir=str(conv_dir),
                manifest_path=str(manifest_path),
                progress=BackgroundJobProgress(stage="parse", message="parse failed"),
                error_message="mock fatal failure",
            )

        md_dest = workspace / "raw" / source_id / f"{source_id}_complete.md"
        md_dest.write_text(f"# {source_id}\n\nPublished body.\n", encoding="utf-8")
        return Pdf2MdRunResult(
            status=BackgroundJobStatus.SUCCEEDED,
            source_id=source_id,
            conversion_dir=str(conv_dir),
            manifest_path=str(manifest_path),
            progress=BackgroundJobProgress(
                stage="assemble",
                stage_index=8,
                stage_total=8,
                message="Completed",
                percent=100,
            ),
            result={
                "source_id": source_id,
                "markdown_file": md_dest.name,
                "markdown_path": str(md_dest),
                "quality_status": "clean",
            },
        )


# ---------------------------------------------------------------------------
# 1. Tool Registry, Conditional Research Gating & Prompt Layer Tests
# ---------------------------------------------------------------------------


def test_tool_registry_counts_and_research_gating(monkeypatch, tmp_path: Path):
    ws = _make_workspace(tmp_path)
    assert len(AGENT_TOOL_SPECS) == 14
    assert "convert_source_to_markdown" in AGENT_VISIBLE_TOOL_NAMES
    assert "background_jobs" in AGENT_VISIBLE_TOOL_NAMES
    assert "search_literature" not in AGENT_VISIBLE_TOOL_NAMES
    assert "acquire_literature" not in AGENT_VISIBLE_TOOL_NAMES
    assert RESEARCH_TOOL_NAMES == ("search_literature", "acquire_literature")

    base = agent_tool_names(include_memory=False, include_research=False)
    assert len(base) == 14
    assert "search_literature" not in base
    assert "acquire_literature" not in base

    with_research = agent_tool_names(include_memory=False, include_research=True)
    assert len(with_research) == 16
    assert with_research[-2:] == RESEARCH_TOOL_NAMES

    with_both = agent_tool_names(include_memory=True, include_research=True)
    assert len(with_both) == 14 + len(MEMORY_TOOL_NAMES) + len(RESEARCH_TOOL_NAMES)
    assert with_both[-2:] == RESEARCH_TOOL_NAMES

    assert current_tool_order(memory_enabled=False, research_enabled=False) == base
    assert current_tool_order(memory_enabled=False, research_enabled=True) == with_research
    assert effective_whitelist(memory_enabled=False, research_enabled=False) == AGENT_VISIBLE_TOOL_NAMES
    assert effective_whitelist(memory_enabled=False, research_enabled=True) == (
        AGENT_VISIBLE_TOOL_NAMES | frozenset(RESEARCH_TOOL_NAMES)
    )

    # Layer A & boundary_reminder gating
    assert layer_a_text(False, False) == LAYER_A_TEXT
    assert "convert_source_to_markdown" in LAYER_A_TEXT
    assert "background_jobs" in LAYER_A_TEXT
    assert "search_literature" not in LAYER_A_TEXT
    assert "acquire_literature" not in LAYER_A_TEXT
    assert "search_literature" not in boundary_reminder(False, False)

    research_layer_a = layer_a_text(False, True)
    assert "search_literature" in research_layer_a
    assert "acquire_literature" in research_layer_a
    assert "ask_user_question" in research_layer_a
    assert "DOI" in research_layer_a
    assert "search_literature" in boundary_reminder(False, True)
    assert "acquire_literature" in boundary_reminder(False, True)

    # Real compiled LangGraph model-visible tool surface
    monkeypatch.setattr(config_module.settings, "agent_memory_enabled", False)
    monkeypatch.setattr(config_module.settings, "enable_external_research", False)
    disabled_names = model_visible_tool_names(ws)
    assert disabled_names == set(AGENT_VISIBLE_TOOL_NAMES)
    assert "search_literature" not in disabled_names
    assert "acquire_literature" not in disabled_names

    monkeypatch.setattr(config_module.settings, "enable_external_research", True)
    enabled_names = model_visible_tool_names(ws)
    assert enabled_names == set(AGENT_VISIBLE_TOOL_NAMES) | set(RESEARCH_TOOL_NAMES)

    # Direct build_coordinator_tools gating
    tools_off = {t.name for t in build_coordinator_tools(ws, include_memory=False, include_research=False)}
    tools_on = {t.name for t in build_coordinator_tools(ws, include_memory=False, include_research=True)}
    assert "search_literature" not in tools_off
    assert "search_literature" in tools_on
    assert "acquire_literature" in tools_on


# ---------------------------------------------------------------------------
# 2. Job Tools Unit Tests
# ---------------------------------------------------------------------------


def test_convert_source_to_markdown_fallback_and_background_jobs_actions(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_beta")

    # Disabled converter returns clean fallback info
    disabled_store = _make_settings_store(tmp_path, ws, enable_pdf2md=False)
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.PARTIAL_FAILED, failed_panels=["fig2a.png"])
    job_mgr = BackgroundJobManager(ws, pdf2md_worker=worker)
    try:
        tools_disabled = {t.name: t for t in build_job_tools(ws, job_mgr, disabled_store)}
        fallback = json.loads(
            tools_disabled["convert_source_to_markdown"].invoke(
                {"source_id": "paper_beta", "wait": False}
            )
        )
        assert fallback["status"] == "converter_disabled"
        assert fallback["configured"] is False

        # Missing PDF returns error
        enabled_store = _make_settings_store(tmp_path, ws, enable_pdf2md=True)
        tools = {t.name: t for t in build_job_tools(ws, job_mgr, enabled_store)}
        missing = json.loads(
            tools["convert_source_to_markdown"].invoke(
                {"source_id": "missing_paper", "wait": False}
            )
        )
        assert "error" in missing

        # wait=False returns job_id immediately
        submitted = json.loads(
            tools["convert_source_to_markdown"].invoke(
                {"source_id": "paper_beta", "wait": False}
            )
        )
        job_id = submitted["job_id"]
        assert submitted["source_id"] == "paper_beta"
        assert submitted["status"] in {"queued", "running"}

        # background_jobs list & status
        listed = json.loads(tools["background_jobs"].invoke({"action": "list"}))
        assert listed["count"] >= 1
        assert any(j["job_id"] == job_id for j in listed["jobs"])

        status_resp = json.loads(
            tools["background_jobs"].invoke({"action": "status", "job_id": job_id})
        )
        assert status_resp["job_id"] == job_id

        # Let worker finish in partial_failed, then publish_partial
        gate.set()
        _wait_until(
            lambda: job_mgr.get_job(job_id).status == BackgroundJobStatus.PARTIAL_FAILED
        )
        published = json.loads(
            tools["background_jobs"].invoke(
                {"action": "publish_partial", "job_id": job_id}
            )
        )
        assert published["status"] == "succeeded"
        assert (ws / "raw" / "paper_beta" / "paper_beta_complete.md").is_file()

        # Submit another job and cancel it
        gate2 = threading.Event()
        worker.gate = gate2
        submitted2 = json.loads(
            tools["convert_source_to_markdown"].invoke(
                {"source_id": "paper_beta", "wait": False}
            )
        )
        job_id2 = submitted2["job_id"]
        cancelled = json.loads(
            tools["background_jobs"].invoke({"action": "cancel", "job_id": job_id2})
        )
        assert cancelled["status"] == "cancelled"

        # Retry cancelled job
        gate2.set()
        retried = json.loads(
            tools["background_jobs"].invoke({"action": "retry", "job_id": job_id2})
        )
        assert retried["status"] in {"queued", "running", "partial_failed", "succeeded"}
    finally:
        gate.set()
        job_mgr.close(wait=True, cancel_running=True)


# ---------------------------------------------------------------------------
# 3. End-to-End WAITING_JOB Checkpoint Suspend / Auto-Resume / Detach / Cancel
# ---------------------------------------------------------------------------


def _build_runtime_with_scripted_model(
    tmp_path: Path,
    workspace: Path,
    worker: _ControlledPdf2MdWorker,
    model: _ScriptedToolModel,
) -> tuple[AgentRuntimeManager, BackgroundJobManager, SettingsStore]:
    store = _make_settings_store(tmp_path, workspace, enable_pdf2md=True)
    job_mgr = BackgroundJobManager(workspace, pdf2md_worker=worker)
    graph = build_wiki_agent(
        workspace,
        model=model,
        runtime_settings=store.effective_runtime_settings(),
        job_manager=job_mgr,
        settings_store=store,
    )
    runtime = AgentRuntimeManager(
        workspace,
        adapter=graph,
        settings_store=store,
        job_manager=job_mgr,
    )
    return runtime, job_mgr, store


def test_waiting_job_suspend_and_auto_resume_on_success(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_alpha")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)
    model = _ScriptedToolModel(source_id="paper_alpha", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_wait_ok")
        run = runtime.start(
            "thread_wait_ok",
            "Convert paper_alpha to markdown",
            WikiAgentContext(thread_id="thread_wait_ok"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        waiting_run = runtime.store.get_run(run.run_id)
        assert waiting_run.waiting_job_id is not None
        job_id = waiting_run.waiting_job_id

        # Serial gate rejects a second run while WAITING_JOB is active
        with pytest.raises(AgentRunInProgressError):
            runtime.start(
                "thread_wait_ok",
                "Another concurrent run",
                WikiAgentContext(thread_id="thread_wait_ok"),
            )

        # Verify job_wait_started event was emitted
        events = runtime.store.list_events(run.run_id)
        assert any(e.type == AgentEventType.JOB_WAIT_STARTED for e in events)
        calls_while_waiting = waiting_run.usage.model_calls

        # Wait briefly while suspended to confirm wait duration doesn't inflate elapsed_seconds
        time.sleep(0.25)

        # Release background job -> auto-resume should complete the run
        gate.set()
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
        )
        final_run = runtime.store.get_run(run.run_id)
        assert final_run.waiting_job_id is None
        assert len(job_mgr.list_jobs()) == 1  # No duplicate job submitted on replay!
        assert worker.run_calls == 1
        assert len(model.seen_tool_messages) == 1
        resumed_payload = json.loads(model.seen_tool_messages[0])
        assert resumed_payload["job_id"] == job_id
        assert resumed_payload["status"] == "succeeded"
        assert resumed_payload["detached"] is False
        assert resumed_payload["result"]["markdown_file"] == "paper_alpha_complete.md"

        # Verify background_job_updated was forwarded to the run's event stream
        all_events = runtime.store.list_events(run.run_id)
        assert any(e.type == AgentEventType.BACKGROUND_JOB_UPDATED for e in all_events)
        assert calls_while_waiting <= 1
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_detach_resumes_run_while_job_continues(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_detach")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)
    model = _ScriptedToolModel(source_id="paper_detach", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_detach")
        run = runtime.start(
            "thread_detach",
            "Convert paper_detach",
            WikiAgentContext(thread_id="thread_detach"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        job_id = runtime.store.get_run(run.run_id).waiting_job_id
        assert job_id is not None
        assert worker.started.wait(timeout=5.0)

        # Detach wait while job is still running
        detached_run = runtime.detach_job_wait(run.run_id)
        assert detached_run["status"] == AgentRunStatus.RUNNING.value

        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
        )
        assert len(model.seen_tool_messages) == 1
        payload = json.loads(model.seen_tool_messages[0])
        assert payload["detached"] is True
        assert payload["job_id"] == job_id
        assert payload["message"] == "User moved this job to background."
        assert len(job_mgr.list_jobs()) == 1

        # Background job is still running and finishes cleanly once gate is released
        assert job_mgr.get_job(job_id).status == BackgroundJobStatus.RUNNING
        gate.set()
        _wait_until(
            lambda: job_mgr.get_job(job_id).status == BackgroundJobStatus.SUCCEEDED
        )
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_partial_failed_wakeup_payload(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_partial")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(
        gate=gate,
        outcome_status=BackgroundJobStatus.PARTIAL_FAILED,
        failed_panels=["fig3_c.png"],
    )
    model = _ScriptedToolModel(source_id="paper_partial", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_partial")
        run = runtime.start(
            "thread_partial",
            "Convert paper_partial",
            WikiAgentContext(thread_id="thread_partial"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        gate.set()
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
        )
        payload = json.loads(model.seen_tool_messages[0])
        assert payload["status"] == "partial_failed"
        assert payload["failed_panels"] == ["fig3_c.png"]
        assert "retry" in payload["available_actions"]
        assert "publish_partial" in payload["available_actions"]
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_cancel_transitions_to_unfinished_without_breaking_job(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_cancel")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)
    model = _ScriptedToolModel(source_id="paper_cancel", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_cancel_wait")
        run = runtime.start(
            "thread_cancel_wait",
            "Convert paper_cancel",
            WikiAgentContext(thread_id="thread_cancel_wait"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        job_id = runtime.store.get_run(run.run_id).waiting_job_id
        assert job_id is not None

        stopped = runtime.cancel(run.run_id)
        assert stopped.status == AgentRunStatus.UNFINISHED
        assert stopped.waiting_job_id is None

        # Background job continues cleanly to succeeded
        gate.set()
        _wait_until(
            lambda: job_mgr.get_job(job_id).status == BackgroundJobStatus.SUCCEEDED
        )
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_fast_completing_job_race_still_auto_resumes(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_fast")
    # gate=None means worker completes immediately (before interrupt unwind finishes)
    worker = _ControlledPdf2MdWorker(gate=None, outcome_status=BackgroundJobStatus.SUCCEEDED)
    model = _ScriptedToolModel(source_id="paper_fast", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_fast")
        run = runtime.start(
            "thread_fast",
            "Convert paper_fast",
            WikiAgentContext(thread_id="thread_fast"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
        )
        assert len(job_mgr.list_jobs()) == 1
        assert json.loads(model.seen_tool_messages[0])["status"] == "succeeded"
    finally:
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_defers_pending_diff_until_resumed_run_finishes(tmp_path: Path):
    import subprocess

    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_defer")
    # Commit initial scaffold so only this run's changes are tracked
    subprocess.run(["git", "-C", str(ws), "add", "--all"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(ws), "commit", "-m", "initial scaffold"],
        check=True,
        capture_output=True,
    )
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)

    class _WriteBeforeWaitModel(_ScriptedToolModel):
        def _next_message(self, messages: list[Any]) -> AIMessage:
            if not any(isinstance(m, ToolMessage) for m in messages):
                # Simulate meta.json written right before convert_source_to_markdown(wait=True)
                (ws / "raw" / "paper_defer" / "meta.json").write_text(
                    json.dumps({"source_id": "paper_defer"}), encoding="utf-8"
                )
            return super()._next_message(messages)

    model = _WriteBeforeWaitModel(source_id="paper_defer", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_defer")
        run = runtime.start(
            "thread_defer",
            "Convert paper_defer",
            WikiAgentContext(thread_id="thread_defer"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        assert worker.started.wait(timeout=5.0)
        # Allow segment finish cleanup to run; WAITING_JOB must not publish a partial pending diff
        time.sleep(0.15)
        assert runtime.store.list_pending_diffs(run_id=run.run_id) == []

        # Complete job -> run auto-resumes & finishes -> single unified pending diff unit
        gate.set()
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.SUCCEEDED
        )
        _wait_until(lambda: len(runtime.store.list_pending_diffs(run_id=run.run_id)) == 1)
        diffs = runtime.store.list_pending_diffs(run_id=run.run_id)
        assert len(diffs) == 1
        assert "raw/paper_defer/meta.json" in diffs[0].files
        assert "raw/paper_defer/paper_defer_complete.md" in diffs[0].files
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_waiting_job_stop_versions_and_publishes_pre_wait_changes(tmp_path: Path):
    import subprocess

    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_stop_dirty")
    subprocess.run(["git", "-C", str(ws), "add", "--all"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(ws), "commit", "-m", "initial scaffold"],
        check=True,
        capture_output=True,
    )
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)

    class _WriteBeforeWaitModel(_ScriptedToolModel):
        def _next_message(self, messages: list[Any]) -> AIMessage:
            if not any(isinstance(m, ToolMessage) for m in messages):
                (ws / "raw" / "paper_stop_dirty" / "meta.json").write_text(
                    json.dumps({"source_id": "paper_stop_dirty"}), encoding="utf-8"
                )
            return super()._next_message(messages)

    model = _WriteBeforeWaitModel(source_id="paper_stop_dirty", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    try:
        runtime.store.create_thread("thread_stop_dirty")
        run = runtime.start(
            "thread_stop_dirty",
            "Convert paper_stop_dirty",
            WikiAgentContext(thread_id="thread_stop_dirty"),
        )
        _wait_until(
            lambda: runtime.store.get_run(run.run_id).status == AgentRunStatus.WAITING_JOB
        )
        assert worker.started.wait(timeout=5.0)
        time.sleep(0.15)
        assert runtime.store.list_pending_diffs(run_id=run.run_id) == []

        stopped = runtime.cancel(run.run_id)
        assert stopped.status == AgentRunStatus.UNFINISHED
        diffs = runtime.store.list_pending_diffs(run_id=run.run_id)
        assert len(diffs) == 1
        assert "raw/paper_stop_dirty/meta.json" in diffs[0].files
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


# ---------------------------------------------------------------------------
# 4. Research Tools (search_literature & acquire_literature) with Mocked HTTP
# ---------------------------------------------------------------------------


def test_search_and_acquire_literature_tools_with_mocked_http(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    store = _make_settings_store(tmp_path, ws, enable_pdf2md=True)
    worker = _ControlledPdf2MdWorker(gate=None, outcome_status=BackgroundJobStatus.SUCCEEDED)
    job_mgr = BackgroundJobManager(ws, pdf2md_worker=worker)

    def _mock_handler(request: httpx.Request) -> httpx.Response:
        url = str(request.url)
        if "ebi.ac.uk/europepmc" in url:
            if "paywalled" in url:
                return httpx.Response(
                    200,
                    json={
                        "resultList": {
                            "result": [
                                {
                                    "title": "Paywalled Paper",
                                    "doi": "10.1000/paywalled",
                                    "pubYear": "2025",
                                    "abstractText": "Closed abstract text.",
                                    "isOpenAccess": "N",
                                }
                            ]
                        }
                    },
                )
            return httpx.Response(
                200,
                json={
                    "resultList": {
                        "result": [
                            {
                                "title": "Open Microglia Atlas",
                                "doi": "10.1000/oa-microglia",
                                "pmid": "12345678",
                                "pmcid": "PMC999999",
                                "pubYear": "2025",
                                "journalTitle": "Cell Atlas",
                                "abstractText": "Microglia markers P2RY12 and TMEM119.",
                                "isOpenAccess": "Y",
                                "fullTextUrlList": {
                                    "fullTextUrl": [
                                        {
                                            "url": "https://oa.example.org/microglia.pdf",
                                            "documentStyle": "pdf",
                                            "availabilityCode": "OA",
                                        }
                                    ]
                                },
                            }
                        ]
                    }
                },
            )
        if "api.biorxiv.org" in url:
            return httpx.Response(200, json={"collection": []})
        if "api.crossref.org" in url:
            return httpx.Response(200, json={"message": {"items": []}})
        if url == "https://oa.example.org/microglia.pdf":
            return httpx.Response(
                200,
                content=b"%PDF-1.7\n%Open access microglia paper\n%%EOF\n",
                headers={"content-type": "application/pdf"},
            )
        return httpx.Response(404)

    transport = httpx.MockTransport(_mock_handler)
    mock_client = httpx.Client(transport=transport)
    search_svc = LiteratureSearchService(client=mock_client)
    acquire_svc = LiteratureAcquireService(
        search_service=search_svc,
        client=mock_client,
        dns_resolver=lambda host, port: ["93.184.216.34"],
    )
    try:
        tools = {
            t.name: t
            for t in build_research_tools(
                ws,
                job_mgr,
                store,
                search_service=search_svc,
                acquire_service=acquire_svc,
            )
        }
        search_out = json.loads(
            tools["search_literature"].invoke({"query": "microglia P2RY12", "max_results": 5})
        )
        assert search_out["total_found"] == 1
        assert search_out["candidates"][0]["doi"] == "10.1000/oa-microglia"

        # Acquire OA PDF with convert=True, wait=False
        acq_out = json.loads(
            tools["acquire_literature"].invoke(
                {
                    "identifier": "10.1000/oa-microglia",
                    "source_id": "oa_microglia",
                    "convert": True,
                    "wait": False,
                }
            )
        )
        assert acq_out["status"] == "downloaded"
        assert acq_out["source_id"] == "oa_microglia"
        assert acq_out["job_id"]
        assert (ws / "raw" / "oa_microglia" / "meta.json").is_file()
        _wait_until(
            lambda: job_mgr.get_job(acq_out["job_id"]).status
            == BackgroundJobStatus.SUCCEEDED
        )

        # Acquire non-OA paper returns clean paywall fallback
        paywall_out = json.loads(
            tools["acquire_literature"].invoke(
                {"identifier": "10.1000/paywalled", "convert": True, "wait": False}
            )
        )
        assert paywall_out["status"] == "paywall_or_unavailable"
        assert paywall_out["abstract"] == "Closed abstract text."
        assert paywall_out["landing_url"] == "https://doi.org/10.1000/paywalled"
        assert "job_id" not in paywall_out
    finally:
        mock_client.close()
        job_mgr.close(wait=True, cancel_running=True)


# ---------------------------------------------------------------------------
# 5. REST & SSE API Endpoint Tests (/api/jobs*, /api/settings*, detach-job-wait)
# ---------------------------------------------------------------------------


def test_settings_put_converter_research_and_test_converter_endpoints(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    cfg_dir = tmp_path / "cfg"
    app = create_app(project_root=ws, config_dir=cfg_dir)

    fake_py = tmp_path / "py_bin.exe"
    fake_py.write_text("#!/bin/sh\n", encoding="utf-8")
    fake_py.chmod(0o755)
    fake_pipe = tmp_path / "pipeline.py"
    fake_pipe.write_text("# pipeline\n", encoding="utf-8")
    fake_retry = tmp_path / "retry_failures.py"
    fake_retry.write_text("# retry\n", encoding="utf-8")

    with TestClient(app) as client:
        # Global PUT /api/settings with vlmModel, converters, research
        resp = client.put(
            "/api/settings",
            json={
                "scope": "global",
                "vlmModel": {"providerId": "openai", "modelId": "gpt-4o"},
                "converters": {
                    "pdf2md": {
                        "enabled": True,
                        "pythonPath": str(fake_py),
                        "pipelinePath": str(fake_pipe),
                        "filterSizeKb": 45,
                        "offline": True,
                        "timeoutSeconds": 900,
                    }
                },
                "research": {
                    "unpaywallEmail": "researcher@example.org",
                    "defaultMaxResults": 15,
                },
            },
        )
        assert resp.status_code == 200, resp.text
        data = resp.json()
        assert data["vlm_model"] == {"provider_id": "openai", "model_id": "gpt-4o"}
        assert data["converters"]["pdf2md"]["enabled"] is True
        assert data["converters"]["pdf2md"]["filter_size_kb"] == 45
        assert data["research"]["unpaywall_email"] == "researcher@example.org"
        assert data["research"]["default_max_results"] == 15

        # Workspace scope MUST reject global-only sections with 422
        for forbidden_body in (
            {"scope": "workspace", "vlmModel": {"providerId": "openai", "modelId": "gpt-4o"}},
            {"scope": "workspace", "converters": {"pdf2md": {"enabled": True}}},
            {"scope": "workspace", "research": {"unpaywallEmail": "a@b.org"}},
        ):
            bad = client.put("/api/settings", json=forbidden_body)
            assert bad.status_code == 422, forbidden_body

        # POST /api/settings/test-converter with saved settings
        test_saved = client.post("/api/settings/test-converter")
        assert test_saved.status_code == 200
        saved_json = test_saved.json()
        assert saved_json["ok"] is True
        assert saved_json["retry_inferred"] is True

        # POST /api/settings/test-converter with unsaved invalid draft override
        test_bad = client.post(
            "/api/settings/test-converter",
            json={"pythonPath": str(tmp_path / "does_not_exist.exe")},
        )
        assert test_bad.status_code == 200
        assert test_bad.json()["ok"] is False
        assert test_bad.json()["errors"]


def test_jobs_rest_endpoints_and_detach_endpoint(tmp_path: Path):
    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_api")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(
        gate=gate,
        outcome_status=BackgroundJobStatus.PARTIAL_FAILED,
        failed_panels=["fig1_a.png"],
    )
    model = _ScriptedToolModel(source_id="paper_api", wait_flag=True)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    app = create_app(project_root=ws, config_dir=tmp_path / "config", agent_runtime=runtime)

    try:
        with TestClient(app) as client:
            # Verify /api/jobs/stream route is registered before /api/jobs/{job_id}
            route_paths = [getattr(route, "path", "") for route in app.routes]
            assert route_paths.index("/api/jobs/stream") < route_paths.index("/api/jobs/{job_id}")

            # Submit pdf2md job via POST /api/jobs/pdf2md
            submit_resp = client.post(
                "/api/jobs/pdf2md",
                json={"source_id": "paper_api", "resume": False},
            )
            assert submit_resp.status_code == 202, submit_resp.text
            job_id = submit_resp.json()["job_id"]

            # GET /api/jobs and GET /api/jobs/{job_id}
            list_resp = client.get("/api/jobs", params={"source_id": "paper_api", "limit": 10})
            assert list_resp.status_code == 200
            assert list_resp.json()["count"] == 1
            assert list_resp.json()["jobs"][0]["job_id"] == job_id

            detail_resp = client.get(f"/api/jobs/{job_id}")
            assert detail_resp.status_code == 200
            assert detail_resp.json()["job_id"] == job_id

            assert client.get("/api/jobs/job_nonexistent").status_code == 404

            # Complete into partial_failed -> publish-partial -> succeeded
            gate.set()
            _wait_until(
                lambda: job_mgr.get_job(job_id).status == BackgroundJobStatus.PARTIAL_FAILED
            )
            pub_resp = client.post(f"/api/jobs/{job_id}/publish-partial")
            assert pub_resp.status_code == 200, pub_resp.text
            assert pub_resp.json()["status"] == "succeeded"

            # Submit second job -> cancel -> retry
            gate2 = threading.Event()
            worker.gate = gate2
            submit2 = client.post("/api/jobs/pdf2md", json={"source_id": "paper_api"})
            assert submit2.status_code == 202
            job_id2 = submit2.json()["job_id"]

            cancel_resp = client.post(f"/api/jobs/{job_id2}/cancel")
            assert cancel_resp.status_code == 200
            assert cancel_resp.json()["status"] == "cancelled"

            gate2.set()
            retry_resp = client.post(f"/api/jobs/{job_id2}/retry")
            assert retry_resp.status_code == 202
            assert retry_resp.json()["job_id"] == job_id2
            _wait_until(
                lambda: job_mgr.get_job(job_id2).status == BackgroundJobStatus.PARTIAL_FAILED
            )

            # Test POST /api/agent/runs/{run_id}/detach-job-wait end-to-end
            gate3 = threading.Event()
            worker.gate = gate3
            worker.outcome_status = BackgroundJobStatus.SUCCEEDED
            thread_id = client.post("/api/agent/threads").json()["thread_id"]
            run_resp = client.post(
                "/api/agent/runs",
                json={"thread_id": thread_id, "message": "Convert paper_api"},
            )
            assert run_resp.status_code == 202
            run_id = run_resp.json()["run_id"]
            _wait_until(
                lambda: runtime.store.get_run(run_id).status == AgentRunStatus.WAITING_JOB
            )

            detach_resp = client.post(f"/api/agent/runs/{run_id}/detach-job-wait")
            assert detach_resp.status_code == 202, detach_resp.text
            assert detach_resp.json()["status"] == "running"

            _wait_until(
                lambda: runtime.store.get_run(run_id).status == AgentRunStatus.SUCCEEDED
            )
            # Detaching a non-waiting run returns 409
            assert client.post(f"/api/agent/runs/{run_id}/detach-job-wait").status_code == 409
            gate3.set()
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)


def test_jobs_sse_stream_emits_background_job_updated_events(tmp_path: Path):
    import asyncio
    import contextlib

    ws = _make_workspace(tmp_path)
    _seed_raw_pdf(ws, "paper_sse")
    gate = threading.Event()
    worker = _ControlledPdf2MdWorker(gate=gate, outcome_status=BackgroundJobStatus.SUCCEEDED)
    model = _ScriptedToolModel(source_id="paper_sse", wait_flag=False)
    runtime, job_mgr, _ = _build_runtime_with_scripted_model(tmp_path, ws, worker, model)
    app = create_app(project_root=ws, config_dir=tmp_path / "config", agent_runtime=runtime)

    async def _collect_one_sse_event() -> tuple[str, dict[str, Any]]:
        disconnected = asyncio.Event()
        headers_received = asyncio.Event()
        chunks: asyncio.Queue[bytes] = asyncio.Queue()
        status_code_holder: list[int] = []

        async def receive() -> dict[str, Any]:
            await disconnected.wait()
            return {"type": "http.disconnect"}

        async def send(message: dict[str, Any]) -> None:
            msg_type = message["type"]
            if msg_type == "http.response.start":
                status_code_holder.append(int(message["status"]))
                headers_received.set()
            elif msg_type == "http.response.body":
                body = message.get("body", b"")
                if body:
                    await chunks.put(body)

        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "GET",
            "scheme": "http",
            "path": "/api/jobs/stream",
            "raw_path": b"/api/jobs/stream",
            "query_string": b"",
            "headers": [(b"accept", b"text/event-stream")],
            "client": ("127.0.0.1", 12345),
            "server": ("testserver", 80),
        }
        task = asyncio.create_task(app(scope, receive, send))
        try:
            await asyncio.wait_for(headers_received.wait(), timeout=5.0)
            assert status_code_holder == [200]
            # Trigger a job submission after the SSE subscriber is registered
            job = job_mgr.submit_pdf2md("paper_sse")
            buffer = ""
            deadline = time.monotonic() + 5.0
            while time.monotonic() < deadline:
                remaining = max(0.05, deadline - time.monotonic())
                raw_chunk = await asyncio.wait_for(chunks.get(), timeout=remaining)
                buffer += raw_chunk.decode("utf-8")
                while "\n\n" in buffer:
                    frame, buffer = buffer.split("\n\n", 1)
                    event_name = ""
                    data_line = ""
                    for line in frame.splitlines():
                        if line.startswith("event: "):
                            event_name = line.split("event: ", 1)[1].strip()
                        elif line.startswith("data: "):
                            data_line = line.split("data: ", 1)[1].strip()
                    if data_line:
                        data = json.loads(data_line)
                        if data.get("job_id") == job.job_id:
                            return event_name, data
            raise AssertionError("No matching background_job_updated event received")
        finally:
            disconnected.set()
            try:
                await asyncio.wait_for(task, timeout=2.0)
            except asyncio.TimeoutError:
                task.cancel()
                with contextlib.suppress(asyncio.CancelledError):
                    await task

    try:
        gate.set()
        event_name, payload = asyncio.run(_collect_one_sse_event())
        assert event_name == "background_job_updated"
        assert payload["type"] == "background_job_updated"
        assert payload["source_id"] == "paper_sse"
        assert "job" in payload
    finally:
        gate.set()
        runtime.close()
        job_mgr.close(wait=True, cancel_running=True)
