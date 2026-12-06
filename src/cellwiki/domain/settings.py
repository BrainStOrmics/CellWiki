# =============================================================================
# 统一配置契约 —— ~/.cellwiki/settings.json、工作区覆写与 state.json
# =============================================================================
# 所有用户可编辑配置统一采用 JSON（camelCase 别名，同时兼容 snake_case 读取）。
# 两层边界：
#   - 全局 ~/.cellwiki/settings.json：含 providers、ui、vlmModel、converters、
#     research 及全局默认运行策略；
#     允许用户手工写入 provider.apiKey（但 UI 写入一律走全局密钥库并剥离明文）。
#   - 工作区 <workspace>/.cellwiki/settings.json：仅允许覆写运行与记忆策略及
#     defaultModel；严格禁止 providers、ui、vlmModel、converters、research 及任何明文 apiKey。
#   - 应用状态 ~/.cellwiki/state.json：存放 lastWorkspace / recentWorkspaces。
# =============================================================================

"""Unified JSON settings & state contracts for CellWiki."""

from __future__ import annotations

import json
from typing import Any, Literal
from urllib.parse import urlparse

from pydantic import AliasChoices, BaseModel, ConfigDict, Field, field_validator, model_validator

from cellwiki.domain.model_provider import (
    AGENT_CONTEXT_MAX_TOKEN_PRESETS,
    WIRE_PROTOCOL_CHAT_COMPLETIONS,
    normalize_wire_protocol,
)
from cellwiki.domain.model_providers import (
    ENV_VAR_NAME_PATTERN,
    PROVIDER_ID_PATTERN,
    ModelSelection,
    ProviderConfig,
    ProviderModel,
    format_model_selection,
    parse_model_selection,
)

SETTINGS_SCHEMA_VERSION = 1
STATE_SCHEMA_VERSION = 1

SUPPORTED_LANGUAGES = frozenset({"zh-CN", "en"})
SUPPORTED_LOG_LEVELS = frozenset({"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"})
SUPPORTED_THEMES = frozenset(
    {
        "auto",
        "dark",
        "light",
        "dark-daltonized",
        "light-daltonized",
        "dark-ansi",
        "light-ansi",
    }
)
GLOBAL_ONLY_TOP_LEVEL_KEYS = frozenset(
    {"providers", "ui", "vlmModel", "vlm_model", "converters", "research"}
)
WORKSPACE_FORBIDDEN_KEY_NAMES = frozenset(
    {
        "apiKey",
        "api_key",
        "openai_api_key",
        "OPENAI_API_KEY",
        "vlmApiKey",
        "vlm_api_key",
        "semanticScholarApiKey",
        "semantic_scholar_api_key",
        "SEMANTIC_SCHOLAR_API_KEY",
    }
)

DEFAULT_CONTEXT_MAX_TOKENS = AGENT_CONTEXT_MAX_TOKEN_PRESETS[2]  # 512_000


def _validate_single_line(value: str, label: str, *, max_length: int = 4096) -> str:
    if "\n" in value or "\r" in value or "\x00" in value:
        raise ValueError(f"{label} must be a single line without NUL characters")
    if len(value) > max_length:
        raise ValueError(f"{label} exceeds maximum length ({max_length})")
    return value


def _validate_language(value: str) -> str:
    cleaned = value.strip()
    if cleaned not in SUPPORTED_LANGUAGES:
        allowed = ", ".join(sorted(SUPPORTED_LANGUAGES))
        raise ValueError(f"language must be one of: {allowed}")
    return cleaned


def _validate_log_level(value: str) -> str:
    cleaned = value.strip().upper()
    if cleaned not in SUPPORTED_LOG_LEVELS:
        allowed = ", ".join(sorted(SUPPORTED_LOG_LEVELS))
        raise ValueError(f"log level must be one of: {allowed}")
    return cleaned


def _validate_theme(value: str) -> str:
    cleaned = value.strip().lower()
    if cleaned not in SUPPORTED_THEMES:
        allowed = ", ".join(sorted(SUPPORTED_THEMES))
        raise ValueError(f"theme must be one of: {allowed}")
    return cleaned


def _validate_context_preset(value: int) -> int:
    if value not in AGENT_CONTEXT_MAX_TOKEN_PRESETS:
        presets = ", ".join(str(item) for item in AGENT_CONTEXT_MAX_TOKEN_PRESETS)
        raise ValueError(f"contextMaxTokens must be one of: {presets}")
    return value


