---
id: tan_triad_ifit1_spp1_ccl4_prognostic
type: feature
feature_kind: program
title: TAN Triad (Neu_09_IFIT1 / Neu_10_SPP1 / Neu_11_CCL4) — TIME-ISM Neutrophil Signature Axis
aliases: [TAN triad, Neu_09/10/11, ISM neutrophil signature, IFIT1-SPP1-CCL4 TAN triad]
modalities: [rna, protein, spatial]
key_cells: [neutrophil_tan_ifit1_pdl1, neutrophil_tan_spp1, neutrophil_tan_ccl4_chemokine, spp1_macrophage]
---

# TAN Triad (Neu_09_IFIT1 / Neu_10_SPP1 / Neu_11_CCL4) — TIME-ISM Neutrophil Signature Axis

> The three tumour-enriched neutrophil states that **jointly define the TIME-ISM (CM2) myeloid-suppressive module** and act as the prognostic neutrophil axis in primary liver cancer. The triad averages **86.8% of all TANs** and a combinatorial-high triad proportion predicts **worse progression-free survival**.

## Composition / Mapping

- **Members** (human, 11-state neutrophil map): [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]] (PD-L1/CD274+), [[neutrophil_tan_spp1|Neu_10_SPP1]], [[neutrophil_tan_ccl4_chemokine|Neu_11_CCL4]][r1]
- **Abundance**: mean **86.8%** of TANs across patients — i.e. the triad, not any single state, is the tumour-neutrophil default[r1]
- **Enrichment metric**: all enrichment statements are **Ro/e** (observed/expected, > 1 = enriched); the triad members are Ro/e > 1 in tumour and < 1 in adjacent liver and blood[r1]
- **Module anchor**: these three cells carry the CM2 "immune suppression by myeloid cells" / "pro-tumour cytokines" signatures that define [[time_subtype_cellular_modules_cm1_cm5|TIME-ISM]], together with [[spp1_macrophage|Mph_03_SPP1]] and IL1B-high myeloid cells[r1]
- **Chemokine axis**: ISM is dominated by **CXCL1/3/8–CXCR2** ligand–receptor pairs, concordantly elevated in tumour cells and TIME cells ([[concordant_chemokine_feedback_time_ia_ism]])[r1]
- **Mouse counterparts**: human **Neu_09/10/11 ↔ mouse mNeu_10/11/12** by cross-species integration plus correlated signature expression; mouse TANs likewise show higher `Cd274`[r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA-seq`)**: triad states are only recoverable under the neutrophil-adapted clustering settings (100–6,000 genes, res 0.8 on 500 HVGs — see [[low_transcript_immune_cell_clustering_parameters]])[r1]
- **Chromatin (`scATAC-seq`, sorted patient neutrophils)**: `CD274` accessibility elevated in TANs; `CCL4` accessibility elevated vs non-TAN neutrophils; the triad's TF program (MAFG/BHLHE40/HES4) is accessibility-supported ([[tan_tf_regulon_reprogramming]])[r1]
- **Protein**: PD-L1 protein highest in Neu_09_IFIT1; secreted CCL4 protein confirmed by ELISA for Neu_11_CCL4; in vitro-differentiated TANs induce `CD274` in a time-dependent manner[r1]
- **Spatial (`mIHC`, `CODEX`)**: PD-L1+CD66B+ neutrophils sit in **physical proximity to PD-1+CD8+ T cells**; ICC shows higher neutrophil abundance than HCC, consistent with ICC's ISM bias[r1]
- **Functional assays**: PD-L1+ TANs suppress CD8+ T cells (↓IFNG, ↓CD25, ↓CD69, ↓CFSE proliferation, ↓GZMB, ↓PRF1) and suppression is **reversed by anti-PD-L1**; TANs increase autologous monocyte chemotaxis (CCL4–CCR5)[r1]

## Specificity & Pitfalls

- **The triad is a proportion, not a threshold**: prognosis is called on the **combinatorial** proportion of Neu_09/10/11 among TANs; high levels of any single member are not equivalent to a high triad score[r1]
- **Do not gate TANs on `IFIT1` alone**: blood [[neutrophil_pbn_s100a12_isg15_txnip|Neu_03_ISG15]] is also `IFIT1+` but PD-L1-low — the discriminatory marker is `CD274`/PD-L1 plus tumour enrichment (Ro/e)[r1]
- **`APOA2+` TANs are excluded from the triad on purpose**: [[neutrophil_tan_apoa2_lipid|Neu_07_APOA2]] is prognostic-**favourable** and is spared/expanded after [[anti_ly6g_neutrophil_depletion_mouse|anti-Ly6G]]; lumping it in with the other TANs reverses the prognostic signal[r1]
- **`SPP1` is shared with macrophages**: `SPP1+` cannot by itself define Neu_10_SPP1 — require `CSF3R`/`FCGR3B`/`CXCR2` lineage gating against [[spp1_macrophage]][r1]
- **PD-L1 on neutrophils is a checkpoint *source*, not T-cell exhaustion**: mIHC pairs PD-L1+CD66B+ cells with PD-1+CD8+ cells; do not annotate the adjacent CD8 as exhausted on that evidence alone[r1]
- **Prognosis tested in liver cohorts only** (cohort survival + 453-patient bulk re-analysis); no cross-tissue validation of the triad score[r1]
- **Human cohort is observational**: no blinding or randomization; the causal arm is the mouse depletion experiment[r1]
- **Anti-Ly6G is a proxy, not a selective triad depleter**: ~70% pan-neutrophil depletion removes most TANs but spares mNeu_09_Apoa2[r1]

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Therapeutic framing of the source paper**: CCL4+ and PD-L1+ (and SPP1+) TANs are proposed as immunotherapy targets, alone or combined with checkpoint blockade — rationale rests on the physical PD-L1+CD66B+ ↔ PD-1+CD8+ proximity plus anti-PD-L1 reversal in vitro.
- **Where the triad sits in the trajectory**: terminal end of [[neutrophil_pbn_aln_tan_trajectory]]; the shared TF program is [[tan_tf_regulon_reprogramming]].
- **Cohort context**: [[liver_cancer_time_timelaser_xue2022]]; module definitions in [[time_subtype_cellular_modules_cm1_cm5]].