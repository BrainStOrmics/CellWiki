"""Bundled default workspace templates shipped inside the cellwiki package."""

from __future__ import annotations

from importlib import resources


def default_schema_template() -> str:
    """Return the canonical default v3 ``schema.md`` template for new workspaces."""
    return (
        resources.files("cellwiki.templates")
        .joinpath("default_schema.md")
        .read_text(encoding="utf-8")
    )


__all__ = ["default_schema_template"]
