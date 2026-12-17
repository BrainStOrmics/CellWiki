---
id: cd4_treg
type: cell_identity
granularity: cell_type
title: Regulatory T Cell (Treg)
aliases: [Treg, CD4+ Treg, FOXP3+ regulatory T cell]
cl_id: CL:0000815
parent: cd4_t_cell
confused_with: [cd4_t_cell]
core_signature:
  rna:
    pos: [FOXP3, IL2RA, CTLA4, TIGIT, IKZF2]
    neg: [CD8A]
  protein:
    pos: [CD25, CD4]
    neg: [CD127]
  chromatin:
    motifs: [FOXP3]
---

# Regulatory T Cell (Treg)

> Immunosuppressive CD4+ T cell population governed by master transcription factor `FOXP3` and high `IL2RA` (`CD25`) / low `IL7R` (`CD127`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +FOXP3[r1], +IL2RA[r1], +CTLA4[r1], +TIGIT[r1], +IKZF2[r1], -CD8A[r1]
- **Protein** (`CITE-seq/mIHC`): +CD25[r2], +CD4[r2], -CD127[r2]
- **Chromatin** (`scATAC`): motif:FOXP3[r1]

## Distinguishing

- vs activated conventional [[cd4_t_cell]]: co-expression of `+FOXP3` with `hi:IL2RA/CD25`, `+CTLA4`, `+TIGIT`, and `lo:IL7R/CD127` distinguishes true Treg from transient `IL2RA+` effector T cells[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000815`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: cd4_treg`.
