---
id: b_cell
type: cell_identity
granularity: cell_type
title: B Cell
aliases: [B lymphocyte, B-cell, CD19+ CD20+ B cell]
cl_id: CL:0000236
parent: immune_cell
confused_with: [plasma_cell, t_cell]
core_signature:
  rna:
    pos: [MS4A1, CD79A, CD79B, CD19, BANK1, PAX5]
    neg: [CD3E, SDC1]
  protein:
    pos: [CD20, CD19]
    neg: [CD3, CD138]
  chromatin:
    motifs: [PAX5, EBF1]
---

# B Cell

> Adaptive humoral lymphocyte expressing surface BCR (`CD79A/B`), `MS4A1` (`CD20`), and MHC class II antigen-presentation machinery.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +MS4A1[r1], +CD79A[r1], +CD79B[r1], +CD19[r1], +BANK1[r1], +PAX5[r1], -CD3E[r1], -SDC1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD20[r2], +CD19[r2], -CD3[r2], -CD138[r2]
- **Chromatin** (`scATAC`): motif:PAX5[r1], motif:EBF1[r1]

## Distinguishing

- vs [[plasma_cell]]: retains `+MS4A1(CD20)/+CD19/+PAX5` and `HLA-DRA`, while lacking high `SDC1(CD138)/MZB1/XBP1/PRDM1` secretory program[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000236`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: b_cell`.
