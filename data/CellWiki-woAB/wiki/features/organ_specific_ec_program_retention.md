---
id: organ_specific_ec_program_retention
type: feature
feature_kind: program
title: Organ-Specific EC Identity Programs (Retained, Diminished in Tumor)
aliases:
  - organ-specific EC program retention
  - retained organ vascular identity
  - convergence-with-retention model
  - organotypic EC program
modalities: [rna]
key_cells: [endothelial_hypoxia_mt1x_stress, endothelial_capillary_tmem100_scavenging, endothelial_vein_fabp4_mhc2]
---

# Organ-Specific EC Identity Programs (Retained, Diminished in Tumor)

> Endothelial cells in tumors do **not** become a uniform tumor endothelium. Organ-specific EC identity programs are **retained** in tumor but **diminished** relative to matched normal tissue (NT) — a **convergence-with-retention** model of tumor vascular reprogramming: a shared pan-cancer tumor-endothelial program [[pan_cancer_tec_signature]] is layered on top of a waning, organ-type-specific vascular identity [r1].

## Composition / Mapping

**Organ / cancer-type-specific identity programs retained in tumor (all diminished vs NT)** [r1]:

| Cancer | Retained organ-specific program |
|---|---|
| **Glioma** | Blood–brain-barrier **transporters**: `SLC2A1`, `BSG`, `SLC7A1`, `SLC7A5`, `SLC19A3`, `SLC1A1`, `SLC38A3`; barrier transcription factors **`FOXQ1`, `FOXF2`, `ZIC1`–`ZIC3`** |
| **BRCA** | `FABP4` |
| **CHOL / LIHC** | `OIT3`, `GATA4` |
| **LUAD** | `TMEM100`, `FOXF1` |
| **CRC / STAD / PAAD** | `NKX2-3` |
| **TGCT** | `NR2F1`, `NR2F2` |
| **THCA** | `RXRA`, `FOXC2`, `NR2F2` |
| **PRAD** | `ELF3` |
| **cSCC** | `RFX8` |

- **Pattern**: these are **organotypic identity** genes (barrier transporters, organ-restricted TFs) rather than tumor-specific stress genes — the tumor vasculature retains the transcriptional fingerprint of its tissue of origin [r1]
- **Direction of change**: **retained but diminished** — the programs are still detectable in tumor ECs but at lower magnitude than in matched NT [r1]
- **Counterpart program**: a **pan-cancer tumor-up program** ([[pan_cancer_tec_signature]]) is gained simultaneously — the two together constitute the convergence-with-retention model [r1]
- **Tissue-relevant markers that double as organ-program genes**: `TMEM100` (LUAD-lung; also the marker of [[endothelial_capillary_tmem100_scavenging]]) and `FABP4` (BRCA/basal; also the marker of the venous state [[endothelial_vein_fabp4_mhc2]] and the tumor-enriched capillary `E12-capillaries-FABP4`) [r1]
- **Transporter identity is the clearest case**: the glioma BBB transporter module (`SLC2A1/SLC7A1/SLC7A5/SLC19A3/SLC1A1/SLC38A3` with `FOXQ1/FOXF2/ZIC1-3`) is the largest single-cancer program in the compendium and the canonical example of retained organ identity — contrast with the organ-agnostic tumor program [r1]

## Cross-modal Behavior

- **RNA** (`scRNA-seq`, pan-cancer compendium; 149,854 ECs, 19 cancer types, 575 patients, 723 T/NT samples, **no prior cell sorting**): organ programs are derived from tumor-vs-matched-NT differential expression **within** each cancer type, then contrasted with the pan-cancer tumor program [r1]
- **Comparability to NT is the enabling feature**: because the compendium was assembled **without prior cell sorting**, EC frequencies and NT baselines are not distorted by enrichment — the "diminished vs NT" direction depends on this [r1]
- **Two-round clustering is required to see these programs**: EC scarcity in the TME (median ≈ 2.8% of cells; highest LIHC ~6.6%, lowest NPC ~0.5%) means organ-specific signals are invisible without compartment→subset resolution [r1]
- **Bulk (`TCGA`)**: the compartment-level signatures (artery / capillary / vein / tip / lymphatic) are largely superimposable across cancers and were the basis for the pan-cancer TEC signature; **subset** signatures retain the organ differences — deconvolution was used to validate composition (deep-learning BEC/EC model) rather than organ identity [r1]
- **Spatial** (`MERFISH`, public ROIs: colon, liver, melanoma, uterine): confirms that EC state territories are tissue-positioned (malignant-adjacent tip vs T-cell-adjacent vein), but does **not** directly test organ-identity retention — the organ-program claim is scRNA-only [r1]

