---
id: pan_cancer_myeloid_atlas_cheng2021
type: context
title: Pan-Cancer Tumor-Infiltrating Myeloid Atlas (Cheng 2021, 15 Cancer Types, 138,161 Cells)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases: [Cheng 2021 pan-cancer myeloid, Pan-cancer TIM atlas, Cheng 2021 TIM compendium, Pan-cancer tumor-infiltrating myeloid atlas]
conditions: [pan-cancer, treatment-naive, tumor, adjacent normal, peripheral blood]
---

# Pan-Cancer Tumor-Infiltrating Myeloid Atlas (Cheng 2021)

> Pan-cancer single-cell compendium of **tumor-infiltrating myeloid cells (TIMs)**: 138,161 myeloid cells from 380 samples / 210 patients across **15 human cancer types**, all treatment-naive (pre-chemo/pre-radiation, pre-immunotherapy). The reference context for the mast-cell TNF/VEGFA axis, the six cDC2 subsets, the LAMP3+ cDC tumor state, and the TAM angiogenesis-vs-phagocytosis dichotomy.

## Cohort Frame

- **Cells**: **138,161 myeloid cells**; **380 samples / 210 patients** (338 samples / 194 patients after QC)[r1].
- **New data**: **82 treatment-naive patients across 10 cancer types** (153 samples); integrated with 128 patients / 227 public samples[r1].
- **Cancer types (n=15)**: PAAD 40, STAD 24, CRC 19, KIDNEY 16, MEL 16, LUNG 15, HCC 11, NPC 10, THCA 10, UCEC 9, BRCA 8, ESCA 7, MYE 4, LYM 3, OV-FTC 2[r1].
- **Assays**: FACS-sorted **CD45+ 7AAD−** cells → **10x Genomics 5′ V3 scRNA-seq** (HiSeq X Ten, 150-bp PE); public 3′/5′ and non-10x data (MARS-Seq, inDrop) merged by **two-round Scanorama**, patient-level batch correction by **bbknn**, Leiden clustering (res 0.6–1.0)[r1].
- **QC**: ≥2,000 UMI, ≥500 genes, <10% mito; removed cells with >40,000 UMI or >5,000 genes; **CD3E+ CST3+ heterotypic doublets removed with Scrublet**[r1].
- **Analytical stack**: ROGUE (population purity/heterogeneity), Ro/e (tissue enrichment/avoidance), Monocle2 + CytoTRACE + PAGA (trajectory/ontogeny), SingleR (origin deconvolution), SCENIC (regulons), NicheNet (ligand–target inference), CellphoneDB (interactions), GSVA, Lasso/elastic-net logistic regression (cluster similarity, mutation↔composition association)[r1].

## Spatial Compartments

> 按解剖区室整理的候选先验池入口；本页不抄写 marker 表。

