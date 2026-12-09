"""Bridge CellWiki provider catalog and settings.json for evaluation runs."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from langchain_core.language_models.chat_models import BaseChatModel

from cellwiki.adapters.openai_model import build_model_from_spec
from cellwiki.domain.model_providers import (
    ModelSelection,
    ResolvedModelSpec,
    parse_model_selection,
)
from cellwiki.services.model_catalog import ModelCatalogService


def resolve_cellwiki_model(
    selection_str: str | None = None,
    *,
    config_dir: Path | None = None,
) -> ResolvedModelSpec:
    """Resolve a CellWiki model selection from unified settings.json."""
    catalog = ModelCatalogService(config_dir=config_dir)
    cleaned = (selection_str or "").strip()
    selection: ModelSelection | None = (
        parse_model_selection(cleaned) if cleaned else None
    )
    spec = catalog.resolve(selection)
    if spec is None:
        raise ValueError(
            "No CellWiki model resolved: configure a defaultModel in "
            "~/.cellwiki/settings.json or pass '<provider_id>/<model_id>'."
        )
    if not spec.api_key:
        raise ValueError(
            f"Provider '{spec.provider_id}' for model '{spec.model_id}' "
            "has no API key configured."
        )
    return spec


def build_judge_chat_model(
    selection_str: str | None = None,
    *,
    config_dir: Path | None = None,
    timeout_seconds: float = 90.0,
) -> tuple[BaseChatModel, str]:
    """Build a non-streaming structured-purpose chat model for rubric judging."""
    spec = resolve_cellwiki_model(selection_str, config_dir=config_dir)
    chat_model: BaseChatModel = build_model_from_spec(
        spec,
        timeout_seconds=timeout_seconds,
        max_retries=1,
        disable_streaming=True,
        purpose="structured",
    )
    return chat_model, f"{spec.provider_id}/{spec.model_id}"


def describe_spec(spec: ResolvedModelSpec | None) -> dict[str, Any]:
    """Return a secret-free summary dict for telemetry and logs."""
    if spec is None:
        return {"provider_id": "", "model_id": "", "protocol": ""}
    return {
        "provider_id": spec.provider_id,
        "model_id": spec.model_id,
        "protocol": spec.protocol,
    }