def _contains_forbidden_secret_keys(payload: Any) -> str | None:
    if isinstance(payload, dict):
        for key, item in payload.items():
            if str(key) in WORKSPACE_FORBIDDEN_KEY_NAMES:
                return str(key)
            found = _contains_forbidden_secret_keys(item)
            if found is not None:
                return found
    elif isinstance(payload, list):
        for item in payload:
            found = _contains_forbidden_secret_keys(item)
            if found is not None:
                return found
    return None


class _SettingsBase(BaseModel):
    model_config = ConfigDict(
        frozen=True,
        extra="forbid",
        populate_by_name=True,
    )


class ProviderModelSetting(_SettingsBase):
    """One model entry inside a provider configuration."""

    id: str
    display_name: str | None = Field(
        default=None,
        validation_alias=AliasChoices("displayName", "display_name"),
        serialization_alias="displayName",
    )
    enabled: bool = True
    max_input_tokens: int | None = Field(
        default=None,
        validation_alias=AliasChoices("maxInputTokens", "max_input_tokens"),
        serialization_alias="maxInputTokens",
        ge=8_000,
        le=2_000_000,
    )

    @field_validator("id")
    @classmethod
    def _validate_id(cls, value: str) -> str:
        stripped = _validate_single_line(value.strip(), "model id", max_length=300)
        if not stripped:
            raise ValueError("model id must be non-empty")
        return stripped

    @field_validator("display_name")
    @classmethod
    def _validate_display_name(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = _validate_single_line(value.strip(), "displayName", max_length=120)
        return stripped or None

    def to_provider_model(self) -> ProviderModel:
        return ProviderModel(
            id=self.id,
            display_name=self.display_name,
            enabled=self.enabled,
            max_input_tokens=self.max_input_tokens,
        )

    @classmethod
    def from_provider_model(cls, model: ProviderModel) -> "ProviderModelSetting":
        return cls(
            id=model.id,
            display_name=model.display_name,
            enabled=model.enabled,
            max_input_tokens=model.max_input_tokens,
        )


class ProviderSetting(_SettingsBase):
    """One provider entry stored in user-global ~/.cellwiki/settings.json."""

    name: str
    base_url: str = Field(
        default="",
        validation_alias=AliasChoices("baseUrl", "base_url"),
        serialization_alias="baseUrl",
    )
    protocol: str = WIRE_PROTOCOL_CHAT_COMPLETIONS
    enabled: bool = True
    api_key_env: str | None = Field(
        default=None,
        validation_alias=AliasChoices("apiKeyEnv", "api_key_env"),
        serialization_alias="apiKeyEnv",
    )
    # Global-only optional inline secret for hand-edited settings.json.
    # Never serialized by API views; UI updates move secrets to credentials store.
    api_key: str | None = Field(
        default=None,
        validation_alias=AliasChoices("apiKey", "api_key"),
        serialization_alias="apiKey",
        repr=False,
    )
    models: list[ProviderModelSetting] = Field(default_factory=list)
    request_overrides: dict[str, Any] = Field(
        default_factory=dict,
        validation_alias=AliasChoices("requestOverrides", "request_overrides"),
        serialization_alias="requestOverrides",
    )
    source: str = "user"

    @field_validator("name")
    @classmethod
    def _validate_name(cls, value: str) -> str:
        stripped = _validate_single_line(value.strip(), "provider name", max_length=120)
        if not stripped:
            raise ValueError("provider name must be non-empty")
        return stripped

    @field_validator("base_url")
    @classmethod
    def _validate_base_url(cls, value: str) -> str:
        stripped = value.strip()
        if not stripped:
            return ""
        if any(character.isspace() for character in stripped):
            raise ValueError("baseUrl must not contain whitespace")
        parsed = urlparse(stripped)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError("baseUrl must be an absolute http(s) URL")
        return stripped

    @field_validator("protocol")
    @classmethod
    def _validate_protocol(cls, value: str) -> str:
        return normalize_wire_protocol(value)

    @field_validator("api_key_env")
    @classmethod
    def _validate_api_key_env(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = value.strip()
        if not stripped:
            return None
        if not ENV_VAR_NAME_PATTERN.fullmatch(stripped):
            raise ValueError(
                "apiKeyEnv must be a valid environment variable name"
            )
        return stripped

    @field_validator("api_key")
    @classmethod
    def _validate_api_key(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = _validate_single_line(value.strip(), "apiKey", max_length=4000)
        return stripped or None

    @field_validator("source")
    @classmethod
    def _validate_source(cls, value: str) -> str:
        if value not in {"user", "legacy"}:
            raise ValueError("provider source must be user or legacy")
        return value

    @field_validator("request_overrides")
    @classmethod
    def _validate_request_overrides(cls, value: dict[str, Any]) -> dict[str, Any]:
        for key, item in value.items():
            if not key.strip():
                raise ValueError("requestOverrides keys must be non-empty")
            try:
                json.dumps(item)
            except (TypeError, ValueError) as error:
                raise ValueError(
                    f"requestOverrides[{key!r}] must be JSON-serializable"
                ) from error
        return value

    @model_validator(mode="after")
    def _validate_unique_models(self) -> "ProviderSetting":
        ids = [model.id for model in self.models]
        if len(ids) != len(set(ids)):
            raise ValueError("model ids must be unique within a provider")
        return self

    def to_provider_config(self, provider_id: str) -> ProviderConfig:
        return ProviderConfig(
            id=provider_id,
            name=self.name,
            base_url=self.base_url,
            protocol=self.protocol,
            enabled=self.enabled,
            models=[model.to_provider_model() for model in self.models],
            request_overrides=dict(self.request_overrides),
            api_key_env=self.api_key_env,
            source=self.source,
        )

    @classmethod
    def from_provider_config(
        cls,
        provider: ProviderConfig,
        *,
        inline_api_key: str | None = None,
    ) -> "ProviderSetting":
        return cls(
            name=provider.name,
            base_url=provider.base_url,
            protocol=provider.protocol,
            enabled=provider.enabled,
            api_key_env=provider.api_key_env,
            api_key=inline_api_key,
            models=[
                ProviderModelSetting.from_provider_model(model)
                for model in provider.models
            ],
            request_overrides=dict(provider.request_overrides),
            source=provider.source,
        )


class UiSettings(_SettingsBase):
    """Global-only UI & editor preferences."""

    language: str = "zh-CN"
    theme: str = "auto"
    editor: str = ""

    @field_validator("language")
    @classmethod
    def _validate_lang(cls, value: str) -> str:
        return _validate_language(value)

    @field_validator("theme")
    @classmethod
    def _validate_ui_theme(cls, value: str) -> str:
        return _validate_theme(value)

    @field_validator("editor")
    @classmethod
    def _validate_editor(cls, value: str) -> str:
        return _validate_single_line(value.strip(), "ui.editor", max_length=512)


class AgentSettings(_SettingsBase):
    """Agent runtime budgets, context window, streaming & checkpointing."""

    context_max_tokens: int = Field(
        default=DEFAULT_CONTEXT_MAX_TOKENS,
        validation_alias=AliasChoices("contextMaxTokens", "context_max_tokens"),
        serialization_alias="contextMaxTokens",
        ge=8_000,
        le=2_000_000,
    )
    context_retained_tokens: int = Field(
        default=32_768,
        validation_alias=AliasChoices("contextRetainedTokens", "context_retained_tokens"),
        serialization_alias="contextRetainedTokens",
        ge=4_000,
        le=200_000,
    )
    max_model_calls: int = Field(
        default=100,
        validation_alias=AliasChoices("maxModelCalls", "max_model_calls"),
        serialization_alias="maxModelCalls",
        ge=1,
        le=5000,
    )
    run_max_seconds: int = Field(
        default=7200,
        validation_alias=AliasChoices("runMaxSeconds", "run_max_seconds"),
        serialization_alias="runMaxSeconds",
        ge=60,
        le=86_400,
    )
    request_timeout_seconds: float = Field(
        default=90.0,
        validation_alias=AliasChoices("requestTimeoutSeconds", "request_timeout_seconds"),
        serialization_alias="requestTimeoutSeconds",
        ge=5.0,
        le=300.0,
    )
    cancel_grace_seconds: int = Field(
        default=15,
        validation_alias=AliasChoices("cancelGraceSeconds", "cancel_grace_seconds"),
        serialization_alias="cancelGraceSeconds",
        ge=1,
        le=600,
    )
    stream_idle_seconds: int = Field(
        default=300,
        validation_alias=AliasChoices("streamIdleSeconds", "stream_idle_seconds"),
        serialization_alias="streamIdleSeconds",
        ge=1,
        le=3600,
    )
    attachment_preview_chars: int = Field(
        default=2000,
        validation_alias=AliasChoices("attachmentPreviewChars", "attachment_preview_chars"),
        serialization_alias="attachmentPreviewChars",
        ge=0,
        le=20_000,
    )
    attachment_read_budget_chars: int = Field(
        default=400_000,
        validation_alias=AliasChoices(
            "attachmentReadBudgetChars", "attachment_read_budget_chars"
        ),
        serialization_alias="attachmentReadBudgetChars",
        ge=0,
        le=20_000_000,
    )
    streaming: bool = True
    checkpointer: Literal["sqlite", "inmemory"] = "sqlite"

    @field_validator("context_max_tokens")
    @classmethod
    def _validate_context_max(cls, value: int) -> int:
        return _validate_context_preset(value)


class MemorySettings(_SettingsBase):
    """Workspace memory extraction & injection policy."""

    enabled: bool = False
    generate: bool = True
    use: bool = True
    auto_extract: bool = Field(
        default=True,
        validation_alias=AliasChoices("autoExtract", "auto_extract"),
        serialization_alias="autoExtract",
    )
    debounce_minutes: int = Field(
        default=10,
        validation_alias=AliasChoices("debounceMinutes", "debounce_minutes"),
        serialization_alias="debounceMinutes",
        ge=1,
        le=720,
    )
    min_idle_hours: int = Field(
        default=4,
        validation_alias=AliasChoices("minIdleHours", "min_idle_hours"),
        serialization_alias="minIdleHours",
        ge=1,
        le=720,
    )
    max_age_days: int = Field(
        default=30,
        validation_alias=AliasChoices("maxAgeDays", "max_age_days"),
        serialization_alias="maxAgeDays",
        ge=1,
        le=3650,
    )
    max_threads_per_scan: int = Field(
        default=5,
        validation_alias=AliasChoices("maxThreadsPerScan", "max_threads_per_scan"),
        serialization_alias="maxThreadsPerScan",
        ge=1,
        le=100,
    )
    extract_concurrency: int = Field(
        default=2,
        validation_alias=AliasChoices("extractConcurrency", "extract_concurrency"),
        serialization_alias="extractConcurrency",
        ge=1,
        le=8,
    )
    daily_extractions: int = Field(
        default=24,
        validation_alias=AliasChoices("dailyExtractions", "daily_extractions"),
        serialization_alias="dailyExtractions",
        ge=1,
        le=500,
    )


class VlmModelRef(_SettingsBase):
    """Global-only provider/model reference used for vision/VLM document conversion."""

    provider_id: str = Field(
        validation_alias=AliasChoices("providerId", "provider_id"),
        serialization_alias="providerId",
    )
    model_id: str = Field(
        validation_alias=AliasChoices("modelId", "model_id"),
        serialization_alias="modelId",
    )

    @field_validator("provider_id")
    @classmethod
    def _validate_provider_id(cls, value: str) -> str:
        stripped = _validate_single_line(value.strip(), "vlmModel.providerId", max_length=64)
        if not stripped or not PROVIDER_ID_PATTERN.fullmatch(stripped):
            raise ValueError(
                f"vlmModel.providerId {stripped!r} must match ^[a-z0-9][a-z0-9._-]{{0,63}}$"
            )
        return stripped

    @field_validator("model_id")
    @classmethod
    def _validate_model_id(cls, value: str) -> str:
        stripped = _validate_single_line(value.strip(), "vlmModel.modelId", max_length=300)
        if not stripped:
            raise ValueError("vlmModel.modelId must be non-empty")
        return stripped

    def to_model_selection(self) -> ModelSelection:
        return ModelSelection(provider_id=self.provider_id, model_id=self.model_id)


class Pdf2MdConverterSettings(_SettingsBase):
    """Global-only external pdf2md converter settings."""

    enabled: bool = False
    python_path: str = Field(
        default="",
        validation_alias=AliasChoices("pythonPath", "python_path"),
        serialization_alias="pythonPath",
    )
    pipeline_path: str = Field(
        default="",
        validation_alias=AliasChoices("pipelinePath", "pipeline_path"),
        serialization_alias="pipelinePath",
    )
    retry_path: str = Field(
        default="",
        validation_alias=AliasChoices("retryPath", "retry_path"),
        serialization_alias="retryPath",
    )
    filter_size_kb: int = Field(
        default=30,
        validation_alias=AliasChoices("filterSizeKb", "filter_size_kb"),
        serialization_alias="filterSizeKb",
        ge=0,
        le=100_000,
    )
    offline: bool = False
    use_hf_mirror: bool = Field(
        default=False,
        validation_alias=AliasChoices("useHfMirror", "use_hf_mirror"),
        serialization_alias="useHfMirror",
    )
    timeout_seconds: int = Field(
        default=1800,
        validation_alias=AliasChoices("timeoutSeconds", "timeout_seconds"),
        serialization_alias="timeoutSeconds",
        ge=10,
        le=86_400,
    )

    @field_validator("python_path", "pipeline_path", "retry_path", mode="before")
    @classmethod
    def _coerce_optional_path(cls, value: Any) -> Any:
        if value is None:
            return ""
        return value

    @field_validator("python_path")
    @classmethod
    def _validate_python_path(cls, value: str) -> str:
        return _validate_single_line(value.strip(), "converters.pdf2md.pythonPath")

    @field_validator("pipeline_path")
    @classmethod
    def _validate_pipeline_path(cls, value: str) -> str:
        return _validate_single_line(value.strip(), "converters.pdf2md.pipelinePath")

    @field_validator("retry_path")
    @classmethod
    def _validate_retry_path(cls, value: str) -> str:
        return _validate_single_line(value.strip(), "converters.pdf2md.retryPath")


class ConvertersSettings(_SettingsBase):
    """Global-only document converter configurations."""

    pdf2md: Pdf2MdConverterSettings = Field(default_factory=Pdf2MdConverterSettings)


class ResearchSettings(_SettingsBase):
    """Global-only external literature search & OA acquisition settings."""

    unpaywall_email: str = Field(
        default="",
        validation_alias=AliasChoices("unpaywallEmail", "unpaywall_email"),
        serialization_alias="unpaywallEmail",
    )
    semantic_scholar_api_key_env: str | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "semanticScholarApiKeyEnv", "semantic_scholar_api_key_env"
        ),
        serialization_alias="semanticScholarApiKeyEnv",
    )
    default_max_results: int = Field(
        default=10,
        validation_alias=AliasChoices("defaultMaxResults", "default_max_results"),
        serialization_alias="defaultMaxResults",
        ge=1,
        le=100,
    )

    @field_validator("unpaywall_email", mode="before")
    @classmethod
    def _coerce_email(cls, value: Any) -> Any:
        if value is None:
            return ""
        return value

    @field_validator("unpaywall_email")
    @classmethod
    def _validate_email(cls, value: str) -> str:
        stripped = _validate_single_line(
            value.strip(), "research.unpaywallEmail", max_length=320
        )
        if not stripped:
            return ""
        if any(ch.isspace() for ch in stripped) or "@" not in stripped:
            raise ValueError("research.unpaywallEmail must be a valid email address")
        local, _, domain = stripped.partition("@")
        if not local or not domain or "." not in domain:
            raise ValueError("research.unpaywallEmail must be a valid email address")
        return stripped

    @field_validator("semantic_scholar_api_key_env")
    @classmethod
    def _validate_s2_env(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = value.strip()
        if not stripped:
            return None
        if not ENV_VAR_NAME_PATTERN.fullmatch(stripped):
            raise ValueError(
                "research.semanticScholarApiKeyEnv must be a valid environment variable name"
            )
        return stripped


class GlobalSettingsDocument(_SettingsBase):
    """Canonical schema for ~/.cellwiki/settings.json."""

    schema_version: int = Field(
        default=SETTINGS_SCHEMA_VERSION,
        validation_alias=AliasChoices("schemaVersion", "schema_version"),
        serialization_alias="schemaVersion",
    )
    default_model: str | None = Field(
        default=None,
        validation_alias=AliasChoices("defaultModel", "default_model"),
        serialization_alias="defaultModel",
    )
    vlm_model: VlmModelRef | None = Field(
        default=None,
        validation_alias=AliasChoices("vlmModel", "vlm_model"),
        serialization_alias="vlmModel",
    )
    providers: dict[str, ProviderSetting] = Field(default_factory=dict)
    ui: UiSettings = Field(default_factory=UiSettings)
    auto_accept_pending_diffs: bool = Field(
        default=False,
        validation_alias=AliasChoices(
            "autoAcceptPendingDiffs", "auto_accept_pending_diffs"
        ),
        serialization_alias="autoAcceptPendingDiffs",
    )
    enable_external_research: bool = Field(
        default=False,
        validation_alias=AliasChoices(
            "enableExternalResearch", "enable_external_research"
        ),
        serialization_alias="enableExternalResearch",
    )
    log_level: str = Field(
        default="INFO",
        validation_alias=AliasChoices("logLevel", "log_level"),
        serialization_alias="logLevel",
    )
    agent: AgentSettings = Field(default_factory=AgentSettings)
    memory: MemorySettings = Field(default_factory=MemorySettings)
    converters: ConvertersSettings = Field(default_factory=ConvertersSettings)
    research: ResearchSettings = Field(default_factory=ResearchSettings)

    @field_validator("schema_version")
    @classmethod
    def _validate_schema_version(cls, value: int) -> int:
        if value != SETTINGS_SCHEMA_VERSION:
            raise ValueError(
                f"unsupported settings schemaVersion {value}; expected {SETTINGS_SCHEMA_VERSION}"
            )
        return value

    @field_validator("default_model", mode="before")
    @classmethod
    def _validate_default_model(cls, value: Any) -> str | None:
        parsed = parse_model_selection(value)
        return format_model_selection(parsed)

    @field_validator("vlm_model", mode="before")
    @classmethod
    def _validate_vlm_model(cls, value: Any) -> Any:
        if value is None:
            return None
        if isinstance(value, VlmModelRef):
            return value
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                return None
            parsed = parse_model_selection(stripped)
            if parsed is None:
                return None
            return {"provider_id": parsed.provider_id, "model_id": parsed.model_id}
        return value

    @field_validator("log_level")
    @classmethod
    def _validate_level(cls, value: str) -> str:
        return _validate_log_level(value)

    @field_validator("providers")
    @classmethod
    def _validate_provider_ids(
        cls, value: dict[str, ProviderSetting]
    ) -> dict[str, ProviderSetting]:
        for provider_id in value:
            if not PROVIDER_ID_PATTERN.fullmatch(provider_id):
                raise ValueError(
                    f"provider id {provider_id!r} must match ^[a-z0-9][a-z0-9._-]{{0,63}}$"
                )
        return value

    def default_selection(self) -> ModelSelection | None:
        return parse_model_selection(self.default_model)

    def to_disk_dict(self) -> dict[str, Any]:
        payload = self.model_dump(mode="json", by_alias=True, exclude_none=True)
        # Keep top-level structure legible and predictable when serialized.
        if "providers" not in payload:
            payload["providers"] = {}
        return payload


class WorkspaceAgentSettingsPatch(_SettingsBase):
    """Workspace-level partial overrides for agent runtime settings."""

    context_max_tokens: int | None = Field(
        default=None,
        validation_alias=AliasChoices("contextMaxTokens", "context_max_tokens"),
        serialization_alias="contextMaxTokens",
        ge=8_000,
        le=2_000_000,
    )
    context_retained_tokens: int | None = Field(
        default=None,
        validation_alias=AliasChoices("contextRetainedTokens", "context_retained_tokens"),
        serialization_alias="contextRetainedTokens",
        ge=4_000,
        le=200_000,
    )
    max_model_calls: int | None = Field(
        default=None,
        validation_alias=AliasChoices("maxModelCalls", "max_model_calls"),
        serialization_alias="maxModelCalls",
        ge=1,
        le=5000,
    )
    run_max_seconds: int | None = Field(
        default=None,
        validation_alias=AliasChoices("runMaxSeconds", "run_max_seconds"),
        serialization_alias="runMaxSeconds",
        ge=60,
        le=86_400,
    )
    request_timeout_seconds: float | None = Field(
        default=None,
        validation_alias=AliasChoices("requestTimeoutSeconds", "request_timeout_seconds"),
        serialization_alias="requestTimeoutSeconds",
        ge=5.0,
        le=300.0,
    )
    cancel_grace_seconds: int | None = Field(
        default=None,
        validation_alias=AliasChoices("cancelGraceSeconds", "cancel_grace_seconds"),
        serialization_alias="cancelGraceSeconds",
        ge=1,
        le=600,
    )
    stream_idle_seconds: int | None = Field(
        default=None,
        validation_alias=AliasChoices("streamIdleSeconds", "stream_idle_seconds"),
        serialization_alias="streamIdleSeconds",
        ge=1,
        le=3600,
    )
    attachment_preview_chars: int | None = Field(
        default=None,
        validation_alias=AliasChoices("attachmentPreviewChars", "attachment_preview_chars"),
        serialization_alias="attachmentPreviewChars",
        ge=0,
        le=20_000,
    )
    attachment_read_budget_chars: int | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "attachmentReadBudgetChars", "attachment_read_budget_chars"
        ),
        serialization_alias="attachmentReadBudgetChars",
        ge=0,
        le=20_000_000,
    )
    streaming: bool | None = None
    checkpointer: Literal["sqlite", "inmemory"] | None = None

    @field_validator("context_max_tokens")
    @classmethod
    def _validate_context_max(cls, value: int | None) -> int | None:
        if value is None:
            return None
        return _validate_context_preset(value)


