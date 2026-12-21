---
id: pan_cancer_tec_atlas_li2024
type: context
title: Pan-Cancer Tumor Endothelial Cell (TEC) Atlas (Li 2024)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases:
  - Pan-endo atlas
  - Pan-cancer EC compendium (Li 2024)
  - Pan-cancer TEC atlas
  - E01-E18 TEC taxonomy
conditions: [normal, pan-cancer, tumor endothelial cell, anti-angiogenic therapy, immune checkpoint blockade]
---

# Pan-Cancer Tumor Endothelial Cell (TEC) Atlas (Li 2024)

> Unbiased pan-cancer vascular endothelial compendium: **149,854 ECs**, **19 solid tumor types**, **575 patients**, **723 tumor / normal-tissue (T/NT) samples**, integrated from public scRNA-seq **without prior cell sorting**, so EC frequencies are directly comparable across samples[r1]. Resource portal: `http://pan-endo.cancer-pku.cn/`.

> **Core thesis**: ECs are not a passive vessel lining but a **remodeled, cancer-conserved lineage** whose compositional shifts stratify patients along orthogonal therapeutic axes — an angiogenic pole ([[endothelial_tip_cxcr4_angiogenic]], E02) predicting poor survival but **AAT benefit**, and a proinflammatory pole ([[endothelial_vein_sele_proinflammatory]], E06) predicting favorable survival and **ICB benefit**.

- **Resource**: `http://pan-endo.cancer-pku.cn/` (interactive subset browser, AUCell axis scores, deconvolution signatures).
- **Composition of the compendium**: 19 cancers × 723 T/NT samples × 575 patients; **median EC abundance in the TME ≈ 2.8%** (highest **LIHC ~6.6%**; lowest **NPC ~0.5%**).
- **Why two-round clustering**: EC scarcity (median 2.8%) plus platform variability makes single-pass clustering under-resolve tumor endothelial states; the study therefore clusters **major vascular compartments first (artery / capillary / vein / tip / lymphatic), then subsets within each compartment** — giving the `E01`–`E18` taxonomy.

## Spatial Compartments

- **Tumor core / malignant-adjacent niche**: [[endothelial_tip_cxcr4_angiogenic]] (CXCR4⁺ tip cells) dispersed through the tumor core; MERFISH co-localization with epithelial/malignant cells (**Wilcoxon p < 2.2e-16**) [r1]
- **T-cell–adjacent venous niche**: [[endothelial_vein_sele_proinflammatory]] (ICAM1⁺/SELE⁺ veins) co-localize with T cells (**p < 2.2e-16**); paired residual tests favour two distinct niches (**p = 0.019 / 0.012**) → *vessels of different states occupy orthogonal territories* [r1]
- **Arterial / capillary territories**: arterial states ([[endothelial_artery_col1a1_activated]], [[endothelial_artery_clu_low_collagen]]) and the scavenging-type capillary [[endothelial_capillary_tmem100_scavenging]]; capillaries show the **largest NT→T drop** and the sharpest cross-cancer transcriptome divergence [r1]
- **Hypoxic / oxidative-stress territory**: [[endothelial_hypoxia_mt1x_stress]] — metallothionein-high vascular state; may partly reflect organ-associated rather than purely tumor-intrinsic factors (caveat) [r1]
- **Lymphatic compartment**: [[endothelial_lyve1_lymphatic]] (`E18-lymphatics-PROX1`) — depleted in tumor, but enriched in lymph-rich organs (HNSC, cSCC) [r1]

## Cell Roster

### normal (NT) — vascular compartments
- **Tip**: `E01-tip-KDR`, `E03-tip-DNAJB1`, `E04-tip-ATP5E`, `E05-tip-STMN1` — all present in NT but **all tumor-enriched in relative terms** [r1]
- **Artery**: [[endothelial_artery_clu_low_collagen]] (`E15-arteries-CLU`, NT-enriched), `E14-arteries-DNAJB1` (stress/activated artery) [r1]
- **Capillary**: [[endothelial_capillary_tmem100_scavenging]] (`E11-capillaries-TMEM100`, NT-enriched), `E13-capillaries-RGCC` (strongly NT-enriched, residual −17), `E12-capillaries-FABP4` (tumor-enriched; BRCA) [r1]
- **Vein**: [[endothelial_vein_sele_proinflammatory]] (`E06-veins-SELE`), `E07-veins-CLU`, [[endothelial_vein_fabp4_mhc2]] (`E08-veins-FABP4`) — all **NT-enriched**; `E06/E07/E08` MHC-II-high [r1]
- **Lymphatic**: [[endothelial_lyve1_lymphatic]] (`E18-lymphatics-PROX1`) [r1]

