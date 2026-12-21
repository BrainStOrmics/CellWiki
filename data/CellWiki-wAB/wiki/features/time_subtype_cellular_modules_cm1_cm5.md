---
id: time_subtype_cellular_modules_cm1_cm5
type: feature
feature_kind: program
title: TIMELASER TIME Subtypes — Cellular Modules CM1–CM5 (IA, ISM, ISS, IE, IR)
aliases:
- TIMELASER subtypes
- TIME-IA
- TIME-ISM
- TIME-ISS
- TIME-IE
- TIME-IR
- CM1-CM5
- liver cancer immune microenvironment subtypes
modalities:
- rna
- spatial
key_cells:
- lamp3_dendritic_cell
- spp1_macrophage
- neutrophil_tan_ifit1_pdl1
- neutrophil_tan_spp1
- neutrophil_tan_ccl4_chemokine
---

# TIMELASER TIME Subtypes — Cellular Modules CM1–CM5 (IA, ISM, ISS, IE, IR)

> Patient-level, **multicellular** classification of the liver cancer tumour immune microenvironment: each patient is assigned the **dominant cellular module (CM1–CM5)** computed from recurrent, patient-shared TIME clusters — not from single-cell states and not from tumour cells.

## Composition / Mapping

**Assignment rule.** Score every patient for the five modules on the recurrent TIME clusters, then take the **dominant module** as the subtype. Low-frequency clusters shared by essentially all patients (`CD4T_01_CCR7`, `CD4T_09_FOXP3`, `CD8T_01_CCR7`, `CD8T_02_CX3CR1`, `CD8T_03_GZMK_S1PR1`, `γδT_01_GNLY_S1PR5`, `NK_01_FCGR3A_CX3CR1`, `MonoDC`, `Mo_01_CD14`, `Mo_02_CD16`, `Neu_01_MMP8`, `Neu_02_S100A12`, `Neu_03_ISG15`, `Neu_04_TXNIP`, `Fb_06_FABP3`) are **excluded** from module scoring because they do not discriminate patients[r1].

| Subtype | Module | Defining clusters | Program signatures | Prognosis / cancer bias |
|---|---|---|---|---|
| **TIME-IA** immune activation | CM1 | DC_03_LAMP3 ([[lamp3_dendritic_cell]], mregDC), Mph_06_CXCL9, CD4T_07_CXCL13 ([[cd4_t_cxcl13_th1_tfh_mixed]]), exhausted CD8 ([[cd8_t_exhausted_layn]]) | `IFNG`, `GZMB`, `PDCD1`; "co-activation molecules" + "checkpoint molecules"; CXCL9/10/11–CXCR3 L–R pairs; tumour-cell cell-cycle module | — |
| **TIME-ISM** immune-suppressive myeloid | CM2 | Mph_03_SPP1 ([[spp1_macrophage]]), the TAN triad ([[neutrophil_tan_ifit1_pdl1]], [[neutrophil_tan_spp1]], [[neutrophil_tan_ccl4_chemokine]]), IL1B-high myeloid | "immune suppression by myeloid cells", "pro-tumour cytokines"; CXCL1/3/8–CXCR2 L–R pairs | **worse PFS**; enriched in ICC |
| **TIME-ISS** immune-suppressive stromal | CM3 | EC_03_TFF3, Fb_01_FAP | `COL1A1`, `MMP11`, `ITGA1`; "matrix" / "CAF" signatures | **worse PFS** |
| **TIME-IE** immune exclusion | CM4 | most EC + most mesenchymal clusters, Fb_02_CXCL12, **CD8T_08_GZMK** ([[time_intrinsic_immune_excluded_cd8_gzmk_stroma]]) | few infiltrating immune cells; CXCL12-mediated exclusion; α-SMA fibroblasts, VON+ EC | — |
| **TIME-IR** immune residence | CM5 | NK_05_CD160, Mph_01_MARCO (Kupffer), EC_01_CLEC4A (LSEC) | liver-resident identity programs | **better PFS** |

