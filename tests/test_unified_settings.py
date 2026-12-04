"""End-to-end tests for the unified two-tier settings.json architecture."""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from cellwiki.api.app import create_app
from cellwiki.domain.model_providers import ProviderModel
from cellwiki.services.agent_runtime import (
    AgentRuntimeManager,
    _is_sensitive_path,
)
from cellwiki.services.model_catalog import ModelCatalogService
from cellwiki.services.path_guard import PathGuardError, validate_workspace_path
from cellwiki.services.prompt_cache import (
    FALLBACK_MODEL_INPUT_TOKENS,
    resolve_prompt_cache_policy,
)
from cellwiki.services.settings_store import SettingsStore, SettingsValidationError
from cellwiki.services.workspace import WORKSPACE_IGNORE_CONTENT, ensure_workspace


class _FakeSecretEntry:
    def __init__(self, vault: dict[str, str], entry: str) -> None:
        self._vault = vault
        self._entry = entry

    def get(self) -> str | None:
        return self._vault.get(self._entry)

    def set(self, value: str) -> bool:
        self._vault[self._entry] = value
        return True

    def delete(self) -> bool:
        self._vault.pop(self._entry, None)
        return True


def test_two_tier_merge_precedence_and_provenance(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg_dir = tmp_path / "home_cfg"
    ws = tmp_path / "kb"
    ws.mkdir()

    store = SettingsStore(workspace_root=ws, config_dir=cfg_dir, prefer_system_store=False)
    store.update_settings(
        {"log_level": "WARNING", "agent_context_max_tokens": 400_000, "app_language": "en"},
        scope="global",
    )
    store.update_settings(
        {"auto_accept_pending_diffs": True, "log_level": "DEBUG"},
        scope="workspace",
    )

    view = store.resolve_effective()
    assert view.effective.ui.language == "en"
    assert view.sources["ui.language"] == "global"
    assert view.effective.agent.context_max_tokens == 400_000
    assert view.sources["agent.context_max_tokens"] == "global"
    assert view.effective.auto_accept_pending_diffs is True
    assert view.sources["auto_accept_pending_diffs"] == "workspace"
    assert view.effective.log_level == "DEBUG"
    assert view.sources["log_level"] == "workspace"

    # Process env var wins over workspace override
    monkeypatch.setenv("CELLWIKI_LOG_LEVEL", "ERROR")
    env_view = store.resolve_effective()
    assert env_view.effective.log_level == "ERROR"
    assert env_view.sources["log_level"] == "env"

    # Reset workspace override restores global value cleanly and removes empty workspace file
    monkeypatch.delenv("CELLWIKI_LOG_LEVEL")
    store.update_settings(
        {}, scope="workspace", reset_keys=("log_level", "auto_accept_pending_diffs")
    )
    reset_view = store.resolve_effective()
    assert reset_view.effective.log_level == "WARNING"
    assert reset_view.sources["log_level"] == "global"
    assert reset_view.effective.auto_accept_pending_diffs is False
    assert not (ws / ".cellwiki" / "settings.json").exists()


def test_workspace_settings_rejects_global_only_sections_and_secrets(
    tmp_path: Path,
) -> None:
    cfg_dir = tmp_path / "home_cfg"
    ws = tmp_path / "kb"
    ws.mkdir()
    store = SettingsStore(workspace_root=ws, config_dir=cfg_dir, prefer_system_store=False)

    with pytest.raises(SettingsValidationError, match="global-only"):
        store.update_settings({"app_language": "en"}, scope="workspace")

    with pytest.raises(SettingsValidationError, match="global-only"):
        store.update_settings({"ui_theme": "dark"}, scope="workspace")

    ws_file = ws / ".cellwiki" / "settings.json"
    ws_file.parent.mkdir(parents=True, exist_ok=True)
    ws_file.write_text(json.dumps({"providers": {"p": {"name": "X"}}}), encoding="utf-8")
    with pytest.raises(SettingsValidationError, match="global-only"):
        store.load_workspace()

    ws_file.write_text(json.dumps({"apiKey": "sk-leak"}), encoding="utf-8")
    with pytest.raises(SettingsValidationError, match="secret key"):
        store.load_workspace()


def test_secret_precedence_global_sharing_and_inline_stripping(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    cfg_dir = tmp_path / "home_cfg"
    ws_a = tmp_path / "kb_a"
    ws_b = tmp_path / "kb_b"
    ws_a.mkdir()
    ws_b.mkdir()
    vault: dict[str, str] = {}
    factory = lambda entry: _FakeSecretEntry(vault, entry)  # noqa: E731

    # Hand-edited global settings.json with inline apiKey and apiKeyEnv
    cfg_dir.mkdir(parents=True, exist_ok=True)
    (cfg_dir / "settings.json").write_text(
        json.dumps(
            {
                "schemaVersion": 1,
                "defaultModel": "bailian/deepseek-v4",
                "providers": {
                    "bailian": {
                        "name": "阿里云百炼",
                        "baseUrl": "https://dashscope.aliyuncs.com/compatible-mode/v1",
                        "protocol": "responses",
                        "apiKeyEnv": "TEST_BAILIAN_KEY",
                        "apiKey": "sk-inline-key",
                        "models": [{"id": "deepseek-v4", "maxInputTokens": 524288}],
                    }
                },
            }
        ),
        encoding="utf-8",
    )

    store_a = SettingsStore(
        workspace_root=ws_a, config_dir=cfg_dir, prefer_system_store=True, credential_factory=factory
    )
    store_b = SettingsStore(
        workspace_root=ws_b, config_dir=cfg_dir, prefer_system_store=True, credential_factory=factory
    )
    cat_a = ModelCatalogService(settings_store=store_a)
    cat_b = ModelCatalogService(settings_store=store_b)

    # 1. Inline fallback works when env & vault are absent, shared across both workspaces
    monkeypatch.delenv("TEST_BAILIAN_KEY", raising=False)
    spec_a = cat_a.resolve()
    spec_b = cat_b.resolve()
    assert spec_a is not None and spec_a.api_key == "sk-inline-key"
    assert spec_b is not None and spec_b.api_key == "sk-inline-key"
    assert cat_a.public_view()["providers"][0]["secret_source"] == "inline"
    assert "sk-inline-key" not in json.dumps(cat_a.public_view())

    # 2. Managed secret store beats inline AND strips inline apiKey from settings.json on UI update
    cat_a.update_provider("bailian", api_key="sk-vault-key")
    raw_disk = (cfg_dir / "settings.json").read_text(encoding="utf-8")
    assert "sk-inline-key" not in raw_disk
    assert "sk-vault-key" not in raw_disk
    assert cat_b.resolve().api_key == "sk-vault-key"  # type: ignore[union-attr]
    assert cat_b.public_view()["providers"][0]["secret_source"] == "system"

    # 3. apiKeyEnv beats managed secret store
    monkeypatch.setenv("TEST_BAILIAN_KEY", "sk-env-key")
    assert cat_b.resolve().api_key == "sk-env-key"  # type: ignore[union-attr]
    assert cat_b.public_view()["providers"][0]["secret_source"] == "env"


def test_one_time_migration_imports_legacy_catalog_env_and_tui_theme(
    tmp_path: Path,
) -> None:
    cfg_dir = tmp_path / "home_cfg"
    cfg_dir.mkdir(parents=True)
    ws = tmp_path / "legacy_kb"
    (ws / "data" / "runtime").mkdir(parents=True)
    target_ws = tmp_path / "saved_ws"
    target_ws.mkdir()

    # Seed legacy tui.json, model_providers.json, model_provider_keys.json, and .env
    (cfg_dir / "tui.json").write_text(json.dumps({"theme": "light-daltonized"}), encoding="utf-8")
    (ws / "data" / "runtime" / "model_providers.json").write_text(
        json.dumps(
            {
                "version": 1,
                "default_selection": {"provider_id": "gw", "model_id": "m1"},
                "providers": [
                    {
                        "id": "gw",
                        "name": "Legacy GW",
                        "base_url": "https://api.example.com/v1",
                        "protocol": "responses",
                        "enabled": True,
                        "models": [{"id": "m1", "max_input_tokens": 200000}],
                    }
                ],
            }
        ),
        encoding="utf-8",
    )
    (ws / "data" / "runtime" / "model_provider_keys.json").write_text(
        json.dumps({"gw": "sk-legacy-1234"}), encoding="utf-8"
    )
    (ws / ".env").write_text(
        f"APP_LANGUAGE=en\nAUTO_ACCEPT_PENDING_DIFFS=true\nAGENT_MEMORY_ENABLED=true\nPROJECT_ROOT={target_ws}\n",
        encoding="utf-8",
    )

    store = SettingsStore(
        workspace_root=ws, config_dir=cfg_dir, prefer_system_store=False, legacy_roots=[ws]
    )
    migrated = store.ensure_migrated()
    assert migrated is True
    assert (cfg_dir / "settings.json").is_file()
    assert (cfg_dir / "credentials.json").is_file()
    assert (cfg_dir / "state.json").is_file()

    # Original legacy files remain untouched
    assert (ws / ".env").is_file()
    assert (ws / "data" / "runtime" / "model_providers.json").is_file()
    assert (cfg_dir / "tui.json").is_file()

    view = store.resolve_effective()
    assert view.effective.ui.theme == "light-daltonized"
    assert view.effective.ui.language == "en"
    assert view.effective.auto_accept_pending_diffs is True
    assert view.effective.memory.enabled is True
    assert view.effective.default_model == "gw/m1"
    assert store.read_state().last_workspace == str(target_ws.resolve())
    secret, src = store.resolve_provider_secret("gw")
    assert secret == "sk-legacy-1234"
    assert src == "credentials"

    # Second boot does NOT re-migrate or pick up later .env edits
    (ws / ".env").write_text("APP_LANGUAGE=zh-CN\n", encoding="utf-8")
    store2 = SettingsStore(
        workspace_root=ws, config_dir=cfg_dir, prefer_system_store=False, legacy_roots=[ws]
    )
    assert store2.ensure_migrated() is False
    assert store2.resolve_effective().effective.ui.language == "en"


def test_dot_cellwiki_is_blocked_for_agent_and_gitignored(tmp_path: Path) -> None:
    ensure_workspace(tmp_path)
    assert ".cellwiki/\n" in WORKSPACE_IGNORE_CONTENT
    assert ".cellwiki/" in (tmp_path / ".gitignore").read_text(encoding="utf-8")

    with pytest.raises(PathGuardError, match=r"\.cellwiki"):
        validate_workspace_path(tmp_path, ".cellwiki/settings.json", allow_missing=True)
    with pytest.raises(PathGuardError, match=r"\.cellwiki"):
        validate_workspace_path(tmp_path, ".CELLWIKI/settings.json", allow_missing=True)

    assert _is_sensitive_path(".cellwiki/settings.json") is True


def test_hot_reload_without_restart_and_workspace_default_model_via_api(
    tmp_path: Path,
) -> None:
    ensure_workspace(tmp_path)
    client = TestClient(create_app(tmp_path))

    # Create provider with two models
    created = client.post(
        "/api/model-providers",
        json={
            "provider_id": "gw",
            "name": "GW",
            "base_url": "https://api.example.com/v1",
            "protocol": "responses",
            "api_key": "sk-secret-9999",
            "models": [
                {"id": "m-global", "max_input_tokens": 200_000},
                {"id": "m-ws", "max_input_tokens": 512_000},
            ],
        },
    )
    assert created.status_code == 201
    assert created.json()["default_selection"] == {"provider_id": "gw", "model_id": "m-global"}

    # Override workspace default model via default-selection scope="workspace"
    ws_def = client.put(
        "/api/model-providers/default-selection",
        json={"provider_id": "gw", "model_id": "m-ws", "scope": "workspace"},
    )
    assert ws_def.status_code == 200
    assert ws_def.json()["default_selection"] == {"provider_id": "gw", "model_id": "m-ws"}
    assert ws_def.json()["global_default_selection"] == {"provider_id": "gw", "model_id": "m-global"}
    assert ws_def.json()["workspace_default_selection"] == {"provider_id": "gw", "model_id": "m-ws"}

    # Enable memory via workspace override without restarting: /api/memory immediately reflects it
    assert client.get("/api/memory").json()["status"]["enabled"] is False
    upd = client.post(
        "/api/settings",
        json={"scope": "workspace", "agent_memory_enabled": True},
    )
    assert upd.status_code == 200
    assert upd.json()["restart_required"] is False
    assert upd.json()["sources"]["memory.enabled"] == "workspace"
    assert client.get("/api/memory").json()["status"]["enabled"] is True

    # Global-only field rejected in workspace scope
    bad = client.post(
        "/api/settings",
        json={"scope": "workspace", "app_language": "en"},
    )
    assert bad.status_code == 422


def test_runtime_run_captures_immutable_snapshot_and_hot_applies_next_run(
    tmp_path: Path,
) -> None:
    ensure_workspace(tmp_path)
    store = SettingsStore(workspace_root=tmp_path, prefer_system_store=False)
    catalog = ModelCatalogService(settings_store=store)
    catalog.create_provider(
        provider_id="gw",
        name="GW",
        base_url="https://api.example.com/v1",
        protocol="responses",
        models=[ProviderModel(id="m1")],
        api_key="sk-1",
    )
    manager = AgentRuntimeManager(tmp_path, model_catalog=catalog, settings_store=store)
    try:
        # Lock run-1 snapshot with auto_accept=False
        snap1 = manager._capture_run_settings_snapshot("run_1")
        assert snap1.auto_accept_pending_diffs is False

        # Mutate settings.json mid-flight
        store.update_settings({"auto_accept_pending_diffs": True}, scope="workspace")

        # Run 1 still sees its immutable snapshot (False)
        assert manager._cfg_for_run("run_1").auto_accept_pending_diffs is False
        # Next run immediately sees updated setting (True) without restart
        snap2 = manager._capture_run_settings_snapshot("run_2")
        assert snap2.auto_accept_pending_diffs is True
    finally:
        manager.close()


def test_fallback_model_input_window_is_256k() -> None:
    assert FALLBACK_MODEL_INPUT_TOKENS == 262_144
    policy = resolve_prompt_cache_policy(
        protocol="responses",
        model_id="undeclared-model",
        base_url="https://api.example.com/v1",
    )
    assert policy.input_window_source == "fallback"
    assert policy.model_input_tokens == 262_144
    assert policy.effective_context_limit == 262_144
    assert policy.compact_threshold == 229_144
    assert policy.retained_tokens == 32_768
    assert policy.summary_input_tokens == 242_144