### pan-cancer (T vs NT remodeling)
- **Expanded in tumor (T-enriched)**: [[endothelial_tip_cxcr4_angiogenic]] (`E02-tip-CXCR4`, residual **+28**) and **all other tip subsets**; `E12-capillaries-FABP4`; [[endothelial_artery_col1a1_activated]] (`E16-arteries-COL1A1`); `E09-veins-COL4A1` (unique OV abundance); [[endothelial_vein_igfbp5_ephb4]] (`E10-veins-IGFBP5`) [r1]
- **Depleted in tumor (NT-enriched)**: [[endothelial_vein_sele_proinflammatory]] (`E06`, residual **−23**), `E07-veins-CLU`, [[endothelial_vein_fabp4_mhc2]] (`E08`), [[endothelial_artery_clu_low_collagen]] (`E15`), [[endothelial_capillary_tmem100_scavenging]] (`E11`, residual **−12**), `E13-capillaries-RGCC`, [[endothelial_lyve1_lymphatic]] [r1]
- **Compartment-level net shift**: ↓ arteries, ↓ capillaries, ↓ lymphatics, ↓ hypoxia-state ECs; ↑ **tip cells** and ↑ **veins** [r1]
- **Divergent tip biology**: E02-tip-CXCR4 anchors the angiogenic pole while `E05-tip-STMN1` (cycling) is the only tip subset with **low** angiogenesis (0.085) and `E04-tip-ATP5E` carries the top collagen-formation score (0.07) — "tip" is a compartment, not a single state [r1]
- **Tumor-specific angiogenic state**: see [[endothelial_esm1_tumor_angiogenic]] — `ESM1` is a shared tip marker, but the E02 anchor is the `CXCR4/ACKR3/KDR` tip state [r1]

### pan-cancer (functional axes & clinical strata)
- **Angiogenesis axis** (AUCell): highest in tip cells — [[endothelial_tip_cxcr4_angiogenic]] top score **0.098**, conserved across cancers [r1]
- **Collagen-formation axis** (AUCell): positively coupled to angiogenesis across **all ECs** (**R = 0.49, p < 2.2e-16**) and across **cancer types** (**R = 0.6, p = 0.007**) — see [[angiogenesis_collagen_formation_coupling]] [r1]
- **Leukocyte–endothelial adhesion axis** (AUCell): highest in veins — [[endothelial_vein_sele_proinflammatory]] top score **0.43** [r1]
- **Poor-prognosis / AAT-benefit stratum**: [[endothelial_tip_cxcr4_angiogenic]]-dominated tumors (AAT-ORR **R = 0.72, p = 0.012**) [r1]
- **Favorable-prognosis / ICB-benefit stratum**: [[endothelial_vein_sele_proinflammatory]]-dominated tumors (ICB-ORR **R = 0.72, p = 0.0051**) [r1]
- **Tumor endothelial signature**: [[pan_cancer_tec_signature]] — 22 genes up in **all 4 blood vascular compartments**, 7-gene conserved core, **AUC 0.81** for TEC vs NEC [r1]
- **Organ-specific identity retained but diminished**: see [[organ_specific_ec_program_retention]] — convergence-with-retention model of vascular reprogramming [r1]

## Annotation Pitfalls