- **Tumor bed (TIM-enriched)**: LAMP3+ mature cDC ([[lamp3_dendritic_cell]]), pro-inflammatory cDC2 [[cdc2_il1b_proinflammatory]], IFN-inducible cDC2 [[cdc2_isg15_interferon]], LAMP3-precursor cDC2 [[cdc2_cxcl9_lamp3_precursor]]; TAMs [[spp1_macrophage]], [[macro_c1qc_phagocytic]], [[macro_isg15_interferon]], and the compensatory angiogenic TAMs [[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[macro_fn1_angiogenic]][r1]
- **Adjacent / non-cancer tissue (resident-like)**: LYVE1+ interstitial tissue-resident macrophages and NLRP3+ inflammatory TRM-like macrophages — represented here by the resident-branch pages [[macro_lyve1_resident]] and [[macro_nlrp3_il1b]][r1]
- **Peripheral blood**: [[cdc2_fcn1_blood]] (the only strongly blood-enriched cDC2 subset, Ro/e 4.58)[r1]
- **Tertiary/inflammatory hubs**: DC-LAMP+ cDCs juxtaposed to CD4+ Th, CD8+ Tc and FOXP3+ Tregs in CRC IHC — a tri-partite T-cell interaction hub[r1]

## Cell Roster

### Tumor / TME (TIM, tumor-enriched)
- **DC lineage**: [[cdc2_il1b_proinflammatory]] (C03), [[cdc2_isg15_interferon]] (C05), [[cdc2_cxcl9_lamp3_precursor]] (C06), [[lamp3_dendritic_cell]] (LAMP3+ mregDC-like; also cDC1-derived), cDC1 (`CLEC9Ahi XCR1hi BATF3hi`), pDC (`LILRA4hi`)[r1]
- **Macrophage lineage**: [[spp1_macrophage]] (angiogenesis-high/phagocytosis-low; 8 tumor types: BRCA, PAAD, LUNG, CRC, UCEC, NPC, OV-FTC, THCA), [[macro_c1qc_phagocytic]] (phagocytosis-high, unexpectedly low M2), [[macro_isg15_interferon]] (M1-high)[r1]
- **Compensatory pro-angiogenic TAMs** (where SPP1+ TAMs are absent): [[macro_vcan_angiogenic]] (BRCA, SKCM), [[macro_inhba_angiogenic]] (STAD, ESCA), [[macro_fn1_angiogenic]] (KIDNEY)[r1]
- **Mast cells**: [[mast_cell]] compartment resolved into the TNF+ vs VEGFA+ functional axis — [[mast_cell_tnf_vs_vegf_axis]][r1]
- **Other myeloid clusters present but not paged here**: NLRP3+, GPNMB+, IL1B+, PPARG+, CX3CR1+ macrophage clusters (cancer-restricted; no universal macrophage identity clusters across cancers by heatmap 1F)[r1]

### Adjacent normal / non-cancer
- **Resident-like macrophage branch**: [[macro_lyve1_resident]] (LYVE1+ interstitial TRM-like; PAGA adjacency to C1QC+ TAMs) and [[macro_nlrp3_il1b]] (NLRP3+ inflammatory TRM-like)[r1]
- **cDC2 reference state**: [[cdc2_cxcr4_steady_state]] (C01, HLA-DQB1^hi CXCR4+) is evenly distributed across tumor and non-cancer; [[cdc2_cd1a_langerin_like]] (C02) is non-blood-enriched[r1]

### Peripheral blood
- [[cdc2_fcn1_blood]] (C04; Ro/e 4.58) — candidate peripherally recruited pro-inflammatory cDC2; conventional monocytes (`CD14+`/`CD16+`) present in the compartment[r1]

### Composition Delta (tumor vs non-cancer)
- **Compartment dominance**: **monocyte/macrophage >50% of TIMs in most tumors**; cDC ~10–20%; pDC <10%; **mast cells generally tumor-enriched** — the exception is **UCEC**, where mast cells accumulate in adjacent normal uterus[r1]
- **LAMP3+ cDC abundance** varies widely (highest **NPC ~70% median**; ESCA 28, STAD 35, CRC 15, PAAD 8; lowest **MYE 2**) and is tumor-enriched (paired Wilcoxon) in most cancers **except THCA**, where it is enriched in adjacent non-cancer[r1]
- **Prognosis direction is opposite by cancer**: high mast signature = worse OS in **UCEC** (~0.72 vs 0.90) but better OS in **NPC** (N=85, P=0.0018; ~0.85 vs 0.55)[r1]
- **Therapy context (LUNG)**: TNF+ mast cells rise in **residual disease** after TKI vs treatment-naive/progressive[r1]

## Annotation Pitfalls

- **Platform mixing**: new 10x 5′ V3 data were merged with public 3′/5′ and non-10x (MARS-Seq, inDrop) data behind **two-round Scanorama + bbknn**; depth differences (public sets allowing ≥300 counts / <20% mito) mean cross-platform cluster comparisons must be normalized and not read as absolute abundance differences[r1]
- **Heterotypic doublets**: the explicit **CD3E+ CST3+** hybrid cluster was removed by Scrublet; myeloid–T doublet signal must be re-checked in any reanalysis that extends this atlas[r1]
- **No universal macrophage clusters**: TAM identities are **cancer-restricted**; a "macrophage subtype" label borrowed from one cancer cannot be assumed present in another — use the `[[cell_identity]]` pages' cancer lists and Ro/e values[r1]
- **SPP1 vs C1QC exclusivity is cancer-dependent**: mutually exclusive in CRC/BRCA but **co-expressed in a UCEC subset**; do not apply a hard exclusivity gate pan-cancer[r1]
- **Ro/e as a directional statistic**: Ro/e >1 = enrichment, <1 = avoidance; the same cluster can be tumor-enriched in one cancer and blood-enriched in another (e.g. C06 blood Ro/e = 0)[r1]
- **ROGUE for cluster purity**: ROGUE (0–1) measures population purity/heterogeneity — cDC2 was the highest-ROGUE DC lineage, which is why it supports six stable subsets[r1]
- **All inference is associative**: marker claims (TPSAB1/TNF/VEGFA, DC-LAMP/T cells, CD68/SPP1/CD52) were IHC/IF-validated, but drivers (NicheNet, CellphoneDB) and composition↔mutation links (Lasso) are **computational associations with no functional perturbation**[r1]
- **Program-level caveat**: M1/M2 canonical signatures are co-expressed in the same macrophage subsets here — see [[m1_m2_coexpression_caveat]] before assigning polarization labels[r1]
- **Cohort size is unequal across cancers**: PAAD 40 patients vs OV-FTC 2 / LYM 3 — cancer-level composition claims for the tiny strata are anecdotal[r1]

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., Qin, S., Zhang, L., Ouyang, H., Du, P., Jiang, L., Li, B., Yang, Y., Wang, J., Sun, X., Ren, Z., Yang, J., Zhang, Z., & Zhang, L. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43.0

## Notes

- **Parent context** for the 16 TIM identity pages and 2 feature pages created in this batch: [[mast_cell_tnf_vs_vegf_axis]], [[cdc2_il1b_proinflammatory]], [[cdc2_fcn1_blood]], [[cdc2_isg15_interferon]], [[cdc2_cxcl9_lamp3_precursor]], [[cdc2_cd1a_langerin_like]], [[cdc2_cxcr4_steady_state]], [[macro_c1qc_phagocytic]], [[macro_isg15_interferon]], [[macro_vcan_angiogenic]], [[macro_inhba_angiogenic]], [[macro_fn1_angiogenic]], [[tam_angiogenesis_vs_phagocytosis_axis]], [[m1_m2_coexpression_caveat]].
- **Cross-cancer anchors**: the TAM angiogenesis-vs-phagocytosis dichotomy extends the Zhang 2020 CRC duality to 15 cancers (see [[tam_angiogenesis_vs_phagocytosis_axis]]); the healthy-tissue comparison uses HCL (Han 2020) and shows angiogenesis genes are far higher in tumor → a **TME-induced** program[r1].
- **External validation**: bulk TCGA Cox (SPP1, FN1, VCAN adverse) and reanalysis of the Sade-Feldman MEL ICI cohort (VCAN+ TAMs lower in responders) — see the individual TAM pages[r1].
- **Composition determinants not paged here** (mutation/expression associations): Lasso coefficients — mono/macro negative for BRAF (−4.39), KRAS (−12.35), PIK3CA (−10.67); LAMP3+ cDC positive for ARID1A (1.70), BRAF (1.38), TP53 (1.31) and negative for KMT2C (−1.52), MUC4 (−1.98), PTEN (−1.15); MUC4-mutant tumors have lower LAMP3+ cDC fraction (Wilcoxon p=0.0039; median 2.1% vs 0.1%); pathway-level: LAMP3+ cDC ↔ inflammatory response (+3.22) and apoptosis (−1.17), pDC ↔ Hedgehog (6.72) and myogenesis (3.51); PYCR1 (THCA, tumor-cell-derived) correlates with SPP1+ TAM proportion (Spearman R=0.8, p=0.014)[r1].
- **Assay-level bias manual**: [[scrna_10x_3p]]; ambient/doublet caveats: [[ambient_rna_contamination]], [[doublet_heterotypic_artifacts]].