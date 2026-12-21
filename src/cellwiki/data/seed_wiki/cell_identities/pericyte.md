---
id: pericyte
type: cell_identity
granularity: cell_type
title: Pericyte
aliases: [Mural cell, Microvascular pericyte, RGS5+ pericyte]
cl_id: CL:0000669
parent: null
confused_with: [smooth_muscle_cell, fibroblast, endothelial_cell]
core_signature:
  rna:
    pos: [RGS5, PDGFRB, MCAM, CSPG4, NOTCH3, ABCC9]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [CD140B, CD146]
    neg: [CD31, CD45]
  chromatin:
    motifs: [MEF2C]
---

# Pericyte

> Perivascular mural cell embedded in capillary basement membranes regulating microvascular stability, blood-tissue barrier integrity, and angiogenesis.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +RGS5[r1], +PDGFRB[r1], +MCAM[r1], +CSPG4[r1], +NOTCH3[r1], +ABCC9[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **Protein** (`CITE-seq/mIHC`): +CD140B[r2], +CD146[r2], -CD31[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:MEF2C[r1]

## Distinguishing

- vs [[fibroblast]]: `+RGS5/+MCAM(CD146)/+CSPG4/+NOTCH3/+PDGFRB` and low `DCN/LUM/PDGFRA`[r1,r2].
- vs [[smooth_muscle_cell]]: lower contractile `MYH11/CNN1/ACTA2` and higher `RGS5/ABCC9/KCNJ8`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000669`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: pericyte`.
