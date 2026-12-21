# Xue et al. 2022 (Nature) — Liver Tumour Immune Microenvironment Subtypes (TIMELASER) & Neutrophil Heterogeneity

## 1. Study Scope & Scale

Xue et al. (2022), *Nature* (IF 50.5, weight 48.5), DOI 10.1038/s41586-022-05400-x, introduces the **TIMELASER** framework for stratifying the liver cancer tumour immune microenvironment (TIME).

- **Human cohort**: unsorted, enrichment-free 10x 3′ scRNA-seq of 160 samples from 124 treatment-naive primary liver cancer (PLC) patients — 79 HCC, 25 intrahepatic cholangiocarcinoma (ICC), 7 combined HCC-CC (CHC), plus rare HH/ASC/SAR/SLC. **1,092,172 cells**; WES available for 84 patients; adjacent liver (AL ≥2 cm from tumour) and peripheral blood (PB) from 14 patients; ATAC-seq on FACS-sorted patient neutrophils; mIHC and CODEX validation.
- **Bulk reanalysis**: 453 patients (TCGA-LIHC, TCGA-CHOL, a CHC cohort) used to extend the 5 TIME-program signature scores to survival.
- **Mouse**: two spontaneous Trp53-cKO models (Alb-cre × Trp53 fl/fl) by hydrodynamic tail-vein injection — **pTMC** (Myc + Δ90Ctnnb1, HCC-dominant) and **pTMK** (Myc + Kras G12D, ICC-dominant); 29 samples / 8 mice / 205,437 cells; additional neutrophil scRNA-seq after anti-Ly6G depletion.
- **Total ~1.3 million cells**; **89 TIME clusters** spanning 14 major lineages (13 CD8T, 8 CD4T, 3 Treg, 4 γδT, 7 NK, 4 B, 5 mono, 9 Mph, 7 DC, 1 mast, 11 neutrophil, 10 EC, 7 mesenchymal). Tumour-cell clusters are patient-specific, whereas TIME clusters are recurrently shared across patients — the analytic basis for cross-patient subtype calling.

## 2. Five TIMELASER TIME Subtypes & Cellular Modules (CM1–CM5)

Subtype assignment = dominant **cellular module** per patient (after excluding low-frequency shared clusters, e.g. CD4T_01_CCR7, CD4T_09_FOXP3, CD8T_01_CCR7, CD8T_02_CX3CR1, CD8T_03_GZMK_S1PR1, γδT_01_GNLY_S1PR5, NK_01_FCGR3A_CX3CR1, MonoDC, Mo_01_CD14, Mo_02_CD16, Neu_01/02/03/04_TXNIP/S100A12/ISG15/MMP8, Fb_06_FABP3). Bulk cohorts classified via top-8 DEGs per cluster per module (z-score of 5 signatures).

| Subtype | Cellular Module | Key clusters | Program / Signatures | Prognosis & Cancer bias |
|---|---|---|---|---|
| **TIME-IA** (immune activation) | CM1 | DC_03_LAMP3 (mregDC), Mph_06_CXCL9, CD4T_07_CXCL13 (Th1-like), exhausted CD8 | IFNG, GZMB, PDCD1; "co-activation molecules" / "checkpoint molecules"; CXCL9/10/11–CXCR3 L–R pairs; cell-cycle gene module enriched in tumour cells | — |
| **TIME-ISM** (immune suppressive myeloid) | CM2 | Mph_03_SPP1, TAN subsets, IL1B-high myeloid | "immune suppression by myeloid cells", "pro-tumour cytokines"; CXCL1/3/8–CXCR2 L–R pairs | Worse PFS; enriched in ICC |
| **TIME-ISS** (immune suppressive stromal) | CM3 | EC_03_TFF3, Fb_01_FAP | COL1A1, MMP11, ITGA1; "matrix"/"CAF" signatures | Worse PFS |
| **TIME-IE** (immune exclusion) | CM4 | Most EC and mesenchymal clusters; Fb_02_CXCL12; CD8T_08_GZMK (stromal-confined, cytotoxic not exhausted by mIHC) | Few immune cells; CXCL12-mediated exclusion; α-SMA fibroblasts / VON+ EC | — |
| **TIME-IR** (immune residence) | CM5 | NK_05_CD160, Mph_01_MARCO (Kupffer), EC_01_CLEC4A (LSEC) | Liver-resident identity programs | Better PFS |

