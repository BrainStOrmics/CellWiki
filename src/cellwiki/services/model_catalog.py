# =============================================================================
# 供应商目录服务 —— 基于 SettingsStore 的多供应商管理、密钥解析与 run 级选择
# =============================================================================
# 所有供应商配置统一读写自用户全局 ~/.cellwiki/settings.json（via SettingsStore），
# 默认模型支持全局与工作区两层覆写；API Key 遵循
#   apiKeyEnv > 全局系统 Keyring / ~/.cellwiki/credentials.json > 全局手写 inline apiKey
# 优先级，且永不通过 API 响应泄露明文。
# =============================================================================

"""Provider catalog facade over SettingsStore for multi-provider model selection."""

from __future__ import annotations

import re
import threading
from pathlib import Path
from typing import Any, Callable, Protocol

from cellwiki.domain.model_provider import WIRE_PROTOCOL_ANTHROPIC
from cellwiki.domain.model_providers import (
    CATALOG_VERSION,
    PROVIDER_ID_PATTERN,
    ModelSelection,
    ProviderCatalog,
    ProviderConfig,
    ProviderModel,
    ResolvedModelSpec,
    format_model_selection,
)
from cellwiki.domain.settings import (
    GlobalSettingsDocument,
    ProviderModelSetting,
    ProviderSetting,
)
from cellwiki.services.settings_store import (
    SettingsScope,
    SettingsStore,
    SettingsValidationError,
)


class ModelCatalogError(ValueError):
    """目录校验或解析失败；API 层映射为 422。"""


class ProviderNotFoundError(ModelCatalogError):
    """选择或操作引用了不存在的供应商；API 层映射为 404。"""


class _SecretEntry(Protocol):
    def get(self) -> str | None: ...

    def set(self, value: str) -> bool: ...

    def delete(self) -> bool: ...