## Specificity & Pitfalls

- **"Retained but diminished" is a relative statement, not loss**: the organ programs are still present in tumor ECs; treating them as absent (and gating tumor ECs as organ-naive) is wrong [r1]
- **Organ-identity genes are not EC-exclusive**: `FABP4` (adipocyte-like/stromal, macrophages), `TMEM100` (also in other endothelium types), `SLC2A1`/`SLC7A1`/`SLC38A3` (ubiquitous transporters) and the TFs (`FOXF1/FOXF2`, `NKX2-3`, `GATA4`, `NR2F1/2`) are expressed beyond endothelium — attribution to EC requires the pan-endothelial backbone (see [[endothelial_cell]]) [r1]
- **BBB transporter genes are also generic hypoxia targets**: `SLC2A1` (GLUT1) in particular is hypoxia-inducible in many tissues — its glioma-restriction cannot be assumed; the multi-gene transporter panel plus `FOXQ1/FOXF2/ZIC1-3` is the discriminating unit [r1]
- **Cancer-type heterogeneity is large, and the definition of "organ" here is a cancer type**: the compendium's granularity is 19 solid tumor types (e.g. CRC/STAD/PAAD share `NKX2-3`, CHOL/LIHC share `OIT3`/`GATA4`) — organ programs are therefore collinear with *lineage of origin* and with *anatomical site*, and the two cannot be separated here [r1]
- **Diminution could be confounded by subset composition**: a fall in a transporter's average expression may reflect a shift in which EC subsets are present (tip/vein expansion, capillary depletion) rather than per-cell down-regulation — the analysis does not fully separate these [r1]
- **The hypoxia state may itself be organ-driven**: [[endothelial_hypoxia_mt1x_stress]] enrichment in PRAD and RCC is explicitly flagged as possibly reflecting organ-associated rather than tumor-specific factors — the same caveat applies to other organ-biased states [r1]
- **Not every fine subset has distinct biology**: the authors flag uncertainty over whether all `E01`–`E18` states are functionally distinct, which bears on how much organ-program difference can be attributed to specific subsets [r1]
- **Residual integration bias**: imbalanced sample sizes across cancers and platform variability in rare-cell capture of rare ECs remain after integration — a per-cancer NT-vs-T comparison inherits this [r1]
- **Clinical relevance is indirect**: this feature carries no direct ORR/survival association; the clinical payload lives at the subset level ([[e02_e06_ratio_therapeutic_selection_axis]]) [r1]
- **Spatial evidence for organ retention is limited**: MERFISH was drawn from public datasets (colon, liver, melanoma, uterine) at 1000×1000 ROI resolution, not from the compendium's own samples [r1]

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- **Atlas context**: [[pan_cancer_tec_atlas_li2024]]; portal `http://pan-endo.cancer-pku.cn/`.
- **Model statement**: **convergence-with-retention** — tumor vascular reprogramming converges on a shared pan-cancer TEC program while organotypic identity persists but wanes. The gain program is [[pan_cancer_tec_signature]]; the retention program is this page.
- **State pages carrying organ-linked markers**: [[endothelial_capillary_tmem100_scavenging]] (`TMEM100`, lung scavenging-capillary-like), [[endothelial_vein_fabp4_mhc2]] (`FABP4`, BRCA-enriched NT vein).
- **Mechanistic frame**: the organ programs sit in the low-angiogenesis, NT-enriched half of the taxonomy (artery `CLU`-high/collagen-low, capillary `TMEM100`, veins `SELE`/`CLU`/`FABP4`, lymphatics) — tumor expansion of tip and vein states is the compositional driver of "diminution" (see [[angiogenesis_collagen_formation_coupling]]).
- **Why it matters**: retention of organ identity argues that the tumor vasculature is not a single homogeneous target — an anti-angiogenic or proinflammatory-EC strategy acts on a tissue-specific background, and cross-cancer transplantation of EC signatures must account for the residual organ program.