class WorkspaceMemorySettingsPatch(_SettingsBase):
    """Workspace-level partial overrides for workspace memory settings."""

    enabled: bool | None = None
    generate: bool | None = None
    use: bool | None = None
    auto_extract: bool | None = Field(
        default=None,
        validation_alias=AliasChoices("autoExtract", "auto_extract"),
        serialization_alias="autoExtract",
    )
    debounce_minutes: int | None = Field(
        default=None,
        validation_alias=AliasChoices("debounceMinutes", "debounce_minutes"),
        serialization_alias="debounceMinutes",
        ge=1,
        le=720,
    )
    min_idle_hours: int | None = Field(
        default=None,
        validation_alias=AliasChoices("minIdleHours", "min_idle_hours"),
        serialization_alias="minIdleHours",
        ge=1,
        le=720,
    )
    max_age_days: int | None = Field(
        default=None,
        validation_alias=AliasChoices("maxAgeDays", "max_age_days"),
        serialization_alias="maxAgeDays",
        ge=1,
        le=3650,
    )
    max_threads_per_scan: int | None = Field(
        default=None,
        validation_alias=AliasChoices("maxThreadsPerScan", "max_threads_per_scan"),
        serialization_alias="maxThreadsPerScan",
        ge=1,
        le=100,
    )
    extract_concurrency: int | None = Field(
        default=None,
        validation_alias=AliasChoices("extractConcurrency", "extract_concurrency"),
        serialization_alias="extractConcurrency",
        ge=1,
        le=8,
    )
    daily_extractions: int | None = Field(
        default=None,
        validation_alias=AliasChoices("dailyExtractions", "daily_extractions"),
        serialization_alias="dailyExtractions",
        ge=1,
        le=500,
    )


