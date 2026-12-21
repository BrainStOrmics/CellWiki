---
id: cdc2_fcn1_blood
type: cell_identity
granularity: cell_state
title: Blood-Enriched Pro-Inflammatory FCN1+ cDC2 (C04_cDC2_FCN1)
aliases: [C04_cDC2_FCN1, FCN1+ cDC2, Blood-enriched cDC2, FCN1-hi cDC2]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_il1b_proinflammatory, monocyte, cdc2_cxcr4_steady_state, neutrophil]
core_signature:
  rna:
    pos: [CD1C, CD1E, FCER1A, FCN1, CD163, CD14]
    neg: [CLEC9A, LILRA4, CD3E, CD5, IL1B]
  chromatin:
    motifs: [FOXO1, SP1, CEBPA, KLF13, ZBTB7A]
---

# Blood-Enriched Pro-Inflammatory FCN1+ cDC2 (C04_cDC2_FCN1)

> Circulating-flavoured cDC2 state with `FCN1^hi` and `CD163^hi/CD14^hi`; the single most **blood-enriched** cDC2 subset of the pan-cancer myeloid atlas and the prime candidate for peripheral recruitment into tumors.

## Contexts

### Homo sapiens · Pan-cancer tumor (treatment-naive, 15 cancer types)
- **RNA** (`10x 5' V3 scRNA`): +CD1C[r1], +CD1E[r1], +FCER1A[r1], hi:FCN1[r1], +CD163[r1], +CD14[r1], lo:CD5[r1], -CLEC9A[r1], -LILRA4[r1], -CD3E[r1]
- **Regulons** (`SCENIC`): motif:FOXO1[r1], motif:SP1[r1], motif:CEBPA[r1], motif:KLF13[r1], motif:ZBTB7A[r1]
- **Tissue enrichment** (`Ro/e`): **strongly blood-enriched — Ro/e 4.58** vs tumor tissue[r1]
- **Interpretation**: candidate **peripherally recruited** cDC2 state — i.e. the blood pool from which tumor cDC2 states such as [[cdc2_il1b_proinflammatory]] would be drawn; the recruitment claim is compositional (`Ro/e`), not lineage-traced[r1]
- **Cross-cancer composition**: proportions differ significantly across the 15 cancer types (Kruskal–Wallis); the blood-enriched phenotype is shared across cancers[r1]

## Distinguishing

- **vs [[cdc2_il1b_proinflammatory]] (C03)**: both are `CD163^hi/CD14^hi/CD5^lo`; the IL1B+ state is **tumor-enriched** and carries `+IL1B/+TNF/+CCL3/+CCL4` with PRDM1/BCL6/NFAT5/EGR2/EGR4 regulons, whereas this state is **blood-enriched (Ro/e 4.58)** with `hi:FCN1` and FOXO1/SP1/CEBPA/KLF13/ZBTB7A[r1].
- **vs [[cdc2_cxcr4_steady_state]] (C01)**: the steady-state subset is `HLA-DQB1^hi`, evenly distributed, KLF3/ZNF467/HES4 regulons, `FCN1`-low[r1].
- **vs [[cdc2_isg15_interferon]] (C05)** and **[[cdc2_cd1a_langerin_like]] (C02)**: no IFN program (`ISG15/IFI6/IFIT1/CXCL10`) and no `CD1A/CD207`[r1].
- **vs [[cdc2_cxcl9_lamp3_precursor]] (C06)**: CXCL9+ cDC2 is `Ro/e` 0 in blood and 1.27 in tumor — the **opposite** blood/tumor polarity[r1].
- **vs [[monocyte]]**: classical/non-classical monocytes share `CD14/CD163/FCN1`; require `+CD1C/+CD1E/+FCER1A` and absence of the monocyte `LYZ/S100A8/S100A12`-dominant program, plus doublet screening ([[doublet_heterotypic_artifacts]])[r1].

## Annotation Pitfalls

- **`FCN1` is a monocyte gene**: FCN1-high cDC2 sits at the cDC2/monocyte boundary and is a classic doublet false-positive zone; the atlas removed `CD3E+CST3+` heterotypic doublets via Scrublet but did not resolve every cDC2-vs-monocyte border[r1].
- **Blood-vs-tumor sampling asymmetry**: `Ro/e 4.58` depends on blood being sampled in only part of the cohort; blood/tumor comparisons should be read as enrichment ratios, not absolute abundances[r1].
- **Regulons are activity calls, not expression** (FOXO1/SP1/CEBPA/KLF13/ZBTB7A come from SCENIC on the same RNA matrix)[r1].
- **"Recruited" is inference**: no TCR/clonal or barcoding evidence links this blood state to intratumoral cDC2; state it as a hypothesis[r1].

## References

- [r1] Cheng, S., et al. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43

## Notes

- cDC2 subset C04 of six in [[pan_cancer_myeloid_atlas_cheng2021]]; `parent: [[dendritic_cell]]`, `cl_id` `CL:0000990` shared with the other cDC2 subsets.
- Blood compartment of the atlas is the reference for all `Ro/e` comparisons; see [[pan_cancer_myeloid_atlas_cheng2021]] for the sampling frame (380 samples / 210 patients; 338 / 194 after QC).