---
id: liver_cancer_time_timelaser_xue2022
type: context
title: Liver Cancer TIMELASER Cohort (Xue 2022; 124 PLC patients, 160 samples, ~1.3M cells)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases:
- TIMELASER
- Xue 2022 PLC cohort
- Primary liver cancer TIMELASER atlas
- liver cancer TIME atlas
conditions:
- primary liver cancer
- hepatocellular carcinoma
- intrahepatic cholangiocarcinoma
- combined hepatocellular-cholangiocarcinoma
- adjacent liver
- peripheral blood
---

# Liver Cancer TIMELASER Cohort (Xue 2022)

> Treatment-naive **primary liver cancer (PLC)** single-cell atlas that defines five patient-level tumour immune microenvironment (TIME) subtypes (**TIME-IA / -ISM / -ISS / -IE / -IR**) plus an 11-state human neutrophil map along a **PBN → ALN → TAN** trajectory, with mouse `Trp53`-cKO models and anti-Ly6G depletion as in vivo validation.

## Cohort Frame

- **Human discovery cohort**: **160 samples from 124 treatment-naive PLC patients** — 79 HCC, 25 intrahepatic cholangiocarcinoma (ICC), 7 combined HCC-CC (CHC), plus rare HH / ASC / SAR / SLC[r1].
- **Scale**: **1,092,172 cells** by unsorted, enrichment-free `10x 3' scRNA-seq` (v3.1, CellRanger v3.1, GRCh38)[r1].
- **Matched compartments**: adjacent liver (AL, ≥ 2 cm from tumour) and **peripheral blood (PB)** from 14 patients — the only axis on which the neutrophil trajectory ([[neutrophil_pbn_aln_tan_trajectory]]) is resolvable[r1].
- **Genomics**: whole-exome sequencing for 84 patients; recurrent driver mutations (`TP53`, `CTNNB1`, `KRAS`, `IDH1`) associate with specific TIME subtypes[r1].
- **Bulk extension**: 453 patients (TCGA-LIHC, TCGA-CHOL, and an independent CHC cohort) re-scored for the 5 module signatures → survival association[r1].
- **Mouse**: two spontaneous `Trp53`-cKO models by hydrodynamic tail-vein injection — **pTMC** (*Myc* + Δ90*Ctnnb1*, HCC-dominant) and **pTMK** (*Myc* + *Kras* G12D, ICC-dominant); 29 samples / 8 mice / **205,437 cells**, plus neutrophil scRNA-seq after [[anti_ly6g_neutrophil_depletion_mouse]][r1].
- **Total ≈ 1.3 million cells** across human and mouse[r1].
- **Orthogonal validation**: FACS-sorted patient-neutrophil **ATAC-seq**, multiplex IHC (mIHC) for PD-L1/CD66B/PD-1/CD8 and stroma confinement, CODEX, ELISA for secreted CCL4, and in vitro TAN induction with HepG2 / HCCLM3 / MHCC97H[r1].

## Spatial Compartments

- **Tumour core — immune-activated niche**: LAMP3+ mature DC ([[lamp3_dendritic_cell]]), CXCL9+ macrophage, CXCL13+ Th1-like CD4 ([[cd4_t_cxcl13_th1_tfh_mixed]]), exhausted CD8 ([[cd8_t_exhausted_layn]]) — the **CM1** module defining [[time_subtype_cellular_modules_cm1_cm5|TIME-IA]][r1]
- **Tumour core — myeloid-suppressive niche**: SPP1+ macrophage ([[spp1_macrophage]]), the TAN triad ([[neutrophil_tan_ifit1_pdl1]], [[neutrophil_tan_spp1]], [[neutrophil_tan_ccl4_chemokine]]), IL1B-high myeloid — **CM2** defining [[time_subtype_cellular_modules_cm1_cm5|TIME-ISM]][r1]
- **Desmoplastic stroma**: TFF3+ endothelial cells and FAP+ fibroblasts — **CM3** defining [[time_subtype_cellular_modules_cm1_cm5|TIME-ISS]][r1]
- **Immune-excluded stroma**: most endothelial and mesenchymal clusters plus **CD8T_08_GZMK**, which mIHC places strictly inside the stroma (cytotoxic, not exhausted) — **CM4** defining [[time_intrinsic_immune_excluded_cd8_gzmk_stroma|TIME-IE]]; CXCL12+ Fb_02_CXCL12 marks the exclusion axis[r1]
- **Adjacent liver — resident compartment**: Kupffer cells (Mph_01_MARCO), LSEC (EC_01_CLEC4A), CD160+ NK — **CM5** defining [[time_subtype_cellular_modules_cm1_cm5|TIME-IR]], the favourable renal-like residence program[r1]
- **Peripheral blood**: SPI1-high PBN states ([[neutrophil_pbn_s100a12_isg15_txnip]]) and shared low-frequency clusters (CD4T_01_CCR7, CD8T_01_CCR7, Mo_01_CD14) — excluded from module scoring because they are not tissue-discriminative[r1]

