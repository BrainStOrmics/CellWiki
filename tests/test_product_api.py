# =============================================================================
# 产品 API 测试 —— 工作区版 FastAPI 端点契约
# =============================================================================

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Iterable

from fastapi.testclient import TestClient

from cellwiki.api.app import create_app
from cellwiki.config import settings
from cellwiki.domain.runs import (
    AgentErrorType,
    AgentEventType,
    AgentRun,
    AgentRunOutcome,
    AgentRunStatus,
)
from cellwiki.services.agent_runtime import AgentRuntimeManager, RuntimeSignal


class _ApiAgentAdapter:
    """Keep Product API streaming tests independent from an external model provider."""

    def __init__(self, scripts: list[list[RuntimeSignal] | Exception] | None = None):
        self.scripts = scripts or []
        self.calls = 0

    def execute(self, *, thread_id: str, message, context) -> Iterable[RuntimeSignal]:
        self.calls += 1
        if self.scripts:
            script = self.scripts.pop(0)
            if isinstance(script, Exception):
                raise script
            yield from script
            return
        yield RuntimeSignal(type=AgentEventType.MESSAGE_DELTA, message="live ")
        yield RuntimeSignal(
            type=AgentEventType.FINAL_RESPONSE,
            message="answer",
            data={"answer": "answer", "file_paths": ["wiki/cell_types/alpha.md"]},
        )

    def close(self) -> None:
        return None


def _write_workspace(root: Path) -> None:
    wiki = root / "wiki" / "cell_types"
    wiki.mkdir(parents=True, exist_ok=True)
    (wiki / "alpha.md").write_text(
        "# Alpha\n\nFOXP3 marks Tregs.\n",
        encoding="utf-8",
    )


def _prepare_committed_workspace(root: Path) -> None:
    """Give API tests a clean baseline so scaffold files never enter a run diff."""
    import subprocess

    from cellwiki.services.workspace import (
        AGENT_GIT_IDENTITY_EMAIL,
        AGENT_GIT_IDENTITY_NAME,
        ensure_workspace,
    )

    ensure_workspace(root)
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


def _wait_for_run(client: TestClient, run_id: str, statuses: set[AgentRunStatus]):
    deadline = time.monotonic() + 5
    last_status = "<no run payload>"
    while time.monotonic() < deadline:
        response = client.get(f"/api/agent/runs/{run_id}")
        assert response.status_code == 200
        run = response.json()
        last_status = run["status"]
        if run["status"] in {s.value for s in statuses}:
            return run
        time.sleep(0.02)
    raise AssertionError(
        f"run {run_id} did not reach {statuses}; last status={last_status}"
    )


def test_health_and_system_info(tmp_path: Path):
    client = TestClient(create_app(tmp_path))
    assert client.get("/health").json() == {"status": "ok"}
    assert client.get("/api/health").json() == {"status": "ok"}
    info = client.get("/api/system/info").json()
    assert info["status"] == "ok"
    assert info["project_root"] == str(tmp_path.resolve())


def test_project_tree_and_page_reading(tmp_path: Path):
    _write_workspace(tmp_path)
    client = TestClient(create_app(tmp_path))
    tree = client.get("/api/projects/cellwiki/tree")
    assert tree.status_code == 200
    page = client.get("/api/pages/alpha")
    assert page.status_code == 200
    assert "FOXP3" in page.json().get("markdown", "")


