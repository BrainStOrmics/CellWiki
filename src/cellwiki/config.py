# =============================================================================
# 配置模块 —— 运行时默认设置、进程环境变量解析与不可变快照模型
# =============================================================================
# 持久化配置已统一迁至 ~/.cellwiki/settings.json（用户全局）与可选的
# <workspace>/.cellwiki/settings.json（工作区覆写），由 services/settings_store.py
# 动态加载并按 run 拍不可变快照。本模块不再自动读取 .env 文件，仅定义运行时
# Settings 形状与进程环境变量覆盖。
# =============================================================================

"""Runtime settings model for CellWiki.

Persistent user and workspace configuration lives in `~/.cellwiki/settings.json`
and `<workspace>/.cellwiki/settings.json` (managed by `services.settings_store`).
This module defines the `Settings` runtime snapshot contract and environment-only
defaults without reading `.env` files.
"""

import logging
from typing import Literal

from cellwiki.services.logging_context import setup_structured_logging
from pathlib import Path

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from cellwiki.domain.model_provider import AGENT_CONTEXT_MAX_TOKEN_PRESETS


# ---------------------------------------------------------------------------
# 日志初始化
# 在模块加载时调用，确保所有下游模块在首次使用日志时已有配置。
# 如果提供了无效的日志级别字符串，则回退到 INFO。
# ---------------------------------------------------------------------------
def setup_logging(level: str = "INFO"):
    """Configure logging for CellWiki with structured context support."""
    logging.basicConfig(
        # 如果传入的 level 字符串不是有效的日志常量，则回退到 INFO
        level=getattr(logging, level.upper(), logging.INFO),
        # 日志格式：时间 [级别] 模块名: 消息
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )
    # Add structured logging with run correlation context
    setup_structured_logging(level)


