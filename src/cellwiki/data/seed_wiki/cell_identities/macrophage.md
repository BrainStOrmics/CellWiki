---
id: macrophage
type: cell_identity
granularity: cell_type
title: Macrophage
aliases: [Tissue macrophage, TAM, Histiocyte, CD68+ macrophage]
cl_id: CL:0000235
parent: myeloid_cell
confused_with: [monocyte, dendritic_cell, microglia]
core_signature:
  rna:
    pos: [CD68, C1QA, C1QB, C1QC, APOE, MRC1]
    neg: [CD3E, MS4A1]
  protein:
    pos: [CD68, CD163, CD206]
    neg: [CD3]
  chromatin:
    motifs: [SPI1, MAFB]
---

# Macrophage

> Tissue-resident or monocyte-derived phagocytic myeloid cell with broad plasticity across homeostatic, inflammatory, angiogenic, and tumor-associated states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CD68[r1], +C1QA[r1], +C1QB[r1], +C1QC[r1], +APOE[r1], +MRC1[r1], +CD163[r1], +CSF1R[r1], -CD3E[r1], -MS4A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD68[r2], +CD163[r2], +CD206[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:SPI1[r1], motif:MAFB[r1]

## Distinguishing

- vs [[monocyte]]: higher `C1QA/B/C`, `APOE`, `CD68`, `MRC1(CD206)`, `CD163`, and lower `S100A8/A9/FCN1/VCAN`[r1,r2].
- vs [[dendritic_cell]]: lacks canonical cDC1 (`CLEC9A/XCR1`), cDC2 (`CD1C/FCER1A`), and mregDC (`LAMP3/CCR7`) programs[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: macrophage`.
