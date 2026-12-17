---
id: t_cell
type: cell_identity
granularity: lineage
title: T Cell
aliases: [T lymphocyte, T-cell, CD3+ T cell]
cl_id: CL:0000084
parent: immune_cell
confused_with: [nk_cell, b_cell]
core_signature:
  rna:
    pos: [CD3D, CD3E, CD3G, TRAC]
    neg: [MS4A1, CD14, EPCAM]
  protein:
    pos: [CD3]
    neg: [CD19, CD20]
  chromatin:
    motifs: [TCF7, LEF1]
---

# T Cell

> Thymus-derived adaptive lymphocyte defined by the CD3–TCR complex, splitting into [[cd4_t_cell]], [[cd8_t_cell]], and unconventional T subsets.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CD3D[r1], +CD3E[r1], +CD3G[r1], +TRAC[r1], -MS4A1[r1], -CD14[r1], -EPCAM[r1]
- **Protein** (`CITE-seq/mIHC`): +CD3[r2], -CD19[r2], -CD20[r2]
- **Chromatin** (`scATAC`): motif:TCF7[r1], motif:LEF1[r1]

## Distinguishing

- vs [[nk_cell]]: `+CD3D/+CD3E/+TRAC` (protein `+CD3`) separates T cells from `CD3- NCAM1+` NK cells (note NKT/CD8 Temra overlap on cytotoxic genes `NKG7/GNLY`)[r1,r2].
- vs [[b_cell]]: lacks `MS4A1`, `CD79A`, `CD19`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000084`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: t_cell`.