def test_project_tree_scans_nested_wiki_pages(tmp_path: Path):
    # wiki/ 子目录中的页面也应进入目录树、可被 page_id 读取、可被搜索命中
    _write_workspace(tmp_path)
    nested = tmp_path / "wiki" / "diseases" / "pancreatic_cancer"
    nested.mkdir(parents=True, exist_ok=True)
    (nested / "beta.md").write_text(
        "---\ndisplay_name: Beta Page\n---\n# Beta\n\nFOXP3 is a marker.\n",
        encoding="utf-8",
    )
    client = TestClient(create_app(tmp_path))
    tree = client.get("/api/projects/cellwiki/tree").json()
    ids = {item["page_id"]: item for item in tree}
    assert "alpha" in ids
    assert "beta" in ids
    assert ids["beta"]["path"] == "wiki/diseases/pancreatic_cancer/beta.md"
    page = client.get("/api/pages/beta")
    assert page.status_code == 200
    assert "FOXP3 is a marker" in page.json()["markdown"]
    hits = client.get("/api/search", params={"q": "FOXP3"}).json()
    assert any(hit["page_id"] == "beta" for hit in hits)


def test_settings_roundtrip_and_test(tmp_path: Path):
    client = TestClient(create_app(tmp_path))
    current = client.get("/api/settings")
    assert current.status_code == 200
    payload = current.json()
    assert payload["schema_version"] == 1
    assert payload["fallback_model_input_tokens"] == 262_144
    assert "global_settings" in payload["paths"]
    probe = client.post(
        "/api/settings/test",
        json={
            "openai_base_url": "http://127.0.0.1:1",
            "openai_model": "test-model",
            "openai_api_key": "invalid-key-that-must-not-leak",
        },
    )
    assert probe.status_code == 200
    assert probe.json()["ok"] is False


def test_settings_auto_accept_pending_diffs_roundtrip(tmp_path: Path):
    """自动接受策略经统一设置 API 往返：默认关闭，开启后写盘且免重启生效。"""
    client = TestClient(create_app(tmp_path))
    assert client.get("/api/settings").json()["auto_accept_pending_diffs"] is False

    updated = client.post(
        "/api/settings",
        json={"auto_accept_pending_diffs": True},
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["auto_accept_pending_diffs"] is True
    assert updated.json()["restart_required"] is False
    assert client.get("/api/settings").json()["auto_accept_pending_diffs"] is True


def test_settings_context_window_preset_roundtrip(tmp_path: Path):
    client = TestClient(create_app(tmp_path))
    current = client.get("/api/settings")
    assert current.status_code == 200
    assert current.json()["agent_context_max_tokens"] == 512_000
    assert current.json()["agent_context_max_token_presets"] == [
        200_000,
        400_000,
        512_000,
        1_000_000,
    ]

    updated = client.post(
        "/api/settings",
        json={"agent_context_max_tokens": 1_000_000},
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["agent_context_max_tokens"] == 1_000_000
    assert updated.json()["restart_required"] is False

    invalid = client.post(
        "/api/settings",
        json={"agent_context_max_tokens": 300_000},
    )
    assert invalid.status_code == 422


def test_agent_thread_and_run_lifecycle(tmp_path: Path):
    _prepare_committed_workspace(tmp_path)
    adapter = _ApiAgentAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        thread = client.post("/api/agent/threads")
        assert thread.status_code == 201
        thread_id = thread.json()["thread_id"]

        started = client.post(
            "/api/agent/runs",
            json={"message": "总结细胞类型", "thread_id": thread_id},
        )
        assert started.status_code == 202
        run_id = started.json()["run_id"]
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})

        runs = client.get("/api/agent/runs", params={"thread_id": thread_id})
        assert any(item["run_id"] == run_id for item in runs.json())
        detail = client.get(f"/api/agent/runs/{run_id}")
        assert detail.json()["status"] == "succeeded"
        events = client.get(f"/api/agent/runs/{run_id}/events")
        assert events.status_code == 200
        types = [event["type"] for event in events.json()]
        assert AgentEventType.FINAL_RESPONSE.value in types
        messages = client.get(f"/api/agent/threads/{thread_id}/messages")
        assert any(item["role"] == "assistant" for item in messages.json())
        diagnostics = client.get(f"/api/agent/runs/{run_id}/diagnostics")
        assert diagnostics.status_code == 200
        assert diagnostics.json()["run_id"] == run_id

        deleted = client.delete(f"/api/agent/threads/{thread_id}")
        assert deleted.status_code == 200
    finally:
        manager.close()