**Concordant chemokine feedback**: chemokine ligand expression is concordantly elevated in tumour cells and matched TIME cells in IA and ISM — a positive-feedback loop. Recurrent driver mutations (**TP53, CTNNB1, KRAS, IDH1**) associate with specific subtypes; 8 tumour gene modules align with TIME subtypes.

## 3. Neutrophil Heterogeneity (Human)

**34,307 human neutrophils → 11 subsets**, tissue-restricted along an ordered trajectory **PBN → ALN → TAN**.

- **PBN-enriched**: Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP — high **SPI1** regulon activity; secretory-vesicle / anti-pathogen signatures.
- **ALN-enriched**: Neu_05_ELL2, Neu_06_PTGS2.
- **TAN-enriched (tumour)**: Neu_01_MMP8, Neu_07_APOA2, Neu_08_CD74, **Neu_09_IFIT1, Neu_10_SPP1, Neu_11_CCL4**.
- **TIME-ISM TAN triad Neu_09/10/11 = 86.8% (mean) of TANs**; combinatorial high proportion predicts worse prognosis.
- **TF regulons**: SPI1-high in PBN; **NFE2L2 and CREM** active in ALN + TAN; **MAFG, BHLHE40, HES4** further activated in TANs (proposed tumour reprogramming), confirmed by matched ATAC-seq in PBN/ALN/TAN.

### Functional axes of TANs

- **CCL4+ TANs (Neu_11_CCL4)**: high CCL3/CCL4; elevated CCL4 chromatin accessibility + secreted CCL4 protein (ELISA) vs non-TANs; CCL4–CCR5 predicted macrophage recruitment; autologous monocyte chemotaxis increased with TANs added.
- **PD-L1 (CD274)+ TANs — highest in Neu_09_IFIT1**: CD274 accessibility + PD-L1 protein higher in TANs; in vitro-differentiated TANs show time-dependent CD274 induction. Suppress CD8+ T cells (↓IFNγ, ↓CD25, ↓CD69, ↓CFSE proliferation, ↓GZMB, ↓PRF1), reversed by anti-PD-L1. mIHC: PD-L1+CD66b+ neutrophils sit in physical proximity to PD-1+CD8+ T cells. Neu_09_IFIT1 predicted to interact with IFNG+ lymphocytes (CD8T_13_PDCD1_IFNG, NK_03_FCGR3A_IFNG) via IFNγ–IFNGR — likely the driver of PD-L1.
- **Neu_07_APOA2**: favourable prognosis; unique lipid-metabolism signature resembling hepatic lipid-associated macrophages → proposed "lipid-associated neutrophils"; retained/expanded after anti-Ly6G.
- **In vitro TAN induction**: human PBNs co-cultured with HepG2 / HCCLM3 / MHCC97H (vs HEK293T) upregulate pro-angiogenesis + chemokine programs and most TAN subsets (highest Neu_11_CCL4) while downregulating PBN/ALN subsets.
- **ICC > HCC neutrophil abundance** by mIHC — consistent with ISM enrichment in ICC.
- **Neu_03_ISG15 (PBN) vs Neu_09_IFIT1 (TAN)**: both IFIT1+, but differ in PD-L1 — a critical distinction for interferon-stimulated vs tumour-reprogrammed neutrophil states.

## 4. Mouse Conservation & In Vivo TAN Targeting

