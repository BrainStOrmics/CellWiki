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

### Mus musculus · Brain (normal, adult P60-70)
- **RNA** (`Drop-seq`, 9-region atlas): +Vtn[r4] (strongest pericyte marker, IC 13), +Kcnj8[r4], +Abcc9[r4], +Art3[r4], +Rgs5[r4], lo:Acta2[r4], -Pecam1[r4], -Cldn5[r4], -Pdgfra[r4]
- **RNA** (`Drop-seq`, mural partition): mural cells n = 4,713, 7 subclusters, 7 ICs; **IC 13** encodes the pericyte-vs-SMA distinction[r4]
- **Spatial** (`ISDbrain` / on-slide validation): pericyte subclusters localize to capillary beds; SMA cells track larger-caliber vessels[r4]

## Distinguishing

- vs [[fibroblast]]: `+RGS5/+MCAM(CD146)/+CSPG4/+NOTCH3/+PDGFRB` and low `DCN/LUM/PDGFRA`[r1,r2].
- vs [[smooth_muscle_cell]]: lower contractile `MYH11/CNN1/ACTA2` and higher `RGS5/ABCC9/KCNJ8`[r1].
- vs [[brain_mural_sma_acta2_cell]] (mouse brain): the `Rgs5` ↔ `Acta2` axis is a **continuous gradient, not a categorical split** — `Acta2` varies by vessel segment (venous vs arterial), so `Acta2+` alone cannot be read as non-pericyte. Use `+Vtn` (strongest pericyte marker), `+Kcnj8/+Abcc9/+Art3` versus `hi:Acta2` + `Aldh1a1` transitional state (cluster 1 co-expresses `Rgs5` + `Acta2`)[r4].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000669`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: pericyte`.
- **Mouse brain mural partition (Saunders 2018, [r4])**: mural cells were captured as a single class of n = 4,713 cells resolved into 7 subclusters over 7 ICs; the pericyte/SMA boundary is carried by IC 13 rather than by a hard cluster cut. `Vtn` is the strongest pericyte marker in this dataset; the capillary-pericyte arm is further marked by `Kcnj8/Abcc9/Art3`. Because `Rgs5` and `Acta2` vary reciprocally along a vessel-segment gradient, cross-dataset pericyte calls should anchor on `Vtn`+`Kcnj8`+`Abcc9` rather than on `Acta2` negativity.
- **Transitional arm**: mural subcluster 1 co-expresses `Rgs5` + `Acta2` and is marked by `Aldh1a1` — treat as a pericyte-to-SMA transitional state, not as a third lineage (see [[brain_mural_sma_acta2_cell]]).
