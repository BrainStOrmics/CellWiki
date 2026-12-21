---
id: pan_cancer_nk_atlas_tang2023
type: context
title: Pan-Cancer Human NK Cell Single-Cell Atlas (Tang 2023; 716 patients, 24 cancer types, 160,011 NK cells)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
- Tang 2023 pan-cancer NK atlas
- Pan-cancer NK cell panorama
- pan-nk.cancer-pku.cn
- 160,011 NK cell pan-cancer atlas
conditions:
- tumor
- adjacent non-tumor
- peripheral blood
- lymph node
- healthy donor
- 24 cancer types
---

# Pan-Cancer Human NK Cell Single-Cell Atlas (Tang 2023)

> The largest integrated pan-cancer atlas of human **natural killer cells**: **160,011 high-quality NK cells** from **716 patients, 24 cancer types, 1,223 samples** (tumor / adjacent non-tumor / peripheral blood / lymph node) plus **60 healthy donors**. Defines a three-compartment NK taxonomy (CD56bright CD16lo, CD56dim CD16hi, CD56bright CD16hi) resolved into **20 subsets**, and profiles their tissue preference, tumor-vs-adjacent shifts, TME interactome and clinical associations.

## Cohort Frame

- **Cells**: **160,011** high-quality NK cells[r1].
- **Patients / samples**: **716 patients**, **24 cancer types**, **1,223 samples** — tumor, adjacent non-tumor, peripheral blood, lymph node and other sites[r1].
- **Healthy controls**: **60 healthy donors**; blood NK comparison across **9 published blood scRNA datasets / 35 healthy donors**[r1].
- **Newly generated data**: **11,963 NK cells**, **10x Genomics 5′ v3 GEX**, **47 new patients** across **8 cancer types**; the remainder harmonized from public compendia[r1].
- **Integration**: [[bbknn_batch_integration]] (`batch_key = patient`, 40 PCs) → **two-round Leiden** (resolution 1.0, then 0.6) → UMAP[r1].
- **Cell definition**: in-silico gating rather than surface sorting — [[computational_cell_gating_scrna]] (`CD3⁻` + `NCAM1⁺ or KLRF1⁺`)[r1].
- **Portal**: interactive atlas at `pan-nk.cancer-pku.cn`[r1].
- **Analytical toolkit**: AUCell signature scoring; SCENIC (`grnboost2`, new data only); RNA velocity (`velocyto`/scVelo, dynamical mode, new data only); pseudotime; **Ro/e** tissue-preference ratios; hierarchical clustering of cancer types by subset proportions; cosine-distance blood comparisons; **CellPhoneDB** permutation ligand–receptor testing; multiplex IF (`OlyVIA`/`Halo v3.3`); FACS (intracellular IL-15, granzyme B, perforin, CD158a/CD158e, MHC class II)[r1].

## Spatial Compartments

- **Tumor core / TME**: [[nk_tank_dnajb1_hsp40]] (terminal stress state, tumor-enriched), [[nk_nfkbia_inflammatory]], [[nk_proliferative_mki67]]; the dominant interacting myeloid partner is [[lamp3_dendritic_cell]] (see [[lamp3_dc_il15_nectin2_nk_support_axis]])[r1]
- **Adjacent non-tumor tissue**: [[nk_nr4a3_adjacent_cytotoxic]] (highest cytotoxicity, adjacent-tissue enriched)[r1]
- **Tissue-infiltrating interface (blood vs non-blood axis)**: [[rgs1_tissue_infiltrating_nk_marker]] — `RGS1` marks tumor/adjacent NK and is near-absent in blood; `RGS1 + CD69` gives the highest AUC for blood-vs-non-blood discrimination[r1]
- **Peripheral blood**: [[nk_klrc2_adaptive_mhc2]] (adaptive NK, blood-enriched in colorectal/gastric cancer), plus the `c2-IL-7R-RGS1lo` precursor state of [[nk_cd56bright_cd16low]][r1]
- **Myeloid suppression niche**: `ANXA1⁺` NK → myeloid `FPR` signaling ([[anxa1_nk_myeloid_suppression_axis]])[r1]

