# =============================================================================
# 统一配置存储服务 —— 两层 settings.json、全局密钥库、应用状态与一次性迁移
# =============================================================================
# 合并优先级（由低到高）：
#   1. 代码内置默认值（domain/settings.py）
#   2. 用户全局 ~/.cellwiki/settings.json（可由 CELLWIKI_CONFIG_DIR 重定向）
#   3. 工作区覆盖 <workspace>/.cellwiki/settings.json（可选，禁止 providers/ui/apiKey）
#   4. 进程环境变量（仅作临时/CI/测试覆盖，永不读取或写入 .env 文件）
#
# 密钥解析优先级（按 provider_id 全局共享）：
#   apiKeyEnv 指向的进程环境变量 > 系统 Keyring（打包态） / credentials.json > 全局手写 inline apiKey
#
# 一次性迁移：仅当 <config_dir>/settings.json 尚不存在时，从候选旧根的
# model_providers.json / model_provider_keys.json / .env / tui.json 导入一次，
# 原文件保留不删；此后彻底脱离 .env 与 mtime 双向同步。
# =============================================================================

"""Unified two-tier JSON settings store, global secret store, state & migration."""

from __future__ import annotations

import json
import logging
import os
import threading
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Literal, Protocol

from pydantic import ValidationError

from cellwiki.domain.model_provider import (
    AGENT_CONTEXT_MAX_TOKEN_PRESETS,
    normalize_wire_protocol,
)
from cellwiki.domain.model_providers import (
    LEGACY_PROVIDER_ID,
    ModelSelection,
    format_model_selection,
    parse_model_selection,
)
from cellwiki.domain.settings import (
    AgentSettings,
    AppStateDocument,
    ConvertersSettings,
    GlobalSettingsDocument,
    MemorySettings,
    Pdf2MdConverterSettings,
    ProviderModelSetting,
    ProviderSetting,
    ResearchSettings,
    SETTINGS_SCHEMA_VERSION,
    UiSettings,
    VlmModelRef,
    WORKSPACE_FORBIDDEN_KEY_NAMES,
    WorkspaceAgentSettingsPatch,
    WorkspaceMemorySettingsPatch,
    WorkspaceSettingsDocument,
)
from cellwiki.services.credentials import CredentialStore
from cellwiki.services.pdf2md_env import resolve_pdf2md_paths
from cellwiki.services.prompt_cache import FALLBACK_MODEL_INPUT_TOKENS

ConfigSource = Literal["default", "global", "workspace", "env"]
SecretSource = Literal["env", "system", "credentials", "inline", "none"]
SettingsScope = Literal["global", "workspace"]


class SettingsValidationError(ValueError):
    """Raised when settings JSON or an update request fails validation."""


class _SecretEntry(Protocol):
    def get(self) -> str | None: ...

    def set(self, value: str) -> bool: ...

    def delete(self) -> bool: ...


def default_config_dir() -> Path:
    """Resolve user-global CellWiki config directory (shared across Desktop/TUI/daemon)."""
    configured = os.getenv("CELLWIKI_CONFIG_DIR", "").strip()
    if configured:
        return Path(configured).expanduser().resolve()
    return (Path.home() / ".cellwiki").resolve()


