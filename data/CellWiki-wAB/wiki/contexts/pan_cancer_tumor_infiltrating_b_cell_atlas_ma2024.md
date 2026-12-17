---
id: pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024
type: context
title: Pan-Cancer Tumor-Infiltrating B Cell Atlas (Ma 2024; 474,718 B cells, 269 donors, 20 cancer types, paired scBCR-seq + scATAC-seq + mIHC)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
  - Ma 2024 TIB atlas
  - Pan-cancer TIB atlas
  - pancancer.cn/B
  - A blueprint for tumor-infiltrating B cells across human cancers
conditions: [normal, tumor, lymph_node_metastasis, adjacent_normal, peripheral_blood, pan-cancer, 20 cancer types]
---

# Pan-Cancer Tumor-Infiltrating B Cell Atlas (Ma 2024)

> **474,718 single B-cell transcriptomes** (69.24% newly generated) across **477 samples / 269 donors / 20 cancer types**, paired with **scBCR-seq** (166,733 cells; 150,949 clonotypes; 61 donors; 15 cancers; 12.76% clonal; 21,268 expanded clonotypes) and **scATAC-seq** on 53,428 tumor-infiltrating B cells (TIBs; 9 patients / 5 cancers), plus **mIHC tissue microarrays**, 81 spatial-transcriptomics datasets (9 cancers), mass-spectrometry metabolomics, ¹³C-glutamine tracing and Seahorse OCR. Resolved into **15 B-cell subsets (B_01–B_15)** and **10 plasma-cell clusters (PC01–PC10)**[r1].

## Spatial Compartments

- **Tertiary lymphoid structure (TLS) — immature (stage I–II lymphoid aggregates)**: [[atypical_memory_b_cell_tumor_atm]] is **enriched at the TLS center** of immature TLS, and **relocates to the marginal periphery upon maturation**; [[b_cell_naive_tcl1a_fcer2_tib]] stays central regardless of stage[r1]
- **TLS — mature (stage III–IV, GC-like with CD21-long/CD23/CD35⁺ fDCs)**: [[b_cell_memory_itgb1_crip2_tumor]] predominates; naïve B cells remain central; **ASC density does not differ across TLS stages**[r1]
- **TLS interface shells (20 × 20 µm)**: segmented with PerkinElmer Vectra 3 / Inform v2.6.0 → HALO → spatstat v2.3-4; [[atypical_memory_b_cell_tumor_atm]] correlates with **PD1^hi CD4⁺ Tph (PD1^hi CXCL13⁺ CXCR5⁻)** within **20 µm** (LIHC TMA, n=180) — see [[tph_il21_atm_b_cell_niche_axis]][r1]
- **Tumor core vs adjacent normal**: plasma cells (MZB1⁺, median 12.52% of TIBs, range 1.85% CHOL → 70.18% COAD) are **adjacent-normal-associated**; [[b_plasmablast_txndc5_tumor]] (median 0.13%) and PC04/PC05/PC06/PC08 are tumor-associated[r1]
- **Lymph-node metastasis (LN_Mets)**: enriched for [[b_cell_ifit3_interferon_naive_tib]], [[b_cell_gc_lz_lmo2_pou2f1_mef2b]], [[b_cell_gc_dz_cxcr4_cycling_tib]], [[b_cell_mt1x_metallothionein_lnmet]], PC01 (NME2), PC02 (RGS13)[r1]
- **Peripheral blood**: the highest AtM frequency of any tissue; also PC01 (NME2)[r1]
- **Epigenomic (scATAC) analog compartment**: 8 analogous populations (naïve, 2 ACB, Bm, AtM, GC DZ, GC LZ, PC); shared accessibility naïve/ACB/Bm → `BCL11A`, `ELF2`, `SPIB`, `STAT6`; GC DZ/LZ → `CTCFL`, `EBF1`, `HMGA1`, `POU2F1`[r1]

## Cell Roster

