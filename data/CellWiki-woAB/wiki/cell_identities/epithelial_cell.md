---
id: epithelial_cell
type: cell_identity
granularity: lineage
title: Epithelial Cell
aliases: [Epithelium, Carcinoma cell (malignant epithelial), EpCAM+ cell]
cl_id: CL:0000066
parent: null
confused_with: [endothelial_cell, fibroblast, immune_cell]
core_signature:
  rna:
    pos: [EPCAM, KRT8, KRT18, KRT19, CDH1]
    neg: [PTPRC, PECAM1, COL1A1]
  protein:
    pos: [CD326, CK8, CK18, CK19]
    neg: [CD45, CD31]
  chromatin:
    motifs: [GRHL2, KLF5]
---

# Epithelial Cell

> Polarized barrier/secretory parenchymal lineage lining organs and ducts (`EPCAM+`, `CDH1+`, cytokeratins), and the cell of origin for carcinomas.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +EPCAM[r1], +KRT8[r1], +KRT18[r1], +KRT19[r1], +CDH1[r1], -PTPRC[r1], -PECAM1[r1], -COL1A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD326[r2], +CK8[r2], +CK18[r2], +CK19[r2], -CD45[r2], -CD31[r2]
- **Chromatin** (`scATAC`): motif:GRHL2[r1], motif:KLF5[r1]

## Distinguishing

- vs [[endothelial_cell]] / [[fibroblast]] / [[immune_cell]]: `+EPCAM/+CDH1/+KRT8/+KRT18/+KRT19` and negative for `PTPRC`, `PECAM1`, `COL1A1` (caution: EMT/basal malignant cells may downregulate `EPCAM`/`CDH1` while retaining keratins)[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000066`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: epithelial_cell`.