**Bulk transfer.** For external (bulk) cohorts, per cluster take the **top-8 DEGs** of each cluster within each module, collapse to a module signature (= 5 signatures total), and assign each patient the subtype with the highest **signature z-score**. Applied to **453 patients** (TCGA-LIHC, TCGA-CHOL, and an independent CHC cohort)[r1].

## Cross-modal Behavior

- **Spatial readout**: the modules are **spatial compartments**, not cell states — CM2 maps to tumour core, CM3/CM4 to desmoplastic and excluded stroma, CM5 to adjacent-liver-type resident niches, and CM4's stromal confinement of CD8T_08_GZMK was confirmed by mIHC (see [[time_intrinsic_immune_excluded_cd8_gzmk_stroma]])[r1]
- **Tumour–TIME coupling**: the tumour cells themselves carry **8 gene modules** that align with the TIME subtypes; chemokine ligands are **concordantly** elevated in tumour cells and in the matched TIME cells for IA (CXCL9/10/11–CXCR3) and ISM (CXCL1/3/8–CXCR2) — see [[concordant_chemokine_feedback_time_ia_ism]][r1]
- **Genomic correlates**: recurrent drivers `TP53`, `CTNNB1`, `KRAS`, `IDH1` associate with specific subtypes (WES available for 84 patients)[r1]
- **Cross-modal caution**: module signatures are computed on **RNA clusters**; the bulk signatures were never protein- or chromatin-validated as subtype classifiers, only the constituent cells were[r1]

## Specificity & Pitfalls

- **Patient-level ≠ cell-level**: modules summarize a patient, not a cell. A TIME-ISM patient still contains GZMK+ CD8; a TIME-IE patient still contains DC_03_LAMP3. Never annotate a single cell with a module label[r1]
- **Mutually exclusive by construction**: the dominant-module rule forces one label per patient; subtype prevalence therefore cannot be read as independent pathway activities (CM1 and CM2 signatures co-vary within a patient)[r1]
- **Do not use tumour clusters for classification**: tumour-cell clusters are **patient-private** while TIME clusters recur — the whole cross-patient scheme depends on the TIME compartment[r1]
- **Excluded low-frequency clusters**: if you re-derive the modules, you must apply the same exclusion list, otherwise ubiquitous clusters dominate the z-scores and destroy the subtype contrast[r1]
- **Cancer-type confounding**: ISM enrichment in ICC implies the subtype partly encodes histological lineage rather than immune state alone; compare within cancer type before claiming an immune effect[r1]
- **Survival association tested only in liver bulk**: do not transfer the PFS polarity to other tissues (see the LIHC-vs-pan-cancer discordance logged in `contradictions.md`)[r1]
- **Not the same as pan-cancer `TIME` labels** (inflamed / excluded / desert): TIMELASER splits "immune-suppressive" into myeloid (ISM) vs stromal (ISS) and separates "residence" (IR) — the two vocabularies do not map one-to-one[r1]

## References

- [r1] Xue, R., Zhang, Q., Cao, Q., Kong, R., Xu, X., Li, K., ... & Zhang, Z. (2022). Liver tumour immune microenvironment subtypes and neutrophil heterogeneity. Nature, 612(7938), 141-147. 10.1038/s41586-022-05400-x | year: 2022 | if: 50.5 | weight: 48.5

## Notes

- **Structure of the claim**: this is a *reproducibility* claim (module membership is recurrent across patients), not a mechanistic one — the mechanistic arms are [[tan_tf_regulon_reprogramming]], [[tan_triad_ifit1_spp1_ccl4_prognostic]] and [[anti_ly6g_neutrophil_depletion_mouse]].
- **Where the numbers live**: cohort composition and the 89-cluster taxonomy → [[liver_cancer_time_timelaser_xue2022]].
- **Neutrophil angle**: the CM2/ISM arm is the only module whose defining cells received a dedicated sub-clustering effort (11 human neutrophil states, see [[neutrophil_pbn_aln_tan_trajectory]]).