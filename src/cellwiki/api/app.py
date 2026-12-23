# =============================================================================
# FastAPI 产品 API —— CellWiki 桌面应用的 HTTP 接口层（工作区版）
# =============================================================================
# 提供工作区版产品 API：系统管理、设置、项目树浏览、Markdown 页面读取、
# 智能体线程与运行管理、事件流。旧治理端点（来源、变更集、审批、任务、
# 搜索/查询、扩展）已移除；工作区目录浏览 API 与待确认 diff 审批端点
# 由本模块提供。
# =============================================================================

"""FastAPI Product API for the workspace-based CellWiki application."""

from __future__ import annotations

import asyncio
import html
import json
import os
import re
import threading
import time
import uuid
from contextlib import contextmanager
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Callable, Literal

from fastapi import (
    FastAPI,
    File,
    HTTPException,
    Query,
    Request,
    UploadFile,
    status,
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, Response, StreamingResponse
from pydantic import AliasChoices, BaseModel, ConfigDict, Field

from cellwiki.config import Settings, settings
from cellwiki.api.reader import WikiReader
from cellwiki.api.annotation import create_annotation_router
from cellwiki.services.annotation_support import AnnotationSupportService
from cellwiki.services.kb_registry import (
    KnowledgeBaseError,
    KnowledgeBaseNotFoundError,
    active_database,
    find_database_by_path,
    list_databases,
    register_database,
    resolve_database_workspace,
    set_active_database,
    suggest_database_name,
    unregister_database,
)
from cellwiki.api.errors import create_error_router
from cellwiki.api.retention import create_retention_router
from cellwiki.api.security import DesktopTokenMiddleware
from cellwiki.domain.contracts import WikiAgentContext
from cellwiki.domain.jobs import BackgroundJob, BackgroundJobKind
from cellwiki.domain.model_providers import ModelSelection, ProviderModel
from cellwiki.domain.runs import (
    AgentEvent,
    AgentEventType,
    AgentRun,
    AgentRunStatus,
    RunBudget,
)
from cellwiki.services.attachment_store import (
    AttachmentFileStore,
    MAX_ATTACHMENTS_PER_UPLOAD,
)
from cellwiki.services.background_jobs import (
    JobNotFoundError,
    Pdf2MdNotConfiguredError,
)
from cellwiki.services.pdf2md_env import Pdf2MdEnvironmentManager
from cellwiki.services.agent_runtime import (
    AgentRuntimeBusyError,
    AgentRuntimeManager,
    InvalidRunTransitionError,
    AgentRunInProgressError,
    is_retryable_run,
)
from cellwiki.services.checkpoints import CheckpointMissingError, checkpoint_file_bytes
from cellwiki.services.environment import EnvironmentSettingsService
from cellwiki.services.model_catalog import (
    ModelCatalogError,
    ModelCatalogService,
    ProviderNotFoundError,
)
from cellwiki.services.settings_store import (
    SettingsScope,
    SettingsStore,
    SettingsValidationError,
)
from cellwiki.services.path_guard import PathGuardError, validate_workspace_path
from cellwiki.services.runtime_store import RuntimeStore, ThreadDeletionBlockedError
from cellwiki.services.agent_memory import (
    MEMORY_INDEX_FILE,
    MEMORY_SUMMARY_FILE,
    WorkspaceMemoryStore,
)
from cellwiki.domain.memory import MemoryJobStatus
from cellwiki.services.agent_memory_jobs import MemoryJobStore
from cellwiki.services.agent_memory_merge import (
    MemoryConsolidationService,
    MemoryMergeUnavailable,
)


# checkpoint 缺失是**永久性**拒绝——载体里没有该 run 的
# 图状态，「继续」不可能成功，正确的出路是 retry（清状态 + 从有界 transcript 重放）。
# 而同一个端点的门禁冲突 409 是**可重试**拒绝。两者 HTTP 状态相同、消息都是英文，
# 前端只能靠这个稳定码区分：否则要么把死结的「继续」按钮还回来，要么在门禁冲突时
# 误摘按钮。码是契约，消息文案不是。
CHECKPOINT_MISSING_CODE = "checkpoint_missing"


# ===========================================================================
# 请求/响应模型 —— 定义所有 API 端点的输入输出格式
# ===========================================================================

# ---- 设置更新请求（支持全局与工作区两层部分更新及重置）----
class SettingsUpdateRequest(BaseModel):
    """Partial settings update targeting global `~/.cellwiki/settings.json` or workspace override."""

    model_config = ConfigDict(populate_by_name=True)

    scope: SettingsScope = "global"
    reset_keys: list[str] = Field(default_factory=list)
    default_model: str | None = Field(default=None, max_length=400)
    vlm_model: dict[str, Any] | str | None = Field(
        default=None,
        validation_alias=AliasChoices("vlmModel", "vlm_model"),
    )
    log_level: str | None = Field(default=None, max_length=20)
    app_language: str | None = Field(default=None, max_length=10)
    ui_theme: str | None = Field(default=None, max_length=40)
    ui_editor: str | None = Field(default=None, max_length=512)
    enable_external_research: bool | None = None
    agent_context_max_tokens: int | None = Field(
        default=None, ge=8_000, le=2_000_000
    )
    agent_context_retained_tokens: int | None = Field(
        default=None, ge=4_000, le=200_000
    )
    agent_max_model_calls: int | None = Field(default=None, ge=1, le=5000)
    agent_run_max_seconds: int | None = Field(default=None, ge=60, le=86_400)
    agent_memory_enabled: bool | None = None
    agent_memory_generate: bool | None = None
    agent_memory_use: bool | None = None
    agent_memory_auto_extract: bool | None = None
    agent_memory_debounce_minutes: int | None = Field(default=None, ge=1, le=720)
    agent_memory_min_idle_hours: int | None = Field(default=None, ge=1, le=720)
    agent_memory_max_age_days: int | None = Field(default=None, ge=1, le=3650)
    agent_memory_max_threads_per_scan: int | None = Field(default=None, ge=1, le=100)
    agent_memory_extract_concurrency: int | None = Field(default=None, ge=1, le=8)
    agent_memory_daily_extractions: int | None = Field(default=None, ge=1, le=500)
    auto_accept_pending_diffs: bool | None = None
    converters: dict[str, Any] | None = None
    research: dict[str, Any] | None = None


class ConverterTestRequest(BaseModel):
    """Optional unsaved path overrides for static pdf2md converter validation."""

    model_config = ConfigDict(populate_by_name=True)

    python_path: str | None = Field(
        default=None,
        validation_alias=AliasChoices("pythonPath", "python_path"),
        max_length=4096,
    )
    pipeline_path: str | None = Field(
        default=None,
        validation_alias=AliasChoices("pipelinePath", "pipeline_path"),
        max_length=4096,
    )
    retry_path: str | None = Field(
        default=None,
        validation_alias=AliasChoices("retryPath", "retry_path"),
        max_length=4096,
    )


class Pdf2MdJobSubmitRequest(BaseModel):
    """Request payload for submitting a background pdf2md conversion job."""

    model_config = ConfigDict(populate_by_name=True)

    source_id: str = Field(
        min_length=1,
        max_length=128,
        validation_alias=AliasChoices("sourceId", "source_id"),
    )
    resume: bool = False


class Pdf2MdInstallRequest(BaseModel):
    """Request payload for installing the managed isolated pdf2md environment."""

    model_config = ConfigDict(populate_by_name=True)

    use_hf_mirror: bool = Field(
        default=False,
        validation_alias=AliasChoices("useHfMirror", "use_hf_mirror"),
    )
    device: Literal["cpu", "cuda"] = "cpu"
    pre_download_models: bool = Field(
        default=True,
        validation_alias=AliasChoices("preDownloadModels", "pre_download_models"),
    )
    auto_enable: bool = Field(
        default=True,
        validation_alias=AliasChoices("autoEnable", "auto_enable"),
    )


# ---- 设置测试请求（仅用于连接测试，不持久化）----
class SettingsTestRequest(BaseModel):
    """A transient provider draft used only for a bounded connection test."""

    openai_base_url: str = Field(default="", max_length=2000)
    openai_model: str = Field(min_length=1, max_length=300)
    openai_api_protocol: str | None = Field(default=None, max_length=40)
    openai_api_key: str | None = Field(default=None, max_length=4000)


# ---- 供应商目录请求（目录 CRUD；key 只写不读）----
class ProviderModelDraft(BaseModel):
    """供应商目录里一个模型条目的 API 形状。"""

    id: str = Field(min_length=1, max_length=300)
    display_name: str | None = Field(default=None, max_length=120)
    enabled: bool = True
    max_input_tokens: int | None = Field(default=None, ge=8_000, le=2_000_000)


class ProviderCreateRequest(BaseModel):
    """新建供应商；`provider_id` 缺省时由 name 生成 slug。"""

    provider_id: str | None = Field(default=None, max_length=64)
    name: str = Field(min_length=1, max_length=120)
    base_url: str = Field(default="", max_length=2000)
    protocol: str = Field(default="chat_completions", max_length=40)
    enabled: bool = True
    models: list[ProviderModelDraft] = Field(default_factory=list)
    request_overrides: dict[str, object] = Field(default_factory=dict)
    api_key: str | None = Field(default=None, max_length=4000)
    api_key_env: str | None = Field(default=None, max_length=128)


class ProviderUpdateRequest(BaseModel):
    """部分更新供应商；`api_key=None` 表示保留已存密钥。"""

    name: str | None = Field(default=None, max_length=120)
    base_url: str | None = Field(default=None, max_length=2000)
    protocol: str | None = Field(default=None, max_length=40)
    enabled: bool | None = None
    models: list[ProviderModelDraft] | None = None
    request_overrides: dict[str, object] | None = None
    api_key: str | None = Field(default=None, max_length=4000)
    api_key_env: str | None = Field(default=None, max_length=128)
    clear_api_key: bool = False


class ProviderDefaultRequest(BaseModel):
    """设置（provider_id/model_id 均非空）或清除（均为空）全局/工作区默认模型选择。"""

    provider_id: str | None = Field(default=None, max_length=64)
    model_id: str | None = Field(default=None, max_length=300)
    scope: SettingsScope = "global"


class ProviderFetchDraftRequest(BaseModel):
    """未保存供应商草稿的 /models 拉取请求；key 只随本次请求发往草稿 base_url。"""

    base_url: str = Field(default="", max_length=2000)
    protocol: str = Field(default="chat_completions", max_length=40)
    api_key: str | None = Field(default=None, max_length=4000)
    api_key_env: str | None = Field(default=None, max_length=128)


class ProviderTestRequest(BaseModel):
    """连接探测的可选目标；省略 model_id 时测第一个启用模型。"""

    model_id: str | None = Field(default=None, max_length=300)


# ---- 智能体运行请求 ----
class AnswerQuestionRequest(BaseModel):
    """ask_user_question 5+1 回复：string | array + 超时标记。"""

    answers: str | list[str] | None = None
    timed_out: bool = False


class MemoryUpdateRequest(BaseModel):
    """Panel edit of one memory body: writes through the store."""

    body: str = Field(max_length=20_000)
    reenable_auto_update: bool = False


class WorkspaceEditRequest(BaseModel):
    """APP 受控编辑：md/txt 内容保存（走合成 run + pending diff 审批）。"""
    path: str = Field(min_length=1, max_length=4096)
    content: str = Field(max_length=400_000)

class KnowledgeBaseRegisterRequest(BaseModel):
    """注册命名知识库。"""

    name: str = Field(min_length=1, max_length=64)
    path: str = Field(min_length=1, max_length=4096)
    description: str = Field(default="", max_length=500)
    set_active: bool = False
    initialize: bool = False


class KnowledgeBaseSwitchRequest(BaseModel):
    """热切换知识库（按注册名或绝对路径，免重启生效）。"""

    name: str | None = Field(default=None, max_length=64)
    path: str | None = Field(default=None, max_length=4096)
    create_if_missing: bool = False
    auto_register: bool = False


class AgentRunRequest(BaseModel):
    """Natural-language Product API input; routing stays inside the Agent."""

    message: str = Field(min_length=1, max_length=100_000)
    thread_id: str | None = Field(default=None, max_length=128)   # 对话线程 ID
    project_id: str = Field(default="cellwiki", max_length=128)
    source_id: str | None = Field(default=None, max_length=256)
    page_id: str | None = Field(default=None, max_length=256)
    selected_text: str | None = Field(default=None, max_length=4000)  # 用户选中的文本
    attachment_ids: list[str] = Field(default_factory=list)       # 线程附件（临时 Agent 上下文）
    # 幂等提交键。重试同一次提交（网络抖动/重复点击）带上同一个
    # request_id，服务端命中既有 run 并原样返回；省略则每次提交都新建 run。
    request_id: str | None = Field(default=None, max_length=128)
    # 省略即 None -> 运行时回退 settings（AGENT_MAX_MODEL_CALLS，
    # 未设置时再回退 AGENT_MAX_TOOL_STEPS / AGENT_RUN_MAX_SECONDS）。
    # 曾写成 default_factory=RunBudget，把 100/7200 硬编码进 API 边界，配置覆盖成为死路径。
    budget: RunBudget | None = None                               # 运行预算
    # 供应商目录选择（provider_id + model_id）。缺省 = 目录默认选择，目录
    # 也没有时回退 legacy .env 单供应商链。解析在 API 层完成，执行者按 run
    # 记录快照重建模型。
    model: ModelSelection | None = None


# ===========================================================================
# create_app —— 创建 FastAPI 应用实例
# 组装所有路由、中间件和服务依赖，返回配置好的 FastAPI 应用。
# 智能体运行时延迟加载：仅在首次使用智能体端点时创建。
# ===========================================================================
def create_app(
    project_root: Path | None = None,
    *,
    env_root: Path | None = None,
    config_dir: Path | None = None,
    agent_runtime: AgentRuntimeManager | None = None,
    local_token: str | None = None,
    annotation_token: str | None = None,
    shutdown_callback: Callable[[], None] | None = None,
    static_dir: Path | None = None,
) -> FastAPI:
    """构造产品 API 应用：路由、桌面令牌中间件与延迟加载的 Agent 运行时。

    ``agent_runtime`` 显式传入时直接使用（测试/嵌入方），否则按项目根延迟构造。
    """
    if project_root is not None:
        root = Path(project_root).resolve()
    else:
        env_workspace = os.getenv("PROJECT_ROOT", "").strip()
        if env_workspace:
            root = Path(env_workspace).expanduser().resolve()
        else:
            state_ws = SettingsStore(config_dir=config_dir).read_state().last_workspace
            active_kb = active_database(config_dir=config_dir)
            if state_ws and Path(state_ws).is_dir():
                root = Path(state_ws).expanduser().resolve()
            elif active_kb is not None and active_kb.path.is_dir():
                root = active_kb.path
            else:
                root = Path(settings.workspace_root).resolve()

    reader = WikiReader(root)
    legacy_roots: list[Path] = []
    if env_root is not None:
        legacy_roots.append(Path(env_root).resolve())
    if root not in legacy_roots:
        legacy_roots.append(root)
    if project_root is None and settings.project_root.resolve() not in legacy_roots:
        legacy_roots.append(settings.project_root.resolve())

    settings_store = SettingsStore(
        workspace_root=root,
        config_dir=config_dir,
        legacy_roots=legacy_roots,
    )

    def active_settings() -> Settings:
        return settings_store.effective_runtime_settings()

    environment = EnvironmentSettingsService(root)
    model_catalog = ModelCatalogService(settings_store=settings_store)
    # 智能体运行时（延迟加载）
    runtime = agent_runtime
    runtime_lock = threading.Lock()
    owns_runtime = agent_runtime is None         # 是否拥有运行时（用于关闭）
    attachment_files = AttachmentFileStore(root)  # 线程附件文件存储

    # 延迟创建智能体运行时，仅在首次使用智能体端点时加载
    def get_agent_runtime() -> AgentRuntimeManager:
        """Create the model-bearing runtime only when an Agent endpoint is first used."""
        nonlocal runtime
        if runtime is not None:
            return runtime
        with runtime_lock:
            if runtime is None:
                try:
                    runtime = AgentRuntimeManager(
                        root,
                        model_catalog=model_catalog,
                        settings_store=settings_store,
                    )
                except AgentRuntimeBusyError as error:
                    raise HTTPException(
                        status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                        detail=str(error),
                    ) from None
        return runtime

    app = FastAPI(title="CellWiki Product API", version="0.1.0")
    @contextmanager
    def annotation_guard():
        from cellwiki.services.annotation_support import AnnotationUnavailable

        if not runtime_lock.acquire(blocking=False):
            raise AnnotationUnavailable("KNOWLEDGE_BUSY")
        try:
            if runtime is None:
                yield
            else:
                with runtime.annotation_read_guard():
                    yield
        finally:
            runtime_lock.release()

    def _resolve_annotation_service(kb_name: str | None) -> AnnotationSupportService:
        if kb_name:
            target = resolve_database_workspace(
                kb=kb_name,
                fallback_to_active=False,
                config_dir=config_dir,
            )
            guard = annotation_guard if target == root else None
            return AnnotationSupportService(target, maintenance_guard=guard)
        return AnnotationSupportService(root, maintenance_guard=annotation_guard)

    app.include_router(create_annotation_router(
        AnnotationSupportService(root, maintenance_guard=annotation_guard),
        annotation_token if annotation_token is not None else os.getenv("CELLWIKI_ANNOTATION_API_TOKEN", settings.cellwiki_annotation_api_token),
        service_resolver=_resolve_annotation_service,
    ))
    effective_desktop_token = (
        local_token if local_token is not None else os.getenv("CELLWIKI_DESKTOP_TOKEN", "")
    )
    is_packaged_desktop = (
        os.getenv("CELLWIKI_PACKAGED", "").strip().lower() in {"1", "true", "yes"}
    )
    # 空 token 表示浏览器开发模式；Tauri 开发态带 token 但不设 CELLWIKI_PACKAGED=1；
    # 打包桌面构建始终同时注入随机 token 与 CELLWIKI_PACKAGED=1。
    app.add_middleware(
        DesktopTokenMiddleware,
        token=effective_desktop_token,
    )
    # CORS 配置：打包态仅放行 Tauri 桌面来源；Tauri 开发态仅额外放行 Vite 5173 源；
    # 浏览器本地开发（无 token）放行本机环回动态端口。
    cors_origins = [
        "http://tauri.localhost",
        "https://tauri.localhost",
        "tauri://localhost",
    ]
    if not is_packaged_desktop:
        cors_origins.extend(
            [
                "http://127.0.0.1:5173",       # Vite 开发服务器（含 Tauri desktop:dev）
                "http://localhost:5173",
            ]
        )
        if not effective_desktop_token:
            cors_origins.extend(
                [
                    "http://127.0.0.1:15173",  # Isolated Playwright workbench
                    "http://localhost:15173",
                ]
            )
    app.add_middleware(
        CORSMiddleware,
        allow_origins=cors_origins,
        allow_origin_regex=(
            None
            if (effective_desktop_token or is_packaged_desktop)
            else r"^https?://(?:127\.0\.0\.1|localhost):\d+$"
        ),
        allow_credentials=False,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # ==================== 健康检查 ====================
    @app.get("/health")
    def health_legacy() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    # ==================== 系统管理 ====================
    @app.get("/api/system/info")
    def system_info() -> dict[str, str | bool]:
        """Expose non-secret runtime diagnostics for the desktop recovery view."""
        paths = getattr(app.state, "application_paths", None)
        logs_dir = (
            str(paths.logs_dir)
            if paths is not None and getattr(paths, "logs_dir", None)
            else str(root / "logs")
        )
        return {
            "status": "ok",
            "packaged": bool(local_token or os.getenv("CELLWIKI_DESKTOP_TOKEN")),
            "project_root": str(root),
            "logs_dir": logs_dir,
        }

    @app.post("/api/system/shutdown", status_code=status.HTTP_202_ACCEPTED)
    def shutdown() -> dict[str, str]:
        """Request a graceful uvicorn stop after in-flight atomic requests finish."""
        if shutdown_callback is None:
            raise HTTPException(status_code=409, detail="runtime shutdown is managed externally")
        if runtime is not None:
            runtime.close()
        shutdown_callback()
        return {"status": "stopping"}

    # ==================== 设置管理 ====================
    @app.get("/api/settings")
    def get_settings() -> dict:
        """Expose non-secret merged settings with global/workspace layers and provenance."""
        try:
            return settings_store.public_settings()
        except SettingsValidationError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

    def _apply_settings_update(request: SettingsUpdateRequest) -> dict:
        raw_fields = request.model_dump(exclude_unset=True)
        scope = raw_fields.pop("scope", request.scope)
        reset_keys = raw_fields.pop("reset_keys", request.reset_keys)
        # Drop explicit None values unless clearing global default_model or vlm_model
        patch: dict[str, object] = {}
        for key, value in raw_fields.items():
            if value is None and key not in {"default_model", "vlm_model"}:
                continue
            patch[key] = value
        try:
            settings_store.update_settings(patch, scope=scope, reset_keys=reset_keys)
        except AgentRuntimeBusyError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        return {
            **settings_store.public_settings(),
            "restart_required": False,
        }

    @app.post("/api/settings")
    def update_settings(request: SettingsUpdateRequest) -> dict:
        """Persist settings into global or workspace settings.json (hot-applied next run)."""
        return _apply_settings_update(request)

    @app.put("/api/settings")
    def put_settings(request: SettingsUpdateRequest) -> dict:
        """Update settings into global or workspace settings.json (hot-applied next run)."""
        return _apply_settings_update(request)

    @app.patch("/api/settings")
    def patch_settings(request: SettingsUpdateRequest) -> dict:
        """Partial update alias for `/api/settings`."""
        return _apply_settings_update(request)

    @app.post("/api/settings/test")
    def test_settings(request: SettingsTestRequest) -> dict:
        """Test a draft against the provider without writing it to disk."""
        try:
            return environment.test_connection(**request.model_dump())
        except (ValueError, RuntimeError) as error:
            return {"ok": False, "message": str(error)}

    @app.post("/api/settings/test-converter")
    def test_converter_settings(
        request: ConverterTestRequest | None = None,
    ) -> dict:
        """Statically validate configured or draft pdf2md converter paths."""
        try:
            return settings_store.test_pdf2md_converter(
                python_path=request.python_path if request is not None else None,
                pipeline_path=request.pipeline_path if request is not None else None,
                retry_path=request.retry_path if request is not None else None,
            )
        except SettingsValidationError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

    @app.get("/api/converters/pdf2md/status")
    def get_pdf2md_env_status() -> dict:
        """Inspect managed pdf2md venv status, disk footprint, uv availability, and resolution."""
        cfg = settings_store.resolve_effective().effective.converters.pdf2md
        active_setup: BackgroundJob | None = None
        if runtime is not None:
            active_setup = runtime.job_manager.has_active_job(
                BackgroundJobKind.PDF2MD_SETUP
            )
        env_mgr = Pdf2MdEnvironmentManager(settings_store.config_dir)
        payload = env_mgr.status(cfg, active_setup_job=active_setup)
        payload["active_job"] = (
            active_setup.model_dump(mode="json") if active_setup is not None else None
        )
        return payload

    @app.post("/api/converters/pdf2md/install", status_code=status.HTTP_202_ACCEPTED)
    def install_pdf2md_env(request: Pdf2MdInstallRequest | None = None) -> dict:
        """Install the managed pdf2md venv and pre-download models in a background job."""
        opts = request or Pdf2MdInstallRequest()
        try:
            settings_store.update_settings(
                {"converters": {"pdf2md": {"use_hf_mirror": opts.use_hf_mirror}}},
                scope="global",
            )
        except (SettingsValidationError, ValueError) as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

        job_manager = get_agent_runtime().job_manager

        def _setup_runner(on_progress, cancel_event):
            env_mgr = Pdf2MdEnvironmentManager(settings_store.config_dir)
            result = env_mgr.install(
                use_hf_mirror=opts.use_hf_mirror,
                device=opts.device,
                pre_download_models=opts.pre_download_models,
                progress_callback=on_progress,
                cancel_event=cancel_event,
            )
            if opts.auto_enable:
                settings_store.update_settings(
                    {
                        "converters": {
                            "pdf2md": {
                                "enabled": True,
                                "use_hf_mirror": opts.use_hf_mirror,
                            }
                        }
                    },
                    scope="global",
                )
            return result

        try:
            job = job_manager.submit_pdf2md_setup(
                _setup_runner,
                params={
                    "use_hf_mirror": opts.use_hf_mirror,
                    "device": opts.device,
                    "pre_download_models": opts.pre_download_models,
                    "auto_enable": opts.auto_enable,
                },
            )
            return job.model_dump(mode="json")
        except RuntimeError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/converters/pdf2md/uninstall", status_code=status.HTTP_200_OK)
    def uninstall_pdf2md_env() -> dict:
        """Remove the managed pdf2md venv and isolated model cache."""
        if runtime is not None:
            conflict = runtime.job_manager.has_active_job(
                (BackgroundJobKind.PDF2MD, BackgroundJobKind.PDF2MD_SETUP)
            )
            if conflict is not None:
                raise HTTPException(
                    status_code=409,
                    detail=(
                        f"Cannot uninstall pdf2md environment while job {conflict.job_id} "
                        f"({conflict.kind.value}, {conflict.status.value}) is active."
                    ),
                )
        env_mgr = Pdf2MdEnvironmentManager(settings_store.config_dir)
        result = env_mgr.uninstall()
        cfg = settings_store.resolve_effective().effective.converters.pdf2md
        if not cfg.python_path.strip() and cfg.enabled:
            settings_store.update_settings(
                {"converters": {"pdf2md": {"enabled": False}}},
                scope="global",
            )
        return result

    # ==================== 工作区记忆 ====================
    def _memory_store() -> WorkspaceMemoryStore:
        """Memory artifacts of the current workspace, sharing the runtime DB."""
        from cellwiki.services.runtime_store import RuntimeStore

        runtime_store = RuntimeStore(root, backfill=False)
        return WorkspaceMemoryStore(root, runtime_store.path)

    def _memory_payload(store: WorkspaceMemoryStore, entry) -> dict:
        return {
            "memory_id": entry.memory_id,
            "kind": entry.kind.value,
            "topic_family": entry.topic_family.value,
            "title": entry.title,
            "file_name": entry.file_name,
            "origin_thread_id": entry.origin_thread_id,
            "origin_run_id": entry.origin_run_id,
            "source_refs": list(entry.source_refs),
            "user_edited": entry.user_edited,
            "auto_update": entry.auto_update,
            "updated_at": entry.updated_at.isoformat(),
        }

    memory_view_files = (MEMORY_SUMMARY_FILE, MEMORY_INDEX_FILE)

    def _memory_view_payload(store: WorkspaceMemoryStore, file_name: str) -> dict:
        path = (
            store.summary_path()
            if file_name == MEMORY_SUMMARY_FILE
            else store.index_path()
        )
        try:
            updated_at = datetime.fromtimestamp(
                path.stat().st_mtime, tz=UTC
            ).isoformat()
            exists = True
        except OSError:
            updated_at = None
            exists = False
        return {
            "file_name": file_name,
            "read_only": True,
            "exists": exists,
            "updated_at": updated_at,
        }

    @app.get("/api/memory")
    def list_memory() -> dict:
        """List workspace memories, derived views and scheduler status."""

        store = _memory_store()
        entry_records = store.list_entries()
        entries = [_memory_payload(store, entry) for entry in entry_records]
        views = [
            _memory_view_payload(store, file_name)
            for file_name in memory_view_files
        ]
        jobs = MemoryJobStore(store.runtime_db, store.workspace_root).list_jobs()
        pending_jobs = [
            job for job in jobs if job.status is MemoryJobStatus.PENDING
        ]
        leased_jobs = [
            job for job in jobs if job.status is MemoryJobStatus.LEASED
        ]
        failed_jobs = [
            job for job in jobs if job.status is MemoryJobStatus.FAILED
        ]
        pending_candidates = len(store.list_candidates())
        next_job_at = min(
            (job.available_at for job in pending_jobs),
            default=None,
        )
        last_job = max(jobs, key=lambda job: job.updated_at, default=None)
        last_consolidated_at = max(
            (entry.updated_at for entry in entry_records),
            default=None,
        )
        cfg = active_settings()
        return {
            "entries": entries,
            "count": len(entries),
            "views": views,
            "status": {
                "enabled": cfg.agent_memory_enabled,
                "auto_extract": cfg.agent_memory_auto_extract,
                "min_idle_hours": cfg.agent_memory_min_idle_hours,
                "debounce_minutes": cfg.agent_memory_debounce_minutes,
                "daily_extractions": cfg.agent_memory_daily_extractions,
                "pending_candidates": pending_candidates,
                "jobs_pending": len(pending_jobs),
                "jobs_leased": len(leased_jobs),
                "jobs_failed": len(failed_jobs),
                "next_job_at": (
                    next_job_at.isoformat() if next_job_at is not None else None
                ),
                "last_job_status": (
                    last_job.status.value if last_job is not None else None
                ),
                "last_job_error": (
                    last_job.last_error if last_job is not None else ""
                ),
                "last_job_updated_at": (
                    last_job.updated_at.isoformat()
                    if last_job is not None
                    else None
                ),
                "last_consolidated_at": (
                    last_consolidated_at.isoformat()
                    if last_consolidated_at is not None
                    else None
                ),
            },
        }

    @app.get("/api/memory/views/{view_name}")
    def read_memory_view(view_name: str) -> dict:
        """Read one fixed, read-only memory view."""

        if view_name not in memory_view_files:
            raise HTTPException(status_code=404, detail="memory view not found")
        store = _memory_store()
        path = (
            store.summary_path()
            if view_name == MEMORY_SUMMARY_FILE
            else store.index_path()
        )
        try:
            content = path.read_text(encoding="utf-8")
            updated_at = datetime.fromtimestamp(
                path.stat().st_mtime, tz=UTC
            ).isoformat()
        except OSError:
            raise HTTPException(
                status_code=404, detail="memory view not generated"
            ) from None
        return {
            "file_name": view_name,
            "read_only": True,
            "exists": True,
            "updated_at": updated_at,
            "content": content,
        }

    @app.get("/api/memory/{memory_id}")
    def read_memory(memory_id: str) -> dict:
        store = _memory_store()
        entry = store.get_entry(memory_id)
        if entry is None:
            raise HTTPException(status_code=404, detail="memory entry not found")
        payload = _memory_payload(store, entry)
        payload["body"] = store.read_entry_body(entry.file_name)
        return payload

    @app.post("/api/memory/consolidate")
    def consolidate_memory() -> dict:
        """Run the single-writer consolidation pass on demand."""

        if not active_settings().agent_memory_enabled:
            raise HTTPException(
                status_code=409, detail="workspace memory is disabled"
            )
        store = _memory_store()
        try:
            entries = MemoryConsolidationService(store, model_catalog).consolidate()
        except MemoryMergeUnavailable as error:
            raise HTTPException(status_code=422, detail=str(error)) from error
        return {
            "consolidated": len(entries),
            "entries": [_memory_payload(store, entry) for entry in entries],
        }

    @app.delete("/api/memory/sources/{source}")
    def delete_memory_source(source: str) -> dict:
        """Delete active entries and candidates attributable to one source."""

        entries, candidates = _memory_store().delete_by_source(source)
        return {
            "source": source,
            "deleted_entries": entries,
            "deleted_candidates": candidates,
        }

    @app.put("/api/memory/{memory_id}")
    def update_memory(memory_id: str, request: MemoryUpdateRequest) -> dict:
        """Panel edit: one body write through the store so derived_hash stays valid."""

        store = _memory_store()
        entry = store.get_entry(memory_id)
        if entry is None:
            raise HTTPException(status_code=404, detail="memory entry not found")
        derived = store.write_entry_file(entry, request.body)
        store.upsert_entry(
            memory_id=entry.memory_id,
            kind=entry.kind,
            topic_family=entry.topic_family,
            title=entry.title,
            file_name=entry.file_name,
            derived_hash=derived,
            user_edited=not request.reenable_auto_update,
            auto_update=request.reenable_auto_update or entry.auto_update,
        )
        updated = store.get_entry(memory_id)
        assert updated is not None
        payload = _memory_payload(store, updated)
        payload["body"] = store.read_entry_body(updated.file_name)
        return payload

    @app.delete("/api/memory/{memory_id}", status_code=status.HTTP_200_OK)
    def delete_memory(memory_id: str) -> dict:
        """Delete one memory entry plus its file; never touches formal knowledge."""

        store = _memory_store()
        if store.get_entry(memory_id) is None:
            raise HTTPException(status_code=404, detail="memory entry not found")
        store.delete_entry(memory_id)
        return {"deleted": memory_id}

    # ==================== 供应商目录（免重启生效）====================
    def _catalog_response() -> dict:
        return model_catalog.public_view()

    def _catalog_http_error(error: Exception) -> HTTPException:
        # ValueError 涵盖 pydantic ValidationError（域合约校验失败）与
        # ModelCatalogError；ProviderNotFoundError 单独映射 404。
        if isinstance(error, ProviderNotFoundError):
            return HTTPException(status_code=404, detail=str(error))
        return HTTPException(status_code=422, detail=str(error))

    @app.get("/api/model-providers")
    def list_model_providers() -> dict:
        """Sanitized provider catalog: never includes key material."""
        return _catalog_response()

    @app.post("/api/model-providers", status_code=status.HTTP_201_CREATED)
    def create_model_provider(request: ProviderCreateRequest) -> dict:
        try:
            provider = model_catalog.create_provider(
                name=request.name,
                base_url=request.base_url,
                protocol=request.protocol,
                enabled=request.enabled,
                models=[ProviderModel(**item.model_dump()) for item in request.models],
                request_overrides=dict(request.request_overrides),
                api_key=request.api_key,
                api_key_env=request.api_key_env,
                provider_id=request.provider_id,
            )
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return {"created_id": provider.id, **_catalog_response()}

    # 注意：default-selection 必须先于 /{provider_id} 路由注册——FastAPI 按
    # 注册顺序匹配，静态段不自动优先。
    @app.put("/api/model-providers/default-selection")
    def set_default_model_provider(request: ProviderDefaultRequest) -> dict:
        selection = None
        if request.provider_id and request.model_id:
            selection = ModelSelection(
                provider_id=request.provider_id, model_id=request.model_id
            )
        try:
            model_catalog.set_default_selection(selection, scope=request.scope)
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return _catalog_response()

    @app.put("/api/model-providers/{provider_id}")
    def update_model_provider(provider_id: str, request: ProviderUpdateRequest) -> dict:
        try:
            models = (
                [ProviderModel(**item.model_dump()) for item in request.models]
                if request.models is not None
                else None
            )
            model_catalog.update_provider(
                provider_id,
                name=request.name,
                base_url=request.base_url,
                protocol=request.protocol,
                enabled=request.enabled,
                models=models,
                request_overrides=request.request_overrides,
                api_key=request.api_key,
                api_key_env=request.api_key_env,
                clear_api_key=request.clear_api_key,
            )
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return _catalog_response()

    @app.delete("/api/model-providers/{provider_id}")
    def delete_model_provider(provider_id: str) -> dict:
        try:
            model_catalog.delete_provider(provider_id)
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return _catalog_response()

    @app.post("/api/model-providers/{provider_id}/test")
    def test_model_provider(
        provider_id: str, request: ProviderTestRequest | None = None
    ) -> dict:
        """Bounded connection probe using the provider's stored configuration.

        带 model_id 时只探测该模型（模型行上的逐个测试走这条）；省略则探测第一个
        启用模型（供应商级测试）。
        """
        try:
            return model_catalog.test_provider(
                provider_id, model_id=(request.model_id if request else None)
            )
        except ValueError as error:
            raise _catalog_http_error(error) from None
        except RuntimeError as error:
            return {"ok": False, "message": str(error)}

    @app.post("/api/model-providers/fetch-models")
    def fetch_draft_model_provider_models(request: ProviderFetchDraftRequest) -> dict:
        """Proxy a not-yet-saved provider draft's `/models`.

        与 `/api/settings/test` 同级的草稿信任边界：key 只在本次请求内存中
        消费、只发往请求里的 base_url、不落盘也不回显。
        """
        try:
            models = model_catalog.fetch_models_draft(
                base_url=request.base_url,
                protocol=request.protocol,
                api_key=request.api_key or "",
                api_key_env=request.api_key_env,
            )
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return {"models": models}

    @app.post("/api/model-providers/{provider_id}/fetch-models")
    def fetch_model_provider_models(provider_id: str) -> dict:
        """Proxy `{base_url}/models` for one provider; the key never leaves the backend."""
        try:
            models = model_catalog.fetch_models(provider_id)
        except ValueError as error:
            raise _catalog_http_error(error) from None
        return {"models": models}
    # ==================== 项目与页面（工作区浏览）====================
    @app.get("/api/projects/{project_id}/tree")
    def project_tree(project_id: str) -> list[dict]:
        if project_id != "cellwiki":
            raise HTTPException(status_code=404, detail="project not found")
        return reader.tree()

    @app.get("/api/pages/{page_id}")
    def page(page_id: str) -> dict:
        try:
            return reader.read_page(page_id)
        except FileNotFoundError:
            raise HTTPException(status_code=404, detail="page not found") from None

    @app.get("/api/search")
    def search(
        q: str = Query(default="", min_length=0, max_length=200),
        limit: int = Query(default=40, ge=1, le=100),
    ) -> list[dict]:
        """Bounded full-text search over workspace wiki pages (no index, gitignored)."""
        results = []
        for hit in reader.search(q, limit=limit):
            page_id = str(hit["page_id"])
            results.append(
                {
                    "document_id": page_id,
                    "type": "page",
                    "title": str(hit.get("title") or page_id),
                    "snippet": str(hit["snippet"]),
                    "score": int(hit["score"]),
                    "page_id": page_id,
                    "source_id": None,
                    "locator": None,
                }
            )
        return results

    # ==================== 知识库管理与免重启切换 ====================
    @app.get("/api/workspace")
    def get_workspace() -> dict:
        """返回当前知识库根目录与初始化状态。"""
        return {
            "path": str(root),
            "git_ready": (root / ".git").exists(),
            "wiki_page_count": reader.page_count(),
        }

    @app.get("/api/kbs")
    def get_knowledge_bases() -> dict:
        """列出已注册知识库、实时页数统计与当前激活库。"""
        return list_databases(current_workspace=root, config_dir=config_dir)

    @app.post("/api/kbs/register")
    def register_knowledge_base(request: KnowledgeBaseRegisterRequest) -> dict:
        """注册或更新一个命名知识库。"""
        try:
            return register_database(
                request.name,
                request.path,
                description=request.description,
                set_active=request.set_active,
                initialize=request.initialize,
                config_dir=config_dir,
            )
        except KnowledgeBaseError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

    @app.delete("/api/kbs/{name}")
    def delete_knowledge_base(name: str) -> dict:
        """仅从知识库列表中移出登记，不删除磁盘上的文件。"""
        if not unregister_database(name, config_dir=config_dir):
            raise HTTPException(status_code=404, detail=f"Knowledge base {name!r} is not registered.")
        return {"status": "removed", "name": name}

    @app.post("/api/kbs/switch")
    def switch_knowledge_base(request: KnowledgeBaseSwitchRequest) -> dict:
        """热切换当前知识库（按注册名或绝对路径，零重启；活跃 Run / 待审 Diff / 后台任务时拒绝）。"""
        nonlocal root, reader, runtime, attachment_files, settings_store, model_catalog, environment
        from cellwiki.services.workspace import ensure_workspace, WorkspaceNotInitializedError

        target_name = (request.name or "").strip() or None
        target_path = (request.path or "").strip() or None
        if not target_name and not target_path:
            raise HTTPException(status_code=422, detail="either 'name' or 'path' is required")
        if target_path is not None:
            if "\x00" in target_path:
                raise HTTPException(status_code=422, detail="knowledge-base path must not contain NUL bytes")
            if not Path(target_path).expanduser().is_absolute():
                raise HTTPException(status_code=422, detail="knowledge-base path must be absolute")
        try:
            resolved = resolve_database_workspace(
                kb=target_name,
                workspace=Path(target_path) if target_path else None,
                fallback_to_active=False,
                config_dir=config_dir,
            )
        except KnowledgeBaseNotFoundError as error:
            raise HTTPException(status_code=404, detail=str(error)) from None
        except (KnowledgeBaseError, OSError) as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

        if not resolved.is_dir() and not request.create_if_missing:
            raise HTTPException(status_code=404, detail=f"knowledge-base directory not found: {resolved}")

        def _ensure_registered(target_dir: Path, explicit_name: str | None) -> str | None:
            existing = find_database_by_path(target_dir, config_dir=config_dir)
            if existing is not None:
                set_active_database(existing.name, config_dir=config_dir)
                return existing.name
            if explicit_name is not None:
                set_active_database(explicit_name, config_dir=config_dir)
                return explicit_name
            if request.auto_register:
                current_list = list_databases(config_dir=config_dir)
                taken = {item["name"] for item in current_list["databases"]}
                slug = suggest_database_name(target_dir, taken)
                register_database(
                    slug,
                    target_dir,
                    set_active=True,
                    initialize=False,
                    config_dir=config_dir,
                )
                return slug
            return None

        if resolved == root:
            if request.create_if_missing:
                try:
                    ensure_workspace(resolved)
                except (WorkspaceNotInitializedError, OSError) as error:
                    raise HTTPException(status_code=409, detail=str(error)) from None
            active_name = _ensure_registered(resolved, target_name)
            try:
                settings_store.set_last_workspace(str(resolved))
            except Exception:
                pass
            return {
                "status": "unchanged",
                "requires_restart": False,
                "active": active_name,
                "path": str(root),
                "wiki_page_count": reader.page_count(),
            }

        with runtime_lock:
            if runtime is not None:
                blocking_statuses = {
                    AgentRunStatus.QUEUED,
                    AgentRunStatus.RUNNING,
                    AgentRunStatus.WAITING_CONFIRMATION,
                    AgentRunStatus.WAITING_JOB,
                    AgentRunStatus.WAITING_APPROVAL,
                    AgentRunStatus.APPLYING,
                    AgentRunStatus.VERIFYING,
                    AgentRunStatus.RETRYING,
                    AgentRunStatus.CANCELLING,
                }
                active_runs = [
                    r for r in runtime.store.list_runs(limit=20)
                    if getattr(r, "status", None) in blocking_statuses
                ]
                open_diffs = [
                    d for d in runtime.store.list_pending_diffs(limit=20)
                    if str(getattr(d, "status", "")) in {"pending", "PendingDiffStatus.PENDING"}
                ]
                active_job = runtime.job_manager.has_active_job()
                if active_runs or open_diffs or active_job is not None:
                    raise HTTPException(
                        status_code=409,
                        detail="Cannot switch knowledge base while a run, background job, or pending diff is active.",
                    )
            try:
                ensure_workspace(resolved)
            except (WorkspaceNotInitializedError, OSError) as error:
                raise HTTPException(status_code=409, detail=str(error)) from None

            if owns_runtime and runtime is not None:
                runtime.close()
                runtime = None
            root = resolved
            reader = WikiReader(root)
            attachment_files = AttachmentFileStore(root)
            settings_store = SettingsStore(
                workspace_root=root,
                config_dir=config_dir,
                legacy_roots=[root],
            )
            model_catalog = ModelCatalogService(settings_store=settings_store)
            environment = EnvironmentSettingsService(root)

        active_name = _ensure_registered(resolved, target_name)
        try:
            settings_store.set_last_workspace(str(resolved))
        except Exception:
            pass
        return {
            "status": "switched",
            "requires_restart": False,
            "active": active_name,
            "path": str(root),
            "wiki_page_count": reader.page_count(),
        }

    # ---- 工作区文件浏览器（Obsidian 式文件树 / 只读 / 受控编辑）----
    _workflow_tree_excludes = frozenset({".git", ".cellwiki", "data", "node_modules", ".venv", "build"})
    _viewable_suffixes = frozenset({".md", ".txt", ".pdf", ".json", ".mmd", ".dot", ".yml", ".yaml"})

    def _resolve_workspace_file(path: str) -> Path:
        """Validate a readable workspace file; raise HTTPException on violation."""
        try:
            target = validate_workspace_path(root, path, allow_missing=True)
        except PathGuardError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        rel_parts = target.relative_to(root).parts
        if ".git" in rel_parts or "data" in rel_parts:
            raise HTTPException(status_code=403, detail="runtime and git files are not readable")
        if target.name.endswith(".staging") or target.name.startswith("."):
            raise HTTPException(status_code=403, detail="hidden or staging files are not readable")
        if not target.is_file():
            raise HTTPException(status_code=404, detail="file not found")
        if target.suffix.lower() not in _viewable_suffixes:
            raise HTTPException(status_code=422, detail="unsupported file type")
        return target

    @app.get("/api/workspace/tree")
    def workspace_tree() -> list[dict]:
        """Return a flat workspace file tree (wiki/, raw/, root md, schema.md)."""
        entries: list[dict] = []
        include_dirs = {"wiki", "raw"}
        for candidate in sorted(root.iterdir(), key=lambda item: item.name.lower()):
            if candidate.name in _workflow_tree_excludes or candidate.name.startswith("."):
                continue
            if candidate.is_dir():
                if candidate.name not in include_dirs:
                    continue
                entries.append(
                    {"name": candidate.name, "path": candidate.name, "kind": "dir", "type": "dir", "size": None}
                )
                for child in sorted(candidate.rglob("*"), key=lambda item: (not item.is_dir(), item.name.lower())):
                    if ".git" in child.parts or child.name.endswith(".staging"):
                        continue
                    rel = child.relative_to(root).as_posix()
                    if child.is_dir():
                        entries.append({"name": child.name, "path": rel, "kind": "dir", "type": "dir", "size": None})
                    else:
                        suffix = child.suffix.lower().lstrip(".")
                        if suffix == "md":
                            ftype = "md"
                        elif suffix == "pdf":
                            ftype = "pdf"
                        elif suffix in {"txt", "json", "mmd", "dot", "yml", "yaml"}:
                            ftype = "txt"
                        else:
                            ftype = "binary"
                        entries.append(
                            {"name": child.name, "path": rel, "kind": "file", "type": ftype, "size": child.stat().st_size}
                        )
            elif candidate.is_file() and candidate.suffix.lower() in {".md"}:
                entries.append(
                    {"name": candidate.name, "path": candidate.name, "kind": "file", "type": "md", "size": candidate.stat().st_size}
                )
        return entries

    @app.get("/api/workspace/file")
    def workspace_file(path: str = Query(min_length=1, max_length=4096)) -> Response:
        """Serve one workspace file read-only (PDF binary for inline preview)."""
        target = _resolve_workspace_file(path)
        data = target.read_bytes()
        suffix = target.suffix.lower()
        if suffix == ".pdf":
            return Response(content=data, media_type="application/pdf")
        if suffix in {".md", ".txt", ".json", ".mmd", ".dot", ".yml", ".yaml"}:
            return Response(content=data.decode("utf-8", errors="replace"), media_type="text/plain; charset=utf-8")
        return Response(content=data, media_type="application/octet-stream")

    @app.post("/api/workspace/edit")
    def workspace_edit(request: WorkspaceEditRequest) -> dict:
        """Stage a controlled md/txt edit: synthetic run + git commit + pending diff."""
        try:
            run = get_agent_runtime().propose_workspace_edit(request.path, request.content)
            return {"run_id": run.run_id, "status": run.status.value, "pending_diff_id": run.pending_diff_id}
        except AgentRunInProgressError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

    # ==================== 智能体线程管理 ====================
    @app.post("/api/agent/threads", status_code=status.HTTP_201_CREATED)
    def create_agent_thread() -> dict[str, str]:
        """Allocate a durable conversation identity without creating framework state yet."""
        thread_id = f"thread_{uuid.uuid4().hex}"
        get_agent_runtime().store.create_thread(thread_id)
        return {"thread_id": thread_id}

    @app.get("/api/agent/threads")
    def list_agent_threads(limit: int = Query(default=50, ge=1, le=500)) -> list[dict]:
        """列出会话登记条目（含尚未产生 run 的新会话），按最近活动排序。"""
        return get_agent_runtime().store.list_threads(limit=limit)

    @app.post("/api/agent/threads/{thread_id}/attachments", status_code=status.HTTP_201_CREATED)
    def upload_thread_attachments(thread_id: str, files: list[UploadFile] = File(...)) -> list[dict]:
        """将上传文件作为该线程的临时 Agent 上下文保存（不登记 Source、不 ingest）。"""
        if not files:
            raise HTTPException(status_code=422, detail="no files provided")
        if len(files) > MAX_ATTACHMENTS_PER_UPLOAD:
            raise HTTPException(
                status_code=422,
                detail=f"at most {MAX_ATTACHMENTS_PER_UPLOAD} files per upload",
            )
        store = get_agent_runtime().store
        if not store.thread_exists(thread_id):
            raise HTTPException(status_code=404, detail="thread not found")
        records = []
        for uploaded in files:
            try:
                attachment = attachment_files.store_upload(
                    thread_id,
                    original_name=uploaded.filename or "file",
                    media_type=uploaded.content_type or "application/octet-stream",
                    stream=uploaded.file,
                )
            except ValueError as error:
                raise HTTPException(status_code=422, detail=str(error)) from None
            store.save_attachment(attachment)
            records.append(attachment.to_payload())
        return records

    @app.get("/api/agent/threads/{thread_id}/attachments")
    def list_thread_attachments(thread_id: str) -> list[dict]:
        """Return the temporary attachments owned by one thread (newest first)."""
        return get_agent_runtime().store.list_attachments(thread_id)

    @app.delete("/api/agent/threads/{thread_id}/attachments/{attachment_id}")
    def delete_thread_attachment(thread_id: str, attachment_id: str) -> dict[str, bool]:
        """Remove one composer attachment before it is sent with a message.

        已随某个 run 发出的附件不可撤回：409 让前端区分"已发送"与通用失败，
        而不是把 run 记录里的引用变成悬空 ID。
        """
        store = get_agent_runtime().store
        if not store.thread_exists(thread_id):
            raise HTTPException(status_code=404, detail="thread not found")
        if store.get_attachment(thread_id, attachment_id) is None:
            raise HTTPException(status_code=404, detail="attachment not found")
        if store.attachment_was_sent(thread_id, attachment_id):
            raise HTTPException(
                status_code=409,
                detail=f"attachment {attachment_id} was already sent with a message",
            )
        store.delete_attachment(thread_id, attachment_id)
        attachment_files.delete_attachment(thread_id, attachment_id)
        return {"deleted": True}

    @app.get("/api/agent/threads/{thread_id}/messages")
    def list_agent_thread_messages(thread_id: str) -> list[dict]:
        """Return the complete persisted transcript for one conversation."""
        return get_agent_runtime().store.list_messages(thread_id)

    @app.get("/api/agent/threads/{thread_id}/context-usage")
    def get_agent_thread_context_usage(thread_id: str) -> dict:
        """估算下次提问的上下文构成（只出数字，不出提示词原文）。

        总量是上一次模型调用的实测 input_tokens；分节是字符估算，读数看占比。
        """
        runtime = get_agent_runtime()
        if not runtime.store.thread_exists(thread_id):
            raise HTTPException(status_code=404, detail="thread not found")
        return runtime.context_composition(thread_id)

    @app.delete("/api/agent/threads/{thread_id}")
    def delete_agent_thread(thread_id: str) -> dict[str, int | str]:
        """Permanently delete a conversation and its LangGraph checkpoint."""
        try:
            deleted_runs = get_agent_runtime().delete_thread(thread_id)
            attachment_files.delete_thread(thread_id)
            return {
                "thread_id": thread_id,
                "deleted_runs": deleted_runs,
            }
        except ThreadDeletionBlockedError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    # ==================== 智能体运行管理 ====================
    @app.post("/api/agent/runs", status_code=status.HTTP_202_ACCEPTED)
    def start_agent_run(request: AgentRunRequest) -> dict:
        """启动一个新的智能体运行"""
        thread_id = request.thread_id or f"thread_{uuid.uuid4().hex}"
        get_agent_runtime().store.create_thread(thread_id)
        context = WikiAgentContext(
            project_id=request.project_id,
            source_id=request.source_id,
            page_id=request.page_id,
            selected_text=request.selected_text,
            thread_id=thread_id,
        )
        try:
            runtime = get_agent_runtime()
            owned = {record["attachment_id"] for record in runtime.store.list_attachments(thread_id)}
            unknown = [aid for aid in request.attachment_ids if aid not in owned]
            if unknown:
                raise ValueError(f"attachment(s) do not belong to thread {thread_id}: {unknown[:5]}")
            # 模型解析链：request.model → 目录默认选择 → legacy .env。目录默认
            # 已配置但不可用（缺 key/被禁用）时显式失败，不静默回退 legacy。
            try:
                model_spec = model_catalog.resolve(request.model)
            except ProviderNotFoundError as error:
                raise HTTPException(status_code=404, detail=str(error)) from None
            except ModelCatalogError as error:
                raise HTTPException(status_code=422, detail=str(error)) from None
            if (
                model_spec is None
                and runtime.adapter is None
                and getattr(runtime._build_agent, "__func__", None)
                is AgentRuntimeManager._build_agent
                and not (active_settings().openai_api_key or "").strip()
            ):
                raise HTTPException(
                    status_code=422,
                    detail="No model provider or OPENAI_API_KEY is configured. Configure a model in Settings -> Model first.",
                )
            run, replayed = runtime.start_idempotent(
                thread_id=thread_id,
                message=request.message,
                context=context,
                budget=request.budget,
                attachment_ids=request.attachment_ids,
                request_id=request.request_id,
                model_spec=model_spec,
                model_name=model_spec.model_id if model_spec else None,
            )
            payload = _agent_run_payload(run, store=runtime.store)
            if replayed:
                # 幂等命中不排队第二个 run，仍是 202，只多一个可辨识标记。
                payload["replayed"] = True
            return payload
        except AgentRuntimeBusyError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None

    @app.get("/api/agent/runs")
    def list_agent_runs(
        thread_id: str | None = None,
        limit: int = Query(default=50, ge=1, le=500),
    ) -> list[dict]:
        """列出智能体运行记录"""
        runs = get_agent_runtime().store.list_runs(thread_id=thread_id, limit=limit)
        return [
            _agent_run_payload(run, store=get_agent_runtime().store) for run in runs
        ]

    @app.get("/api/agent/runs/{run_id}")
    def get_agent_run(run_id: str) -> dict:
        """获取单个智能体运行详情"""
        try:
            _runtime = get_agent_runtime()
            return _agent_run_payload(
                _runtime.store.get_run(run_id), store=_runtime.store
            )
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None

    @app.get("/api/agent/runs/{run_id}/question")
    def get_run_question(run_id: str) -> dict:
        """返回 run 当前挂起问题（5+1：question + 最多 5 个选项 + 自由文本）。"""
        question = get_agent_runtime().store.get_open_question(run_id)
        if question is None:
            raise HTTPException(status_code=404, detail="no open question")
        return question

    @app.post("/api/agent/runs/{run_id}/question")
    def answer_run_question(run_id: str, body: AnswerQuestionRequest) -> dict:
        """登记答案、把 run 转回 RUNNING 后**立即返回**；续跑段在运行时执行器上跑，
        进度走该 run 的 ``/stream`` SSE。answers 为 string | array；timed_out=true
        按超时收尾。"""
        runtime = get_agent_runtime()
        try:
            run_payload = runtime.answer_question(
                run_id, body.answers, timed_out=body.timed_out
            )
        except KeyError:
            raise HTTPException(status_code=404, detail="run not found")
        except InvalidRunTransitionError:
            raise HTTPException(status_code=409, detail="run is not waiting for a question")
        except CheckpointMissingError as error:
            # 载体里也没有该 run 的图状态，明确失败而不是在
            # 空图上静默重放。带稳定码，前端据此不再把用户留在一条走不通的路上。
            raise HTTPException(
                status_code=409,
                detail={"code": CHECKPOINT_MISSING_CODE, "message": str(error)},
            ) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error))
        return _agent_run_payload(
            AgentRun.model_validate(run_payload), runtime.store
        )

    @app.get("/api/agent/runs/{run_id}/events")
    def get_agent_events(
        run_id: str,
        after: int = Query(default=0, ge=0),
    ) -> list[dict]:
        """获取智能体运行的事件流（after 参数用于轮询）"""
        try:
            events = get_agent_runtime().store.list_events(run_id, after=after)
            return [_redacted_event_payload(event) for event in events]
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None

    @app.get("/api/agent/runs/{run_id}/stream")
    async def stream_agent_events(
        run_id: str,
        request: Request,
        after: int = Query(default=0, ge=0),
    ) -> StreamingResponse:
        """SSE 流式推送智能体运行事件"""
        manager = get_agent_runtime()
        try:
            manager.store.get_run(run_id)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None

        async def event_stream():
            cursor = after
            last_keepalive = time.monotonic()
            # 终态集合：到达这些状态后关闭 SSE 连接
            terminal = {
                AgentRunStatus.SUCCEEDED,
                AgentRunStatus.FAILED,
                AgentRunStatus.CANCELLED,
                # 暂停（预算/超时/重启恢复）也是运行终点：SSE 结束，前端可继续/恢复
                AgentRunStatus.UNFINISHED,
            }
            while True:
                events = manager.store.list_events(run_id, after=cursor)
                for event in events:
                    cursor = event.sequence
                    # 与 /events 同一份脱敏。ensure_ascii=False + 紧凑分隔符让线上字节
                    # 与原先的 model_dump_json() 一致：中文按 UTF-8 原样发出，不转义。
                    payload = json.dumps(
                        _redacted_event_payload(event),
                        ensure_ascii=False,
                        separators=(",", ":"),
                    )
                    yield (
                        f"id: {event.sequence}\n"
                        f"event: {event.type.value}\n"
                        f"data: {payload}\n\n"
                    )
                run = manager.store.get_run(run_id)
                if run.status in terminal and not events:
                    break
                if await request.is_disconnected():
                    break
                # 每 10 秒发送心跳保持连接
                if time.monotonic() - last_keepalive >= 10:
                    yield ": keep-alive\n\n"
                    last_keepalive = time.monotonic()
                await asyncio.sleep(0.2)

        return StreamingResponse(
            event_stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @app.post("/api/agent/runs/{run_id}/cancel", status_code=status.HTTP_202_ACCEPTED)
    def cancel_agent_run(run_id: str) -> dict:
        """取消正在运行的智能体"""
        try:
            _runtime = get_agent_runtime()
            return _agent_run_payload(_runtime.cancel(run_id), store=_runtime.store)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None
        except InvalidRunTransitionError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/agent/runs/{run_id}/retry", status_code=status.HTTP_202_ACCEPTED)
    def retry_agent_run(run_id: str) -> dict:
        """重试失败的智能体运行"""
        try:
            _runtime = get_agent_runtime()
            return _agent_run_payload(_runtime.retry(run_id), store=_runtime.store)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None
        # 两个异常都继承 RuntimeError（不是 ValueError）：漏掉它们，门禁冲突就是 500。
        except InvalidRunTransitionError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except AgentRunInProgressError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/agent/runs/{run_id}/resume", status_code=status.HTTP_202_ACCEPTED)
    def resume_agent_run(run_id: str) -> dict:
        """继续/恢复未完成的智能体运行（从 checkpoint 推进）"""
        try:
            _runtime = get_agent_runtime()
            return _agent_run_payload(_runtime.resume(run_id), store=_runtime.store)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None
        except InvalidRunTransitionError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except CheckpointMissingError as error:
            # 载体复核后仍没有该 run 的图状态，明确失败而不是
            # 在空图上静默重放。带稳定码让前端把「继续」换成「重试」——retry 清状态后从
            # 有界 transcript 重放，用的正是后端持久化的 input_message，是这条唯一走得通的
            # 恢复路径；而 UNFINISHED 仍占着串行门禁，所以单纯让用户"重发消息"是死路。
            raise HTTPException(
                status_code=409,
                detail={"code": CHECKPOINT_MISSING_CODE, "message": str(error)},
            ) from None
        except AgentRunInProgressError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post(
        "/api/agent/runs/{run_id}/detach-job-wait",
        status_code=status.HTTP_202_ACCEPTED,
    )
    def detach_agent_run_job_wait(run_id: str) -> dict:
        """Detach a WAITING_JOB run immediately while letting the background job continue."""
        runtime_mgr = get_agent_runtime()
        try:
            run_payload = runtime_mgr.detach_job_wait(run_id)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None
        except InvalidRunTransitionError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None
        except CheckpointMissingError as error:
            raise HTTPException(
                status_code=409,
                detail={"code": CHECKPOINT_MISSING_CODE, "message": str(error)},
            ) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        return _agent_run_payload(
            AgentRun.model_validate(run_payload), runtime_mgr.store
        )

    # ==================== 后台任务（pdf2md / 文献下载）====================
    @app.get("/api/jobs")
    def list_background_jobs(
        job_status: str | None = Query(default=None, alias="status"),
        source_id: str | None = Query(default=None),
        limit: int = Query(default=50, ge=1, le=500),
    ) -> dict:
        """List persisted background jobs newest first."""
        jobs = get_agent_runtime().job_manager.list_jobs(
            status=job_status,
            source_id=source_id,
            limit=limit,
        )
        return {
            "jobs": [job.model_dump(mode="json") for job in jobs],
            "count": len(jobs),
        }

    # Register /api/jobs/stream BEFORE /api/jobs/{job_id} so FastAPI never shadows /stream.
    @app.get("/api/jobs/stream")
    async def stream_background_jobs(request: Request) -> StreamingResponse:
        """SSE stream of background_job_updated events."""
        job_manager = get_agent_runtime().job_manager
        loop = asyncio.get_running_loop()
        queue: asyncio.Queue[dict[str, Any]] = asyncio.Queue()

        def _on_job_event(event: dict[str, Any]) -> None:
            if not loop.is_closed():
                try:
                    loop.call_soon_threadsafe(queue.put_nowait, event)
                except RuntimeError:
                    pass

        unsubscribe = job_manager.subscribe(_on_job_event)

        async def event_stream():
            last_keepalive = time.monotonic()
            try:
                while True:
                    if await request.is_disconnected():
                        break
                    try:
                        event = await asyncio.wait_for(queue.get(), timeout=0.25)
                    except asyncio.TimeoutError:
                        if time.monotonic() - last_keepalive >= 10:
                            yield ": keep-alive\n\n"
                            last_keepalive = time.monotonic()
                        continue
                    payload = json.dumps(
                        event,
                        ensure_ascii=False,
                        separators=(",", ":"),
                        default=str,
                    )
                    yield f"event: background_job_updated\ndata: {payload}\n\n"
            finally:
                unsubscribe()

        return StreamingResponse(
            event_stream(),
            media_type="text/event-stream",
            headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
        )

    @app.get("/api/jobs/{job_id}")
    def get_background_job(job_id: str) -> dict:
        """Fetch one persisted background job by ID."""
        try:
            return get_agent_runtime().job_manager.get_job(job_id).model_dump(
                mode="json"
            )
        except JobNotFoundError:
            raise HTTPException(
                status_code=404, detail="background job not found"
            ) from None

    @app.post("/api/jobs/pdf2md", status_code=status.HTTP_202_ACCEPTED)
    def submit_pdf2md_job(request: Pdf2MdJobSubmitRequest) -> dict:
        """Submit a background pdf2md conversion job for an existing raw/<source_id>/ PDF."""
        try:
            job = get_agent_runtime().job_manager.submit_pdf2md(
                request.source_id,
                resume=request.resume,
            )
            return job.model_dump(mode="json")
        except Pdf2MdNotConfiguredError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        except FileNotFoundError as error:
            raise HTTPException(status_code=404, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        except RuntimeError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/jobs/{job_id}/retry", status_code=status.HTTP_202_ACCEPTED)
    def retry_background_job(job_id: str) -> dict:
        """Re-queue a failed, partial_failed, or cancelled background job."""
        try:
            return (
                get_agent_runtime()
                .job_manager.retry_job(job_id)
                .model_dump(mode="json")
            )
        except JobNotFoundError:
            raise HTTPException(
                status_code=404, detail="background job not found"
            ) from None
        except Pdf2MdNotConfiguredError as error:
            raise HTTPException(status_code=422, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post(
        "/api/jobs/{job_id}/publish-partial", status_code=status.HTTP_200_OK
    )
    def publish_partial_background_job(job_id: str) -> dict:
        """Explicitly publish a partial_failed pdf2md conversion and mark it succeeded."""
        try:
            return (
                get_agent_runtime()
                .job_manager.publish_partial(job_id)
                .model_dump(mode="json")
            )
        except JobNotFoundError:
            raise HTTPException(
                status_code=404, detail="background job not found"
            ) from None
        except FileNotFoundError as error:
            raise HTTPException(status_code=404, detail=str(error)) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/jobs/{job_id}/cancel", status_code=status.HTTP_200_OK)
    def cancel_background_job(job_id: str) -> dict:
        """Cancel a queued or running background job."""
        try:
            return (
                get_agent_runtime()
                .job_manager.cancel_job(job_id)
                .model_dump(mode="json")
            )
        except JobNotFoundError:
            raise HTTPException(
                status_code=404, detail="background job not found"
            ) from None
        except ValueError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.get("/api/pending-diffs")
    def list_pending_diffs(run_id: str | None = None) -> dict:
        """列出待确认/已确认的运行 diff（可按 run_id 过滤）"""
        diffs = get_agent_runtime().store.list_pending_diffs(run_id=run_id)
        return {"pending_diffs": [diff.model_dump() for diff in diffs]}

    @app.get("/api/pending-diffs/{diff_id}")
    def get_pending_diff(diff_id: str) -> dict:
        try:
            return get_agent_runtime().store.get_pending_diff(diff_id).model_dump()
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None

    @app.get("/api/pending-diffs/{diff_id}/patch")
    def get_pending_diff_patch(diff_id: str) -> dict:
        """返回待确认 diff 的统一补丁文本（侧边栏 diff 查看）。"""
        try:
            patch = get_agent_runtime().pending_diff_patch(diff_id)
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None
        return {"diff_id": diff_id, "patch": patch}

    @app.post("/api/pending-diffs/{diff_id}/accept", status_code=status.HTTP_200_OK)
    def accept_pending_diff(diff_id: str) -> dict:
        """接受运行 diff：commit 保留，审计生效"""
        try:
            return get_agent_runtime().accept_pending_diff(diff_id).model_dump()
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None
        except Exception as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/pending-diffs/{diff_id}/reject", status_code=status.HTTP_200_OK)
    def reject_pending_diff(diff_id: str) -> dict:
        """拒绝运行 diff：逐个 revert 该 run 的 commit"""
        try:
            return get_agent_runtime().reject_pending_diff(diff_id).model_dump()
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None
        except Exception as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.post("/api/pending-diffs/{diff_id}/rename", status_code=status.HTTP_200_OK)
    def rename_pending_diff(diff_id: str) -> dict:
        """重新生成一个单元的标题与摘要；命名失败写入 data.unit_title_error。"""
        runtime = get_agent_runtime()
        try:
            return runtime.name_pending_diff(diff_id).model_dump()
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None

    @app.post("/api/pending-diffs/{diff_id}/reopen", status_code=status.HTTP_200_OK)
    def reopen_pending_diff(diff_id: str) -> dict:
        """重新打开当前未判定单元（幂等）；已判定单元不可回退 -> 409。"""
        try:
            return get_agent_runtime().reopen_pending_diff(diff_id).model_dump()
        except KeyError:
            raise HTTPException(status_code=404, detail="pending diff not found") from None
        except InvalidRunTransitionError as error:
            raise HTTPException(status_code=409, detail=str(error)) from None

    @app.get("/api/agent/runs/{run_id}/diagnostics")
    def get_agent_diagnostics(run_id: str) -> dict:
        """Return redacted run telemetry without prompts, reasoning, or credentials."""
        try:
            runtime = get_agent_runtime()
            run = runtime.store.get_run(run_id)
            spans = runtime.store.list_spans(run_id)
        except KeyError:
            raise HTTPException(status_code=404, detail="agent run not found") from None
        return {
            "run_id": run.run_id,
            "thread_id": run.thread_id,
            "status": run.status.value,
            "task_kind": run.task_kind,
            "model": run.model_name,
            "model_role": run.model_role,
            "model_provider": run.model_provider_id or None,
            "error_type": run.error_type.value if run.error_type else None,
            "error_message": _redact_diagnostic_error(run.error_message),
            "usage": run.usage.model_dump(mode="json"),
            "spans": [span.model_dump(mode="json") for span in spans],
            "thread_summary": runtime.store.thread_usage_summary(run.thread_id),
            "cache": {
                "mode": run.cache_mode or None,
                "prefix_hash": run.cache_prefix_hash,
                "transcript_version": run.transcript_version,
                "transcript_epoch": run.transcript_epoch,
                "cached_input_tokens": run.usage.cached_input_tokens,
                "cache_creation_input_tokens": run.usage.cache_creation_input_tokens,
                "cache_hit_rate": (
                    round(run.usage.cached_input_tokens / run.usage.input_tokens, 4)
                    if run.usage.input_tokens > 0
                    else 0.0
                ),
            },
            # 载体不设 TTL/体积上限，膨胀只由删会话治理，所以把体积报出来，
            # 后续才能按实测数据重新评估要不要加上限。
            "checkpoint": {
                "id": run.checkpoint_id,
                "backend": active_settings().agent_checkpointer,
                "file_bytes": checkpoint_file_bytes(runtime.project_root),
            },
        }

    # 关闭时清理智能体运行时
    def close_agent_runtime() -> None:
        # 注入的运行时属于测试/应用所有，只关闭延迟加载的默认运行时
        if owns_runtime and runtime is not None:
            runtime.close()

    app.router.add_event_handler("shutdown", close_agent_runtime)

    # 功能路由保持独立，不扩展主应用组装
    app.include_router(create_error_router(root))
    app.include_router(create_retention_router(root))

    if static_dir is not None:
        static_root = static_dir.expanduser().resolve()
        index_html = static_root / "index.html"
        if index_html.is_file():
            reserved = {"api", "health", "docs", "redoc", "openapi.json"}

            def _serve_web_index() -> Response:
                if not effective_desktop_token:
                    return FileResponse(index_html)
                # Inject the per-launch token into the same-origin SPA shell only;
                # cross-origin sites stay blocked by CORSMiddleware and Bearer checks.
                raw_html = index_html.read_text(encoding="utf-8")
                meta_tag = (
                    f'<meta name="cellwiki-token" '
                    f'content="{html.escape(effective_desktop_token, quote=True)}">'
                )
                injected, count = re.subn(
                    r"</head>",
                    lambda _: f"{meta_tag}</head>",
                    raw_html,
                    count=1,
                    flags=re.IGNORECASE,
                )
                rendered = injected if count else f"{meta_tag}{raw_html}"
                return HTMLResponse(
                    content=rendered,
                    headers={"Cache-Control": "no-store"},
                )

            @app.get("/{full_path:path}", include_in_schema=False)
            def serve_web_spa(full_path: str) -> Response:
                normalized = full_path.lstrip("/")
                if normalized in reserved or normalized.startswith("api/"):
                    raise HTTPException(status_code=404, detail="Not Found")
                if normalized:
                    candidate = (static_root / normalized).resolve()
                    if candidate == index_html:
                        return _serve_web_index()
                    if candidate.is_relative_to(static_root) and candidate.is_file():
                        return FileResponse(candidate)
                return _serve_web_index()

    return app


# ===========================================================================
# 辅助函数
# ===========================================================================

def _agent_run_payload(run: AgentRun, store: RuntimeStore | None = None) -> dict:
    payload = run.model_dump(mode="json")
    if store is not None:
        assistants = [
            m for m in store.list_messages(run.thread_id) if m["role"] == "assistant"
        ]
        payload["answer"] = (assistants[-1]["content"] if assistants else "") or ""
    # 用户提示在队列运行恢复时保持持久化，但不是桌面控制面的 DTO 的一部分
    payload.pop("input_message", None)
    payload["error_message"] = _redact_diagnostic_error(run.error_message)
    # 添加 UI 辅助标记
    payload["retryable"] = is_retryable_run(run)    # 是否可重试
    payload["cancellable"] = run.status in {        # 是否可取消
        AgentRunStatus.QUEUED,
        AgentRunStatus.RUNNING,
        AgentRunStatus.RETRYING,
        AgentRunStatus.WAITING_JOB,
        AgentRunStatus.UNFINISHED,
    }
    payload["resumable"] = run.status == AgentRunStatus.UNFINISHED  # 是否可继续/恢复
    return payload


def _redacted_event_payload(event: AgentEvent) -> dict:
    """事件出口的统一脱敏：ERROR 的 message 与终态 RUN_STATUS 的 error_message。

    这两处原样携带 provider 的报错文本，而它可能把 ``Authorization: Bearer …`` 或
    API key 一起带回来（此前前端直接看到 ``Error code: 500 - {...}``）。
    读侧脱敏而不是写侧：既覆盖已经落库的历史行，又让运行库保留完整原文供调试——与
    diagnostics 现有的读侧脱敏一致。

    只作用于这两类事件：``_redact_diagnostic_error`` 还会截断到 1000 字，套到
    MESSAGE_DELTA / REASONING_DELTA 上会把用户可见的正文悄悄截短。
    """
    payload = event.model_dump(mode="json")
    if event.type == AgentEventType.ERROR:
        payload["message"] = _redact_diagnostic_error(event.message)
    elif event.type == AgentEventType.RUN_STATUS:
        data = payload.get("data")
        if isinstance(data, dict) and data.get("error_message"):
            data["error_message"] = _redact_diagnostic_error(
                str(data["error_message"])
            )
    return payload


def _redact_diagnostic_error(message: str | None) -> str | None:
    if message is None:
        return None
    redacted = re.sub(r"(?i)bearer\s+[^\s,;]+", "Bearer [REDACTED]", message)
    if settings.openai_api_key:
        redacted = redacted.replace(settings.openai_api_key, "[REDACTED]")
    return redacted[:1000]


# 默认导出
app = create_app()