class WorkspaceSettingsDocument(_SettingsBase):
    """Optional workspace override schema for <workspace>/.cellwiki/settings.json.

    Strictly forbids `providers`, `ui`, `vlmModel`, `converters`, `research`,
    and any secret fields.
    """

    schema_version: int = Field(
        default=SETTINGS_SCHEMA_VERSION,
        validation_alias=AliasChoices("schemaVersion", "schema_version"),
        serialization_alias="schemaVersion",
    )
    default_model: str | None = Field(
        default=None,
        validation_alias=AliasChoices("defaultModel", "default_model"),
        serialization_alias="defaultModel",
    )
    auto_accept_pending_diffs: bool | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "autoAcceptPendingDiffs", "auto_accept_pending_diffs"
        ),
        serialization_alias="autoAcceptPendingDiffs",
    )
    enable_external_research: bool | None = Field(
        default=None,
        validation_alias=AliasChoices(
            "enableExternalResearch", "enable_external_research"
        ),
        serialization_alias="enableExternalResearch",
    )
    log_level: str | None = Field(
        default=None,
        validation_alias=AliasChoices("logLevel", "log_level"),
        serialization_alias="logLevel",
    )
    agent: WorkspaceAgentSettingsPatch | None = None
    memory: WorkspaceMemorySettingsPatch | None = None

    @model_validator(mode="before")
    @classmethod
    def _reject_global_only_and_secrets(cls, data: Any) -> Any:
        if not isinstance(data, dict):
            return data
        for forbidden in GLOBAL_ONLY_TOP_LEVEL_KEYS:
            if forbidden in data:
                raise ValueError(
                    f"workspace settings.json cannot declare global-only section {forbidden!r}"
                )
        secret_key = _contains_forbidden_secret_keys(data)
        if secret_key is not None:
            raise ValueError(
                f"workspace settings.json must never contain secret key {secret_key!r}"
            )
        return data

    @field_validator("schema_version")
    @classmethod
    def _validate_schema_version(cls, value: int) -> int:
        if value != SETTINGS_SCHEMA_VERSION:
            raise ValueError(
                f"unsupported workspace settings schemaVersion {value}; expected {SETTINGS_SCHEMA_VERSION}"
            )
        return value

    @field_validator("default_model", mode="before")
    @classmethod
    def _validate_default_model(cls, value: Any) -> str | None:
        parsed = parse_model_selection(value)
        return format_model_selection(parsed)

    @field_validator("log_level")
    @classmethod
    def _validate_level(cls, value: str | None) -> str | None:
        if value is None:
            return None
        return _validate_log_level(value)

    def default_selection(self) -> ModelSelection | None:
        return parse_model_selection(self.default_model)

    def to_disk_dict(self) -> dict[str, Any]:
        payload = self.model_dump(mode="json", by_alias=True, exclude_none=True)
        for nested in ("agent", "memory"):
            if nested in payload and not payload[nested]:
                payload.pop(nested, None)
        return payload

    def has_overrides(self) -> bool:
        data = self.to_disk_dict()
        return any(key != "schemaVersion" for key in data)