class ModelCatalogService:
    """Manage providers and resolve run-level model selections via SettingsStore."""

    def __init__(
        self,
        settings_root: Path | None = None,
        *,
        settings_store: SettingsStore | None = None,
        config_dir: Path | None = None,
        prefer_system_store: bool | None = None,
        credential_factory: Callable[[str], _SecretEntry] | None = None,
    ):
        if settings_store is not None:
            self.store = settings_store
        else:
            legacy_roots = (
                [Path(settings_root).expanduser().resolve()]
                if settings_root is not None
                else None
            )
            self.store = SettingsStore(
                workspace_root=settings_root,
                config_dir=config_dir,
                prefer_system_store=prefer_system_store,
                credential_factory=credential_factory,
                legacy_roots=legacy_roots,
            )
        self.root = self.store.workspace_root or self.store.config_dir
        self.catalog_path = self.store.global_settings_path
        self.keys_path = self.store.credentials_path
        self.prefer_system_store = self.store.prefer_system_store
        self._lock = threading.RLock()

    # ------------------------------------------------------------------
    # 加载（通过 SettingsStore，自动触发一次性旧配置迁移）
    # ------------------------------------------------------------------
    def load(self) -> ProviderCatalog:
        """Load the effective provider catalog from unified settings.json."""
        with self._lock:
            return self._load_catalog_locked()[0]

    def _load_catalog_locked(
        self,
    ) -> tuple[ProviderCatalog, GlobalSettingsDocument]:
        try:
            view = self.store.resolve_effective()
        except SettingsValidationError as error:
            raise ModelCatalogError(str(error)) from None

        global_doc = view.global_doc
        providers = [
            entry.to_provider_config(pid)
            for pid, entry in global_doc.providers.items()
        ]
        effective_default = view.effective.default_selection()
        if effective_default is not None:
            provider = global_doc.providers.get(effective_default.provider_id)
            if provider is None or not any(
                m.id == effective_default.model_id for m in provider.models
            ):
                effective_default = None
        catalog = ProviderCatalog(
            version=CATALOG_VERSION,
            default_selection=effective_default,
            providers=providers,
        )
        return catalog, global_doc

    # ------------------------------------------------------------------
    # 公共视图（脱敏，含 apiKeyEnv 与密钥来源标注）
    # ------------------------------------------------------------------
    def public_view(self) -> dict[str, Any]:
        """Sanitized catalog for Web/TUI: never includes plaintext key material."""
        with self._lock:
            try:
                view = self.store.resolve_effective()
            except SettingsValidationError as error:
                raise ModelCatalogError(str(error)) from None

            global_doc = view.global_doc
            providers_out: list[dict[str, Any]] = []
            for pid, entry in global_doc.providers.items():
                provider_cfg = entry.to_provider_config(pid)
                key, secret_source = self.store.resolve_provider_secret(pid, entry)
                providers_out.append(
                    {
                        **provider_cfg.model_dump(mode="json"),
                        "api_key_configured": bool(key),
                        "api_key_hint": self._mask_secret(key),
                        "secret_source": secret_source,
                    }
                )

            effective_sel = view.effective.default_selection()
            if effective_sel is not None:
                p = global_doc.providers.get(effective_sel.provider_id)
                if p is None or not any(m.id == effective_sel.model_id for m in p.models):
                    effective_sel = None
            global_sel = global_doc.default_selection()
            ws_sel = view.workspace_doc.default_selection()

            return {
                "version": CATALOG_VERSION,
                "default_selection": (
                    effective_sel.model_dump(mode="json") if effective_sel else None
                ),
                "global_default_selection": (
                    global_sel.model_dump(mode="json") if global_sel else None
                ),
                "workspace_default_selection": (
                    ws_sel.model_dump(mode="json") if ws_sel else None
                ),
                "default_selection_source": view.sources.get("default_model", "default"),
                "providers": providers_out,
            }

    @staticmethod
    def _mask_secret(value: str | None) -> str | None:
        if not value:
            return None
        suffix = value[-4:] if len(value) >= 4 else "configured"
        return f"••••{suffix}"

    # ------------------------------------------------------------------
    # CRUD（供应商始终写入全局 ~/.cellwiki/settings.json）
    # ------------------------------------------------------------------
    def create_provider(
        self,
        *,
        name: str,
        base_url: str = "",
        protocol: str = "chat_completions",
        models: list[ProviderModel] | None = None,
        api_key: str | None = None,
        api_key_env: str | None = None,
        enabled: bool = True,
        request_overrides: dict[str, Any] | None = None,
        provider_id: str | None = None,
    ) -> ProviderConfig:
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            existing_ids = set(global_doc.providers.keys())
            if provider_id is None:
                provider_id = self._unique_provider_id(
                    name, base_url=base_url, existing_ids=existing_ids
                )
            if not PROVIDER_ID_PATTERN.fullmatch(provider_id):
                raise ModelCatalogError(
                    "provider id must match ^[a-z0-9][a-z0-9._-]{0,63}$"
                )
            if provider_id in existing_ids:
                raise ModelCatalogError(f"provider id already exists: {provider_id}")
            try:
                provider_cfg = ProviderConfig(
                    id=provider_id,
                    name=name,
                    base_url=base_url,
                    protocol=protocol,
                    enabled=enabled,
                    models=list(models or []),
                    request_overrides=dict(request_overrides or {}),
                    api_key_env=api_key_env,
                    source="user",
                )
                entry = ProviderSetting.from_provider_config(
                    provider_cfg, inline_api_key=None
                )
            except Exception as error:
                raise ModelCatalogError(str(error)) from None

            default_model = global_doc.default_model
            if default_model is None and provider_cfg.enabled:
                first_enabled_model = next(
                    (model for model in provider_cfg.models if model.enabled), None
                )
                if first_enabled_model is not None:
                    default_model = format_model_selection(
                        ModelSelection(
                            provider_id=provider_cfg.id,
                            model_id=first_enabled_model.id,
                        )
                    )

            updated_providers = {**global_doc.providers, provider_id: entry}
            updated_doc = global_doc.model_copy(
                update={
                    "providers": updated_providers,
                    "default_model": default_model,
                }
            )
            self.store.save_global(updated_doc)
            if api_key and api_key.strip():
                self.store.write_provider_secret(provider_id, api_key.strip())
            return provider_cfg

    def update_provider(
        self,
        provider_id: str,
        *,
        name: str | None = None,
        base_url: str | None = None,
        protocol: str | None = None,
        models: list[ProviderModel] | None = None,
        api_key: str | None = None,
        api_key_env: str | None = None,
        clear_api_key: bool = False,
        enabled: bool | None = None,
        request_overrides: dict[str, Any] | None = None,
    ) -> ProviderConfig:
        """Partial update; `api_key=None` preserves existing secret."""
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            existing = global_doc.providers.get(provider_id)
            if existing is None:
                raise ProviderNotFoundError(f"provider {provider_id!r} is not configured")

            updates: dict[str, Any] = {}
            if name is not None:
                updates["name"] = name
            if base_url is not None:
                updates["base_url"] = base_url
            if protocol is not None:
                updates["protocol"] = protocol
            if models is not None:
                updates["models"] = [
                    ProviderModelSetting.from_provider_model(m) for m in models
                ]
            if enabled is not None:
                updates["enabled"] = enabled
            if request_overrides is not None:
                updates["request_overrides"] = dict(request_overrides)
            if api_key_env is not None:
                updates["api_key_env"] = api_key_env.strip() or None

            # Any explicit key mutation strips inline apiKey from settings.json
            if clear_api_key or (api_key is not None and api_key.strip()):
                updates["api_key"] = None

            try:
                updated_entry = ProviderSetting.model_validate(
                    {**existing.model_dump(), **updates}
                )
            except Exception as error:
                raise ModelCatalogError(str(error)) from None

            updated_providers = {**global_doc.providers, provider_id: updated_entry}

            default_model = global_doc.default_model
            global_sel = global_doc.default_selection()
            if global_sel is not None and global_sel.provider_id == provider_id:
                disabled = updated_entry.enabled is False or not any(
                    m.id == global_sel.model_id and m.enabled
                    for m in updated_entry.models
                )
                if disabled:
                    default_model = None

            vlm_model = global_doc.vlm_model
            if vlm_model is not None and vlm_model.provider_id == provider_id:
                vlm_disabled = updated_entry.enabled is False or not any(
                    m.id == vlm_model.model_id and m.enabled
                    for m in updated_entry.models
                )
                if vlm_disabled:
                    vlm_model = None

            updated_doc = global_doc.model_copy(
                update={
                    "providers": updated_providers,
                    "default_model": default_model,
                    "vlm_model": vlm_model,
                }
            )
            self.store.save_global(updated_doc)

            # Also clear workspace defaultModel if it points to a disabled/removed model
            self._prune_invalid_workspace_default_locked(provider_id, updated_entry)

            if clear_api_key:
                self.store.delete_provider_secret(provider_id)
            elif api_key is not None and api_key.strip():
                self.store.write_provider_secret(provider_id, api_key.strip())

            return updated_entry.to_provider_config(provider_id)

    def delete_provider(self, provider_id: str) -> None:
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            if provider_id not in global_doc.providers:
                raise ProviderNotFoundError(f"provider {provider_id!r} is not configured")

            remaining = {
                pid: entry
                for pid, entry in global_doc.providers.items()
                if pid != provider_id
            }
            default_model = global_doc.default_model
            global_sel = global_doc.default_selection()
            if global_sel is not None and global_sel.provider_id == provider_id:
                default_model = None

            vlm_model = global_doc.vlm_model
            if vlm_model is not None and vlm_model.provider_id == provider_id:
                vlm_model = None

            self.store.save_global(
                global_doc.model_copy(
                    update={
                        "providers": remaining,
                        "default_model": default_model,
                        "vlm_model": vlm_model,
                    }
                )
            )
            self._prune_invalid_workspace_default_locked(provider_id, None)
            self.store.delete_provider_secret(provider_id)

    def _prune_invalid_workspace_default_locked(
        self, provider_id: str, entry: ProviderSetting | None
    ) -> None:
        if self.store.workspace_settings_path is None:
            return
        try:
            ws_doc = self.store.load_workspace()
        except SettingsValidationError:
            return
        ws_sel = ws_doc.default_selection()
        if ws_sel is None or ws_sel.provider_id != provider_id:
            return
        invalid = (
            entry is None
            or not entry.enabled
            or not any(m.id == ws_sel.model_id and m.enabled for m in entry.models)
        )
        if invalid:
            self.store.set_default_model(None, scope="workspace")

    def set_default_selection(
        self,
        selection: ModelSelection | None,
        *,
        scope: SettingsScope = "global",
    ) -> None:
        """设置（或清除）全局或工作区默认模型；非空时必须指向启用中的供应商与模型。"""
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            if selection is not None:
                entry = global_doc.providers.get(selection.provider_id)
                if entry is None:
                    raise ProviderNotFoundError(
                        f"provider {selection.provider_id!r} is not configured"
                    )
                if not entry.enabled:
                    raise ModelCatalogError(
                        f"provider {selection.provider_id} is disabled and cannot be the default"
                    )
                if not any(
                    model.id == selection.model_id and model.enabled
                    for model in entry.models
                ):
                    raise ModelCatalogError(
                        f"provider {selection.provider_id} has no enabled model {selection.model_id!r}"
                    )
            try:
                self.store.set_default_model(selection, scope=scope)
            except SettingsValidationError as error:
                raise ModelCatalogError(str(error)) from None

    # ------------------------------------------------------------------
    # run 级解析
    # ------------------------------------------------------------------
    def resolve(self, selection: ModelSelection | None = None) -> ResolvedModelSpec | None:
        """解析一次模型选择为构建输入；无默认且无显式选择时返回 None。"""
        with self._lock:
            catalog, global_doc = self._load_catalog_locked()
            explicit = selection is not None
            effective = selection or catalog.default_selection
            if effective is None:
                return None
            entry = global_doc.providers.get(effective.provider_id)
            if entry is None:
                if explicit:
                    raise ProviderNotFoundError(
                        f"provider {effective.provider_id!r} is not configured"
                    )
                return None
            if not entry.enabled:
                raise ModelCatalogError(f"provider {effective.provider_id} is disabled")
            model = next(
                (item for item in entry.models if item.id == effective.model_id),
                None,
            )
            if model is None:
                raise ModelCatalogError(
                    f"provider {effective.provider_id} has no model {effective.model_id!r}"
                )
            if not model.enabled:
                raise ModelCatalogError(
                    f"model {effective.model_id!r} of provider {effective.provider_id} is disabled"
                )
            api_key, _ = self.store.resolve_provider_secret(
                effective.provider_id, entry
            )
            return ResolvedModelSpec(
                provider_id=effective.provider_id,
                model_id=model.id,
                base_url=entry.base_url,
                protocol=entry.protocol,
                api_key=api_key or "",
                request_overrides=dict(entry.request_overrides),
                max_input_tokens=model.max_input_tokens,
            )

    def scrub_secrets(self, message: str) -> str:
        """把所有已配置供应商的 key 从错误信息中替换为 ***。"""
        with self._lock:
            try:
                _, global_doc = self._load_catalog_locked()
            except ModelCatalogError:
                return message
            scrubbed = message
            for pid, entry in global_doc.providers.items():
                key, _ = self.store.resolve_provider_secret(pid, entry)
                if key:
                    scrubbed = scrubbed.replace(key, "***")
            return scrubbed

    def fetch_models(self, provider_id: str) -> list[str]:
        """后端代理拉取供应商 /models 清单；key 只发往该供应商自己的 base_url。"""
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            entry = global_doc.providers.get(provider_id)
            if entry is None:
                raise ProviderNotFoundError(f"provider {provider_id!r} is not configured")
            api_key, _ = self.store.resolve_provider_secret(provider_id, entry)
            api_key = api_key or ""
        if not entry.base_url and entry.protocol != WIRE_PROTOCOL_ANTHROPIC:
            raise ModelCatalogError(
                "a base URL is required before fetching the model list"
            )
        if not api_key:
            raise ModelCatalogError(
                f"provider {provider_id} has no API key configured"
            )
        from cellwiki.adapters.openai_model import fetch_provider_models

        try:
            return fetch_provider_models(
                entry.base_url, api_key, protocol=entry.protocol
            )
        except Exception as error:
            message = self.scrub_secrets(str(error))
            raise ModelCatalogError(message[:600]) from None

    def fetch_models_draft(
        self,
        *,
        base_url: str,
        protocol: str,
        api_key: str | None = None,
        api_key_env: str | None = None,
    ) -> list[str]:
        """后端代理拉取未保存供应商草稿的 /models 清单。"""
        import os

        resolved_key = (api_key or "").strip()
        if not resolved_key and api_key_env and api_key_env.strip():
            resolved_key = os.environ.get(api_key_env.strip(), "").strip()
        if not resolved_key:
            raise ModelCatalogError(
                "an API key is required before fetching the model list"
            )
        provider = ProviderConfig(
            id="draft", name="Draft", base_url=base_url, protocol=protocol
        )
        if not provider.base_url and provider.protocol != WIRE_PROTOCOL_ANTHROPIC:
            raise ModelCatalogError(
                "a base URL is required before fetching the model list"
            )
        from cellwiki.adapters.openai_model import fetch_provider_models

        try:
            return fetch_provider_models(
                provider.base_url, resolved_key, protocol=provider.protocol
            )
        except Exception as error:
            message = self.scrub_secrets(str(error)).replace(resolved_key, "***")
            raise ModelCatalogError(message[:600]) from None

    def test_provider(
        self, provider_id: str, *, model_id: str | None = None
    ) -> dict[str, Any]:
        """对该供应商已存配置做一次受限连接探测（不持久化、不改状态）。"""
        with self._lock:
            _, global_doc = self._load_catalog_locked()
            entry = global_doc.providers.get(provider_id)
            if entry is None:
                raise ProviderNotFoundError(f"provider {provider_id!r} is not configured")
            api_key, _ = self.store.resolve_provider_secret(provider_id, entry)
            api_key = api_key or ""
        if not api_key:
            raise ModelCatalogError(f"provider {provider_id} has no API key configured")
        if model_id:
            model = next((item for item in entry.models if item.id == model_id), None)
            if model is None or not model.enabled:
                raise ModelCatalogError(
                    f"provider {provider_id} has no saved enabled model {model_id};"
                    " save the provider first"
                )
        else:
            model = next((item for item in entry.models if item.enabled), None)
            if model is None:
                raise ModelCatalogError(
                    f"provider {provider_id} has no enabled model to test"
                )
        from cellwiki.services.environment import EnvironmentSettingsService

        environment = EnvironmentSettingsService(self.root)
        return environment.test_connection(
            openai_base_url=entry.base_url,
            openai_model=model.id,
            openai_api_key=api_key,
            openai_api_protocol=entry.protocol,
        )

    # ------------------------------------------------------------------
    # 内部工具
    # ------------------------------------------------------------------
    @classmethod
    def _unique_provider_id(
        cls,
        name: str,
        *,
        base_url: str = "",
        existing_ids: set[str],
    ) -> str:
        base = cls._slugify(name, base_url=base_url)
        if base not in existing_ids:
            return base
        suffix = 2
        while True:
            tag = f"-{suffix}"
            candidate = f"{base[: 63 - len(tag)].rstrip('-')}{tag}"
            if candidate not in existing_ids:
                return candidate
            suffix += 1

    @staticmethod
    def _slugify(name: str, *, base_url: str = "") -> str:
        from urllib.parse import urlparse

        slug = re.sub(r"[^a-z0-9]+", "-", name.strip().lower()).strip("-")
        if not slug and base_url.strip():
            host = (urlparse(base_url.strip()).hostname or "").lower()
            host = re.sub(r"^(?:www|api)\.", "", host)
            labels = [label for label in host.split(".") if label]
            if len(labels) >= 2:
                host_stem = "-".join(labels[:-1])
            elif labels:
                host_stem = labels[0]
            else:
                host_stem = ""
            slug = re.sub(r"[^a-z0-9]+", "-", host_stem).strip("-")
        slug = slug[:63].strip("-")
        if not slug:
            return "provider"
        if not slug[0].isalnum():
            slug = f"p-{slug}"
        return slug[:63]
