---
id: endothelial_cell
type: cell_identity
granularity: lineage
title: Endothelial Cell
aliases: [Vascular endothelial cell, Blood endothelial cell, Lymphatic endothelial cell, EC]
cl_id: CL:0000115
parent: null
confused_with: [pericyte, fibroblast, epithelial_cell]
core_signature:
  rna:
    pos: [PECAM1, CDH5, VWF, CLDN5, KDR, PLVAP]
    neg: [PTPRC, EPCAM, PDGFRB]
  protein:
    pos: [CD31, CD144]
    neg: [CD45, CD326]
  chromatin:
    motifs: [ERG, SOX17]
---

# Endothelial Cell

> Mesoderm-derived cells lining blood (arterial, capillary, venous, tip) and lymphatic (`PROX1+ LYVE1+ PDPN+`) vasculature.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +PECAM1[r1], +CDH5[r1], +VWF[r1], +CLDN5[r1], +KDR[r1], +PLVAP[r1], -PTPRC[r1], -EPCAM[r1], -PDGFRB[r1]
- **Protein** (`CITE-seq/mIHC`): +CD31[r2], +CD144[r2], -CD45[r2], -CD326[r2]
- **Chromatin** (`scATAC`): motif:ERG[r1], motif:SOX17[r1]

## Distinguishing

- vs [[pericyte]] / [[smooth_muscle_cell]]: `+PECAM1(CD31)/+CDH5/+CLDN5/+VWF` and negative for mural `RGS5/PDGFRB/MYH11`[r1,r2].
- Lymphatic vs blood EC: lymphatic endothelial cells specifically express `+PROX1/+LYVE1/+PDPN`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000115`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: endothelial_cell`.
