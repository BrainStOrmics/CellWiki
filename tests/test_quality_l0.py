"""Slim v3 schema-driven L0 gating and L1 advisory lint tests."""

from __future__ import annotations

from pathlib import Path
from shutil import copyfile

from cellwiki.services.quality import inspect_projection

ROOT = Path(__file__).resolve().parents[1]


def _seed_workspace(tmp_path: Path) -> Path:
    copyfile(ROOT / "schema.md", tmp_path / "schema.md")
    (tmp_path / "wiki" / "cell_identities").mkdir(parents=True, exist_ok=True)
    (tmp_path / "wiki" / "contexts").mkdir(parents=True, exist_ok=True)
    (tmp_path / "wiki" / "features").mkdir(parents=True, exist_ok=True)
    (tmp_path / "wiki" / "assays").mkdir(parents=True, exist_ok=True)
    return tmp_path


def _valid_treg_page() -> str:
    return """---
id: cd4_treg
type: cell_identity
granularity: cell_type
title: CD4+ Regulatory T Cell
aliases: [Treg, Regulatory T cell]
cl_id: CL:0000815
parent: cd4_t_cell
confused_with: [cd4_tconv_activated]
core_signature:
  rna: { pos: [FOXP3, IL2RA], lo: [IL7R], neg: [CD8A] }
  protein: { pos: [CD25], lo: [CD127] }
---

# CD4+ Regulatory T Cell

> Immunosuppressive CD4+ T cell subset defined by FOXP3 and IL2RA.

## Contexts

### Homo sapiens · PBMC (normal)
- **RNA** (`scRNA`): +FOXP3[r1], +IL2RA[r1], lo:IL7R[r1], -CD8A[r2]
- **Protein** (`CITE-seq`): hi:CD25[r2], lo:CD127[r2]

## Distinguishing

- **vs [[cd4_tconv_activated]]**: stable FOXP3 and lo:IL7R[r1].

## References

- [r1] Zheng, L., et al. (2021). Pan-cancer T cell atlas. Science, 374(6574), abe6474. | year: 2021 | if: 44.7 | weight: 40.7
- [r2] https://www.proteinatlas.org/ENSG00000049768-FOXP3 | year: na | if: na | weight: 20

## Notes

- CD4 mRNA often drops out in 10x 3' scRNA-seq.
"""


