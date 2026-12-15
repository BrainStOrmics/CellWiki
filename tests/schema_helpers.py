"""Shared v3 schema fixtures for tests that are not about contract details."""

from __future__ import annotations


def minimal_schema_contract() -> str:
    return '''# Test schema (v3)

```yaml cellwiki-schema
schema_version: 3
pages:
  cell_identity:
    path: wiki/cell_identities/{id}.md
    identity: id
    recommended_sections: [Contexts, Distinguishing, References, Notes]
    frontmatter:
      required:
        id:
          type: string
          pattern: '^[a-z0-9_]+$'
        type:
          type: string
          const: cell_identity
        granularity:
          type: string
          enum: [lineage, cell_type, cell_state]
        title:
          type: string
      optional:
        aliases:
          type: list
        cl_id:
          type: string
          nullable: true
        parent:
          type: string
          nullable: true
        confused_with:
          type: list
        core_signature:
          type: mapping
  cell_type:
    path: wiki/cell_types/{id}.md
    identity: standard_name
    recommended_sections: [Contexts, References]
    frontmatter:
      required:
        standard_name:
          type: string
          pattern: '^[a-z0-9_]+$'
        display_name:
          type: string
      optional:
        aliases:
          type: list
```
'''


def valid_cell_identity_page(
    *,
    page_id: str = "alpha_cell",
    title: str = "Alpha Cell",
    granularity: str = "cell_type",
    body_suffix: str = "",
) -> str:
    return (
        "---\n"
        f"id: {page_id}\n"
        "type: cell_identity\n"
        f"granularity: {granularity}\n"
        f"title: {title}\n"
        "core_signature:\n"
        "  rna: { pos: [CD8A] }\n"
        "---\n\n"
        f"# {title}\n\n"
        f"> Summary of {title}.\n\n"
        "## Contexts\n\n"
        "### Homo sapiens · PBMC (normal)\n"
        "- **RNA** (`scRNA`): +CD8A[r1]\n\n"
        "## Distinguishing\n\n"
        "- Distinct from other subsets[r1].\n\n"
        "## References\n\n"
        "- [r1] Author, A. (2025). Example study. Nature, 1(1), 1-10. | year: 2025 | if: 50.0 | weight: 50.0\n\n"
        "## Notes\n\n"
        "- Fixture note.\n"
        f"{body_suffix}"
    )


def valid_cell_type_page(
    *,
    standard_name: str = "alpha_cell",
    display_name: str = "Alpha Cell",
    body_suffix: str = "",
) -> str:
    return (
        "---\n"
        f"standard_name: {standard_name}\n"
        f"display_name: {display_name}\n"
        "---\n\n"
        f"# {display_name}\n\n"
        "## Contexts\n\n"
        "### Homo sapiens · PBMC (normal)\n"
        "- **RNA** (`scRNA`): +CD8A[r1]\n\n"
        "## References\n\n"
        "- [r1] https://example.org/ref | year: na | if: na | weight: 20\n"
        f"{body_suffix}"
    )


def invalid_cell_type_page() -> str:
    return (
        "---\n"
        "standard_name: alpha_cell\n"
        "---\n\n"
        "# Alpha Cell\n\n"
        "Missing required display_name and undefined [r99].\n"
    )
