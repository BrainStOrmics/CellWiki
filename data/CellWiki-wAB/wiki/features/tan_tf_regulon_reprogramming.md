---
id: tan_tf_regulon_reprogramming
type: feature
feature_kind: program
title: TAN Transcription-Factor Regulon Reprogramming (SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4)
aliases: [TAN TF regulon hand-off, SPI1-NFE2L2-CREM-MAFG-BHLHE40-HES4 axis, neutrophil regulon reprogramming]
modalities: [rna, chromatin]
key_cells: [neutrophil_pbn_s100a12_isg15_txnip, neutrophil_aln_ell2_ptgs2, neutrophil_tan_ifit1_pdl1, neutrophil_tan_spp1, neutrophil_tan_ccl4_chemokine]
---

# TAN Transcription-Factor Regulon Reprogramming (SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4)

> The regulatory hand-off that accompanies the neutrophil [[neutrophil_pbn_aln_tan_trajectory|PBN → ALN → TAN]] gradient: **SPI1** dominates circulating neutrophils, **NFE2L2 and CREM** are active in adjacent-liver and tumour neutrophils, and **MAFG, BHLHE40 and HES4** are additionally activated only in tumour-associated neutrophils.

## Composition / Mapping

- **Step 1 — PBN (root)**: **SPI1** regulon activity is highest in [[neutrophil_pbn_s100a12_isg15_txnip|Neu_02_S100A12 / Neu_03_ISG15 / Neu_04_TXNIP]]; the lineage-defining myeloid TF program is intact and the cells carry secretory-vesicle / anti-pathogen signatures[r1]
- **Step 2 — ALN + TAN (shared)**: **NFE2L2** (oxidative/xenobiotic stress response) and **CREM** (cAMP/CREB-family, anti-inflammatory) are already active in the adjacent-liver states [[neutrophil_aln_ell2_ptgs2|Neu_05_ELL2 / Neu_06_PTGS2]] and remain active in TANs — i.e. this step is a **liver-entry** program, not a tumour program[r1]
- **Step 3 — TAN-restricted**: **MAFG** (stress-response bZIP), **BHLHE40** (hypoxia/activation bHLH) and **HES4** (Notch effector) are **further activated only in TANs**, including [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]], [[neutrophil_tan_spp1|Neu_10_SPP1]] and [[neutrophil_tan_ccl4_chemokine|Neu_11_CCL4]] — the proposed tumour-reprogramming module[r1]
- **Regulon definition**: TF activity inferred from the co-expression of TF + inferred targets (regulon score) in scRNA-seq, not from TF mRNA level alone[r1]

## Cross-modal Behavior

- **Chromatin confirmation**: matched **ATAC-seq on FACS-sorted patient PBN / ALN / TAN neutrophils** shows the corresponding motifs differentially accessible in the same compartment order — i.e. the regulon hand-off is accessibility-supported, not a projection artifact[r1]
- **Consequence programs (protein-validated)**: `CD274` accessibility + PD-L1 protein in Neu_09_IFIT1; `CCL4` accessibility + secreted CCL4 by ELISA in Neu_11_CCL4; time-dependent PD-L1 induction in in vitro-differentiated TANs[r1]
- **Cross-species**: the same ordered TRAJECTORY is seen in 17,780 mouse neutrophils (12 clusters, 2 `Trp53`-cKO models), with human Neu_09/10/11 ↔ mouse mNeu_10/11/12[r1]
- **In vitro**: co-culture of blood neutrophils with HCC lines (HepG2 / HCCLM3 / MHCC97H) drives the TAN program forward — the TF hand-off is inducible by tumour cells alone[r1]

## Specificity & Pitfalls

- **NFE2L2/CREM is not a TAN marker**: it is shared with adjacent-liver neutrophils, so high NFE2L2/CREM activity cannot be used to call a tumour neutrophil. Only MAFG/BHLHE40/HES4 separates TAN from ALN[r1]
- **Regulons are inferential**: TF activity is computed from target-gene co-expression; for low-transcript neutrophils the underlying gene counts are sparse and pipeline-dependent (see [[low_transcript_immune_cell_clustering_parameters]])[r1]
- **ATAC was performed on sorted bulk neutrophils**, not single cells — motif accessibility supports the compartment trend but cannot assign regulon activity to individual states[r1]
- **No genetic perturbation**: no knockdown/knockout of MAFG/BHLHE40/HES4 was done; the "tumour reprogramming" claim rests on concordant accessibility plus in vitro induction[r1]
- **Ordering is not fate-mapping**: SPI1-hi → MAFG-hi is a correlative gradient; no barcoding/temporal labelling was performed[r1]
- **n is small for the ALN/PBN axis**: matched blood/adjacent-liver samples come from 14 patients; per-compartment regulon comparisons inherit that sample size[r1]

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Why this page exists separately**: the TF cascade is the only mechanistic layer of the neutrophil map that was checked on a second modality (ATAC), so it should be cited as such rather than as part of the trajectory feature.
- **Related**: [[neutrophil_pbn_aln_tan_trajectory]], [[tan_triad_ifit1_spp1_ccl4_prognostic]], [[time_subtype_cellular_modules_cm1_cm5]], [[liver_cancer_time_timelaser_xue2022]].