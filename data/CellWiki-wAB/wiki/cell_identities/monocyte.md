---
id: monocyte
type: cell_identity
granularity: cell_type
title: Monocyte
aliases: [Classical monocyte, Non-classical monocyte, CD14+ monocyte, CD16+ monocyte]
cl_id: CL:0000576
parent: myeloid_cell
confused_with: [macrophage, dendritic_cell, neutrophil]
core_signature:
  rna:
    pos: [FCN1, S100A8, S100A9, VCAN, CD14, FCGR3A]
    neg: [C1QA, CD3E]
  protein:
    pos: [CD14, CD16]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, CEBPB]
---

# Monocyte

> Circulating and newly tissue-infiltrating mononuclear phagocyte spanning classical (`CD14+ S100A8/9+ VCAN+`) and non-classical (`FCGR3A+ MS4A7+ LST1+`) subsets.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +FCN1[r1], +S100A8[r1], +S100A9[r1], +VCAN[r1], +CD14[r1], +FCGR3A[r1], -C1QA[r1], -CD3E[r1]
- **Protein** (`CITE-seq/mIHC`): +CD14[r2], +CD16[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:SPI1[r1], motif:CEBPB[r1]

## Distinguishing

- vs [[macrophage]]: high `FCN1`, `VCAN`, `S100A8/A9` and low/absent mature tissue-macrophage `C1QA/B/C`, `MRC1`, `MARCO`[r1,r2].
- vs [[neutrophil]]: lacks `CSF3R`, `CXCR2`, `FCGR3B(CD16B)`, `CEACAM8(CD66B)`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000576`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: monocyte`.