### tumor (20 cancer types; primary tumors)
- **Naive / IFN-stimulated**: [[b_cell_naive_tcl1a_fcer2_tib]] (B_01; `TCL1A+ FCER2/CD23+ IGHD+`, ETS1 activity), [[b_cell_ifit3_interferon_naive_tib]] (B_02; `IFIT3+ IFI44L+ ISG15+`, LN_Mets-enriched)[r1]
- **Activated**: [[b_cell_activated_acb_cd69_cd83_egr1_tib]] (ACB, 3 subclusters; `CD69+ CD83+`, EGR1⁺ subset tumor-preferring)[r1]
- **Atypical / exhausted-like**: [[atypical_memory_b_cell_tumor_atm]] (B_09; `DUSP4+ ITGAX+ FCRL5+ PDCD1+`; CD27-lo CD38-lo IRF8-lo SDC1-lo; retains `IGHD`/`IGHM`)[r1]
- **Memory**: [[b_cell_memory_itgb1_crip2_tumor]] (Bm; `CRIP2+ ITGB1+ CD27-hi CD38-hi IRF8-hi SDC1-hi`)[r1]
- **Transitional**: [[b_cell_pre_gc_psme2_nme1_transitional]] (B_10; `PSME2+ NME1+ ENO1+`)[r1]
- **Stressed**: [[b_cell_stressed_hsp_hif_hnfkb_tib]] (B_03; HSP-hi, `HIF1A+ NFE2L2+ RELB+ NFKB1/2+`; tumor-preferring) — **partly digestion-induced**, validated against 4 °C mechanical dissociation + mIHC[r1]
- **Germinal center**: [[b_cell_gc_lz_lmo2_pou2f1_mef2b]] (`LMO2+ POU2F1+ MEF2B+ BCL6+`), [[b_cell_gc_dz_cxcr4_cycling_tib]] (`CXCR4+` DZ / `MKI67+` cycling)[r1]
- **Minor subset**: [[b_cell_mt1x_metallothionein_lnmet]] (`MT1X+`)[r1]
- **Plasmablast / ASC**: [[b_plasmablast_txndc5_tumor]] (`TXNDC5+`, median 0.13% of TIBs); [[b_plasma_cell_cd83_irf8_ef_early_pc]] (PC07, EF-derived), [[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]] (PC03/PC04/PC10), [[b_plasma_cell_tumor_neat1_slc3a2_ifi6]] (PC05/PC06/PC08)[r1]

### lymph_node_metastasis
- **Enriched**: [[b_cell_ifit3_interferon_naive_tib]], [[b_cell_gc_lz_lmo2_pou2f1_mef2b]], [[b_cell_gc_dz_cxcr4_cycling_tib]], [[b_cell_mt1x_metallothionein_lnmet]], [[b_cell_pre_gc_psme2_nme1_transitional]], PC01 (NME2), PC02 (RGS13)[r1]

### adjacent_normal
- **Plasma-cell-dominated**: MZB1⁺ PC (median 12.52% of TIBs); PC06 (SLC3A2), PC09 (RGS13), PC10 (SPINK2)[r1]

### peripheral_blood
- **AtM-highest tissue**; PC01 (NME2); naive B enriched[r1]

### cancer-type module (pathway preference; see [[extrafollicular_vs_gc_asc_dichotomy_true]])
- **GC-dominant**: COAD, THCA (via GC DZ/LZ/cycling), GBC, STAD, LC, THYM (via Bm)[r1]
- **EF-dominant**: LIHC, PAAD, CESC, HNSC (via AtM); RCC, BLCA (via pre-GC/ACB); GIST (via IFIT3⁺)[r1]
- **Mixed/equal**: OV, BRCA[r1]

## Annotation Pitfalls