## Cell Roster

### Pan-cancer (all sites)
- **CD56bright CD16lo compartment** (NCAM1^hi FCGR3A^lo, 5 subsets): [[nk_cd56bright_cd16low]] — `c1-GZMH`, `c2-IL-7R-RGS1lo`, `c3-CCL3`, `c4-IL-7R`, and [[nk_crem_xcl1_cdc1_recruiter]] (`c5-CREM`)[r1]
- **CD56dim CD16hi compartment** (FCGR3A^hi, 9 subsets): [[nk_cd56dim_cd16hi_cytotoxic]] — contains [[nk_cx3cr1_tissue_enriched]] (`c2-CX3CR1`), [[nk_nfkbia_inflammatory]] (`c4-NFKBIA`), [[nk_proliferative_mki67]] (`c5-MKI67`), [[nk_tank_dnajb1_hsp40]] (`c6-DNAJB1`), [[nk_nr4a3_adjacent_cytotoxic]] (`c7-NR4A3`), [[nk_klrc2_adaptive_mhc2]] (`c8-KLRC2`)[r1]
- **CD56bright CD16hi minor intermediate**: [[nk_cd56bright_cd16hi_transitional]] (NCAM1^hi FCGR3A^hi; lowest activating/inhibitory receptor scores)[r1]

### Cancer types enriched for CD56bright CD16lo NK
- **Nasopharyngeal carcinoma, basal cell carcinoma** — CD56bright CD16lo-rich[r1]
- **Uterine corpus endometrial carcinoma (UCEC), basal cell carcinoma (BCC), esophageal cancer (ESCA)** — cluster defined by abundant `c5-CREM` ([[nk_crem_xcl1_cdc1_recruiter]]) and minimal `c4-IL-7R`[r1]

### Cancer types enriched for CD56dim CD16hi NK
- **Renal carcinoma, lung cancer** — CD56dim CD16hi-rich[r1]
- **Pancreatic / breast / melanoma** — [[nk_cx3cr1_tissue_enriched]] (`c2-CX3CR1`) enriched[r1]
- **Colorectal, HCC** — no clear compartment skew[r1]

### Tumor vs adjacent (paired comparisons)
- **Lung, renal**: CD56dim populations **reduced** in tumor[r1]
- **Breast, esophageal**: reversed dominance of the two compartments[r1]
- **Colorectal**: mirror-symmetric composition between tumor and adjacent[r1]
- **[[nk_nfkbia_inflammatory]] and [[nk_nr4a3_adjacent_cytotoxic]]**: decline from HNSCC/thyroid toward esophageal/nasopharyngeal[r1]
- **[[nk_crem_xcl1_cdc1_recruiter]]**: `XCL1`/`XCL2` reduced in tumors of most cancers (attenuated cDC1 recruitment); `c3-CCL3` of [[nk_cd56bright_cd16low]] shows reduced `CCL3`/`CCL4` output in tumors[r1]
- **Both organ context and malignancy contribute** to NK composition — neither alone explains the skew[r1]

### Peripheral blood (patients vs healthy donors)
- **Healthy circulating NK is consistent** across 9 datasets / 35 donors; **patient blood NK deviates substantially**, more in CD56dim CD16hi than CD56bright CD16lo[r1]
- **Cancer-type-specific shifts**: `c3-CCL3` ([[nk_cd56bright_cd16low]]) expanded in colorectal, HNSCC, renal and HCC blood[r1]
- **[[nk_klrc2_adaptive_mhc2]]** (`c8-KLRC2`) enriched in blood of colorectal and gastric cancer (Ro/e > 1); uniquely expresses MHC class II genes, confirmed by flow in HCC[r1]
- **Developmental states coexist in tumors**: `c4-IL-7R` (tumor-enriched) and `c2-IL-7R-RGS1lo` (blood-enriched) are `KIT^hi IL7R^hi` precursors; migration and maturation are decoupled[r1]

### Clinical association
- **TaNK abundance** ([[nk_tank_dnajb1_hsp40]]): high signal → poorer overall survival (TCGA deconvolution) and enrichment in ICB non-responders — see [[tank_survival_icb_nonresponse_axis]][r1]