def test_thread_attachments_upload_and_run_scope(tmp_path: Path):
    # 线程附件 = 临时 Agent 上下文；上传、线程归属校验、随线程删除
    from cellwiki.services.attachment_store import AttachmentFileStore

    _prepare_committed_workspace(tmp_path)
    # 删除护栏只放行已收敛的会话：注入确定性 adapter 并等 run 落终态，
    # 而不是让删除与仍在执行的 worker 抢同一批行。
    manager = AgentRuntimeManager(tmp_path, adapter=_ApiAgentAdapter())
    client = TestClient(create_app(tmp_path, agent_runtime=manager))
    try:
        thread = client.post("/api/agent/threads")
        assert thread.status_code == 201
        thread_id = thread.json()["thread_id"]

        uploaded = client.post(
            f"/api/agent/threads/{thread_id}/attachments",
            files={"files": ("note.md", b"# Attachment\n\nFOXP3 marker", "text/markdown")},
        )
        assert uploaded.status_code == 201, uploaded.text
        records = uploaded.json()
        assert len(records) == 1
        record = records[0]
        assert record["thread_id"] == thread_id
        assert record["original_name"] == "note.md"
        assert record["content_hash"]

        listed = client.get(f"/api/agent/threads/{thread_id}/attachments")
        assert [item["attachment_id"] for item in listed.json()] == [record["attachment_id"]]

        # 线程附件可以随 run 传递
        started = client.post(
            "/api/agent/runs",
            json={
                "message": "读一下附件",
                "thread_id": thread_id,
                "attachment_ids": [record["attachment_id"]],
            },
        )
        assert started.status_code == 202, started.text
        run_id = started.json()["run_id"]
        run = client.get(f"/api/agent/runs/{run_id}").json()
        assert run["attachment_ids"] == [record["attachment_id"]]
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})

        # 不属于该线程的 attachment_id 必须被拒绝
        foreign = client.post(
            "/api/agent/runs",
            json={
                "message": "x",
                "thread_id": thread_id,
                "attachment_ids": ["att_does_not_exist"],
            },
        )
        assert foreign.status_code == 422

        # 不存在的线程不能上传
        missing = client.post(
            "/api/agent/threads/thread_none/attachments",
            files={"files": ("a.txt", b"x", "text/plain")},
        )
        assert missing.status_code == 404

        # 删除线程时文件与记录一并清理
        store = get_runtime_store(tmp_path)
        assert store.get_attachment(thread_id, record["attachment_id"]) is not None
        deleted = client.delete(f"/api/agent/threads/{thread_id}")
        assert deleted.status_code == 200, deleted.text
        assert store.get_attachment(thread_id, record["attachment_id"]) is None
        assert AttachmentFileStore(tmp_path).path_for(thread_id, record["attachment_id"]) is None
    finally:
        manager.close()


def get_runtime_store(project_root: Path):
    from cellwiki.services.runtime_store import RuntimeStore

    return RuntimeStore(project_root)


def test_agent_run_retry_via_api(tmp_path: Path):
    adapter = _ApiAgentAdapter(
        scripts=[
            RuntimeError("provider exploded"),
            [RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE,
                message="retried answer",
                data={"answer": "retried answer", "file_paths": []},
            )],
        ]
    )
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        started = client.post("/api/agent/runs", json={"message": "会失败"})
        run_id = started.json()["run_id"]
        failed = _wait_for_run(client, run_id, {AgentRunStatus.FAILED})
        assert failed["retryable"] is True
        retried = client.post(f"/api/agent/runs/{run_id}/retry")
        assert retried.status_code == 202
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})
    finally:
        manager.close()


