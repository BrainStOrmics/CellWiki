---
id: smooth_muscle_cell
type: cell_identity
granularity: cell_type
title: Smooth Muscle Cell (SMC)
aliases: [Vascular smooth muscle cell, VSMC, Visceral SMC, Myofibroblast-like SMC]
cl_id: CL:0000192
parent: null
confused_with: [pericyte, fibroblast]
core_signature:
  rna:
    pos: [MYH11, ACTA2, TAGLN, CNN1, MYL9, TPM2]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ALPHA-SMA]
    neg: [CD31, CD45]
  chromatin:
    motifs: [SRF, MYOCD]
---

# Smooth Muscle Cell (SMC)

> Contractile mural and visceral muscle cell wrapping arteries/arterioles and hollow organs, defined by mature contractile apparatus (`MYH11`, `CNN1`, `ACTA2`, `TAGLN`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +MYH11[r1], +ACTA2[r1], +TAGLN[r1], +CNN1[r1], +MYL9[r1], +TPM2[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **Protein** (`CITE-seq/mIHC`): +ALPHA-SMA[r2], -CD31[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:SRF[r1], motif:MYOCD[r1]

## Distinguishing

- vs [[pericyte]]: strong `+MYH11/+CNN1/+TAGLN` contractile program and lower `RGS5/ABCC9`[r1,r2].
- vs myofibroblastic [[fibroblast]] (myCAF): retains `+MYH11/+CNN1` and lacks high `FAP/COL1A1/PDGFRA/LUM` ECM matrix profile[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000192`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: smooth_muscle_cell`.
