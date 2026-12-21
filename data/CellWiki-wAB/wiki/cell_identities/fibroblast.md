---
id: fibroblast
type: cell_identity
granularity: cell_type
title: Fibroblast
aliases: [Stromal fibroblast, CAF, Cancer-associated fibroblast, Mesenchymal cell]
cl_id: CL:0000057
parent: null
confused_with: [pericyte, smooth_muscle_cell, schwann_cell]
core_signature:
  rna:
    pos: [COL1A1, COL1A2, DCN, LUM, PDGFRA, FAP]
    neg: [EPCAM, PECAM1, PTPRC]
  protein:
    pos: [CD140A, CD90]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [PRRX1, TWIST1]
---

# Fibroblast

> Extracellular matrix-producing mesenchymal cell maintaining tissue architecture and polarizing in tumors/fibrosis into progenitor (`PI16/DPT`), inflammatory (`iCAF`), myofibroblastic (`myCAF`), and antigen-presenting states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +COL1A1[r1], +COL1A2[r1], +DCN[r1], +LUM[r1], +PDGFRA[r1], +FAP[r1], -EPCAM[r1], -PECAM1[r1], -PTPRC[r1]
- **Protein** (`CITE-seq/mIHC`): +CD140A[r2], +CD90[r2], -CD45[r2], -CD31[r2], -CD326[r2]
- **Chromatin** (`scATAC`): motif:PRRX1[r1], motif:TWIST1[r1]

## Distinguishing

- vs [[pericyte]] / [[smooth_muscle_cell]]: high `+DCN/+LUM/+PDGFRA/+COL1A1` and low/absent `RGS5/MYH11/MCAM(CD146)` (note `ACTA2` is shared by myCAF and mural cells)[r1,r2].
- vs [[schwann_cell]]: lacks glial/neural-crest markers `SOX10`, `S100B`, `MPZ`, `PLP1`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: fibroblast`.