## Cell Roster

### Primary liver cancer (treatment-naive, all histological types)
- **Epithelial (patient-specific clusters)**: malignant hepatocyte-like and cholangiocyte-like cells, called by [[liver_biliary_malignancy_cnv_gene_scores|inferCNV + hepatic/biliary score panels]]; **tumour clusters are patient-private while TIME clusters recur across patients** — the basis for cross-patient subtype calling[r1]
- **CD8 T (13 clusters)**: including CD8T_08_GZMK ([[time_intrinsic_immune_excluded_cd8_gzmk_stroma|stroma-confined]]), CD8T_13_PDCD1_IFNG (IFNG+ partner of [[neutrophil_tan_ifit1_pdl1]]), exhausted CD8T[r1]
- **CD4 T (8) / Treg (3) / γδT (4)**: CD4T_07_CXCL13 (Th1-like, CM1), CD4T_09_FOXP3 (low-frequency, excluded from modules)[r1]
- **NK (7)**: NK_03_FCGR3A_IFNG (IFNG+ partner of the IFIT1+ TAN), NK_05_CD160 (CM5 liver-resident)[r1]
- **B (4) / plasma**: B and plasma-cell clusters shared across patients[r1]
- **Myeloid — monocyte (5), macrophage (9)**: Mph_03_SPP1 (CM2), Mph_06_CXCL9 (CM1), Mph_01_MARCO (Kupffer, CM5), IL1B-high myeloid (CM2)[r1]
- **Myeloid — DC (7)**: DC_03_LAMP3 (mregDC, CM1)[r1]
- **Neutrophil (11)**: [[neutrophil_pbn_s100a12_isg15_txnip|Neu_02_S100A12]], [[neutrophil_pbn_s100a12_isg15_txnip|Neu_03_ISG15]], [[neutrophil_pbn_s100a12_isg15_txnip|Neu_04_TXNIP]] (PBN); [[neutrophil_aln_ell2_ptgs2|Neu_05_ELL2]], [[neutrophil_aln_ell2_ptgs2|Neu_06_PTGS2]] (ALN); Neu_01_MMP8, Neu_08_CD74, [[neutrophil_tan_apoa2_lipid|Neu_07_APOA2]], [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]], [[neutrophil_tan_spp1|Neu_10_SPP1]], [[neutrophil_tan_ccl4_chemokine|Neu_11_CCL4]] (TAN)[r1]
- **Mast (1)**[r1]
- **Endothelial (10)**: EC_03_TFF3 (CM3), EC_01_CLEC4A (LSEC, CM5); most EC clusters fall in CM4[r1]
- **Mesenchymal (7)**: Fb_01_FAP (CM3), Fb_02_CXCL12 (CM4), α-SMA fibroblasts (CM4); Fb_06_FABP3 is low-frequency and excluded[r1]

### TIME subtype expansion / depletion (population deltas)

- **CM1 / TIME-IA**: LAMP3+ mregDC, Mph_06_CXCL9, Th1-like CD4T_07_CXCL13 and exhausted CD8 expand together with a tumour-cell cell-cycle module; CXCL9/10/11–CXCR3 ligand–receptor pairs dominate ([[concordant_chemokine_feedback_time_ia_ism]])[r1]
- **CM2 / TIME-ISM**: Mph_03_SPP1 plus the **TAN triad makes up a mean 86.8% of TANs** ([[tan_triad_ifit1_spp1_ccl4_prognostic]]); CXCL1/3/8–CXCR2 L–R pairs; **worse PFS and enriched in ICC**[r1]
- **CM3 / TIME-ISS**: EC_03_TFF3 + Fb_01_FAP, COL1A1/MMP11/ITGA1 matrix program; **worse PFS**[r1]
- **CM4 / TIME-IE**: few infiltrating immune cells; CXCL12-mediated exclusion; CD8T_08_GZMK confined to stroma by mIHC[r1]
- **CM5 / TIME-IR**: Kupffer (MARCO), LSEC (CLEC4A), NK_05_CD160 — liver-residence identity; **better PFS**[r1]