## Annotation Pitfalls

- **In-silico NK gating has unquantified bias**: [[computational_cell_gating_scrna]] excludes some NK cells, and the authors explicitly state that **bias across tissue or developmental states is unassessed**[r1]. Loss of `NCAM1`/`KLRF1` transcript (e.g. `FCGR3A`-high mature cells, 5′ dropout) can drop true NK cells.
- **`EOMES` is not an NK gate**: it is shared with T cells and ILC1 — `KLRF1` (NKp80) is used preferentially over `EOMES`[r1].
- **Ambient/dissociation stress vs true TaNK**: the `c6-DNAJB1` stress program is [[nk_tank_dnajb1_hsp40]]; its mitochondrial gene level matches `c7-NR4A3`, arguing the stress phenotype is **not** a dissociation artifact — but this is a within-dataset control only, not a spike-in experiment[r1].
- **`PDCD1`/`CTLA4` are barely expressed in NK**: TaNK shares the stress-high, inhibitory-receptor-high phenotype with exhausted CD8⁺ T cells but is **not** a direct anti-PD-1/CTLA-4 target[r1].
- **Cancer-type composition is confounded by organ**: hierarchical clustering of cancer types by subset proportions shows both organ context and malignancy contribute; do not read a cancer-type enrichment as a tumor-intrinsic effect[r1].
- **ICB-response analyses are not conditioned on other immune populations** (Tcaveats: epigenetics unexplored, limited in vitro validation)[r1] — see [[tank_survival_icb_nonresponse_axis]].
- **Blood vs tissue sampling asymmetry**: blood cohorts (9 datasets / 35 healthy donors) and tissue cohorts come from different studies; cosine-distance comparisons assume comparable processing[r1].
- **Patient-level batch structure**: 716 patients integrated by [[bbknn_batch_integration]] — patient is the batch key, so **donor-level** effects are removed but **cancer-type** structure is retained; composition claims are Ro/e-based, not absolute counts[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- **Three-compartment model**: CD56bright CD16lo (immunoregulatory) → CD56bright CD16hi (hypomature/transitional) → CD56dim CD16hi (cytotoxic); the developmental axis runs `KIT^hi IL7R^hi` precursor → `CD160` gain → `KIR`/`FCGR3A`/`CD57` acquisition[r1].
- **Cross-compartment gene exclusivity**: `GZMK` is exclusive to the CD56bright CD16lo compartment, while `GZMA`/`GZMB`/`GZMH`/`PRF1` dominate the CD56dim compartment[r1].
- **Autocrine IL-18 loop**: `IL18` + `IL18R1` co-expression in `c2-IL-7R-RGS1lo` and `c4-IL-7R` of [[nk_cd56bright_cd16low]][r1].
- **cDC1 recruitment arm**: `XCL1`/`XCL2` in the CD56bright compartment (c2, c4, and [[nk_crem_xcl1_cdc1_recruiter]]) — reduced in tumors, implying attenuated cDC1 recruitment[r1].
- **TME interactome**: myeloid cells (all except mast cells) are the strongest interaction partners of CD56dim CD16hi NK, exceeding T cells; [[lamp3_dendritic_cell]] is the single strongest partner ([[lamp3_dc_il15_nectin2_nk_support_axis]])[r1].
- **Assay frame**: [[scrna_10x_3p]] (5′ v3 for the new data) + public compendia; [[bbknn_batch_integration]]; [[computational_cell_gating_scrna]]; mIF and FACS for protein validation.
- **Related NK pages from other cohorts**: [[nk_cell]] (lineage anchor), [[nk_cd56bright_cd16low]] and [[nk_fgfbp2_cd16hi_cytotoxic]] (NSCLC neoadjuvant atlas, [[nsclc_neoadjuvant_anti_pd1_atlas_liu2025]]).
- **Authors' explicit caveats**: computational gating may exclude NK cells; bias across tissue/developmental states unassessed; TaNK functional claims rest on mIF/flow in liver cancer (6 HCC, 1 ICC) with limited in vitro validation; ICB analyses not conditioned on other immune cells[r1].