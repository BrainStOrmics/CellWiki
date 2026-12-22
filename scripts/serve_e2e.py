"""Start a deterministic local Product API project for Playwright smoke tests."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import uvicorn

from cellwiki.api.app import create_app
from cellwiki.domain.runs import AgentEventType, AgentRun, AgentRunStatus
from cellwiki.services.agent_runtime import AgentRuntimeManager, RuntimeSignal
from cellwiki.services.runtime_store import RuntimeStore
from cellwiki.services.settings_store import SettingsStore
from cellwiki.services.workspace import (
    AGENT_GIT_IDENTITY_EMAIL,
    AGENT_GIT_IDENTITY_NAME,
    ensure_workspace,
)


ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT / "build" / "e2e-project"
E2E_CONFIG = ROOT / "build" / "e2e-config"
FIXTURE_THREAD_ID = "thread_e2e_history"
FIXTURE_RUN_ID = "run_e2e_history"


class E2ELiveAgentAdapter:
    """Deterministic runtime adapter for the browser-to-SSE Agent smoke test."""

    def execute(self, *, thread_id: str, message: str, context):
        yield RuntimeSignal(
            type=AgentEventType.TOOL_STARTED,
            message="read_file started.",
            data={
                "tool_name": "read_file",
                "tool_call_id": "e2e_read_treg",
                "path": "wiki/cell_types/regulatory_t_cell.md",
            },
            model_call_id="e2e_model_1",
        )
        yield RuntimeSignal(
            type=AgentEventType.TOOL_COMPLETED,
            message="Read wiki/cell_types/regulatory_t_cell.md",
            data={
                "tool_name": "read_file",
                "tool_call_id": "e2e_read_treg",
                "path": "wiki/cell_types/regulatory_t_cell.md",
            },
        )
        # Do not emit FINAL_RESPONSE: the runtime must turn regular streamed
        # assistant text into the durable final response itself.
        yield RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="FOXP3 是 Regulatory T cell 的证据标记。",
            model_call_id="e2e_model_1",
        )
        yield RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA,
            message="实际读取：wiki/cell_types/regulatory_t_cell.md",
            model_call_id="e2e_model_1",
        )

    def close(self) -> None:
        return None


def seed_project() -> None:
    """Create an idempotent fixture while keeping all generated data under build/."""

    ensure_workspace(PROJECT)
    wiki = PROJECT / "wiki" / "cell_types"
    wiki.mkdir(parents=True, exist_ok=True)
    (wiki / "regulatory_t_cell.md").write_text(
        """---
display_name: Regulatory T cell
cl_id: CL:0000815
---
# Regulatory T cell

## Generated knowledge

FOXP3 and IL2RA are evidence-linked markers in the fixture.

## Human curation

Activation state must be considered before interpreting a single marker.
""",
        encoding="utf-8",
    )
    source_path = PROJECT / "fixture_source.md"
    source_path.write_text(
        "Fixture source: regulatory T-cell marker context and activation caveats.",
        encoding="utf-8",
    )
    # 无独立 source registry：fixture 源文件直接写入即可
    seed_agent_history()
    # Reset only the generated fixture settings in an isolated config dir so
    # repeated runs start in Chinese without an env override blocking UI changes.
    shutil.rmtree(E2E_CONFIG, ignore_errors=True)
    E2E_CONFIG.mkdir(parents=True, exist_ok=True)
    (PROJECT / ".env").unlink(missing_ok=True)
    os.environ.pop("APP_LANGUAGE", None)
    os.environ["CELLWIKI_CONFIG_DIR"] = str(E2E_CONFIG)
    SettingsStore(
        workspace_root=PROJECT,
        config_dir=E2E_CONFIG,
        prefer_system_store=False,
        legacy_roots=[],
    ).update_settings({"app_language": "zh-CN", "ui_theme": "auto"}, scope="global")
    _commit_seed_state()


def _commit_seed_state() -> None:
    """Commit the fixture baseline so seed files stay out of the agent run diff."""

    status = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=PROJECT,
        check=True,
        capture_output=True,
        text=True,
    )
    if not status.stdout.strip():
        return
    subprocess.run(
        ["git", "add", "-A"],
        cwd=PROJECT,
        check=True,
        capture_output=True,
        text=True,
    )
    subprocess.run(
        [
            "git",
            "-c",
            f"user.name={AGENT_GIT_IDENTITY_NAME}",
            "-c",
            f"user.email={AGENT_GIT_IDENTITY_EMAIL}",
            "commit",
            "-m",
            "test: seed the e2e workspace",
        ],
        cwd=PROJECT,
        check=True,
        capture_output=True,
        text=True,
    )


def seed_agent_history() -> None:
    """Create a completed transcript so browser tests cover durable projections."""

    # The E2E project is disposable. Recreate its runtime truth so local runs
    # cannot accumulate unrelated threads and make the browser fixture order-dependent.
    runtime_db = PROJECT / "data" / "runtime" / "cellwiki.db"
    runtime_db.unlink(missing_ok=True)
    store = RuntimeStore(PROJECT)
    run = AgentRun(
        run_id=FIXTURE_RUN_ID,
        thread_id=FIXTURE_THREAD_ID,
        project_id="cellwiki",
        page_id="regulatory_t_cell",
        input_message="Which markers support this cell type?",
        model_name="fixture-model",
        status=AgentRunStatus.SUCCEEDED,
    )
    store.create_run(run)
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.TOOL_STARTED,
        message="Reading the current Wiki page",
        data={"tool_name": "read_wiki_page"},
    )
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.TOOL_COMPLETED,
        message="Wiki page loaded",
        data={"tool_name": "read_wiki_page"},
    )
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.SUBAGENT_STARTED,
        message="Evidence sub-agent started",
        data={"agent": "evidence-reviewer"},
    )
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.SUBAGENT_COMPLETED,
        message="Evidence sub-agent completed",
        data={"agent": "evidence-reviewer"},
    )
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.PROGRESS,
        message="Evidence ledger assembled",
        progress=75,
        data={"stage": "evidence"},
    )
    store.append_event(
        FIXTURE_RUN_ID,
        AgentEventType.VERIFICATION,
        message="Projection verification passed",
        progress=100,
        data={"status": "passed"},
    )
    answer = (
        "## Evidence summary\n\n"
        "FOXP3 and IL2RA are the strongest fixture markers for this page.\n\n"
        "| Marker | Role |\n| --- | --- |\n| FOXP3 | lineage |\n| IL2RA | activation |\n\n"
        "```text\nEvidence ledger verified\n```"
    )
    store.append_message(
        thread_id=FIXTURE_THREAD_ID,
        run_id=FIXTURE_RUN_ID,
        role="assistant",
        content=answer,
        data={
            "answer": answer,
            "citations": [{"page_id": "regulatory_t_cell", "locator": "Generated knowledge"}],
            "confidence": "high",
            "missing_evidence": [],
        },
    )


if __name__ == "__main__":
    seed_project()
    # Tests bind only loopback and use the development no-token adapter. Packaged
    # security is covered separately by Product API and sidecar smoke tests.
    port = int(os.environ.get("CELLWIKI_E2E_API_PORT", "18000"))
    runtime = AgentRuntimeManager(PROJECT, adapter=E2ELiveAgentAdapter())
    uvicorn.run(
        create_app(PROJECT, config_dir=E2E_CONFIG, agent_runtime=runtime),
        host="127.0.0.1",
        port=port,
        log_level="warning",
    )