def test_agent_thread_registry_lists_zero_run_sessions(tmp_path: Path):
    # 会话登记表是历史下拉的唯一真相：`+` 新建、尚未产生 run 的会话必须可见可回访
    manager = AgentRuntimeManager(tmp_path, adapter=_ApiAgentAdapter())
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        placeholder = client.post("/api/agent/threads").json()["thread_id"]
        active = client.post("/api/agent/threads").json()["thread_id"]
        started = client.post(
            "/api/agent/runs",
            json={"message": "总结细胞类型", "thread_id": active},
        )
        assert started.status_code == 202
        run_id = started.json()["run_id"]
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})

        by_id = {item["thread_id"]: item for item in client.get("/api/agent/threads").json()}
        assert by_id[placeholder]["run_count"] == 0
        assert by_id[placeholder]["latest_run_id"] is None
        assert by_id[placeholder]["latest_status"] is None
        assert by_id[placeholder]["title"] is None
        assert by_id[active]["run_count"] == 1
        assert by_id[active]["latest_run_id"] == run_id
        assert by_id[active]["latest_status"] == "succeeded"
        # 最近活动排前：有 run 的会话活动时刻晚于占位会话的登记时刻
        assert [item["thread_id"] for item in client.get("/api/agent/threads").json()] == [
            active,
            placeholder,
        ]

        assert client.delete(f"/api/agent/threads/{placeholder}").status_code == 200
        remaining = {item["thread_id"] for item in client.get("/api/agent/threads").json()}
        assert placeholder not in remaining
    finally:
        manager.close()


def test_consumer_endpoints_restored_or_removed(tmp_path: Path):
    # 残留 stub 端点（来源/质量/变更集）已彻底移除；真实工作区/搜索端点保留
    _write_workspace(tmp_path)
    client = TestClient(create_app(tmp_path))
    assert client.get("/api/changesets").status_code == 404
    assert client.get("/api/quality").status_code == 404
    assert client.get("/api/sources").status_code == 404
    assert client.get("/api/pipeline/status").status_code == 404
    # 工作区信息与全局搜索（前端依赖的真实端点）
    workspace = client.get("/api/workspace").json()
    assert workspace["path"] == str(tmp_path.resolve())
    hits = client.get("/api/search", params={"q": "FOXP3"}).json()
    assert any(hit["document_id"] == "alpha" and hit["type"] == "page" for hit in hits)

def test_agent_run_resume_via_api(tmp_path: Path):
    # 预算耗尽 -> unfinished -> 继续/恢复 -> succeeded
    from cellwiki.services.agent_runtime import RuntimeSignal

    signals = [
        RuntimeSignal(
            type=AgentEventType.MESSAGE_DELTA, message="token", data={}
        )
        for _ in range(6)
    ]
    adapter = _ApiAgentAdapter(
        scripts=[
            signals,
            [RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="resumed", data={})],
        ]
    )
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        started = client.post(
            "/api/agent/runs",
            json={"message": "长任务", "budget": {"max_model_calls": 3}},
        )
        run_id = started.json()["run_id"]
        unfinished = _wait_for_run(client, run_id, {AgentRunStatus.UNFINISHED})
        assert unfinished["status"] == "unfinished"
        assert unfinished["resumable"] is True
        assert unfinished["cancellable"] is True
        resumed = client.post(f"/api/agent/runs/{run_id}/resume")
        assert resumed.status_code == 202, resumed.text
        completed = _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})
        assert completed["status"] == "succeeded"
        assert completed["resumable"] is False
    finally:
        manager.close()


def test_agent_run_strict_serial_gate_returns_409(tmp_path: Path):
    from threading import Event

    from cellwiki.services.agent_runtime import RuntimeSignal

    release = Event()

    class BlockingAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            release.wait(timeout=8)
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="blocked answer", data={}
            )

    manager = AgentRuntimeManager(tmp_path, adapter=BlockingAdapter())
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        first = client.post("/api/agent/runs", json={"message": "阻塞运行"})
        run_id = first.json()["run_id"]
        _wait_for_run(client, run_id, {AgentRunStatus.RUNNING})
        second = client.post("/api/agent/runs", json={"message": "第二个运行"})
        assert second.status_code == 409, second.text
        assert "another agent run is active" in second.json()["detail"]
        release.set()
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})
    finally:
        release.set()
        manager.close()


