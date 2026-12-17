---
id: cd8_t_cell
type: cell_identity
granularity: cell_type
title: CD8+ Alpha-Beta T Cell
aliases: [CD8 T cell, Cytotoxic T cell, CD8+ T lymphocyte, CTL]
cl_id: CL:0000625
parent: t_cell
confused_with: [cd4_t_cell, nk_cell]
core_signature:
  rna:
    pos: [CD8A, CD8B, CD3E, CD3D]
    neg: [CD4, MS4A1]
  protein:
    pos: [CD8A, CD3]
    neg: [CD4]
  chromatin:
    motifs: [EOMES, TBX21]
---

# CD8+ Alpha-Beta T Cell

> MHC class I-restricted cytotoxic T cell lineage spanning naive, memory, tissue-resident, effector/Temra, and exhausted states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CD8A[r1], +CD8B[r1], +CD3E[r1], +CD3D[r1], -CD4[r1], -MS4A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD8A[r2], +CD3[r2], -CD4[r2]
- **Chromatin** (`scATAC`): motif:EOMES[r1], motif:TBX21[r1]

## Distinguishing

- vs [[cd4_t_cell]]: `+CD8A/+CD8B` and `-CD4`[r1,r2].
- vs [[nk_cell]]: retains `+CD3D/+CD3E/+TRAC` and `+CD8B` (note some NK cells express `CD8A` homodimers without `CD3E`/`CD8B`)[r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000625`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: cd8_t_cell`.