- **17,780 mouse neutrophils → 12 clusters**; tissue-specific clusters with an ordered trajectory; cross-species integration + correlated signature-gene expression shows broad conservation. Human **Neu_09/10/11 ↔ mouse mNeu_10/11/12**; higher Cd274 in mouse TANs mirrors human.
- **Anti-Ly6G**: most TANs depleted, but **mNeu_09_Apoa2 expanded** — the counterpart of human Neu_07_APOA2 (lipid-associated TANs).
- **Therapeutic effect (anti-Ly6G, mouse)**: reduced liver cancer nodules and liver weight/body weight ratio (n=15); ~70% neutrophil depletion by intracellular Ly6G; fewer Ly6G+ neutrophils, fewer Ki-67+ malignant cells, **46.6% fewer CD68+ macrophages**; TAN PD-L1 lowered; CD8+ numbers unchanged but exhaustion relieved (↓PD-1, ↓TIM3). In pTMC-Luc, dosing from day 36 (tumour onset day 7) reduced bioluminescence and tumour burden.
- **Conclusion**: TANs are collectively pro-tumour; CCL4+ / PD-L1+ (and SPP1+) TANs are proposed immunotherapy targets, alone or combined with checkpoint blockade; anti-Ly6G is a proximate proxy for selective Neu_09/10/11 elimination.

## 5. Technical Caveats & Methodological Notes

- **Neutrophil scRNA-seq protocol**: 10x 3′ v3.1, CellRanger v3.1 (GRCh38 / GRCm39); neutrophils have very low transcript counts → lowered gene-detection thresholds (**100–6,000 genes** for neutrophils vs 500–6,000 general) and clustering at resolution 0.8 on 500 HVGs, validated against published PB neutrophil G5a–c subsets. No antibody enrichment (avoids neutrophil loss/bias); dissociation <1 h, cells on ice.
- **Technical-gene exclusion**: 1,514 mitochondria/HSP/ribosome/dissociation genes excluded from sub-clustering.
- **Malignancy calling**: inferCNV against adjacent-normal reference; liver-specific scores — **hepatic 21-gene score** (ADH1A, ADH4, AFM, AHSG, AMBP, C4BPB, C6, CYP2E1, CYP4F2, F9, FGA, FGB, FGG, GC, HPX, PROC, SAA4, SERPINA6, SERPINC1, SERPIND1, SLC2A2) and **biliary score** (KRT14/17/6A/5/19/8/16/6B/15/6C, KRTCAP3, SFN, EPCAM).
- **Enrichment metric**: Ro/e (observed/expected, >1 = enriched); prognosis by PFS log-rank. Human cohort observational — no blinding or randomization.

## 6. Key Novel Biology

1. Five reproducible **TIME subtypes** (IA / ISM / ISS / IE / IR) defined by multicellular modules rather than single-cell states — a patient-level, cross-cancer-type taxonomy.
2. The **TIME-ISM ↔ ICC** link (myeloid-suppressive program dominant in biliary cancers) and **TIME-IR ↔ hepatocyte-resident programs** (Kupffer/LSEC/NK_CD160) with favourable outcome.
3. **Neutrophil state map** with ordered PBN→ALN→TAN trajectory, TAN triad (IFIT1/SPP1/CCL4) as ISM-defining cells, and the **APOA2 lipid-associated neutro-phil** as a distinct favourable-prognosis state spared by anti-Ly6G.
4. **PD-L1+ TANs as an IFNγ-driven checkpoint source** co-localising with PD-1+ CD8+ T cells — mechanistic rationale for TAN-directed combination immunotherapy.

