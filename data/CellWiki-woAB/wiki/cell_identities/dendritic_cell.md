---
id: dendritic_cell
type: cell_identity
granularity: cell_type
title: Dendritic Cell (DC)
aliases: [DC, cDC1, cDC2, pDC, mregDC]
cl_id: CL:0000451
parent: myeloid_cell
confused_with: [macrophage, monocyte]
core_signature:
  rna:
    pos: [HLA-DRA, HLA-DPB1, FLT3, CLEC9A, CD1C, LILRA4]
    neg: [CD3E, MS4A1]
  protein:
    pos: [CD11C, CD123]
    neg: [CD3]
  chromatin:
    motifs: [IRF8, IRF4]
---

# Dendritic Cell (DC)

> Professional antigen-presenting myeloid lineage including cross-presenting cDC1 (`CLEC9A/XCR1`), cDC2 (`CD1C/FCER1A`), migratory `LAMP3+` DC, and plasmacytoid DC (`LILRA4/IL3RA/GZMB`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +HLA-DRA[r1], +HLA-DPB1[r1], +FLT3[r1], +CLEC9A[r1], +CD1C[r1], +LILRA4[r1], +LAMP3[r1], -CD3E[r1], -MS4A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD11C[r2], +CD123[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:IRF8[r1], motif:IRF4[r1]

## Distinguishing

- vs [[macrophage]] / [[monocyte]]: `+FLT3` with subtype-defining `CLEC9A/XCR1` (cDC1), `CD1C/FCER1A` (cDC2), `LAMP3/CCR7` (mregDC), or `LILRA4/TCF4` (pDC) and low `C1QA/CD163`[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000451`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: dendritic_cell`.