def test_valid_changed_v3_page_passes_l0_with_soft_link_l1(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/cell_identities/cd4_treg.md"
    (ws / rel).write_text(_valid_treg_page(), encoding="utf-8")

    report = inspect_projection(ws, changed_paths=[rel])
    assert report["schema"]["version"] == 3
    assert report["error_count"] == 0
    assert report["status"] == "passed_with_warnings"
    issue_types = {item["type"] for item in report["issues"]}
    assert issue_types == {"broken_wikilink"}


def test_custom_sections_and_no_raw_binding_pass_cleanly(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    (ws / "wiki/cell_identities/cd4_tconv_activated.md").write_text(
        "---\nid: cd4_tconv_activated\ntype: cell_identity\ngranularity: cell_state\ntitle: Activated CD4 T\n---\n\n# Activated CD4 T\n\nBody text over 80 chars for a clean stub check in v3 schema.\n",
        encoding="utf-8",
    )
    rel = "wiki/cell_identities/cd4_treg.md"
    page = _valid_treg_page() + "\n## Annotation Pitfalls\n\n- Watch ambient RNA[r2].\n"
    (ws / rel).write_text(page, encoding="utf-8")

    report = inspect_projection(ws, changed_paths=[rel])
    assert report["status"] == "passed"
    assert report["error_count"] == 0
    assert report["warning_count"] == 0


def test_legacy_pages_are_ignored_until_changed(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    (ws / "wiki/cell_identities/legacy.md").write_text("broken frontmatter", encoding="utf-8")

    report = inspect_projection(ws)
    assert report["status"] == "passed"
    assert report["scope"]["legacy_pages_ignored"] is True


def test_missing_required_frontmatter_and_id_mismatch_are_l0(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/cell_identities/cd4_treg.md"
    (ws / rel).write_text(
        "---\nid: wrong_id\ntype: cell_identity\n---\n\n# Treg\n\nBody.\n",
        encoding="utf-8",
    )
    report = inspect_projection(ws, changed_paths=[rel])
    assert report["status"] == "failed"
    types = {item["type"] for item in report["issues"] if item["level"] == "L0"}
    assert {"missing_required_field", "id_mismatch"} <= types


def test_duplicate_frontmatter_key_is_l0(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/cell_identities/cd4_treg.md"
    (ws / rel).write_text(
        "---\nid: cd4_treg\nid: cd4_treg\ntype: cell_identity\ngranularity: cell_type\ntitle: Treg\n---\n\n# Treg\n",
        encoding="utf-8",
    )
    report = inspect_projection(ws, changed_paths=[rel])
    assert report["status"] == "failed"
    assert any(item["type"] == "invalid_frontmatter" for item in report["issues"])


def test_undefined_duplicate_and_malformed_references_are_l0(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/cell_identities/cd4_treg.md"
    page = """---
id: cd4_treg
type: cell_identity
granularity: cell_type
title: CD4 Treg
---

# CD4 Treg

## Contexts
### Homo sapiens · PBMC (normal)
- **RNA** (`scRNA`): +FOXP3[r1,r99]

## References
- [r1] Paper A (2025). Title. Nature. | year: 2025 | if: 50 | weight: 50
- [r1] Duplicate line without metadata
"""
    (ws / rel).write_text(page, encoding="utf-8")
    report = inspect_projection(ws, changed_paths=[rel])
    assert report["status"] == "failed"
    l0_types = {item["type"] for item in report["issues"] if item["level"] == "L0"}
    assert {
        "undefined_reference",
        "duplicate_reference_id",
        "invalid_reference_metadata",
    } <= l0_types


def test_ungrounded_core_signature_is_l1_warning(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/cell_identities/cd4_treg.md"
    page = _valid_treg_page().replace(
        "  rna: { pos: [FOXP3, IL2RA], lo: [IL7R], neg: [CD8A] }",
        "  rna: { pos: [FOXP3, IL2RA, HALLUCINATED_GENE], lo: [IL7R], neg: [CD8A] }",
    )
    (ws / rel).write_text(page, encoding="utf-8")

    report = inspect_projection(ws, changed_paths=[rel])
    assert report["error_count"] == 0
    l1_hits = [
        item for item in report["issues"] if item["type"] == "ungrounded_core_signature"
    ]
    assert len(l1_hits) == 1
    assert l1_hits[0]["level"] == "L1"
    assert "HALLUCINATED_GENE" in l1_hits[0]["detail"]


def test_soft_wikilink_suggests_fuzzy_alias_match(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    (ws / "wiki/cell_identities/cd4_treg.md").write_text(_valid_treg_page(), encoding="utf-8")
    rel = "wiki/contexts/human_pbmc.md"
    (ws / rel).write_text(
        """---
id: human_pbmc
type: context
title: Human PBMC
species: Homo sapiens
tissue: PBMC
---

# Human PBMC

> Human peripheral blood mononuclear cells context prior roster for annotation.

## Spatial Compartments
- Suspension (blood)[r1]

## Cell Roster
### normal
- **Immune**: [[Treg]] [r1]

## Annotation Pitfalls
- None[r1].

## References
- [r1] /path/to/notes/pbmc.md | year: na | if: na | weight: 40

## Notes
- Note.
""",
        encoding="utf-8",
    )
    report = inspect_projection(ws, changed_paths=[rel])
    assert report["error_count"] == 0
    broken = [item for item in report["issues"] if item["type"] == "broken_wikilink"]
    assert len(broken) == 1
    assert "Did you mean [[cd4_treg]]?" in broken[0]["detail"]


def test_duplicate_page_id_across_directories_is_l0(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel1 = "wiki/cell_identities/shared_id.md"
    rel2 = "wiki/features/shared_id.md"
    (ws / rel1).write_text(
        "---\nid: shared_id\ntype: cell_identity\ngranularity: cell_type\ntitle: Shared\n---\n\n# Shared\n\nLong enough body text for v3 page check.\n",
        encoding="utf-8",
    )
    (ws / rel2).write_text(
        "---\nid: shared_id\ntype: feature\nfeature_kind: program\ntitle: Shared\nmodalities: [rna]\n---\n\n# Shared\n\nLong enough body text for v3 page check.\n",
        encoding="utf-8",
    )
    report = inspect_projection(ws, changed_paths=[rel1, rel2])
    assert report["status"] == "failed"
    assert any(item["type"] == "duplicate_page_id" for item in report["issues"])


def test_invalid_schema_is_l0(tmp_path: Path):
    (tmp_path / "schema.md").write_text("# Broken\n", encoding="utf-8")
    report = inspect_projection(tmp_path, changed_paths=["schema.md"])
    assert report["status"] == "failed"
    assert report["schema"]["status"] == "invalid"
    assert any(item["type"] == "invalid_schema" for item in report["issues"])


def test_context_roster_missing_wikilinks_is_l1(tmp_path: Path):
    ws = _seed_workspace(tmp_path)
    rel = "wiki/contexts/human_pancreas.md"
    (ws / rel).write_text(
        """---
id: human_pancreas
type: context
title: Human Pancreas
species: Homo sapiens
tissue: Pancreas
---

# Human Pancreas

> Context prior roster for human pancreas annotation.

## Spatial Compartments
- Ductal niche[r1]

## Cell Roster
### normal
- **Immune**: plain text cell names without wikilinks[r1]

## Annotation Pitfalls
- None[r1].

## References
- [r1] https://example.org/pancreas | year: na | if: na | weight: 20

## Notes
- Note.
""",
        encoding="utf-8",
    )
    report = inspect_projection(ws, changed_paths=[rel])
    assert report["error_count"] == 0
    assert any(
        item["type"] == "roster_missing_wikilinks" and item["level"] == "L1"
        for item in report["issues"]
    )


def test_unknown_and_obsolete_cl_id_are_l0_errors(tmp_path: Path):
    workspace = _seed_workspace(tmp_path)
    template = """---
id: {pid}
title: CL Test Cell
type: cell_identity
granularity: cell_type
cl_id: {cl_id}
parent: null
core_signature:
  rna:
    pos: [CD3E]
---

# CL Test Cell

## Definition
A test cell verifying offline cl-basic.obo L0 validation for unknown, obsolete, valid, and null CL IDs.

## Contexts
### Human · Blood (normal)
- **RNA**: +CD3E[r1]

## References
- [r1] Author (2025). Title. Cell. | year: 2025 | if: 45.5 | weight: 45.0
"""
    for pid, cl_id, expect_fail in (
        ("bogus_cl", "CL:9999999", True),
        ("obsolete_cl", "CL:0000548", True),
        ("valid_cl", "CL:0000815", False),
        ("null_cl", "null", False),
    ):
        rel = f"wiki/cell_identities/{pid}.md"
        (workspace / rel).write_text(template.format(pid=pid, cl_id=cl_id), encoding="utf-8")
        report = inspect_projection(workspace, changed_paths=[rel])
        if expect_fail:
            assert report["levels"]["L0"]["status"] == "failed", (pid, cl_id, report)
            assert any(
                issue["type"] == "unknown_cl_id" and issue["level"] == "L0" and issue["severity"] == "error"
                for issue in report["issues"]
            ), (pid, cl_id, report)
        else:
            assert report["levels"]["L0"]["status"] == "passed", (pid, cl_id, report)


def test_parent_not_cell_identity_emits_l1_warning(tmp_path: Path):
    workspace = _seed_workspace(tmp_path)
    ctx_path = workspace / "wiki" / "contexts" / "pan_cancer.md"
    ctx_path.write_text(
        """---
id: pan_cancer
type: context
title: Pan-cancer
species: Human
tissue: Pan-cancer
---

# Pan-cancer

## Cell Roster
- [[bad_parent_cell]]

## References
- [r1] Author (2025). Title. Cell. | year: 2025 | if: 45.5 | weight: 45.0
""",
        encoding="utf-8",
    )
    cell_path = workspace / "wiki" / "cell_identities" / "bad_parent_cell.md"
    cell_path.write_text(
        """---
id: bad_parent_cell
type: cell_identity
granularity: cell_state
title: Bad Parent Cell
cl_id: CL:0000084
parent: pan_cancer
core_signature:
  rna:
    pos: [CD3E]
---

# Bad Parent Cell

## Definition
A cell identity whose parent mistakenly points to a context page rather than a cell_identity.

## Contexts
### Human · Pan-cancer (tumor)
- **RNA**: +CD3E[r1]

## References
- [r1] Author (2025). Title. Cell. | year: 2025 | if: 45.5 | weight: 45.0
""",
        encoding="utf-8",
    )
    report = inspect_projection(
        workspace,
        changed_paths=["wiki/cell_identities/bad_parent_cell.md"],
    )
    assert report["levels"]["L0"]["status"] == "passed"
    assert any(
        item["type"] == "parent_not_cell_identity" and item["level"] == "L1"
        for item in report["issues"]
    )


def test_empty_frontmatter_reports_missing_required_fields_not_unterminated(tmp_path: Path):
    workspace = _seed_workspace(tmp_path)
    page = workspace / "wiki" / "cell_identities" / "empty_fm.md"
    page.write_text("---\n---\n\n# Empty Frontmatter\n\nBody.\n", encoding="utf-8")
    report = inspect_projection(workspace, changed_paths=["wiki/cell_identities/empty_fm.md"])
    assert report["levels"]["L0"]["status"] == "failed"
    types = {item["type"] for item in report["issues"]}
    assert "missing_required_field" in types
    assert "invalid_frontmatter" not in types