```json entity-manifest
[
  {"type": "context", "id": "liver_cancer_time_timelaser_xue2022", "action": "create", "title": "Liver Cancer TIMELASER Cohort (Xue 2022; 124 PLC patients, 160 samples, ~1.3M cells, human + mouse TAN models)", "cl_id": null, "parent": null, "notes": "Primary liver cancer scRNA-seq atlas (79 HCC, 25 ICC, 7 CHC; pTMC/pTMK mouse Trp53-cKO models; anti-Ly6G in vivo); source of the 89-cluster TIME taxonomy and the five TIMELASER subtypes."},

  {"type": "feature", "id": "time_subtype_cellular_modules_cm1_cm5", "action": "create", "title": "TIMELASER TIME Subtypes: Cellular Modules CM1–CM5 (IA, ISM, ISS, IE, IR)", "cl_id": null, "parent": null, "notes": "Five patient-level TIME subtypes assigned by dominant cellular module (CM1 immune activation, CM2 immune suppressive myeloid, CM3 immune suppressive stromal, CM4 immune exclusion, CM5 immune residence); bulk classification via top-8 DEGs per cluster per module z-score of 5 signatures."},

  {"type": "feature", "id": "tan_triad_ifit1_spp1_ccl4_prognostic", "action": "create", "title": "TAN Triad (Neu_09_IFIT1 / Neu_10_SPP1 / Neu_11_CCL4) — TIME-ISM Neutrophil Signature Axis", "cl_id": null, "parent": null, "notes": "Triad makes up mean 86.8% of TANs; combinatorial high proportion predicts worse PFS; human counterparts of mouse mNeu_10/11/12; enrichment metric Ro/e."},

  {"type": "feature", "id": "neutrophil_pbn_aln_tan_trajectory", "action": "create", "title": "Neutrophil Trajectory: Peripheral Blood (PBN) → Adjacent Liver (ALN) → Tumour-Associated (TAN)", "cl_id": null, "parent": null, "notes": "Ordered tissue-restricted trajectory across 11 human subsets: PBN S100A12/ISG15/TXNIP (SPI1-high) → ALN ELL2/PTGS2 (NFE2L2/CREM) → TAN MMP8/APOA2/CD74/IFIT1/SPP1/CCL4 (MAFG/BHLHE40/HES4)."},

  {"type": "cell_identity", "id": "neutrophil_tan_ifit1_pdl1", "action": "create", "title": "IFIT1+ PD-L1 (CD274+) TAN (Neu_09_IFIT1)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "Tumour-enriched neutrophil with CD274 chromatin accessibility and highest PD-L1 protein; suppresses CD8+ T cells (↓IFNG, ↓CD25, ↓CD69, ↓CFSE, ↓GZMB, ↓PRF1) reversible by anti-PD-L1; predicted IFNγ–IFNGR interaction with IFNG+ CD8/NK; distinct from PBN Neu_03_ISG15 despite shared IFIT1."},

  {"type": "cell_identity", "id": "neutrophil_tan_ccl4_chemokine", "action": "create", "title": "CCL4+ (CCL3+) Chemokine TAN (Neu_11_CCL4)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "Highest induction after in vitro TAN co-culture with HCC lines; elevated CCL4 chromatin accessibility and secreted CCL4 protein (ELISA); CCL4–CCR5 predicted macrophage recruitment with increased autologous monocyte chemotaxis."},

  {"type": "cell_identity", "id": "neutrophil_tan_apoa2_lipid", "action": "create", "title": "APOA2+ Lipid-Associated TAN (Neu_07_APOA2)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "Favourable prognosis; hepatic lipid-metabolism signature akin to lipid-associated macrophages; retained/expanded after anti-Ly6G (mouse counterpart mNeu_09_Apoa2)."},

  {"type": "cell_identity", "id": "neutrophil_tan_spp1", "action": "create", "title": "SPP1+ TAN (Neu_10_SPP1)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "Component of the TIME-ISM TAN triad; pro-tumour, immune-suppressive myeloid partner of Mph_03_SPP1."},

  {"type": "cell_identity", "id": "neutrophil_pbn_s100a12_isg15_txnip", "action": "create", "title": "Peripheral-Blood Neutrophil States (Neu_02_S100A12, Neu_03_ISG15, Neu_04_TXNIP) — SPI1-High", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "PBN-enriched; highest SPI1 regulon activity; secretory-vesicle and anti-pathogen signatures; Neu_03_ISG15 is IFIT1+ but PD-L1-low, contrasting with TAN Neu_09_IFIT1."},

  {"type": "cell_identity", "id": "neutrophil_aln_ell2_ptgs2", "action": "create", "title": "Adjacent-Liver Neutrophil States (Neu_05_ELL2, Neu_06_PTGS2)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "ALN-enriched intermediate compartment along the PBN→ALN→TAN trajectory; NFE2L2 and CREM regulons active."},

  {"type": "feature", "id": "tan_tf_regulon_reprogramming", "action": "create", "title": "TAN Transcription-Factor Regulon Reprogramming (SPI1 → NFE2L2/CREM → MAFG/BHLHE40/HES4)", "cl_id": null, "parent": null, "notes": "SPI1-high in PBN; NFE2L2 and CREM active in ALN + TAN; MAFG, BHLHE40 and HES4 further activated in TANs; confirmed by matched ATAC-seq accessibility on sorted PBN/ALN/TAN neutrophils."},

  {"type": "feature", "id": "time_intrinsic_immune_excluded_cd8_gzmk_stroma", "action": "create", "title": "TIME-IE Immune-Excluded Stromal GZMK+ CD8 (CD8T_08_GZMK; mIHC-confirmed Stroma-Confined)", "cl_id": null, "parent": null, "notes": "CM4 immune-exclusion module: most EC and mesenchymal clusters plus CD8T_08_GZMK, which mIHC shows confined to stroma and cytotoxic (not exhausted); CXCL12+ Fb_02_CXCL12 and α-SMA fibroblasts / VON+ EC."},

  {"type": "feature", "id": "concordant_chemokine_feedback_time_ia_ism", "action": "create", "title": "Tumour–TIME Concordant Chemokine Feedback (CXCL9/10/11–CXCR3 in IA; CXCL1/3/8–CXCR2 in ISM)", "cl_id": null, "parent": null, "notes": "Positive-feedback loop: chemokine ligand expression is concordantly elevated in tumour cells and matching TIME cells; recurrent driver mutations (TP53, CTNNB1, KRAS, IDH1) associate with subtypes; 8 tumour gene modules linked to subtypes."},

  {"type": "assay", "id": "anti_ly6g_neutrophil_depletion_mouse", "action": "create", "title": "In Vivo Neutrophil Depletion via Anti-Ly6G (Mouse TAN Targeting; ~70% Depletion, pTMC/pTMK Models)", "cl_id": null, "parent": null, "notes": "Reduced liver cancer nodules and liver/body weight ratio (n=15); fewer Ki-67+ malignant cells; 46.6% fewer CD68+ macrophages; relieved CD8 exhaustion (↓PD-1, ↓TIM3) unchanged numbers; reduced bioluminescence in pTMC-Luc dosed day 36; mNeu_09_Apoa2 spared (proxy for selective Neu_09/10/11 targeting)."},

  {"type": "feature", "id": "low_transcript_immune_cell_clustering_parameters", "action": "create", "title": "Low-Transcript-Count Immune Cell Clustering Parameters (100–6,000 Genes; Res 0.8 on 500 HVGs; 1,514 Technical Genes Excluded)", "cl_id": null, "parent": null, "notes": "Neutrophil-adapted pipeline: lowered gene-detection thresholds, resolution 0.8, 500 HVGs validated against published PB neutrophil G5a–c subsets; 1,514 mitochondria/HSP/ribosome/dissociation genes excluded from sub-clustering; dissociation <1 h on ice; no antibody enrichment."},

  {"type": "feature", "id": "liver_biliary_malignancy_cnv_gene_scores", "action": "create", "title": "Hepatic (21-Gene) vs Biliary Malignancy Score Panel with inferCNV Calling", "cl_id": null, "parent": null, "notes": "Epithelial malignancy defined by inferCNV vs adjacent-normal reference; hepatic score (ADH1A, ADH4, AFM, AHSG, AMBP, C4BPB, C6, CYP2E1, CYP4F2, F9, FGA, FGB, FGG, GC, HPX, PROC, SAA4, SERPINA6, SERPINC1, SERPIND1, SLC2A2) and biliary score (KRT14/17/6A/5/19/8/16/6B/15/6C, KRTCAP3, SFN, EPCAM)."}
]
```