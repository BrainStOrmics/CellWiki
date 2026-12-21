"""Load and match the v3 workspace page contract from ``schema.md``."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from cellwiki.domain.page_schema import (
    FieldRule,
    PageContract,
    WorkspacePageSchema,
)

SCHEMA_FILE_NAME = "schema.md"
SCHEMA_FENCE = re.compile(
    r"```(?:yaml|yml)\s+cellwiki-schema\s*\r?\n(?P<body>.*?)\r?\n```",
    re.IGNORECASE | re.DOTALL,
)
TEMPLATE_FENCE = re.compile(
    r"```markdown\s+cellwiki-template\s+(?P<page_type>[A-Za-z0-9_-]+)\s*\r?\n"
    r"(?P<body>.*?)\r?\n```",
    re.IGNORECASE | re.DOTALL,
)
PAGE_ID_PATTERN = r"[A-Za-z0-9][A-Za-z0-9_-]{0,127}"
MAX_SCHEMA_CHARS = 1_000_000


class SchemaContractError(ValueError):
    """Raised when the workspace schema file or its contract block is invalid."""


def _parse_yaml_block(text: str) -> dict[str, Any]:
    matches = list(SCHEMA_FENCE.finditer(text))
    if not matches:
        raise SchemaContractError(
            "schema.md must contain one ```yaml cellwiki-schema``` contract block"
        )
    if len(matches) > 1:
        raise SchemaContractError(
            "schema.md must contain only one ```yaml cellwiki-schema``` contract block"
        )
    try:
        payload = yaml.safe_load(matches[0].group("body"))
    except yaml.YAMLError as error:
        raise SchemaContractError(f"schema contract block is not valid YAML: {error}") from error
    if not isinstance(payload, dict):
        raise SchemaContractError("schema contract block must be a YAML mapping")
    return payload


def _parse_templates(text: str) -> dict[str, str]:
    templates: dict[str, str] = {}
    for match in TEMPLATE_FENCE.finditer(text):
        page_type = match.group("page_type").strip()
        if page_type in templates:
            raise SchemaContractError(
                f"duplicate markdown template for page type {page_type!r}"
            )
        templates[page_type] = match.group("body").strip()
    return templates


def load_workspace_schema(root: Path) -> WorkspacePageSchema:
    """Parse and validate ``<root>/schema.md`` into a v3 ``WorkspacePageSchema``."""

    schema_path = Path(root).resolve() / SCHEMA_FILE_NAME
    if not schema_path.is_file():
        raise SchemaContractError(f"{SCHEMA_FILE_NAME} is missing from the workspace root")
    try:
        raw = schema_path.read_text(encoding="utf-8")
    except OSError as error:
        raise SchemaContractError(f"cannot read {SCHEMA_FILE_NAME}: {error}") from error
    if len(raw) > MAX_SCHEMA_CHARS:
        raise SchemaContractError(
            f"{SCHEMA_FILE_NAME} exceeds the {MAX_SCHEMA_CHARS}-character safety limit"
        )

    payload = _parse_yaml_block(raw)
    version = payload.get("schema_version")
    if version in (1, 2):
        raise SchemaContractError(
            f"schema_version {version} is no longer supported; migrate schema.md to schema_version 3"
        )
    if version != 3:
        raise SchemaContractError(
            f"unsupported schema_version {version!r}; expected 3"
        )

    raw_pages = payload.get("pages")
    if not isinstance(raw_pages, dict) or not raw_pages:
        raise SchemaContractError("schema contract must declare a non-empty pages mapping")

    page_contracts: dict[str, PageContract] = {}
    for page_type, page_payload in raw_pages.items():
        if not isinstance(page_type, str) or not isinstance(page_payload, dict):
            raise SchemaContractError(f"invalid page contract for {page_type!r}")
        try:
            page_contracts[page_type] = PageContract.model_validate(page_payload)
        except ValidationError as error:
            first = error.errors()[0]
            location = ".".join(str(part) for part in first.get("loc", ()))
            raise SchemaContractError(
                f"invalid page contract for {page_type!r} at {location}: {first.get('msg')}"
            ) from error

    templates = _parse_templates(raw)
    unknown_templates = sorted(set(templates) - set(page_contracts))
    if unknown_templates:
        raise SchemaContractError(
            f"markdown templates declared for unknown page types: {unknown_templates}"
        )

    attached: dict[str, PageContract] = {}
    for page_type, page in page_contracts.items():
        attached[page_type] = page.model_copy(
            update={"template": templates.get(page_type)}
        )

    try:
        return WorkspacePageSchema.model_validate(
            {"schema_version": version, "pages": attached}
        )
    except ValidationError as error:
        first = error.errors()[0]
        location = ".".join(str(part) for part in first.get("loc", ()))
        raise SchemaContractError(
            f"invalid schema contract at {location}: {first.get('msg')}"
        ) from error


def workspace_schema_hash(root: Path) -> str:
    """Return a deterministic hash of the parsed v3 contract and templates."""

    schema = load_workspace_schema(root)
    canonical = json.dumps(
        schema.model_dump(mode="json"),
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _compiled_path(path_template: str) -> re.Pattern[str]:
    prefix, suffix = path_template.split("{id}", 1)
    return re.compile(
        rf"^{re.escape(prefix)}(?P<id>{PAGE_ID_PATTERN}){re.escape(suffix)}$"
    )


def matching_page_types(
    schema: WorkspacePageSchema,
    relative_path: str,
) -> list[tuple[str, PageContract, str]]:
    """Return every page type matching a workspace-relative POSIX path."""

    matches: list[tuple[str, PageContract, str]] = []
    normalized = relative_path.replace("\\", "/")
    for page_type, contract in schema.pages.items():
        matched = _compiled_path(contract.path).fullmatch(normalized)
        if matched is not None:
            matches.append((page_type, contract, matched.group("id")))
    return matches


def field_rule_error(rule: FieldRule, value: Any) -> str | None:
    """Return a human-readable mismatch for one frontmatter value, else None."""

    if value is None:
        return None if rule.nullable else "must not be null"

    expected = rule.type
    valid_type = {
        "string": isinstance(value, str),
        "integer": isinstance(value, int) and not isinstance(value, bool),
        "boolean": isinstance(value, bool),
        "list": isinstance(value, list),
        "mapping": isinstance(value, dict),
    }[expected]
    if not valid_type:
        return f"must be {expected}"

    if rule.items is not None and isinstance(value, list):
        for index, item in enumerate(value):
            if not isinstance(item, dict):
                return (
                    "must be a list of mappings with "
                    f"{sorted(rule.items)}; item {index} is {type(item).__name__}"
                )
            for key, field_rule in rule.items.items():
                if key not in item:
                    return f"item {index} is missing key {key!r}"
                detail = field_rule_error(field_rule, item[key])
                if detail is not None:
                    return f"item {index} key {key!r} {detail}"
    if rule.const is not None and value != rule.const:
        return f"must equal {rule.const!r}"
    if rule.enum is not None and value not in rule.enum:
        return f"must be one of {rule.enum!r}"
    if rule.pattern is not None and isinstance(value, str) and re.fullmatch(rule.pattern, value) is None:
        return f"must match pattern {rule.pattern!r}"
    if rule.min_length is not None and hasattr(value, "__len__") and len(value) < rule.min_length:
        return f"must contain at least {rule.min_length} item(s)"
    return None


__all__ = [
    "PAGE_ID_PATTERN",
    "SCHEMA_FILE_NAME",
    "SchemaContractError",
    "field_rule_error",
    "load_workspace_schema",
    "matching_page_types",
    "workspace_schema_hash",
]
