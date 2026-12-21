"""Contract parsing and rule-level tests for v3 workspace page schemas."""

from __future__ import annotations

from pathlib import Path
from shutil import copyfile

import pytest

from cellwiki.domain.page_schema import FieldRule, PageContract, WorkspacePageSchema
from cellwiki.services.schema_contract import (
    SchemaContractError,
    field_rule_error,
    load_workspace_schema,
    matching_page_types,
    workspace_schema_hash,
)

ROOT = Path(__file__).resolve().parents[1]


def _write_root_schema(tmp_path: Path) -> None:
    copyfile(ROOT / "schema.md", tmp_path / "schema.md")


def test_root_v3_schema_loads_and_matches_pages(tmp_path: Path):
    _write_root_schema(tmp_path)
    schema = load_workspace_schema(tmp_path)
    assert schema.schema_version == 3
    assert set(schema.pages) == {
        "cell_identity",
        "context",
        "feature",
        "assay",
    }
    matches = matching_page_types(schema, "wiki/cell_identities/cd8_t_cell.md")
    assert matches[0][0] == "cell_identity"
    assert matches[0][2] == "cd8_t_cell"
    assert schema.pages["cell_identity"].template is not None
    assert "<!-- cellwiki" not in schema.pages["cell_identity"].template
    assert "Contexts" in schema.pages["cell_identity"].recommended_sections


@pytest.mark.parametrize("legacy_version", [1, 2])
def test_schema_rejects_v1_and_v2_with_migration_message(
    tmp_path: Path, legacy_version: int
):
    (tmp_path / "schema.md").write_text(
        f"# Schema\n\n```yaml cellwiki-schema\nschema_version: {legacy_version}\npages: {{}}\n```\n",
        encoding="utf-8",
    )
    with pytest.raises(
        SchemaContractError,
        match=f"schema_version {legacy_version} is no longer supported",
    ):
        load_workspace_schema(tmp_path)


def test_schema_hash_uses_parsed_contract_and_templates(tmp_path: Path):
    _write_root_schema(tmp_path)
    schema_path = tmp_path / "schema.md"
    baseline = workspace_schema_hash(tmp_path)

    schema_path.write_text(
        schema_path.read_text(encoding="utf-8") + "\n<!-- prose note only -->\n",
        encoding="utf-8",
    )
    assert workspace_schema_hash(tmp_path) == baseline

    text = schema_path.read_text(encoding="utf-8")
    schema_path.write_text(
        text.replace("### Homo sapiens · PBMC (normal)", "### Homo sapiens · Blood (normal)", 1), encoding="utf-8"
    )
    assert workspace_schema_hash(tmp_path) != baseline


def test_schema_requires_one_machine_readable_block(tmp_path: Path):
    (tmp_path / "schema.md").write_text("# Prose only\n", encoding="utf-8")
    with pytest.raises(SchemaContractError, match="cellwiki-schema"):
        load_workspace_schema(tmp_path)


def test_schema_rejects_unknown_keywords(tmp_path: Path):
    _write_root_schema(tmp_path)
    schema_path = tmp_path / "schema.md"
    text = schema_path.read_text(encoding="utf-8")
    text = text.replace("      optional:\n", "      optional_typo:\n", 1)
    schema_path.write_text(text, encoding="utf-8")
    with pytest.raises(SchemaContractError, match="invalid page contract"):
        load_workspace_schema(tmp_path)


def test_schema_rejects_template_for_unknown_page_type(tmp_path: Path):
    _write_root_schema(tmp_path)
    schema_path = tmp_path / "schema.md"
    schema_path.write_text(
        schema_path.read_text(encoding="utf-8")
        + "\n```markdown cellwiki-template unknown_kind\n# Unknown\n```\n",
        encoding="utf-8",
    )
    with pytest.raises(SchemaContractError, match="unknown page types"):
        load_workspace_schema(tmp_path)


def test_page_contract_requires_safe_path_and_identity():
    with pytest.raises(ValueError, match="identity field"):
        PageContract(
            path="wiki/cell_identities/{id}.md",
            identity="missing",
            frontmatter={"required": {"id": {"type": "string"}}},
        )
    with pytest.raises(ValueError, match="start with wiki/"):
        PageContract(
            path="notes/{id}.md",
            identity="id",
            frontmatter={"required": {"id": {"type": "string"}}},
        )


def test_field_rule_validation():
    rule = FieldRule(type="string", pattern="^[a-z0-9_]+$")
    assert field_rule_error(rule, "cd8_t_cell") is None
    assert "pattern" in (field_rule_error(rule, "CD8 T cell") or "")
    assert field_rule_error(FieldRule(type="integer"), True) == "must be integer"
    assert field_rule_error(FieldRule(type="list"), {}) == "must be list"


def test_workspace_schema_rejects_duplicate_path_templates():
    page = {
        "identity": "id",
        "frontmatter": {"required": {"id": {"type": "string"}}},
    }
    with pytest.raises(ValueError, match="duplicate page path"):
        WorkspacePageSchema.model_validate(
            {
                "schema_version": 3,
                "pages": {
                    "a": {"path": "wiki/a/{id}.md", **page},
                    "b": {"path": "wiki/a/{id}.md", **page},
                },
            }
        )