def _write_json_atomic(path: Path, payload: dict[str, Any], *, private: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    if private and os.name != "nt":
        try:
            os.chmod(temporary, 0o600)
        except OSError:
            pass
    temporary.replace(path)
    if private and os.name != "nt":
        try:
            os.chmod(path, 0o600)
        except OSError:
            pass


def _parse_bool(raw: str) -> bool | None:
    lowered = raw.strip().lower()
    if lowered in {"1", "true", "yes", "on"}:
        return True
    if lowered in {"0", "false", "no", "off"}:
        return False
    return None


def _parse_int(raw: str) -> int | None:
    try:
        return int(raw.strip())
    except (TypeError, ValueError):
        return None


def _parse_float(raw: str) -> float | None:
    try:
        return float(raw.strip())
    except (TypeError, ValueError):
        return None


def _parse_env_file(env_path: Path) -> dict[str, str]:
    """Read-only parser for legacy `.env` files during one-time migration."""
    if not env_path.is_file():
        return {}
    values: dict[str, str] = {}
    try:
        lines = env_path.read_text(encoding="utf-8").splitlines()
    except OSError:
        return {}
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, raw_value = stripped.split("=", 1)
        key = key.strip()
        value = raw_value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
            quote = value[0]
            value = value[1:-1]
            if quote == '"':
                value = (
                    value.replace("\\n", "\n")
                    .replace('\\"', '"')
                    .replace("\\\\", "\\")
                )
        if key:
            values[key] = value
    return values


def _env_first(*names: str) -> str | None:
    for name in names:
        raw = os.environ.get(name)
        if raw is not None and raw.strip() != "":
            return raw.strip()
    return None


def _find_forbidden_secret_key(payload: Any) -> str | None:
    if isinstance(payload, dict):
        for key, item in payload.items():
            if str(key) in WORKSPACE_FORBIDDEN_KEY_NAMES:
                return str(key)
            found = _find_forbidden_secret_key(item)
            if found is not None:
                return found
    elif isinstance(payload, list):
        for item in payload:
            found = _find_forbidden_secret_key(item)
            if found is not None:
                return found
    return None


@dataclass(frozen=True)
class EffectiveSettingsView:
    """Merged configuration snapshot plus layer documents and provenance."""

    effective: GlobalSettingsDocument
    global_doc: GlobalSettingsDocument
    workspace_doc: WorkspaceSettingsDocument
    sources: dict[str, ConfigSource]


EffectiveSettings = EffectiveSettingsView


# Canonical flat API / TUI key -> (section, field_name, allowed_in_workspace)
_FLAT_KEY_MAP: dict[str, tuple[str | None, str, bool]] = {
    "default_model": (None, "default_model", True),
    "defaultModel": (None, "default_model", True),
    "vlm_model": (None, "vlm_model", False),
    "vlmModel": (None, "vlm_model", False),
    "app_language": ("ui", "language", False),
    "ui_language": ("ui", "language", False),
    "ui.language": ("ui", "language", False),
    "ui_theme": ("ui", "theme", False),
    "ui.theme": ("ui", "theme", False),
    "theme": ("ui", "theme", False),
    "ui_editor": ("ui", "editor", False),
    "ui.editor": ("ui", "editor", False),
    "editor": ("ui", "editor", False),
    "auto_accept_pending_diffs": (None, "auto_accept_pending_diffs", True),
    "autoAcceptPendingDiffs": (None, "auto_accept_pending_diffs", True),
    "enable_external_research": (None, "enable_external_research", True),
    "enableExternalResearch": (None, "enable_external_research", True),
    "log_level": (None, "log_level", True),
    "logLevel": (None, "log_level", True),
    "agent_context_max_tokens": ("agent", "context_max_tokens", True),
    "agent.context_max_tokens": ("agent", "context_max_tokens", True),
    "agent.contextMaxTokens": ("agent", "context_max_tokens", True),
    "agent_context_retained_tokens": ("agent", "context_retained_tokens", True),
    "agent.context_retained_tokens": ("agent", "context_retained_tokens", True),
    "agent.contextRetainedTokens": ("agent", "context_retained_tokens", True),
    "agent_max_model_calls": ("agent", "max_model_calls", True),
    "agent.max_model_calls": ("agent", "max_model_calls", True),
    "agent.maxModelCalls": ("agent", "max_model_calls", True),
    "agent_run_max_seconds": ("agent", "run_max_seconds", True),
    "agent.run_max_seconds": ("agent", "run_max_seconds", True),
    "agent.runMaxSeconds": ("agent", "run_max_seconds", True),
    "openai_request_timeout_seconds": ("agent", "request_timeout_seconds", True),
    "agent_request_timeout_seconds": ("agent", "request_timeout_seconds", True),
    "agent.request_timeout_seconds": ("agent", "request_timeout_seconds", True),
    "agent.requestTimeoutSeconds": ("agent", "request_timeout_seconds", True),
    "agent_cancel_grace_seconds": ("agent", "cancel_grace_seconds", True),
    "agent.cancel_grace_seconds": ("agent", "cancel_grace_seconds", True),
    "agent_stream_idle_seconds": ("agent", "stream_idle_seconds", True),
    "agent.stream_idle_seconds": ("agent", "stream_idle_seconds", True),
    "agent_attachment_preview_chars": ("agent", "attachment_preview_chars", True),
    "agent_attachment_read_budget_chars": ("agent", "attachment_read_budget_chars", True),
    "agent_streaming": ("agent", "streaming", True),
    "agent.streaming": ("agent", "streaming", True),
    "agent_checkpointer": ("agent", "checkpointer", True),
    "agent.checkpointer": ("agent", "checkpointer", True),
    "agent_memory_enabled": ("memory", "enabled", True),
    "memory.enabled": ("memory", "enabled", True),
    "agent_memory_generate": ("memory", "generate", True),
    "memory.generate": ("memory", "generate", True),
    "agent_memory_use": ("memory", "use", True),
    "memory.use": ("memory", "use", True),
    "agent_memory_auto_extract": ("memory", "auto_extract", True),
    "memory.auto_extract": ("memory", "auto_extract", True),
    "memory.autoExtract": ("memory", "auto_extract", True),
    "agent_memory_debounce_minutes": ("memory", "debounce_minutes", True),
    "memory.debounce_minutes": ("memory", "debounce_minutes", True),
    "memory.debounceMinutes": ("memory", "debounce_minutes", True),
    "agent_memory_min_idle_hours": ("memory", "min_idle_hours", True),
    "memory.min_idle_hours": ("memory", "min_idle_hours", True),
    "memory.minIdleHours": ("memory", "min_idle_hours", True),
    "agent_memory_max_age_days": ("memory", "max_age_days", True),
    "memory.max_age_days": ("memory", "max_age_days", True),
    "memory.maxAgeDays": ("memory", "max_age_days", True),
    "agent_memory_max_threads_per_scan": ("memory", "max_threads_per_scan", True),
    "memory.max_threads_per_scan": ("memory", "max_threads_per_scan", True),
    "memory.maxThreadsPerScan": ("memory", "max_threads_per_scan", True),
    "agent_memory_extract_concurrency": ("memory", "extract_concurrency", True),
    "memory.extract_concurrency": ("memory", "extract_concurrency", True),
    "memory.extractConcurrency": ("memory", "extract_concurrency", True),
    "agent_memory_daily_extractions": ("memory", "daily_extractions", True),
    "memory.daily_extractions": ("memory", "daily_extractions", True),
    "memory.dailyExtractions": ("memory", "daily_extractions", True),
    # Global-only converters.pdf2md settings
    "converters.pdf2md.enabled": ("converters.pdf2md", "enabled", False),
    "pdf2md_enabled": ("converters.pdf2md", "enabled", False),
    "converters.pdf2md.python_path": ("converters.pdf2md", "python_path", False),
    "converters.pdf2md.pythonPath": ("converters.pdf2md", "python_path", False),
    "pdf2md_python_path": ("converters.pdf2md", "python_path", False),
    "converters.pdf2md.pipeline_path": ("converters.pdf2md", "pipeline_path", False),
    "converters.pdf2md.pipelinePath": ("converters.pdf2md", "pipeline_path", False),
    "pdf2md_pipeline_path": ("converters.pdf2md", "pipeline_path", False),
    "converters.pdf2md.retry_path": ("converters.pdf2md", "retry_path", False),
    "converters.pdf2md.retryPath": ("converters.pdf2md", "retry_path", False),
    "pdf2md_retry_path": ("converters.pdf2md", "retry_path", False),
    "converters.pdf2md.filter_size_kb": ("converters.pdf2md", "filter_size_kb", False),
    "converters.pdf2md.filterSizeKb": ("converters.pdf2md", "filter_size_kb", False),
    "pdf2md_filter_size_kb": ("converters.pdf2md", "filter_size_kb", False),
    "converters.pdf2md.offline": ("converters.pdf2md", "offline", False),
    "pdf2md_offline": ("converters.pdf2md", "offline", False),
    "converters.pdf2md.use_hf_mirror": ("converters.pdf2md", "use_hf_mirror", False),
    "converters.pdf2md.useHfMirror": ("converters.pdf2md", "use_hf_mirror", False),
    "pdf2md_use_hf_mirror": ("converters.pdf2md", "use_hf_mirror", False),
    "converters.pdf2md.timeout_seconds": ("converters.pdf2md", "timeout_seconds", False),
    "converters.pdf2md.timeoutSeconds": ("converters.pdf2md", "timeout_seconds", False),
    "pdf2md_timeout_seconds": ("converters.pdf2md", "timeout_seconds", False),
    # Global-only research settings
    "research.unpaywall_email": ("research", "unpaywall_email", False),
    "research.unpaywallEmail": ("research", "unpaywall_email", False),
    "research_unpaywall_email": ("research", "unpaywall_email", False),
    "research.semantic_scholar_api_key_env": (
        "research",
        "semantic_scholar_api_key_env",
        False,
    ),
    "research.semanticScholarApiKeyEnv": (
        "research",
        "semantic_scholar_api_key_env",
        False,
    ),
    "research_semantic_scholar_api_key_env": (
        "research",
        "semantic_scholar_api_key_env",
        False,
    ),
    "research.default_max_results": ("research", "default_max_results", False),
    "research.defaultMaxResults": ("research", "default_max_results", False),
    "research_default_max_results": ("research", "default_max_results", False),
}


class SettingsStore:
    """Thread-safe reader/writer for two-tier JSON settings, secrets, and state."""

    def __init__(
        self,
        workspace_root: Path | None = None,
        *,
        config_dir: Path | None = None,
        prefer_system_store: bool | None = None,
        credential_factory: Callable[[str], _SecretEntry] | None = None,
        legacy_roots: Sequence[Path] | None = None,
    ):
        self.config_dir = Path(config_dir or default_config_dir()).expanduser().resolve()
        self.workspace_root = (
            Path(workspace_root).expanduser().resolve()
            if workspace_root is not None
            else None
        )
        self.global_settings_path = self.config_dir / "settings.json"
        self.credentials_path = self.config_dir / "credentials.json"
        self.state_path = self.config_dir / "state.json"
        self.workspace_settings_path = (
            self.workspace_root / ".cellwiki" / "settings.json"
            if self.workspace_root is not None
            else None
        )
        self.prefer_system_store = (
            os.getenv("CELLWIKI_PACKAGED") == "1"
            if prefer_system_store is None
            else prefer_system_store
        )
        self._credential_factory = credential_factory or (
            lambda entry: CredentialStore.for_global(entry)
        )
        roots: list[Path] = []
        if legacy_roots is not None:
            for item in legacy_roots:
                resolved = Path(item).expanduser().resolve()
                if resolved not in roots:
                    roots.append(resolved)
        elif self.workspace_root is not None:
            roots.append(self.workspace_root)
        self._legacy_roots = tuple(roots)
        self._lock = threading.RLock()
        self._migration_checked = False

    # ------------------------------------------------------------------
    # 一次性旧配置自动迁移（原文件保留不删，迁移后彻底脱离旧轨）
    # ------------------------------------------------------------------
    def ensure_migrated(self) -> bool:
        """Migrate legacy `.env` / `model_providers.json` / `tui.json` once if needed."""
        with self._lock:
            return self._maybe_migrate_locked()

    def _maybe_migrate_locked(self) -> bool:
        if self._migration_checked:
            return False
        self._migration_checked = True
        if self.global_settings_path.exists():
            return False

        migrated_any = False
        providers: dict[str, ProviderSetting] = {}
        default_model: str | None = None
        secrets_to_store: dict[str, str] = {}

        ui_data: dict[str, Any] = {}
        agent_data: dict[str, Any] = {}
        memory_data: dict[str, Any] = {}
        top_data: dict[str, Any] = {}
        last_workspace: str | None = None

        # 1. Legacy TUI theme (~/.cellwiki/tui.json)
        legacy_tui = self.config_dir / "tui.json"
        if legacy_tui.is_file():
            try:
                tui_payload = json.loads(legacy_tui.read_text(encoding="utf-8"))
                theme = tui_payload.get("theme") if isinstance(tui_payload, dict) else None
                if isinstance(theme, str) and theme.strip():
                    ui_data["theme"] = theme.strip().lower()
                    migrated_any = True
            except (OSError, ValueError):
                pass

        # 2. Legacy model_providers.json (first legacy root that has one)
        for legacy_root in self._legacy_roots:
            legacy_catalog_path = legacy_root / "data" / "runtime" / "model_providers.json"
            if not legacy_catalog_path.is_file():
                continue
            try:
                raw_cat = json.loads(legacy_catalog_path.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                continue
            if not isinstance(raw_cat, dict):
                continue
            legacy_keys: dict[str, str] = {}
            legacy_keys_path = legacy_root / "data" / "runtime" / "model_provider_keys.json"
            if legacy_keys_path.is_file():
                try:
                    loaded_keys = json.loads(legacy_keys_path.read_text(encoding="utf-8"))
                    if isinstance(loaded_keys, dict):
                        legacy_keys = {
                            str(k): str(v)
                            for k, v in loaded_keys.items()
                            if isinstance(v, str) and v.strip()
                        }
                except (OSError, ValueError):
                    pass

            for raw_provider in raw_cat.get("providers") or []:
                if not isinstance(raw_provider, dict):
                    continue
                pid = str(raw_provider.get("id") or "").strip()
                if not pid or pid in providers:
                    continue
                models_list: list[ProviderModelSetting] = []
                for raw_model in raw_provider.get("models") or []:
                    if not isinstance(raw_model, dict):
                        continue
                    try:
                        models_list.append(
                            ProviderModelSetting(
                                id=str(raw_model.get("id") or ""),
                                display_name=raw_model.get("display_name")
                                or raw_model.get("displayName"),
                                enabled=bool(raw_model.get("enabled", True)),
                                max_input_tokens=raw_model.get("max_input_tokens")
                                or raw_model.get("maxInputTokens"),
                            )
                        )
                    except ValidationError:
                        continue
                try:
                    providers[pid] = ProviderSetting(
                        name=str(raw_provider.get("name") or pid),
                        base_url=str(
                            raw_provider.get("base_url")
                            or raw_provider.get("baseUrl")
                            or ""
                        ),
                        protocol=str(raw_provider.get("protocol") or "chat_completions"),
                        enabled=bool(raw_provider.get("enabled", True)),
                        models=models_list,
                        request_overrides=dict(
                            raw_provider.get("request_overrides")
                            or raw_provider.get("requestOverrides")
                            or {}
                        ),
                        source=str(raw_provider.get("source") or "user"),
                    )
                    migrated_any = True
                except ValidationError:
                    continue

                secret = legacy_keys.get(pid)
                if not secret and self.prefer_system_store:
                    secret = CredentialStore(
                        legacy_root, entry=f"provider.{pid}"
                    ).get()
                if secret:
                    secrets_to_store[pid] = secret

            if raw_cat.get("default_selection") is not None:
                try:
                    parsed_default = parse_model_selection(raw_cat["default_selection"])
                    default_model = format_model_selection(parsed_default)
                except ValueError:
                    pass
            if migrated_any:
                break

        # 3. Legacy .env (first legacy root with .env)
        for legacy_root in self._legacy_roots:
            env_values = _parse_env_file(legacy_root / ".env")
            if not env_values:
                continue
            migrated_any = True

            if "APP_LANGUAGE" in env_values and env_values["APP_LANGUAGE"].strip() in {
                "zh-CN",
                "en",
            }:
                ui_data["language"] = env_values["APP_LANGUAGE"].strip()
            if "LOG_LEVEL" in env_values and env_values["LOG_LEVEL"].strip():
                top_data["log_level"] = env_values["LOG_LEVEL"].strip().upper()
            for env_key, target_key in (
                ("AUTO_ACCEPT_PENDING_DIFFS", "auto_accept_pending_diffs"),
                ("ENABLE_EXTERNAL_RESEARCH", "enable_external_research"),
            ):
                if env_key in env_values:
                    parsed_bool = _parse_bool(env_values[env_key])
                    if parsed_bool is not None:
                        top_data[target_key] = parsed_bool

            if "AGENT_CONTEXT_MAX_TOKENS" in env_values:
                parsed_ctx = _parse_int(env_values["AGENT_CONTEXT_MAX_TOKENS"])
                if parsed_ctx in AGENT_CONTEXT_MAX_TOKEN_PRESETS:
                    agent_data["context_max_tokens"] = parsed_ctx
            if "AGENT_CONTEXT_RETAINED_TOKENS" in env_values:
                parsed_ret = _parse_int(env_values["AGENT_CONTEXT_RETAINED_TOKENS"])
                if parsed_ret is not None and 4_000 <= parsed_ret <= 200_000:
                    agent_data["context_retained_tokens"] = parsed_ret
            max_calls_raw = env_values.get("AGENT_MAX_MODEL_CALLS") or env_values.get(
                "AGENT_MAX_TOOL_STEPS"
            )
            if max_calls_raw:
                parsed_calls = _parse_int(max_calls_raw)
                if parsed_calls is not None and 1 <= parsed_calls <= 5000:
                    agent_data["max_model_calls"] = parsed_calls
            if "AGENT_RUN_MAX_SECONDS" in env_values:
                parsed_sec = _parse_int(env_values["AGENT_RUN_MAX_SECONDS"])
                if parsed_sec is not None and 60 <= parsed_sec <= 86_400:
                    agent_data["run_max_seconds"] = parsed_sec
            if "OPENAI_REQUEST_TIMEOUT_SECONDS" in env_values:
                parsed_to = _parse_float(env_values["OPENAI_REQUEST_TIMEOUT_SECONDS"])
                if parsed_to is not None and 5.0 <= parsed_to <= 300.0:
                    agent_data["request_timeout_seconds"] = parsed_to
            if "AGENT_STREAMING" in env_values:
                parsed_stream = _parse_bool(env_values["AGENT_STREAMING"])
                if parsed_stream is not None:
                    agent_data["streaming"] = parsed_stream
            if "AGENT_CHECKPOINTER" in env_values and env_values["AGENT_CHECKPOINTER"].strip() in {
                "sqlite",
                "inmemory",
            }:
                agent_data["checkpointer"] = env_values["AGENT_CHECKPOINTER"].strip()

            for env_key, field_name in (
                ("AGENT_MEMORY_ENABLED", "enabled"),
                ("AGENT_MEMORY_GENERATE", "generate"),
                ("AGENT_MEMORY_USE", "use"),
                ("AGENT_MEMORY_AUTO_EXTRACT", "auto_extract"),
            ):
                if env_key in env_values:
                    parsed_bool = _parse_bool(env_values[env_key])
                    if parsed_bool is not None:
                        memory_data[field_name] = parsed_bool
            for env_key, field_name, lo, hi in (
                ("AGENT_MEMORY_DEBOUNCE_MINUTES", "debounce_minutes", 1, 720),
                ("AGENT_MEMORY_MIN_IDLE_HOURS", "min_idle_hours", 1, 720),
                ("AGENT_MEMORY_MAX_AGE_DAYS", "max_age_days", 1, 3650),
                ("AGENT_MEMORY_MAX_THREADS_PER_SCAN", "max_threads_per_scan", 1, 100),
                ("AGENT_MEMORY_EXTRACT_CONCURRENCY", "extract_concurrency", 1, 8),
                ("AGENT_MEMORY_DAILY_EXTRACTIONS", "daily_extractions", 1, 500),
            ):
                if env_key in env_values:
                    parsed_int = _parse_int(env_values[env_key])
                    if parsed_int is not None and lo <= parsed_int <= hi:
                        memory_data[field_name] = parsed_int

            if env_values.get("PROJECT_ROOT", "").strip():
                last_workspace = env_values["PROJECT_ROOT"].strip()

            # Only synthesize a legacy provider if no catalog providers were imported
            if not providers:
                legacy_model = env_values.get("OPENAI_MODEL", "").strip()
                legacy_base = env_values.get("OPENAI_BASE_URL", "").strip()
                legacy_key = env_values.get("OPENAI_API_KEY", "").strip()
                if not legacy_key and self.prefer_system_store:
                    legacy_key = (
                        CredentialStore(legacy_root, entry="openai").get() or ""
                    ).strip()
                if legacy_model:
                    raw_proto = env_values.get("OPENAI_API_PROTOCOL", "chat_completions").strip()
                    try:
                        proto = normalize_wire_protocol(raw_proto or "chat_completions")
                    except ValueError:
                        proto = "chat_completions"
                    max_in = _parse_int(env_values.get("OPENAI_MAX_INPUT_TOKENS", ""))
                    if max_in is not None and not (8_000 <= max_in <= 2_000_000):
                        max_in = None
                    try:
                        providers[LEGACY_PROVIDER_ID] = ProviderSetting(
                            name="默认供应商",
                            base_url=legacy_base,
                            protocol=proto,
                            enabled=True,
                            models=[
                                ProviderModelSetting(
                                    id=legacy_model,
                                    max_input_tokens=max_in,
                                )
                            ],
                            source="legacy",
                        )
                        default_model = f"{LEGACY_PROVIDER_ID}/{legacy_model}"
                        if legacy_key:
                            secrets_to_store[LEGACY_PROVIDER_ID] = legacy_key
                    except ValidationError:
                        pass
            break

        if not migrated_any:
            return False

        try:
            doc = GlobalSettingsDocument(
                schema_version=SETTINGS_SCHEMA_VERSION,
                default_model=default_model,
                providers=providers,
                ui=UiSettings(**ui_data),
                agent=AgentSettings(**agent_data),
                memory=MemorySettings(**memory_data),
                **top_data,
            )
        except ValidationError:
            doc = GlobalSettingsDocument(
                schema_version=SETTINGS_SCHEMA_VERSION,
                default_model=default_model,
                providers=providers,
            )

        self._save_global_locked(doc)
        for pid, secret_val in secrets_to_store.items():
            self.write_provider_secret(pid, secret_val)
        if last_workspace and not self.state_path.exists():
            self.set_last_workspace(last_workspace)
        return True

    # ------------------------------------------------------------------
    # 读取与持久化
    # ------------------------------------------------------------------
    def load_global(self) -> GlobalSettingsDocument:
        with self._lock:
            return self._load_global_locked()[0]

    def _load_global_locked(self) -> tuple[GlobalSettingsDocument, dict[str, Any]]:
        self._maybe_migrate_locked()
        if not self.global_settings_path.is_file():
            return GlobalSettingsDocument(), {}
        try:
            raw = json.loads(self.global_settings_path.read_text(encoding="utf-8"))
        except Exception as error:
            raise SettingsValidationError(
                f"global settings at {self.global_settings_path} is invalid JSON: {error}"
            ) from None
        if not isinstance(raw, dict):
            raise SettingsValidationError(
                f"global settings at {self.global_settings_path} must be a JSON object"
            )
        try:
            doc = GlobalSettingsDocument.model_validate(raw)
        except ValidationError as error:
            raise SettingsValidationError(
                f"global settings at {self.global_settings_path} failed validation: {error}"
            ) from None
        return self._repair_global_default(doc), raw

    def _repair_global_default(
        self, doc: GlobalSettingsDocument
    ) -> GlobalSettingsDocument:
        selection = doc.default_selection()
        if selection is None:
            return doc
        provider = doc.providers.get(selection.provider_id)
        if provider is not None and any(m.id == selection.model_id for m in provider.models):
            return doc
        return doc.model_copy(update={"default_model": None})

    def save_global(self, doc: GlobalSettingsDocument) -> None:
        with self._lock:
            self._save_global_locked(doc)

    def _save_global_locked(self, doc: GlobalSettingsDocument) -> None:
        _write_json_atomic(self.global_settings_path, doc.to_disk_dict())

    def load_workspace(self) -> WorkspaceSettingsDocument:
        with self._lock:
            return self._load_workspace_locked()[0]

    def _load_workspace_locked(self) -> tuple[WorkspaceSettingsDocument, dict[str, Any]]:
        if self.workspace_settings_path is None or not self.workspace_settings_path.is_file():
            return WorkspaceSettingsDocument(), {}
        try:
            raw = json.loads(self.workspace_settings_path.read_text(encoding="utf-8"))
        except Exception as error:
            raise SettingsValidationError(
                f"workspace settings at {self.workspace_settings_path} is invalid JSON: {error}"
            ) from None
        if not isinstance(raw, dict):
            raise SettingsValidationError(
                f"workspace settings at {self.workspace_settings_path} must be a JSON object"
            )
        try:
            doc = WorkspaceSettingsDocument.model_validate(raw)
        except ValidationError as error:
            raise SettingsValidationError(
                f"workspace settings at {self.workspace_settings_path} failed validation: {error}"
            ) from None
        return doc, raw

    def _save_workspace_locked(self, doc: WorkspaceSettingsDocument) -> None:
        if self.workspace_settings_path is None:
            raise SettingsValidationError("no workspace is bound for workspace-scoped settings")
        if not doc.has_overrides():
            self.workspace_settings_path.unlink(missing_ok=True)
            return
        _write_json_atomic(self.workspace_settings_path, doc.to_disk_dict())

    # ------------------------------------------------------------------
    # 全局密钥管理（Keyring 优先 -> credentials.json -> 全局 inline apiKey）
    # ------------------------------------------------------------------
    def _credential(self, provider_id: str) -> _SecretEntry | None:
        return (
            self._credential_factory(f"provider.{provider_id}")
            if self.prefer_system_store
            else None
        )

    def _read_credentials_file(self) -> dict[str, str]:
        if not self.credentials_path.is_file():
            return {}
        try:
            payload = json.loads(self.credentials_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}
        if not isinstance(payload, dict):
            return {}
        return {
            str(k): v
            for k, v in payload.items()
            if isinstance(v, str) and v.strip()
        }

    def resolve_provider_secret(
        self,
        provider_id: str,
        provider: ProviderSetting | None = None,
    ) -> tuple[str | None, SecretSource]:
        """Resolve a provider's API key following `apiKeyEnv > keyring/credentials > inline`."""
        with self._lock:
            if provider is None:
                doc, _ = self._load_global_locked()
                provider = doc.providers.get(provider_id)

            if provider is not None and provider.api_key_env:
                env_val = os.environ.get(provider.api_key_env, "").strip()
                if env_val:
                    return env_val, "env"

            store = self._credential(provider_id)
            if store is not None:
                value = store.get()
                if value:
                    return value, "system"

            file_keys = self._read_credentials_file()
            file_val = file_keys.get(provider_id)
            if file_val:
                return file_val, "credentials"

            if provider is not None and provider.api_key:
                return provider.api_key, "inline"

            return None, "none"

    def write_provider_secret(
        self, provider_id: str, value: str
    ) -> Literal["system", "credentials"]:
        cleaned = value.strip()
        with self._lock:
            store = self._credential(provider_id)
            if store is not None and store.set(cleaned):
                # Remove any stale fallback file entry so Keyring stays authoritative.
                self._remove_credential_file_entry(provider_id)
                return "system"
            keys = self._read_credentials_file()
            keys[provider_id] = cleaned
            _write_json_atomic(self.credentials_path, keys, private=True)
            return "credentials"

    def delete_provider_secret(self, provider_id: str) -> None:
        with self._lock:
            store = self._credential(provider_id)
            if store is not None:
                store.delete()
            self._remove_credential_file_entry(provider_id)

    def _remove_credential_file_entry(self, provider_id: str) -> None:
        if not self.credentials_path.is_file():
            return
        keys = self._read_credentials_file()
        if provider_id in keys:
            keys.pop(provider_id)
            _write_json_atomic(self.credentials_path, keys, private=True)

    # ------------------------------------------------------------------
    # 两层合并 + 进程环境变量覆盖
    # ------------------------------------------------------------------
    def resolve_effective(self) -> EffectiveSettingsView:
        with self._lock:
            global_doc, raw_global = self._load_global_locked()
            workspace_doc, raw_ws = self._load_workspace_locked()

            sources: dict[str, ConfigSource] = {}

            def _global_has(section: str | None, snake: str, camel: str) -> bool:
                if section is None:
                    return snake in raw_global or camel in raw_global
                sub = raw_global.get(section)
                return isinstance(sub, dict) and (snake in sub or camel in sub)

            def _ws_has(section: str | None, snake: str, camel: str) -> bool:
                if section is None:
                    return snake in raw_ws or camel in raw_ws
                sub = raw_ws.get(section)
                return isinstance(sub, dict) and (snake in sub or camel in sub)

            # Top-level scalars
            default_model = global_doc.default_model
            sources["default_model"] = (
                "global"
                if _global_has(None, "default_model", "defaultModel") and default_model is not None
                else "default"
            )
            if workspace_doc.default_model is not None and _ws_has(
                None, "default_model", "defaultModel"
            ):
                default_model = workspace_doc.default_model
                sources["default_model"] = "workspace"
            env_default_model = _env_first("CELLWIKI_DEFAULT_MODEL")
            if env_default_model is not None:
                try:
                    parsed_env_model = parse_model_selection(env_default_model)
                    default_model = format_model_selection(parsed_env_model)
                    sources["default_model"] = "env"
                except ValueError:
                    pass

            auto_accept = global_doc.auto_accept_pending_diffs
            sources["auto_accept_pending_diffs"] = (
                "global"
                if _global_has(None, "auto_accept_pending_diffs", "autoAcceptPendingDiffs")
                else "default"
            )
            if workspace_doc.auto_accept_pending_diffs is not None:
                auto_accept = workspace_doc.auto_accept_pending_diffs
                sources["auto_accept_pending_diffs"] = "workspace"
            env_auto = _env_first(
                "CELLWIKI_AUTO_ACCEPT_PENDING_DIFFS", "AUTO_ACCEPT_PENDING_DIFFS"
            )
            if env_auto is not None:
                parsed = _parse_bool(env_auto)
                if parsed is not None:
                    auto_accept = parsed
                    sources["auto_accept_pending_diffs"] = "env"

            ext_research = global_doc.enable_external_research
            sources["enable_external_research"] = (
                "global"
                if _global_has(None, "enable_external_research", "enableExternalResearch")
                else "default"
            )
            if workspace_doc.enable_external_research is not None:
                ext_research = workspace_doc.enable_external_research
                sources["enable_external_research"] = "workspace"
            env_ext = _env_first(
                "CELLWIKI_ENABLE_EXTERNAL_RESEARCH", "ENABLE_EXTERNAL_RESEARCH"
            )
            if env_ext is not None:
                parsed = _parse_bool(env_ext)
                if parsed is not None:
                    ext_research = parsed
                    sources["enable_external_research"] = "env"

            log_level = global_doc.log_level
            sources["log_level"] = (
                "global"
                if _global_has(None, "log_level", "logLevel")
                else "default"
            )
            if workspace_doc.log_level is not None:
                log_level = workspace_doc.log_level
                sources["log_level"] = "workspace"
            env_level = _env_first("CELLWIKI_LOG_LEVEL", "LOG_LEVEL")
            if env_level is not None and env_level.upper() in {
                "DEBUG",
                "INFO",
                "WARNING",
                "ERROR",
                "CRITICAL",
            }:
                log_level = env_level.upper()
                sources["log_level"] = "env"

            # UI (global-only + env overrides)
            ui_updates: dict[str, Any] = {}
            ui_lang = global_doc.ui.language
            sources["ui.language"] = (
                "global" if _global_has("ui", "language", "language") else "default"
            )
            env_lang = _env_first("CELLWIKI_APP_LANGUAGE", "APP_LANGUAGE")
            if env_lang in {"zh-CN", "en"}:
                ui_lang = env_lang
                sources["ui.language"] = "env"
            ui_updates["language"] = ui_lang

            ui_theme = global_doc.ui.theme
            sources["ui.theme"] = (
                "global" if _global_has("ui", "theme", "theme") else "default"
            )
            env_theme = _env_first("CELLWIKI_TUI_THEME", "CELLWIKI_UI_THEME")
            if env_theme is not None:
                try:
                    UiSettings(theme=env_theme)
                    ui_theme = env_theme.lower()
                    sources["ui.theme"] = "env"
                except ValidationError:
                    pass
            ui_updates["theme"] = ui_theme

            ui_editor = global_doc.ui.editor
            sources["ui.editor"] = (
                "global" if _global_has("ui", "editor", "editor") else "default"
            )
            env_editor = _env_first("CELLWIKI_EDITOR")
            if env_editor is not None:
                ui_editor = env_editor
                sources["ui.editor"] = "env"
            ui_updates["editor"] = ui_editor
            effective_ui = UiSettings(**ui_updates)

            # Agent section (global -> workspace -> env)
            agent_spec: tuple[tuple[str, str, tuple[str, ...], str], ...] = (
                ("context_max_tokens", "contextMaxTokens", ("CELLWIKI_AGENT_CONTEXT_MAX_TOKENS", "AGENT_CONTEXT_MAX_TOKENS"), "int"),
                ("context_retained_tokens", "contextRetainedTokens", ("CELLWIKI_AGENT_CONTEXT_RETAINED_TOKENS", "AGENT_CONTEXT_RETAINED_TOKENS"), "int"),
                ("max_model_calls", "maxModelCalls", ("CELLWIKI_AGENT_MAX_MODEL_CALLS", "AGENT_MAX_MODEL_CALLS", "AGENT_MAX_TOOL_STEPS"), "int"),
                ("run_max_seconds", "runMaxSeconds", ("CELLWIKI_AGENT_RUN_MAX_SECONDS", "AGENT_RUN_MAX_SECONDS"), "int"),
                ("request_timeout_seconds", "requestTimeoutSeconds", ("CELLWIKI_REQUEST_TIMEOUT_SECONDS", "OPENAI_REQUEST_TIMEOUT_SECONDS"), "float"),
                ("cancel_grace_seconds", "cancelGraceSeconds", ("CELLWIKI_AGENT_CANCEL_GRACE_SECONDS", "AGENT_CANCEL_GRACE_SECONDS"), "int"),
                ("stream_idle_seconds", "streamIdleSeconds", ("CELLWIKI_AGENT_STREAM_IDLE_SECONDS", "AGENT_STREAM_IDLE_SECONDS"), "int"),
                ("attachment_preview_chars", "attachmentPreviewChars", ("CELLWIKI_AGENT_ATTACHMENT_PREVIEW_CHARS", "AGENT_ATTACHMENT_PREVIEW_CHARS"), "int"),
                ("attachment_read_budget_chars", "attachmentReadBudgetChars", ("CELLWIKI_AGENT_ATTACHMENT_READ_BUDGET_CHARS", "AGENT_ATTACHMENT_READ_BUDGET_CHARS"), "int"),
                ("streaming", "streaming", ("CELLWIKI_AGENT_STREAMING", "AGENT_STREAMING"), "bool"),
                ("checkpointer", "checkpointer", ("CELLWIKI_AGENT_CHECKPOINTER", "AGENT_CHECKPOINTER"), "str"),
            )
            agent_values: dict[str, Any] = {}
            ws_agent = workspace_doc.agent
            for snake, camel, env_names, kind in agent_spec:
                val: Any = getattr(global_doc.agent, snake)
                src: ConfigSource = (
                    "global" if _global_has("agent", snake, camel) else "default"
                )
                if ws_agent is not None:
                    ws_val = getattr(ws_agent, snake)
                    if ws_val is not None:
                        val = ws_val
                        src = "workspace"
                env_raw = _env_first(*env_names)
                if env_raw is not None:
                    coerced: Any = None
                    if kind == "int":
                        coerced = _parse_int(env_raw)
                    elif kind == "float":
                        coerced = _parse_float(env_raw)
                    elif kind == "bool":
                        coerced = _parse_bool(env_raw)
                    else:
                        coerced = env_raw
                    if coerced is not None:
                        try:
                            AgentSettings(**{snake: coerced})
                            val = coerced
                            src = "env"
                        except ValidationError:
                            pass
                agent_values[snake] = val
                sources[f"agent.{snake}"] = src
            effective_agent = AgentSettings(**agent_values)

            # Memory section (global -> workspace -> env)
            memory_spec: tuple[tuple[str, str, tuple[str, ...], str], ...] = (
                ("enabled", "enabled", ("CELLWIKI_AGENT_MEMORY_ENABLED", "AGENT_MEMORY_ENABLED"), "bool"),
                ("generate", "generate", ("CELLWIKI_AGENT_MEMORY_GENERATE", "AGENT_MEMORY_GENERATE"), "bool"),
                ("use", "use", ("CELLWIKI_AGENT_MEMORY_USE", "AGENT_MEMORY_USE"), "bool"),
                ("auto_extract", "autoExtract", ("CELLWIKI_AGENT_MEMORY_AUTO_EXTRACT", "AGENT_MEMORY_AUTO_EXTRACT"), "bool"),
                ("debounce_minutes", "debounceMinutes", ("CELLWIKI_AGENT_MEMORY_DEBOUNCE_MINUTES", "AGENT_MEMORY_DEBOUNCE_MINUTES"), "int"),
                ("min_idle_hours", "minIdleHours", ("CELLWIKI_AGENT_MEMORY_MIN_IDLE_HOURS", "AGENT_MEMORY_MIN_IDLE_HOURS"), "int"),
                ("max_age_days", "maxAgeDays", ("CELLWIKI_AGENT_MEMORY_MAX_AGE_DAYS", "AGENT_MEMORY_MAX_AGE_DAYS"), "int"),
                ("max_threads_per_scan", "maxThreadsPerScan", ("CELLWIKI_AGENT_MEMORY_MAX_THREADS_PER_SCAN", "AGENT_MEMORY_MAX_THREADS_PER_SCAN"), "int"),
                ("extract_concurrency", "extractConcurrency", ("CELLWIKI_AGENT_MEMORY_EXTRACT_CONCURRENCY", "AGENT_MEMORY_EXTRACT_CONCURRENCY"), "int"),
                ("daily_extractions", "dailyExtractions", ("CELLWIKI_AGENT_MEMORY_DAILY_EXTRACTIONS", "AGENT_MEMORY_DAILY_EXTRACTIONS"), "int"),
            )
            memory_values: dict[str, Any] = {}
            ws_memory = workspace_doc.memory
            for snake, camel, env_names, kind in memory_spec:
                val = getattr(global_doc.memory, snake)
                src = "global" if _global_has("memory", snake, camel) else "default"
                if ws_memory is not None:
                    ws_val = getattr(ws_memory, snake)
                    if ws_val is not None:
                        val = ws_val
                        src = "workspace"
                env_raw = _env_first(*env_names)
                if env_raw is not None:
                    coerced = (
                        _parse_bool(env_raw) if kind == "bool" else _parse_int(env_raw)
                    )
                    if coerced is not None:
                        try:
                            MemorySettings(**{snake: coerced})
                            val = coerced
                            src = "env"
                        except ValidationError:
                            pass
                memory_values[snake] = val
                sources[f"memory.{snake}"] = src
            effective_memory = MemorySettings(**memory_values)

            # VLM model reference (global-only)
            vlm_model: VlmModelRef | None = global_doc.vlm_model
            sources["vlm_model"] = (
                "global"
                if _global_has(None, "vlm_model", "vlmModel") and vlm_model is not None
                else "default"
            )

            # Converters -> pdf2md (global-only + env overrides)
            def _global_has_pdf2md(snake: str, camel: str) -> bool:
                conv = raw_global.get("converters")
                if not isinstance(conv, dict):
                    return False
                sub = conv.get("pdf2md")
                return isinstance(sub, dict) and (snake in sub or camel in sub)

            pdf2md_spec: tuple[tuple[str, str, tuple[str, ...]], ...] = (
                ("enabled", "enabled", ()),
                ("python_path", "pythonPath", ("CELLWIKI_PDF2MD_PYTHON",)),
                ("pipeline_path", "pipelinePath", ("CELLWIKI_PDF2MD_PIPELINE",)),
                ("retry_path", "retryPath", ()),
                ("filter_size_kb", "filterSizeKb", ()),
                ("offline", "offline", ()),
                ("use_hf_mirror", "useHfMirror", ()),
                ("timeout_seconds", "timeoutSeconds", ()),
            )
            pdf2md_values: dict[str, Any] = {}
            for snake, camel, env_names in pdf2md_spec:
                val = getattr(global_doc.converters.pdf2md, snake)
                src = "global" if _global_has_pdf2md(snake, camel) else "default"
                if env_names:
                    env_raw = _env_first(*env_names)
                    if env_raw is not None:
                        try:
                            Pdf2MdConverterSettings.model_validate({snake: env_raw})
                            val = env_raw
                            src = "env"
                        except ValidationError:
                            pass
                pdf2md_values[snake] = val
                sources[f"converters.pdf2md.{snake}"] = src
            effective_converters = ConvertersSettings(
                pdf2md=Pdf2MdConverterSettings(**pdf2md_values)
            )

            # Research section (global-only)
            research_spec: tuple[tuple[str, str], ...] = (
                ("unpaywall_email", "unpaywallEmail"),
                ("semantic_scholar_api_key_env", "semanticScholarApiKeyEnv"),
                ("default_max_results", "defaultMaxResults"),
            )
            research_values: dict[str, Any] = {}
            for snake, camel in research_spec:
                research_values[snake] = getattr(global_doc.research, snake)
                sources[f"research.{snake}"] = (
                    "global" if _global_has("research", snake, camel) else "default"
                )
            effective_research = ResearchSettings(**research_values)

            effective = GlobalSettingsDocument(
                schema_version=SETTINGS_SCHEMA_VERSION,
                default_model=default_model,
                vlm_model=vlm_model,
                providers=dict(global_doc.providers),
                ui=effective_ui,
                auto_accept_pending_diffs=auto_accept,
                enable_external_research=ext_research,
                log_level=log_level,
                agent=effective_agent,
                memory=effective_memory,
                converters=effective_converters,
                research=effective_research,
            )
            return EffectiveSettingsView(
                effective=effective,
                global_doc=global_doc,
                workspace_doc=workspace_doc,
                sources=sources,
            )

    def effective_runtime_settings(self) -> Any:
        """Build an immutable `cellwiki.config.Settings` runtime snapshot for a run."""
        from cellwiki.config import Settings, active_singleton_overrides, settings as global_singleton

        view = self.resolve_effective()
        eff = view.effective
        overrides = active_singleton_overrides()

        kwargs: dict[str, Any] = {
            "app_language": eff.ui.language,
            "log_level": eff.log_level,
            "enable_external_research": eff.enable_external_research,
            "auto_accept_pending_diffs": eff.auto_accept_pending_diffs,
            "agent_context_max_tokens": eff.agent.context_max_tokens,
            "agent_context_retained_tokens": eff.agent.context_retained_tokens,
            "agent_max_model_calls": eff.agent.max_model_calls,
            "agent_max_tool_steps": eff.agent.max_model_calls,
            "agent_run_max_seconds": eff.agent.run_max_seconds,
            "openai_request_timeout_seconds": eff.agent.request_timeout_seconds,
            "agent_cancel_grace_seconds": eff.agent.cancel_grace_seconds,
            "agent_stream_idle_seconds": eff.agent.stream_idle_seconds,
            "agent_attachment_preview_chars": eff.agent.attachment_preview_chars,
            "agent_attachment_read_budget_chars": eff.agent.attachment_read_budget_chars,
            "agent_streaming": eff.agent.streaming,
            "agent_checkpointer": eff.agent.checkpointer,
            "agent_memory_enabled": eff.memory.enabled,
            "agent_memory_generate": eff.memory.generate,
            "agent_memory_use": eff.memory.use,
            "agent_memory_auto_extract": eff.memory.auto_extract,
            "agent_memory_debounce_minutes": eff.memory.debounce_minutes,
            "agent_memory_min_idle_hours": eff.memory.min_idle_hours,
            "agent_memory_max_age_days": eff.memory.max_age_days,
            "agent_memory_max_threads_per_scan": eff.memory.max_threads_per_scan,
            "agent_memory_extract_concurrency": eff.memory.extract_concurrency,
            "agent_memory_daily_extractions": eff.memory.daily_extractions,
            "project_root": global_singleton.project_root,
            "workspace_root": self.workspace_root or global_singleton.workspace_root,
        }
        # Optional process env fallback for legacy OpenAI single-provider testing
        for env_name, field_name in (
            ("OPENAI_API_KEY", "openai_api_key"),
            ("OPENAI_BASE_URL", "openai_base_url"),
            ("OPENAI_MODEL", "openai_model"),
            ("OPENAI_API_PROTOCOL", "openai_api_protocol"),
        ):
            raw = os.environ.get(env_name)
            if raw is not None and raw.strip():
                kwargs[field_name] = raw.strip()
        raw_max_in = os.environ.get("OPENAI_MAX_INPUT_TOKENS")
        if raw_max_in is not None and raw_max_in.strip():
            parsed_in = _parse_int(raw_max_in)
            if parsed_in is not None:
                kwargs["openai_max_input_tokens"] = parsed_in

        snap = Settings(_env_file=None, **kwargs)  # type: ignore[call-arg]
        # Respect explicit in-process monkeypatch overrides on `cellwiki.config.settings`
        # (including sub-second float watchdog bounds injected in unit tests).
        for key, value in overrides.items():
            if key in Settings.model_fields:
                object.__setattr__(snap, key, value)
                if (
                    key == "agent_max_tool_steps"
                    and "agent_max_model_calls" not in overrides
                    and view.sources.get("agent.max_model_calls") == "default"
                ):
                    object.__setattr__(snap, "agent_max_model_calls", None)
        return snap

    # ------------------------------------------------------------------
    # 更新与重置（默认写全局；支持工作区覆写与单键重置）
    # ------------------------------------------------------------------
    def update_settings(
        self,
        patch: dict[str, Any],
        *,
        scope: SettingsScope = "global",
        reset_keys: Sequence[str] = (),
    ) -> EffectiveSettingsView:
        if scope not in {"global", "workspace"}:
            raise SettingsValidationError(f"unsupported settings scope: {scope!r}")
        if scope == "workspace" and self.workspace_settings_path is None:
            raise SettingsValidationError("no workspace is bound for workspace-scoped settings")

        if scope == "workspace":
            forbidden_secret = _find_forbidden_secret_key(patch)
            if forbidden_secret is not None:
                raise SettingsValidationError(
                    f"workspace settings must never contain secret key {forbidden_secret!r}"
                )

        # Normalize flat + nested keys into canonical (section, field) changes.
        changes: list[tuple[str | None, str, Any]] = []
        for key, value in patch.items():
            if key == "providers" or key in WORKSPACE_FORBIDDEN_KEY_NAMES:
                raise SettingsValidationError(
                    f"{key!r} cannot be updated via settings patch; use provider endpoints"
                )
            if key == "converters" and isinstance(value, dict):
                if scope == "workspace":
                    raise SettingsValidationError(
                        "converters settings are global-only and cannot be set in workspace scope"
                    )
                for conv_key, conv_val in value.items():
                    if conv_key == "pdf2md" and isinstance(conv_val, dict):
                        for sub_key, sub_val in conv_val.items():
                            mapped = _FLAT_KEY_MAP.get(f"converters.pdf2md.{sub_key}")
                            if mapped is None:
                                raise SettingsValidationError(
                                    f"unsupported setting key: converters.pdf2md.{sub_key}"
                                )
                            sec, field, _ws_allowed = mapped
                            changes.append((sec, field, sub_val))
                    else:
                        raise SettingsValidationError(
                            f"unsupported setting key: converters.{conv_key}"
                        )
                continue
            if key in {"ui", "agent", "memory", "research"} and isinstance(value, dict):
                if key in {"ui", "research"} and scope == "workspace":
                    raise SettingsValidationError(
                        f"{key} settings are global-only and cannot be set in workspace scope"
                    )
                for sub_key, sub_val in value.items():
                    mapped = _FLAT_KEY_MAP.get(f"{key}.{sub_key}")
                    if mapped is None:
                        raise SettingsValidationError(
                            f"unsupported setting key: {key}.{sub_key}"
                        )
                    sec, field, ws_allowed = mapped
                    if scope == "workspace" and not ws_allowed:
                        raise SettingsValidationError(
                            f"setting {key}.{sub_key!r} is global-only"
                        )
                    changes.append((sec, field, sub_val))
                continue

            mapped = _FLAT_KEY_MAP.get(key)
            if mapped is None:
                raise SettingsValidationError(f"unsupported setting key: {key!r}")
            sec, field, ws_allowed = mapped
            if scope == "workspace" and not ws_allowed:
                raise SettingsValidationError(
                    f"setting {key!r} is global-only and cannot be overridden per workspace"
                )
            changes.append((sec, field, value))

        resets: list[tuple[str | None, str]] = []
        for raw_key in reset_keys:
            mapped = _FLAT_KEY_MAP.get(raw_key)
            if mapped is None:
                raise SettingsValidationError(f"unsupported reset key: {raw_key!r}")
            sec, field, ws_allowed = mapped
            if scope == "workspace" and not ws_allowed:
                raise SettingsValidationError(
                    f"setting {raw_key!r} is global-only"
                )
            resets.append((sec, field))

        with self._lock:
            if scope == "global":
                doc, _ = self._load_global_locked()
                top_updates: dict[str, Any] = {}
                ui_updates: dict[str, Any] = {}
                agent_updates: dict[str, Any] = {}
                memory_updates: dict[str, Any] = {}
                pdf2md_updates: dict[str, Any] = {}
                research_updates: dict[str, Any] = {}

                defaults = GlobalSettingsDocument()
                for sec, field in resets:
                    if sec is None:
                        top_updates[field] = getattr(defaults, field)
                    elif sec == "ui":
                        ui_updates[field] = getattr(defaults.ui, field)
                    elif sec == "agent":
                        agent_updates[field] = getattr(defaults.agent, field)
                    elif sec == "memory":
                        memory_updates[field] = getattr(defaults.memory, field)
                    elif sec == "converters.pdf2md":
                        pdf2md_updates[field] = getattr(
                            defaults.converters.pdf2md, field
                        )
                    elif sec == "research":
                        research_updates[field] = getattr(defaults.research, field)

                for sec, field, value in changes:
                    if sec is None:
                        top_updates[field] = value
                    elif sec == "ui":
                        ui_updates[field] = value
                    elif sec == "agent":
                        agent_updates[field] = value
                    elif sec == "memory":
                        memory_updates[field] = value
                    elif sec == "converters.pdf2md":
                        pdf2md_updates[field] = value
                    elif sec == "research":
                        research_updates[field] = value

                try:
                    new_ui = (
                        UiSettings.model_validate({**doc.ui.model_dump(), **ui_updates})
                        if ui_updates
                        else doc.ui
                    )
                    new_agent = (
                        AgentSettings.model_validate(
                            {**doc.agent.model_dump(), **agent_updates}
                        )
                        if agent_updates
                        else doc.agent
                    )
                    new_memory = (
                        MemorySettings.model_validate(
                            {**doc.memory.model_dump(), **memory_updates}
                        )
                        if memory_updates
                        else doc.memory
                    )
                    new_pdf2md = (
                        Pdf2MdConverterSettings.model_validate(
                            {**doc.converters.pdf2md.model_dump(), **pdf2md_updates}
                        )
                        if pdf2md_updates
                        else doc.converters.pdf2md
                    )
                    new_research = (
                        ResearchSettings.model_validate(
                            {**doc.research.model_dump(), **research_updates}
                        )
                        if research_updates
                        else doc.research
                    )
                    updated_doc = GlobalSettingsDocument.model_validate(
                        {
                            **doc.model_dump(),
                            **top_updates,
                            "ui": new_ui.model_dump(),
                            "agent": new_agent.model_dump(),
                            "memory": new_memory.model_dump(),
                            "converters": {"pdf2md": new_pdf2md.model_dump()},
                            "research": new_research.model_dump(),
                        }
                    )
                except (ValidationError, ValueError) as error:
                    raise SettingsValidationError(str(error)) from None

                self._save_global_locked(updated_doc)
            else:
                ws_doc, _ = self._load_workspace_locked()
                ws_top: dict[str, Any] = {
                    "schema_version": SETTINGS_SCHEMA_VERSION,
                    "default_model": ws_doc.default_model,
                    "auto_accept_pending_diffs": ws_doc.auto_accept_pending_diffs,
                    "enable_external_research": ws_doc.enable_external_research,
                    "log_level": ws_doc.log_level,
                }
                ws_agent_data = (
                    ws_doc.agent.model_dump(exclude_none=True)
                    if ws_doc.agent is not None
                    else {}
                )
                ws_memory_data = (
                    ws_doc.memory.model_dump(exclude_none=True)
                    if ws_doc.memory is not None
                    else {}
                )

                for sec, field in resets:
                    if sec is None:
                        ws_top[field] = None
                    elif sec == "agent":
                        ws_agent_data.pop(field, None)
                    elif sec == "memory":
                        ws_memory_data.pop(field, None)

                for sec, field, value in changes:
                    if sec is None:
                        ws_top[field] = value
                    elif sec == "agent":
                        if value is None:
                            ws_agent_data.pop(field, None)
                        else:
                            ws_agent_data[field] = value
                    elif sec == "memory":
                        if value is None:
                            ws_memory_data.pop(field, None)
                        else:
                            ws_memory_data[field] = value

                try:
                    ws_agent_patch = (
                        WorkspaceAgentSettingsPatch.model_validate(ws_agent_data)
                        if ws_agent_data
                        else None
                    )
                    ws_memory_patch = (
                        WorkspaceMemorySettingsPatch.model_validate(ws_memory_data)
                        if ws_memory_data
                        else None
                    )
                    updated_ws = WorkspaceSettingsDocument.model_validate(
                        {
                            **ws_top,
                            "agent": (
                                ws_agent_patch.model_dump(exclude_none=True)
                                if ws_agent_patch is not None
                                else None
                            ),
                            "memory": (
                                ws_memory_patch.model_dump(exclude_none=True)
                                if ws_memory_patch is not None
                                else None
                            ),
                        }
                    )
                except (ValidationError, ValueError) as error:
                    raise SettingsValidationError(str(error)) from None

                self._save_workspace_locked(updated_ws)

            view = self.resolve_effective()
            logging.getLogger().setLevel(
                getattr(logging, view.effective.log_level.upper(), logging.INFO)
            )
            return view

    def set_default_model(
        self,
        selection: ModelSelection | None,
        *,
        scope: SettingsScope = "global",
    ) -> EffectiveSettingsView:
        formatted = format_model_selection(selection)
        if scope == "workspace" and formatted is None:
            return self.update_settings({}, scope="workspace", reset_keys=("default_model",))
        return self.update_settings({"default_model": formatted}, scope=scope)

    # ------------------------------------------------------------------
    # VLM 凭据解析与外部 pdf2md 路径静态校验（不执行外部命令）
    # ------------------------------------------------------------------
    def resolve_vlm_credentials(self) -> dict[str, str] | None:
        """Resolve `{model, api_base, api_key}` for `vlmModel` from global providers/secrets.

        Returns `None` when `vlmModel` is unset so callers can fall back to converter defaults.
        """
        with self._lock:
            doc, _ = self._load_global_locked()
            vlm = doc.vlm_model
            if vlm is None:
                return None
            provider = doc.providers.get(vlm.provider_id)
            if provider is None:
                raise SettingsValidationError(
                    f"vlmModel provider {vlm.provider_id!r} is not configured"
                )
            if not provider.enabled:
                raise SettingsValidationError(
                    f"vlmModel provider {vlm.provider_id!r} is disabled"
                )
            matched_model = next(
                (item for item in provider.models if item.id == vlm.model_id),
                None,
            )
            if matched_model is not None and not matched_model.enabled:
                raise SettingsValidationError(
                    f"vlmModel {vlm.model_id!r} of provider {vlm.provider_id!r} is disabled"
                )
            api_key, _ = self.resolve_provider_secret(vlm.provider_id, provider)
            return {
                "model": vlm.model_id,
                "api_base": provider.base_url,
                "api_key": api_key or "",
            }

    def test_pdf2md_converter(
        self,
        *,
        python_path: str | None = None,
        pipeline_path: str | None = None,
        retry_path: str | None = None,
    ) -> dict[str, Any]:
        """Validate pdf2md python executable and script paths without executing commands."""
        view = self.resolve_effective()
        cfg = view.effective.converters.pdf2md

        override_cfg = cfg.model_copy(
            update={
                "python_path": cfg.python_path if python_path is None else python_path.strip(),
                "pipeline_path": (
                    cfg.pipeline_path if pipeline_path is None else pipeline_path.strip()
                ),
                "retry_path": cfg.retry_path if retry_path is None else retry_path.strip(),
            }
        )
        resolved = resolve_pdf2md_paths(override_cfg, config_dir=self.config_dir)
        raw_python = resolved.python_path
        raw_pipeline = resolved.pipeline_path
        raw_retry = resolved.retry_path
        retry_inferred = resolved.retry_source in {"bundled", "inferred"}

        errors: list[str] = []
        warnings: list[str] = []

        def _has_control_chars(value: str) -> bool:
            return "\n" in value or "\r" in value or "\x00" in value

        # 1. Python executable check (filesystem-only, never executes subprocess)
        py_ok = False
        py_error: str | None = None
        resolved_python = raw_python
        if not raw_python:
            py_error = (
                "pdf2md environment is not installed and pythonPath is not configured"
            )
        elif _has_control_chars(raw_python):
            py_error = "pythonPath contains invalid control characters"
        else:
            py_candidate = Path(raw_python).expanduser()
            if not py_candidate.is_file():
                py_error = f"python executable not found: {raw_python}"
            elif not os.access(py_candidate, os.X_OK):
                py_error = f"python path is not executable: {raw_python}"
            else:
                py_ok = True
                resolved_python = str(py_candidate.resolve())
        if py_error is not None:
            errors.append(py_error)

        # 2. pipeline.py check
        pipe_ok = False
        pipe_error: str | None = None
        resolved_pipeline = raw_pipeline
        if not raw_pipeline:
            pipe_error = "pipelinePath is not configured"
        elif _has_control_chars(raw_pipeline):
            pipe_error = "pipelinePath contains invalid control characters"
        else:
            pipe_candidate = Path(raw_pipeline).expanduser()
            if not pipe_candidate.is_file():
                pipe_error = f"pipeline script not found: {raw_pipeline}"
            elif pipe_candidate.suffix.lower() != ".py":
                pipe_error = f"pipeline script must be a .py file: {raw_pipeline}"
            elif not os.access(pipe_candidate, os.R_OK):
                pipe_error = f"pipeline script is not readable: {raw_pipeline}"
            else:
                pipe_ok = True
                resolved_pipeline = str(pipe_candidate.resolve())
        if pipe_error is not None:
            errors.append(pipe_error)

        # 3. retry_failures.py check (explicit -> required; omitted -> infer sibling)
        retry_ok = False
        retry_error: str | None = None
        resolved_retry = raw_retry
        if resolved.retry_source == "custom":
            if _has_control_chars(raw_retry):
                retry_error = "retryPath contains invalid control characters"
            else:
                retry_candidate = Path(raw_retry).expanduser()
                if not retry_candidate.is_file():
                    retry_error = f"retry script not found: {raw_retry}"
                elif retry_candidate.suffix.lower() != ".py":
                    retry_error = f"retry script must be a .py file: {raw_retry}"
                elif not os.access(retry_candidate, os.R_OK):
                    retry_error = f"retry script is not readable: {raw_retry}"
                else:
                    retry_ok = True
                    resolved_retry = str(retry_candidate.resolve())
            if retry_error is not None:
                errors.append(retry_error)
        elif raw_retry:
            inferred = Path(raw_retry).expanduser()
            resolved_retry = str(inferred)
            if inferred.is_file() and os.access(inferred, os.R_OK):
                retry_ok = True
                resolved_retry = str(inferred.resolve())
            else:
                retry_error = f"inferred retry script not found: {inferred}"
                warnings.append(
                    "sibling retry_failures.py not found; automatic failed-panel retry will be unavailable"
                )

        ok = len(errors) == 0
        return {
            "ok": ok,
            "enabled": cfg.enabled,
            "python_path": resolved_python,
            "pipeline_path": resolved_pipeline,
            "retry_path": resolved_retry,
            "retry_inferred": retry_inferred,
            "python_source": resolved.python_source,
            "pipeline_source": resolved.pipeline_source,
            "checks": {
                "python": {"ok": py_ok, "path": resolved_python, "error": py_error},
                "pipeline": {"ok": pipe_ok, "path": resolved_pipeline, "error": pipe_error},
                "retry": {
                    "ok": retry_ok,
                    "path": resolved_retry,
                    "inferred": retry_inferred,
                    "error": retry_error,
                },
            },
            "errors": errors,
            "warnings": warnings,
            "message": (
                "pdf2md converter paths are valid" if ok else "; ".join(errors)
            ),
        }

    # ------------------------------------------------------------------
    # 公共脱敏视图（Web / TUI / API）
    # ------------------------------------------------------------------
    def public_settings(self) -> dict[str, Any]:
        view = self.resolve_effective()
        eff = view.effective
        glob = view.global_doc
        ws = view.workspace_doc

        def _layer_payload(doc: GlobalSettingsDocument) -> dict[str, Any]:
            return {
                "default_model": doc.default_model,
                "vlm_model": (
                    doc.vlm_model.model_dump(mode="json")
                    if doc.vlm_model is not None
                    else None
                ),
                "ui": doc.ui.model_dump(mode="json"),
                "auto_accept_pending_diffs": doc.auto_accept_pending_diffs,
                "enable_external_research": doc.enable_external_research,
                "log_level": doc.log_level,
                "agent": doc.agent.model_dump(mode="json"),
                "memory": doc.memory.model_dump(mode="json"),
                "converters": doc.converters.model_dump(mode="json"),
                "research": doc.research.model_dump(mode="json"),
            }

        ws_payload = ws.model_dump(mode="json", exclude_none=True)
        ws_payload.pop("schema_version", None)

        return {
            "schema_version": SETTINGS_SCHEMA_VERSION,
            "paths": {
                "config_dir": str(self.config_dir),
                "global_settings": str(self.global_settings_path),
                "workspace_settings": (
                    str(self.workspace_settings_path)
                    if self.workspace_settings_path is not None
                    else None
                ),
                "credentials": str(self.credentials_path),
                "state": str(self.state_path),
            },
            "effective": _layer_payload(eff),
            "global": _layer_payload(glob),
            "workspace": ws_payload,
            "sources": dict(view.sources),
            "agent_context_max_token_presets": list(AGENT_CONTEXT_MAX_TOKEN_PRESETS),
            "fallback_model_input_tokens": FALLBACK_MODEL_INPUT_TOKENS,
            # Flat effective fields for straightforward Web/TUI binding
            "default_model": eff.default_model,
            "vlm_model": (
                eff.vlm_model.model_dump(mode="json")
                if eff.vlm_model is not None
                else None
            ),
            "app_language": eff.ui.language,
            "ui_theme": eff.ui.theme,
            "ui_editor": eff.ui.editor,
            "log_level": eff.log_level,
            "enable_external_research": eff.enable_external_research,
            "auto_accept_pending_diffs": eff.auto_accept_pending_diffs,
            "agent_context_max_tokens": eff.agent.context_max_tokens,
            "agent_context_retained_tokens": eff.agent.context_retained_tokens,
            "agent_max_model_calls": eff.agent.max_model_calls,
            "agent_run_max_seconds": eff.agent.run_max_seconds,
            "agent_memory_enabled": eff.memory.enabled,
            "agent_memory_generate": eff.memory.generate,
            "agent_memory_use": eff.memory.use,
            "agent_memory_auto_extract": eff.memory.auto_extract,
            "agent_memory_debounce_minutes": eff.memory.debounce_minutes,
            "agent_memory_min_idle_hours": eff.memory.min_idle_hours,
            "agent_memory_max_age_days": eff.memory.max_age_days,
            "agent_memory_max_threads_per_scan": eff.memory.max_threads_per_scan,
            "agent_memory_extract_concurrency": eff.memory.extract_concurrency,
            "agent_memory_daily_extractions": eff.memory.daily_extractions,
            "converters": eff.converters.model_dump(mode="json"),
            "research": eff.research.model_dump(mode="json"),
            "secret_storage": "system" if self.prefer_system_store else "credentials",
        }

    # ------------------------------------------------------------------
    # 机器级应用状态 (~/.cellwiki/state.json)
    # ------------------------------------------------------------------
    def read_state(self) -> AppStateDocument:
        with self._lock:
            if not self.state_path.is_file():
                return AppStateDocument()
            try:
                raw = json.loads(self.state_path.read_text(encoding="utf-8"))
                if not isinstance(raw, dict):
                    return AppStateDocument()
                return AppStateDocument.model_validate(raw)
            except (OSError, ValueError, ValidationError):
                return AppStateDocument()

    def set_last_workspace(self, workspace_path: str) -> AppStateDocument:
        cleaned = str(Path(workspace_path).expanduser().resolve())
        with self._lock:
            current = self.read_state()
            recent = [cleaned, *[p for p in current.recent_workspaces if p != cleaned]][:20]
            updated = AppStateDocument(
                last_workspace=cleaned,
                recent_workspaces=recent,
            )
            _write_json_atomic(self.state_path, updated.to_disk_dict())
            return updated


__all__ = [
    "ConfigSource",
    "EffectiveSettings",
    "EffectiveSettingsView",
    "SecretSource",
    "SettingsScope",
    "SettingsStore",
    "SettingsValidationError",
    "default_config_dir",
]