def test_pending_diff_endpoints_accept_reject_reopen(tmp_path: Path):
    import subprocess

    from cellwiki.services.agent_runtime import RuntimeSignal
    from cellwiki.services.git_executor import GitExecutor

    subprocess.run(["git", "-C", str(tmp_path), "init"], check=True, capture_output=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "config", "user.email", "t@cellwiki.local"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(tmp_path), "config", "user.name", "T"],
        check=True,
        capture_output=True,
    )
    (tmp_path / "readme.md").write_text("base", encoding="utf-8")
    subprocess.run(
        ["git", "-C", str(tmp_path), "add", "readme.md"],
        check=True,
        capture_output=True,
    )
    subprocess.run(
        ["git", "-C", str(tmp_path), "commit", "-m", "initial"],
        check=True,
        capture_output=True,
    )

    class WritingAdapter:
        def execute(self, *, thread_id, message, context) -> Any:
            (tmp_path / "note.md").write_text("agent note", encoding="utf-8")
            git = GitExecutor(tmp_path)
            git.run("add", "note.md")
            git.run("commit", "-m", "agent change 1")
            yield RuntimeSignal(
                type=AgentEventType.FINAL_RESPONSE, message="done", data={}
            )

    manager = AgentRuntimeManager(tmp_path, adapter=WritingAdapter())
    try:
        client = TestClient(create_app(tmp_path, agent_runtime=manager))
        started = client.post("/api/agent/runs", json={"message": "写笔记"})
        run_id = started.json()["run_id"]
        _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})
        diffs: list = []
        for _ in range(100):
            diffs = client.get(f"/api/pending-diffs?run_id={run_id}").json()["pending_diffs"]
            if diffs:
                break
            time.sleep(0.02)
        assert len(diffs) == 1, diffs
        diff_id = diffs[0]["diff_id"]
        assert diffs[0]["status"] == "pending"
        assert (tmp_path / "note.md").exists()
        # reopen（pending -> pending，幂等语义）
        reopened = client.post(f"/api/pending-diffs/{diff_id}/reopen")
        assert reopened.status_code == 200
        # reject：revert run 内 commit
        rejected = client.post(f"/api/pending-diffs/{diff_id}/reject")
        assert rejected.status_code == 200
        assert rejected.json()["status"] == "rejected"
        assert not (tmp_path / "note.md").exists(), "note.md 应被回滚"
        # 再次 reject 已解决 diff -> 409
        again = client.post(f"/api/pending-diffs/{diff_id}/reject")
        assert again.status_code == 409, again.text
    finally:
        manager.close()


class _QuestionCapableApiAdapter:
    """API 级协议适配器：初始 run 抛出一个挂起问题，回复后继续到成功。"""

    def __init__(self) -> None:
        self.resumed_with: object | None = None

    def execute(self, *, thread_id: str, message, context, resume: object | None = None):
        self.resumed_with = resume
        signal_question = RuntimeSignal(
            type=AgentEventType.TASK_CONFIRMATION_REQUIRED,
            message="Waiting for the user: 是否将结果写入 wiki？",
            data={
                "interrupt": {
                    "question": "是否将结果写入 wiki？",
                    "options": [
                        {"label": "写入", "description": "走审批单元写入", "recommended": True},
                        {"label": "仅回答"},
                        "放弃",
                    ],
                    "required": True,
                }
            },
        )
        if resume is None:
            yield signal_question
            return
        yield RuntimeSignal(type=AgentEventType.FINAL_RESPONSE, message="已按你的选择完成")

    def close(self) -> None:
        return None


