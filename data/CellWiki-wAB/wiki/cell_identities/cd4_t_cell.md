---
id: cd4_t_cell
type: cell_identity
granularity: cell_type
title: CD4+ Alpha-Beta T Cell
aliases: [CD4 T cell, Helper T cell, CD4+ T lymphocyte]
cl_id: CL:0000624
parent: t_cell
confused_with: [cd8_t_cell, cd4_treg]
core_signature:
  rna:
    pos: [CD4, CD3E, IL7R, CD40LG]
    neg: [CD8A, CD8B]
  protein:
    pos: [CD4, CD3]
    neg: [CD8A]
  chromatin:
    motifs: [GATA3, RORC]
---

# CD4+ Alpha-Beta T Cell

> MHC class II-restricted helper/regulatory T cell lineage comprising naive, Th1/Th2/Th17/Tfh, and [[cd4_treg]] states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CD4[r1], +CD3E[r1], +IL7R[r1], +CD40LG[r1], -CD8A[r1], -CD8B[r1]
- **Protein** (`CITE-seq/mIHC`): +CD4[r2], +CD3[r2], -CD8A[r2]
- **Chromatin** (`scATAC`): motif:GATA3[r1], motif:RORC[r1]

## Distinguishing

- vs [[cd8_t_cell]]: `+CD4/+CD40LG` and `-CD8A/-CD8B`; in [[scrna_10x_3p]] where `CD4` suffers high dropout, confirm via `-CD8A/-CD8B` plus `+IL7R/+CD40LG` or [[cite_seq]] `CD4` ADT[r1,r2].
- vs [[cd4_treg]]: conventional CD4 T cells are `FOXP3-` and `IL2RA(CD25)lo`/`IL7R(CD127)hi`[r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000624`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: cd4_t_cell`.