class AppStateDocument(_SettingsBase):
    """Machine-local desktop application state stored in ~/.cellwiki/state.json."""

    schema_version: int = Field(
        default=STATE_SCHEMA_VERSION,
        validation_alias=AliasChoices("schemaVersion", "schema_version"),
        serialization_alias="schemaVersion",
    )
    last_workspace: str | None = Field(
        default=None,
        validation_alias=AliasChoices("lastWorkspace", "last_workspace"),
        serialization_alias="lastWorkspace",
    )
    recent_workspaces: list[str] = Field(
        default_factory=list,
        validation_alias=AliasChoices("recentWorkspaces", "recent_workspaces"),
        serialization_alias="recentWorkspaces",
    )

    @field_validator("schema_version")
    @classmethod
    def _validate_schema_version(cls, value: int) -> int:
        if value != STATE_SCHEMA_VERSION:
            raise ValueError(
                f"unsupported state schemaVersion {value}; expected {STATE_SCHEMA_VERSION}"
            )
        return value

    @field_validator("last_workspace")
    @classmethod
    def _validate_last_workspace(cls, value: str | None) -> str | None:
        if value is None:
            return None
        stripped = _validate_single_line(value.strip(), "lastWorkspace")
        return stripped or None

    @field_validator("recent_workspaces")
    @classmethod
    def _validate_recent(cls, value: list[str]) -> list[str]:
        cleaned: list[str] = []
        for item in value:
            stripped = _validate_single_line(str(item).strip(), "recentWorkspaces")
            if stripped and stripped not in cleaned:
                cleaned.append(stripped)
        return cleaned[:20]

    def to_disk_dict(self) -> dict[str, Any]:
        return self.model_dump(mode="json", by_alias=True, exclude_none=True)


GlobalSettings = GlobalSettingsDocument
WorkspaceSettings = WorkspaceSettingsDocument


__all__ = [
    "AgentSettings",
    "AppStateDocument",
    "ConvertersSettings",
    "DEFAULT_CONTEXT_MAX_TOKENS",
    "GLOBAL_ONLY_TOP_LEVEL_KEYS",
    "GlobalSettings",
    "GlobalSettingsDocument",
    "MemorySettings",
    "Pdf2MdConverterSettings",
    "ProviderModelSetting",
    "ProviderSetting",
    "ResearchSettings",
    "SETTINGS_SCHEMA_VERSION",
    "STATE_SCHEMA_VERSION",
    "SUPPORTED_LANGUAGES",
    "SUPPORTED_LOG_LEVELS",
    "SUPPORTED_THEMES",
    "UiSettings",
    "VlmModelRef",
    "WORKSPACE_FORBIDDEN_KEY_NAMES",
    "WorkspaceAgentSettingsPatch",
    "WorkspaceMemorySettingsPatch",
    "WorkspaceSettings",
    "WorkspaceSettingsDocument",
]