def test_agent_question_flow_via_api(tmp_path: Path):
    # ask_user_question 5+1 —— 挂起 -> GET question -> POST 回复 -> 续跑
    _prepare_committed_workspace(tmp_path)
    adapter = _QuestionCapableApiAdapter()
    manager = AgentRuntimeManager(tmp_path, adapter=adapter)
    client = TestClient(create_app(tmp_path, agent_runtime=manager))
    thread = client.post("/api/agent/threads").json()["thread_id"]

    started = client.post(
        "/api/agent/runs",
        json={"message": "分析 FOXP3", "thread_id": thread},
    )
    assert started.status_code == 202
    run_id = started.json()["run_id"]

    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        questioning = client.get(f"/api/agent/runs/{run_id}/question")
        if questioning.status_code == 200:
            break
        time.sleep(0.02)
    assert questioning.status_code == 200, questioning.text
    question = questioning.json()
    assert question["run_id"] == run_id
    assert question["question"] == "是否将结果写入 wiki？"
    # 选项对象透传到 API；字符串选项（旧载荷/脚本适配器）归一化成只有标签的选项。
    assert question["options"] == [
        {"label": "写入", "description": "走审批单元写入", "recommended": True},
        {"label": "仅回答", "description": "", "recommended": False},
        {"label": "放弃", "description": "", "recommended": False},
    ]

    run_before = client.get(f"/api/agent/runs/{run_id}").json()
    assert run_before["status"] == "waiting_confirmation"

    # 空回复（必答）被拒绝
    rejected = client.post(
        f"/api/agent/runs/{run_id}/question",
        json={"answers": []},
    )
    assert rejected.status_code == 422

    answered = client.post(
        f"/api/agent/runs/{run_id}/question",
        json={"answers": "仅回答"},
    )
    assert answered.status_code == 200, answered.text
    # 接口登记完答案就返回（run 回到 RUNNING），续跑段在执行器线程上完成。
    assert answered.json()["status"] == "running"
    finished = _wait_for_run(client, run_id, {AgentRunStatus.SUCCEEDED})
    assert finished["status"] == "succeeded"
    assert adapter.resumed_with == ["仅回答"]

    # 已回复后 GET question -> 404
    assert client.get(f"/api/agent/runs/{run_id}/question").status_code == 404
    # 已终态 run 再次回复 -> 409
    again = client.post(
        f"/api/agent/runs/{run_id}/question",
        json={"answers": "写入"},
    )
    assert again.status_code == 409