### Adjacent liver and peripheral blood (matched, n=14)
- **ALN**: [[neutrophil_aln_ell2_ptgs2|Neu_05_ELL2 + Neu_06_PTGS2]] with NFE2L2/CREM regulon activity[r1]
- **PBN**: [[neutrophil_pbn_s100a12_isg15_txnip|Neu_02/03/04]] SPI1-high; neutrophils are the only compartment that resolves a full three-compartment gradient[r1]

### Mouse models (pTMC / pTMK, `Trp53`-cKO)
- **Neutrophil map**: 17,780 mouse neutrophils → 12 clusters, tissue-specific with an ordered trajectory; human **Neu_09/10/11 ↔ mouse mNeu_10/11/12**; higher `Cd274` in mouse TANs mirrors human[r1]
- **After anti-Ly6G**: most TANs depleted but **mNeu_09_Apoa2 expanded** — counterpart of human [[neutrophil_tan_apoa2_lipid|Neu_07_APOA2]] (see [[anti_ly6g_neutrophil_depletion_mouse]])[r1]

## Annotation Pitfalls

- **Neutrophils need a dedicated pipeline**: 34,307 human neutrophils carry very low transcript counts; the paper lowers gene-detection thresholds to **100–6,000 genes**, clusters at **resolution 0.8 on 500 HVGs**, excludes 1,514 mitochondria/HSP/ribosome/[[dissociation_stress_signature|dissociation]] genes, and validates against published blood G5a–c subsets ([[low_transcript_immune_cell_clustering_parameters]])[r1]
- **No antibody enrichment and < 1 h dissociation on ice** — depletion-style sorting would bias neutrophil state composition; any protocol that enriches CD66b+ cells is not comparable with this cohort[r1]
- **Cluster labels are patient-shared only for TIME cells**: tumour-cell clusters are patient-private, so subtype calling MUST be done on time clusters, not on malignant clusters[r1]
- **Subtype assignment excludes low-frequency shared clusters** (CD4T_01_CCR7, CD4T_09_FOXP3, CD8T_01_CCR7, CD8T_02_CX3CR1, CD8T_03_GZMK_S1PR1, γδT_01_GNLY_S1PR5, NK_01_FCGR3A_CX3CR1, MonoDC, Mo_01_CD14, Mo_02_CD16, Neu_01/02/03/04, Fb_06_FABP3) — they do not distinguish patients[r1]
- **`IFIT1+` is not one state**: PBN [[neutrophil_pbn_s100a12_isg15_txnip|Neu_03_ISG15]] and tumoral [[neutrophil_tan_ifit1_pdl1|Neu_09_IFIT1]] both express `IFIT1`, but only Neu_09 carries `CD274` accessibility and PD-L1 protein — never gate TANs on `IFIT1` alone[r1]
- **`APOA2` is not a tumour-activation marker**: [[neutrophil_tan_apoa2_lipid|Neu_07_APOA2]] is prognostic-favourable and spared by anti-Ly6G, unlike the triad — and a `APOA2+` ductal cell state exists in pancreas/liver, do not conflate[r1]
- **CM module labels ≠ single-cell states**: CM2/CM4 are patient-level dominant-module assignments; an individual patient may carry TANs and also GZMK+ CD8[r1]
- **No blinding or randomization** in a purely observational human cohort; mouse depletion experiments are the only causal arm[r1]
- **Enrichment metric**: all "enriched" claims are expressed as **Ro/e** (observed/expected); > 1 = enriched. Never read a Ro/e > 1 statement as an abundance fold change[r1]

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Why this cohort is a reusable prior**: it is the source of the **89-cluster TIME taxonomy** (13 CD8T, 8 CD4T, 3 Treg, 4 γδT, 7 NK, 4 B, 5 mono, 9 Mph, 7 DC, 1 mast, 11 neutrophil, 10 EC, 7 mesenchymal) and of the five [[time_subtype_cellular_modules_cm1_cm5|TIMELASER TIME subtypes]], so any new liver TIME annotation should be mapped onto this vocabulary before inventing new IDs.
- **Core reusable deliverables**: [[time_subtype_cellular_modules_cm1_cm5]], [[tan_triad_ifit1_spp1_ccl4_prognostic]], [[neutrophil_pbn_aln_tan_trajectory]], [[tan_tf_regulon_reprogramming]].
- **Cross-cancer generality**: the 5-subtype survival association was only tested on liver bulk cohorts (TCGA-LIHC, TCGA-CHOL, CHC); do not transfer the labels to other tissues without re-derivation.
- Assay-level methodology notes live in [[scrna_10x_3p]]; malignancy calling in [[liver_biliary_malignancy_cnv_gene_scores]]; neutrophil clustering parameters in [[low_transcript_immune_cell_clustering_parameters]].