from __future__ import annotations

from pathlib import Path

from cellwiki.services.reference_base import (
    canonical_feature_symbol,
    compile_cell_ontology_obo,
    compute_reference_weight,
    feature_synonym_group,
    is_valid_cl_id,
    lookup_cl_id,
    lookup_journal_if,
    search_cl_terms,
)


def test_cell_ontology_lookup_and_search():
    t_cell = lookup_cl_id("CL:0000084")
    assert t_cell is not None
    assert t_cell.name == "T cell"
    assert is_valid_cl_id("CL:0000815")
    assert not is_valid_cl_id("CL:9999999")

    hits = search_cl_terms("Treg", limit=3)
    assert any(term.cl_id == "CL:0000815" for term in hits)
    hits2 = search_cl_terms("Schwann cell", limit=3)
    assert hits2 and hits2[0].cl_id == "CL:0002573"


def test_journal_if_and_dynamic_weight():
    assert lookup_journal_if("Cancer Cell") == 48.8
    assert lookup_journal_if("Nat Med") == 58.7
    assert lookup_journal_if("bioRxiv") == 0.0
    assert compute_reference_weight(year=2025, impact_factor=48.8, reference_year=2026) == 48.3
    assert compute_reference_weight(year=2024, impact_factor=0.0, reference_year=2026) == 1.0
    assert compute_reference_weight(kind="web") == 20.0
    assert compute_reference_weight(kind="local_file") == 40.0


def test_feature_synonyms():
    assert canonical_feature_symbol("CD25") == "IL2RA"
    assert canonical_feature_symbol("PD-1") == "PDCD1"
    assert canonical_feature_symbol("UNKNOWN_GENE") == "UNKNOWN_GENE"
    group = feature_synonym_group("CD25")
    assert "il2ra" in group and "cd25" in group


def test_compile_cell_ontology_obo(tmp_path: Path):
    obo = tmp_path / "mini.obo"
    obo.write_text(
        """format-version: 1.2

[Term]
id: CL:0000084
name: T cell
synonym: "T lymphocyte" EXACT []
is_a: CL:0000542 {is_inferred="true"} ! lymphocyte

[Term]
id: CL:0000999
name: obsolete cell
is_obsolete: true
""",
        encoding="utf-8",
    )
    out = tmp_path / "out.tsv"
    count = compile_cell_ontology_obo(obo, out)
    assert count == 1
    lines = out.read_text(encoding="utf-8").splitlines()
    assert lines[1] == "CL:0000084\tT cell\tCL:0000542\tT lymphocyte"


def test_search_cl_terms_strips_marker_prefixes():
    hits_fib = search_cl_terms("CD74+ sublining fibroblast", limit=3)
    assert hits_fib and any("fibroblast" in h.name.lower() for h in hits_fib), hits_fib
    hits_t = search_cl_terms("TNFR2+CD29+ peripherally induced CD8+ regulatory T cell", limit=3)
    assert hits_t and any("regulatory" in h.name.lower() or "t cell" in h.name.lower() for h in hits_t), hits_t