# ---------------------------------------------------------------------------
# Settings —— 从环境变量 /.env 加载的全局配置
# 使用 pydantic-settings 自动读取环境变量，所有字段都有默认值。
# 导出为模块级单例（settings），确保所有模块共享同一份配置。
# ---------------------------------------------------------------------------
class Settings(BaseSettings):
    """CellWiki runtime settings snapshot (environment-only; never reads `.env`)."""

    model_config = SettingsConfigDict(
        env_file=None,
        env_file_encoding="utf-8",
        extra="ignore",
    )

    cellwiki_annotation_api_token: str = Field(default="", repr=False)

    # ---- OpenAI API 设置 ----
    openai_api_key: str = ""
    openai_base_url: str = ""
    # 默认使用非标准模型，用户可以通过环境变量覆盖
    # 兼容 Ollama、vLLM 等 OpenAI 兼容提供商
    openai_model: str = "qwen3.6-plus"
    # OpenAI 风格的 Base URL 无法说明服务端实现的是哪一种请求协议。
    # 显式配置可以避免 LangChain 根据模型名做出错误的自动切换。
    openai_api_protocol: str = "chat_completions"
    # Legacy single-provider declarations do not have a provider catalog model
    # entry, so the same input-capacity contract is available through .env.
    openai_max_input_tokens: int | None = Field(
        default=None, ge=8_000, le=2_000_000
    )
    # 每个请求的超时时间，确保运行级取消和超时能在 HTTP 流停止时
    # 长论文结构化抽取的真实供应商尾延迟可超过 45 秒；默认 90 秒，
    # 同时保留 5-300 秒的显式配置范围。
    openai_request_timeout_seconds: float = Field(default=90.0, ge=5.0, le=300.0)

    # The desktop settings service persists the interface language in .env.
    # Keep it in the shared settings contract so that a saved UI preference
    # cannot make backend startup fail with an unexpected environment field.
    app_language: str = "zh-CN"

    # ---- 导入（Ingest）设置 ----
    # 每个分块的超时时间，防止传输超时被结构化输出重试循环放大
    ingest_chunk_timeout_seconds: float = Field(default=210.0, ge=15.0, le=900.0)
    # 最大重试次数，避免无限制重试耗尽 API 配额
    ingest_max_attempts: int = Field(default=3, ge=1, le=5)
    # 默认串行调用，避免长结构化请求在代理/Provider连接层互相影响；
    # 每次整篇 Agent 草稿定稿的最大输出 token 数（上限 64K）
    ingest_max_output_tokens: int = Field(default=12000, ge=500, le=65_536)

    # ---- 实验性功能 - 默认关闭 ----
    enable_external_research: bool = False  # 是否启用外部文献搜索

    # ---- 工作区记忆 ----
    # 默认关闭；开启后 run 终态触发候选提取，摘要有界注入 Turn Context。
    agent_memory_enabled: bool = False
    agent_memory_generate: bool = True          # 是否允许 run 贡献未来记忆
    agent_memory_use: bool = True               # 是否注入已有记忆摘要
    agent_memory_auto_extract: bool = True      # 普通终态 run 是否自动进入提取队列
    # 终态后的去抖窗口（分钟）：窗口内同线程的新 run 会重置计时。
    agent_memory_debounce_minutes: int = Field(default=10, ge=1, le=720)
    # 普通 run 自动提取前的线程空闲窗口（小时）。
    agent_memory_min_idle_hours: int = Field(default=4, ge=1, le=720)
    # 自动提取只处理该年龄窗口内的终态 run。
    agent_memory_max_age_days: int = Field(default=30, ge=1, le=3650)
    # 每次后台扫描最多处理的线程数。
    agent_memory_max_threads_per_scan: int = Field(default=5, ge=1, le=100)
    # 后台提取 job 的固定并发批次上限。
    agent_memory_extract_concurrency: int = Field(default=2, ge=1, le=8)
    # 每个工作区每日提取次数上限，防止成本失控。
    agent_memory_daily_extractions: int = Field(default=24, ge=1, le=500)

    # ---- 工作区信任策略 ----
    # 开启后，run 以 succeeded / unfinished 收尾后的发布由系统代发接受；
    # failed 与其他终态保持待判。
    # 随进程重启生效，策略在进程内恒定，单元记录的来源快照无歧义。
    auto_accept_pending_diffs: bool = False

    # ---- 工作区版 Agent 运行时设置 ----
    # 兼容旧配置：未显式设置 AGENT_MAX_MODEL_CALLS 时，模型调用预算回退到该值。
    # 历史字段名保留了 "tool_steps"，但运行时一直用它作为模型调用上限。
    agent_max_tool_steps: int = Field(default=100, ge=1, le=500)
    # 单次 run 的模型调用上限；None = 回退 AGENT_MAX_TOOL_STEPS。
    agent_max_model_calls: int | None = Field(default=None, ge=1, le=5000)
    # 单次 run 的墙钟超时（秒），防止模型调用卡死
    agent_run_max_seconds: int = Field(default=7200, ge=60, le=86_400)
    # ---- 活性看门狗 ----
    # 取消门与上面的墙钟预算都只在**分段边界**检查，而分段边界要等模型调用返回才到
    # 得了一次；连接挂起时（SSE keepalive 会不断重置 httpx 的 read 超时）两者永远轮
    # 不到。看门狗照 adapters/openai_structured_output._watch_cancellation 的既有做法
    # 关掉模型的 HTTP client，让阻塞读抛错、生成器沿既有的 finally 路径退栈。
    # 点停止后多久升级为强制断开模型连接。
    agent_cancel_grace_seconds: int = Field(default=15, ge=1, le=600)
    # 没有工具在跑时，多久收不到任何流式增量就判定模型连接挂起。必须显著高于 SDK
    # 自己的 read 超时（openai_request_timeout_seconds × (1 + max_retries)），否则
    # 会抢在一次正常重试之前误杀。工具执行期间本就没有增量（一次 ingest 可以合法地
    # 静默好几分钟），所以运行时有工具在飞时会挂起这条界，不受此值影响。
    # 这两个值是**活性界**而不是预算语义，因此不套 MAX_RUN_SECONDS_FLOOR：测试需要
    # 亚秒值才能确定性地验证看门狗。
    agent_stream_idle_seconds: int = Field(default=300, ge=1, le=3600)
    # 会话上下文上限（token）；压缩阈值 = 有效窗口 − 33K 预留（绝对值），
    # 摘要输出 20K + 缓冲 13K；保留窗口 32K。旧比例旋钮
    # agent_context_auto_compact_ratio 已于 2026-09-22 退役。
    agent_context_max_tokens: int = Field(
        default=AGENT_CONTEXT_MAX_TOKEN_PRESETS[2],
        ge=8_000,
        le=2_000_000,
    )
    agent_context_retained_tokens: int = Field(default=32_768, ge=4_000, le=200_000)
    # ---- 附件感知与读取预算（附件驱动导入）----
    agent_attachment_preview_chars: int = Field(default=2000, ge=0, le=20_000)
    agent_attachment_read_budget_chars: int = Field(default=400_000, ge=0, le=20_000_000)  # 0 = 不限制
    # ---- 协调器逐 token 流式输出 ----
    # 开启后 coordinator 模型以流式请求调用 Responses API，正文/思考按增量
    # 推送；置 0（AGENT_STREAMING=0）一键回退为整块返回。
    agent_streaming: bool = True

    @field_validator("openai_max_input_tokens", mode="before")
    @classmethod
    def _blank_max_input_tokens(cls, value: object) -> object:
        if value is None:
            return None
        if isinstance(value, str) and not value.strip():
            return None
        return value

    # ---- Run 作用域持久化 checkpoint ----
    # sqlite：图状态落 data/runtime/checkpoints.sqlite，跨重启可续跑（默认）。
    # inmemory：仅作短期回滚闸，回到进程内图状态；稳定一个版本后删除该开关，
    # 不构成长期兼容承诺。
    agent_checkpointer: Literal["sqlite", "inmemory"] = "sqlite"

    # ---- 日志级别 ----
    log_level: str = "INFO"

    # ---- 项目路径（应用根与工作区根分离）----
    # 应用根 = 代码仓库根：由 __file__ 固定推断，不依赖工作目录；env alias
    # 指向不会出现的变量名，因此不会被 .env 的 PROJECT_ROOT 覆盖。
    project_root: Path = Field(
        default_factory=lambda: Path(__file__).resolve().parent.parent.parent,
        validation_alias="CELLWIKI_APP_ROOT",
    )
    # 工作区根 = 用户选择的知识库目录：Settings UI 持久化到 .env 的
    # PROJECT_ROOT；未选择时回退到应用根（单目录工作流）。
    workspace_root: Path = Field(
        default_factory=lambda: Path(__file__).resolve().parent.parent.parent,
        validation_alias="PROJECT_ROOT",
    )

    # ---- 知识库派生路径（基于工作区根，动态计算）----
    @property
    def data_dir(self) -> Path:
        return self.workspace_root / "data"

    @property
    def extraction_dir(self) -> Path:
        return self.data_dir / "extraction"

    @property
    def wiki_dir(self) -> Path:
        return self.workspace_root / "wiki"

    @property
    def wiki_cell_types_dir(self) -> Path:
        return self.wiki_dir / "cell_types"

# ---- 进程默认配置对象 & 兼容测试补丁基线 ----
# 运行时首选由 SettingsStore 动态合成每 run 不可变快照；此对象保留用于默认路径、
# 日志初始化，以及兼容在单测中通过 monkeypatch.setattr(settings, ...) 注入覆写。
settings = Settings()
_SETTINGS_BASELINE: dict[str, object] = {
    name: getattr(settings, name) for name in Settings.model_fields
}


def active_singleton_overrides() -> dict[str, object]:
    """Return fields explicitly monkeypatched on `cellwiki.config.settings`."""
    overrides: dict[str, object] = {}
    for name, baseline in _SETTINGS_BASELINE.items():
        current = getattr(settings, name)
        if current != baseline:
            overrides[name] = current
    return overrides


setup_logging(settings.log_level)