- **EC scarcity is the dominant analytic caveat**: median 2.8% of TME cells (down to ~0.5% in NPC) — subset frequencies are noisy per sample, and single-pass clustering under-resolves the `E01`–`E18` states; the paper's two-round (compartment → subset) design is the mitigation [r1]
- **Unbiased sampling, but not unbiased detection**: no prior cell sorting means *frequencies* are unbiased, yet **rare-cell capture varies by platform** (10x 3′ vs 5′ vs snRNA) and by dissociation protocol; residual integration bias is acknowledged [r1]
- **Residual integration bias**: imbalanced sample sizes across cancers/samples and platform variability remain in the integrated embedding [r1]
- **`E`-number labels are not a taxonomy**: `E02-tip-CXCR4` / `E06-veins-SELE` are compendium-internal cluster IDs; keep them in `aliases`, never as the canonical `id` [r1]
- **All tip subsets are tumor-enriched — but not all are angiogenic**: only E02 and E01 carry the highest angiogenesis scores; `E05-tip-STMN1` is cycling and low-angiogenesis — do **not** use "tip" as a synonym for "angiogenic" [r1]
- **Not every fine subset is necessarily a distinct biology**: the authors explicitly flag that it is unclear whether all `E01`–`E18` subsets have distinct functions [r1]
- **Subset resolution is required for clinical claims**: **compartment-level** (tip vs vein) signatures showed **no significant clinical association**; only subset-level abundance correlated with AAT/ICB ORR — pooling tips or veins destroys the signal (see [[e02_e06_ratio_therapeutic_selection_axis]]) [r1]
- **HEV were not resolved**: no lymph-node samples in the compendium, so [[endothelial_ackr1_hev_like]]-type HEV biology is out of scope; `E06-veins-SELE` is a *tumor* proinflammatory vein state, not a bona fide HEV [r1]
- **Borderline statistics**: E02–ICB ORR `p = 0.055`; E06 responder vs non-responder in scRNA ICB cohorts `p = 0.099` / `0.12` — directionally consistent, individually non-significant [r1]
- **Clinical heterogeneity blocks stage-modulation testing**: tumor-stage effects on subset abundance could not be formally modelled across cancers [r1]
- **Cancer-type heterogeneity in E06 prognosis**: E06-favorable in READ / THCA / KIRP / MESO but **unfavorable** in LUSC / KIRC / ESCA / HNSC — the pan-cancer "favorable" call does not hold per-cancer [r1]
- **Hypoxia state may reflect organ factors**: [[endothelial_hypoxia_mt1x_stress]] enrichment (PRAD, RCC) may track organ physiology rather than tumor-specific hypoxia [r1]
- **Spatial validation is limited**: MERFISH is derived from **public** datasets (colon, liver, melanoma, uterine; 1000×1000 ROIs), not generated in this study [r1]
- **Signature correlations are associative**: TCGA deconvolution (R ≈ 0.45–0.62 for E06 vs T-cell/CD8 signatures) and the deep-learning BEC/EC composition model support the direction but do not establish causality [r1]

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- **Registry role**: this context is the master index for the `E01`–`E18` pan-cancer TEC taxonomy; individual states live at `cell_identity` pages under [[endothelial_cell]] and must carry the `Exx-…` label in `aliases`.
- **Two poles dominate the translational payload** — angiogenesis/AAT ([[endothelial_tip_cxcr4_angiogenic]]) vs proinflammatory/ICB ([[endothelial_vein_sele_proinflammatory]]); their ratio is formalised in [[e02_e06_ratio_therapeutic_selection_axis]].
- **Assembled from public scRNA-seq**; no new sequencing was generated for the discovery layer. Spatial layer = public MERFISH; clinical layer = TCGA bulk deconvolution + Cox regression (age/gender/stage-adjusted, BH-corrected) + log-rank KM + trial ORR correlation (Pearson, 11 cancer types for AAT).
- **Analytic stack**: two-round unsupervised clustering; **AUCell** for the three functional axes (angiogenesis / collagen formation / leukocyte–endothelial adhesion); **Cytosig** for cytokine-activity inference (TGFB1, GDF11, BMP4, Activin A, WNT3A, CXCL12, VEGFA in E02); Two-sided Wilcoxon for responder vs non-responder.
- **Platform note**: public MERFISH ROIs were 1000×1000; spatial claims are ROI-scale, not single-molecule.
- **Portal**: `http://pan-endo.cancer-pku.cn/`.