- **"Stressed B cells" are partly a digestion artifact**: the HSP-hi B_03 state was reported in 37 °C collagenase digests and **confirmed against 4 °C mechanical dissociation + mIHC**; treat it as a validated state but keep [[dissociation_stress_signature]] in mind when annotating[r1]
- **AtM ≠ non-tumor atypical B cells**: tumor AtM is enriched for **stress** (FOSB, HSPA1A), **IFN-induced** (IFITM1, IFI30), **activation** (CD83, NR4A1, CD69), inflammatory-response and hypoxia pathways; **non-tumor** AtM (autoimmune/HBV comparators) retains naïve genes (`TXNIP`, `IGHD`), metabolic genes (`MT-ATP6`, `NDUFB1`) and angiogenesis/metabolism programs[r1]
- **AtM vs Bm is a 4-marker polarity flip, not a cluster number**: AtM `CD27-lo CD38-lo IRF8-lo SDC1-lo`; Bm `CD27-hi CD38-hi IRF8-hi SDC1-hi` — do not anchor on cluster IDs (see [[atypical_memory_b_cell_tumor_atm]], [[b_cell_memory_itgb1_crip2_tumor]])[r1]
- **ASC compartment has the highest expression heterogeneity (ROGUE)** of all 15 subsets; ASC diversity is highest in tumor (Shannon P<0.01), with higher clonotype diversity and more expanded clones at lower clonal frequency[r1]
- **Clonal sharing is lineage-resolved, not cell-resolved**: EF-derived ASCs share BCR with AtM (47%), ACB (29%), IFIT3⁺ (8%), HSP⁺ (6%), pre-GC (5%), MT1X⁺ (3%); GC-derived with Bm (66%), cycling GC (13%), GC LZ (12%), GC DZ (7%)[r1]
- **`IGHD`/`IGHM` retention in AtM** is a state-defining feature, not a technical artifact of 3' capture[r1]
- **Sampling caveat**: B-cell-rich indications were pre-selected by TCGA deconvolution (6 algorithms, n=8,863 samples, 31 types), so cancer-type proportions are not a prevalence estimate[r1]
- **Cross-atlas deduplication**: [[atypical_memory_b_cell_tumor_atm]] is a tumor AtM B state distinct from the healthy-tissue [[age_associated_b_cell_itgax_tbx21]] (ABC) — same `ITGAX+/TBX21+` core but different tissue context and activation program[r1]

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7

## Notes

- **Cohort design in one line**: 474,718 B-cell transcriptomes · 477 samples · 269 donors · 20 cancer types · CD19⁺ sorted · paired scBCR-seq (166,733 cells) + scATAC-seq (53,428 TIBs, 9 patients / 5 cancers) · mIHC TMAs · 81 spatial datasets (9 cancers) · MS metabolomics · ¹³C-glutamine tracing · Seahorse OCR[r1]
- **Cancer types**: COAD, LIHC, THCA, GBC, STAD, LC, THYM, PAAD, CESC, HNSC, RCC, BLCA, GIST, OV, BRCA, CHOL, PRAD, SKCM, LGG[r1]
- **Subset inventory**: 15 B subsets B_01–B_15 + PC01–PC10[r1]
- **Analytic stack**: cellranger-atac v1.2.0 → ArchR v1.0.2 (doublet scoring, Harmony v0.1.0 batch correction, MACS2 reproducible peak set, `addGeneIntegrationMatrix`, co-accessibility/Peak2Gene, cisbp motif deviations); mIHC by PerkinElmer Vectra 3 / HALO / spatstat; 20 × 20 µm TLS interface shells[r1]
- **Portal**: http://pancancer.cn/B/[r1]
- **Knowledge produced by this atlas** (each on its own page): the EF-vs-GC ASC dichotomy [[extrafollicular_vs_gc_asc_dichotomy_true]]; the Tph–IL-21–AtM niche axis [[tph_il21_atm_b_cell_niche_axis]]; the glutamine–α-KG–TBX21/BATF epigenetic axis [[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]; the AtM/Bm prognostic and anti-PD-1 response balance [[atmb_regulatory_signature_anti_pd1_resistance]]
- **Adjacent B-lineage anchors in the workspace**: [[b_cell]], [[plasma_cell]], [[germinal_center_b_cell]], [[age_associated_b_cell_itgax_tbx21]], [[cd4_tfh_il6st]]
- **Related cohorts**: [[pan_cancer_t_cell_atlas_chu2023]] (TSTR / ICB resistance), [[pan_cancer_t_cell_atlas_zheng2021]] — different integration stacks and vocabulary