def test_kb_switch_by_path_creates_registers_and_syncs_state(tmp_path: Path):
    # 免重启按路径切库：支持新建并初始化新目录、自动登记并双写 state.json + databases.json
    _write_workspace(tmp_path)
    client = TestClient(create_app(tmp_path))
    target = tmp_path / "kb2"
    response = client.post(
        "/api/kbs/switch",
        json={"path": str(target), "create_if_missing": True, "auto_register": True},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "switched" and payload["requires_restart"] is False
    assert payload["path"] == str(target.resolve())
    assert payload["active"] == "kb2"
    assert (target / ".git").exists(), "目标目录应初始化为 git 知识库"
    state_path = Path(client.get("/api/settings").json()["paths"]["state"])
    state_doc = json.loads(state_path.read_text(encoding="utf-8"))
    assert state_doc["lastWorkspace"] == str(target.resolve())
    assert not (tmp_path / ".env").exists()
    # 相对路径 / 空路径被拒绝；老 /api/workspace/select 已退役
    assert client.post("/api/kbs/switch", json={"path": "kb3"}).status_code == 422
    assert client.post("/api/kbs/switch", json={"path": ""}).status_code == 422
    assert client.post("/api/workspace/select", json={"path": str(target)}).status_code == 404
    # 选择当前目录 -> unchanged
    same = client.post("/api/kbs/switch", json={"path": str(target)})
    assert same.status_code == 200 and same.json()["status"] == "unchanged"
    # 可移出列表且不删磁盘文件
    removed = client.delete("/api/kbs/kb2")
    assert removed.status_code == 200 and removed.json()["status"] == "removed"
    assert target.is_dir()


def test_kb_switch_initializes_current_uninitialized_root(tmp_path: Path):
    """P3 回归：以空目录启动应用时，选择当前目录并开启 create_if_missing 也必须初始化脚手架与默认 schema.md。"""
    empty_root = tmp_path / "fresh_empty_ws"
    empty_root.mkdir()
    client = TestClient(create_app(empty_root))
    assert not (empty_root / ".git").exists()
    response = client.post(
        "/api/kbs/switch",
        json={"path": str(empty_root), "create_if_missing": True},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "unchanged"
    assert payload["requires_restart"] is False
    assert (empty_root / ".git").exists()
    assert (empty_root / "schema.md").is_file()


def test_event_endpoints_redact_provider_secrets(tmp_path: Path, monkeypatch):
    """实测交接问题 E 的另一半：密钥经事件流直达前端。

    ``/events`` 与 ``/stream`` 过去把事件原样 dump 出去，而脱敏只用在 diagnostics 与
    run payload 上。provider 的报错文本会把 ``Authorization: Bearer …`` 和 API key 一
    起回显，于是密钥落进前端 DOM、截图与桌面日志。读侧脱敏也覆盖已经落库的历史行。
    """
    monkeypatch.setattr(settings, "openai_api_key", "sk-live-secret-key")
    manager = AgentRuntimeManager(tmp_path, adapter=_ApiAgentAdapter())
    client = TestClient(create_app(tmp_path, agent_runtime=manager))
    try:
        store = manager.store
        store.create_run(
            AgentRun(run_id="run_leak", thread_id="t_leak", input_message="x")
        )
        store.transition("run_leak", AgentRunStatus.RUNNING, message="Started.")
        bearer_leak = (
            "Error code: 401 - {'error': {'message': "
            "'Invalid Authorization: Bearer sk-live-secret-key'}}"
        )
        key_leak = (
            "Error code: 500 - {'error': {'message': 'upstream failure', "
            "'api_key': 'sk-live-secret-key'}}"
        )
        # 比脱敏助手的 1000 字截断更长：正文增量必须原样通过，否则脱敏会变成审查。
        long_delta = "证据" * 900
        store.append_event(
            "run_leak", AgentEventType.MESSAGE_DELTA, message=long_delta
        )
        store.append_event("run_leak", AgentEventType.ERROR, message=bearer_leak)
        store.finalize_run(
            "run_leak",
            AgentRunOutcome(
                status=AgentRunStatus.FAILED,
                message="Run failed.",
                error_type=AgentErrorType.SYSTEM,
                error_message=key_leak,
            ),
        )

        events = client.get("/api/agent/runs/run_leak/events")
        assert events.status_code == 200
        payload = events.json()

        # finalize_run 对 FAILED 还会补一条 ERROR，所以这里是两条：手写的那条（Bearer
        # 形态）与终态那条（裸 key 形态）。两条脱敏规则都要看得见。
        errors = [event for event in payload if event["type"] == "error"]
        assert len(errors) == 2
        assert all("sk-live-secret-key" not in event["message"] for event in errors)
        assert any("Bearer [REDACTED]" in event["message"] for event in errors)
        assert any("'api_key': '[REDACTED]'" in event["message"] for event in errors)

        terminal = next(
            event
            for event in payload
            if event["type"] == "run_status" and event["data"].get("terminal")
        )
        assert "sk-live-secret-key" not in terminal["data"]["error_message"]
        assert "[REDACTED]" in terminal["data"]["error_message"]

        delta = next(
            event for event in payload if event["type"] == "message_delta"
        )
        assert delta["message"] == long_delta

        streamed = client.get("/api/agent/runs/run_leak/stream")
        assert streamed.status_code == 200
        assert "sk-live-secret-key" not in streamed.text
        assert "Bearer [REDACTED]" in streamed.text
        assert long_delta in streamed.text
    finally:
        manager.close()
