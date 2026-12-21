---
id: cdc2_isg15_interferon
type: cell_identity
granularity: cell_state
title: Interferon-Inducible ISG15+ cDC2 (C05_cDC2_ISG15, CXCL10+/TNFSF10+/CASP1+)
aliases: [C05_cDC2_ISG15, ISG15+ cDC2, IFN-inducible cDC2, ISG cDC2]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_il1b_proinflammatory, macro_isg15_interferon, cdc2_cxcr4_steady_state, monocyte]
core_signature:
  rna:
    pos: [CD1C, CD1E, FCER1A, ISG15, IFI6, IFIT1, IFITM1, CXCL10, TNFSF10, CASP1, CASP4]
    neg: [CLEC9A, LILRA4, CD3E]
  chromatin:
    motifs: [IRF9, IRF7, STAT1, TBL1XR1]
---

# Interferon-Inducible ISG15+ cDC2 (C05_cDC2_ISG15)

> Type I/II interferon-driven cDC2 state (`ISG15^hi IFI6 IFIT1 IFITM1`) that adds `CXCL10`, `TNFSF10` and `CASP1/CASP4` — an M1-biased, apoptosis/pyroptosis-primed conventional DC2 found in tumors.

## Contexts

### Homo sapiens · Pan-cancer tumor (treatment-naive, 15 cancer types)
- **RNA** (`10x 5' V3 scRNA`): +CD1C[r1], +CD1E[r1], +FCER1A[r1], hi:ISG15[r1], +IFI6[r1], +IFIT1[r1], +IFITM1[r1], +CXCL10[r1], +TNFSF10[r1], +CASP1[r1], +CASP4[r1], -CLEC9A[r1], -LILRA4[r1], -CD3E[r1]
- **Regulons** (`SCENIC`): motif:IRF9[r1], motif:IRF7[r1], motif:STAT1[r1], motif:TBL1XR1[r1]
- **Tissue enrichment** (`Ro/e`): **tumor** (present in tumor tissue; not a blood-restricted state)[r1]
- **Programme**: shares the interferon-inducible program with ISG15+ tumor-associated macrophages ([[macro_isg15_interferon]]); the M1 bias is described as **synergistically induced by type I + type II IFN**[r1]
- **Functional reading**: `CXCL10` (CXCR3 ligand, T/NK recruitment), `TNFSF10` (TRAIL) and `CASP1/CASP4` (inflammasome/pyroptosis) — all inferred from transcript, no perturbation[r1]

## Distinguishing

- **vs [[cdc2_il1b_proinflammatory]] (C03)**: IL1B+ cDC2 is driven by PRDM1/BCL6/NFAT5/EGR2/EGR4 and `+IL1B/+TNF/+CCL3/+CCL4`; this state is IRF7/IRF9/STAT1-driven with `+ISG15/+IFI6/+IFIT1`[r1].
- **vs [[cdc2_cxcl9_lamp3_precursor]] (C06)**: both can express CXCR3 ligands and STAT1, but C06 is `+CXCL9/+IDO1` and sits on the [[lamp3_dendritic_cell]] trajectory; C05 is ISG15/IFI6/IFIT1-high and lacks the `IDO1`-up migratory-regulatory step[r1].
- **vs [[cdc2_cxcr4_steady_state]] (C01)** and **[[cdc2_fcn1_blood]] (C04)**: no ISG module, and C04 is `hi:FCN1` blood-enriched (Ro/e 4.58)[r1].
- **vs [[macro_isg15_interferon]]**: shared ISG program is a **convergence**, not identity — macrophages are `+CD68/+C1QA` and lack `+CD1C/+CD1E/+FCER1A`[r1].
- **vs [[cdc2_cd1a_langerin_like]] (C02)**: C02 is `+CD1A/+CD207`, SPI1/RUNX3/RFX5-driven and non-blood/non-inflammatory[r1].

## Annotation Pitfalls

- **ISG program is not lineage**: IFN-stimulated genes are induced in nearly any myeloid cell (and in ambient-contaminated droplets); gate on `+CD1C/+CD1E/+FCER1A` before assigning the state, and consider whether neighbouring [[macro_isg15_interferon]] or T/NK `CXCL10` signal is bleeding in ([[ambient_rna_contamination]])[r1].
- **`CASP1/CASP4` do not equal pyroptosis**: inflammasome transcripts mark priming, not activation; no functional assay in the atlas[r1].
- **IFN source unresolved**: the atlas reports the IFN programme, not whether it is driven by type I vs type II IFN in vivo (the synergy statement comes from the macrophage-side literature discussed by the authors)[r1].
- **Regulons ≠ phospho-STAT1**: IRF7/IRF9/STAT1/TBL1XR1 are SCENIC activity inferences from RNA (see [[scrna_10x_3p]])[r1].
- **Cross-cancer proportions vary** (Kruskal–Wallis across 15 cancers); do not report a cancer-specific frequency for this state[r1].

## References

- [r1] Cheng, S., et al. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43

## Notes

- cDC2 subset C05 of six in [[pan_cancer_myeloid_atlas_cheng2021]]; `parent: [[dendritic_cell]]`, `cl_id` `CL:0000990`.
- IFN-axis partner page: [[macro_isg15_interferon]] — treat the two as the DC and macrophage arms of one induced program.