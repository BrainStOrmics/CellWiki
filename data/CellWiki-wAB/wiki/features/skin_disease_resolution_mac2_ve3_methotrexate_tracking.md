---
id: skin_disease_resolution_mac2_ve3_methotrexate_tracking
type: feature
feature_kind: program
title: Post-Methotrexate Disease Resolution Tracking — Mac2 and VE3 Decline in Parallel with EASI Improvement (12 weeks)
aliases: [methotrexate response tracking, Mac2/VE3 drug response, EASI-parallel state decline, 12-week methotrexate skin scRNA]
modalities: [rna, spatial, protein]
key_cells: [skin_macrophage_f13a1_nr4a1_mac2_lesional, endothelial_ackr1_hev_like]
---

# Post-Methotrexate Disease Resolution Tracking (Mac2 / VE3 ↔ EASI)

> In systemic-treatment follow-up, the two developmentally-derived inflammatory skin states — **Mac2** (`F13A1+`) and **VE3** (`ACKR1+`) — **both decline 12 weeks after methotrexate**, in parallel with clinical **EASI improvement**[r1].

## Composition / Mapping

- **Tracked states**:
  - **Mac2** = `F13A1+ NR4A1+ NR4A2+ KLF4+` macrophage state ([[skin_macrophage_f13a1_nr4a1_mac2_lesional]])[r1]
  - **VE3** = `SNCG+ ACKR1-hi IL6+ IL33+ SELE+ ICAM1+` venular/HEV-like endothelium ([[endothelial_ackr1_hev_like]] program)[r1]
- **Clinical axis**: **EASI** (Eczema Area and Severity Index) improvement at **12 weeks** post-methotrexate[r1]
- **Quantitative readout**: VE3 reduction reported at **p = 5.0e-2** (marginal)[r1]; Mac2 decline reported in parallel with EASI improvement[r1]
- **Rationale for expecting this**: both states carry the co-opted developmental leukocyte-migration module ([[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]]) and form the `ACKR1`–`CXCL8` recruitment niche ([[skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis]]), making them plausible surrogates of disease activity[r1]

## Cross-modal Behavior

- **RNA (`10x Genomics 3' scRNA`)**: paired lesional/clinical sampling pre- and 12-week post-methotrexate, state frequencies tracked per donor[r1]
- **Protein (`IHC`)**: `F13A` (Mac2) and `ACKR1` (VE3) validated in skin sections and used for the in situ expansion claims[r1]
- **Bulk deconvolution (`AutoGeneS`, GSE121212)**: independent bulk cohort used to corroborate the state-level changes[r1]

## Specificity & Pitfalls

- **Small, marginal statistics**: `p = 5.0e-2` for VE3 reduction sits right at the 0.05 boundary — this is a **suggestive parallel trend**, not an established pharmacodynamic biomarker[r1]
- **Parallel decline is correlation, not causation**: no mediation analysis demonstrates that Mac2/VE3 loss causes EASI improvement; methotrexate acts broadly across lymphocyte, epithelial and myeloid compartments[r1]
- **Confounded by co-medication and time**: 12 weeks of systemic therapy coincides with background clinical care; no placebo arm[r1]
- **Do not generalise the readout to other therapies**: the source study reports methotrexate follow-up only; durability and drug-class specificity are untested[r1]
- **State frequency vs absolute abundance**: scRNA-seq proportions are compositional; a decline in Mac2/VE3 fraction can partly reflect expansion of another compartment. Where bulk deconvolution is used, report absolute estimates[r1]
- **Sampling caveat**: top-reticular-dermis-only mammoplasty/biopsy blocks (see [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]])[r1]

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Registered context: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- Disease-expansion baselines that this tracking reverses: Mac2 ↑ in AD (NL p=6.3e-3; L p=6.0e-5) and psoriasis lesional (p=1.4e-6); VE3 ↑ in AD NL (p=1.3e-2)/L (p=1.5e-4) and psoriasis NL (p=1.3e-3)/L (p=6.2e-9)[r1].
- This page is the clinical-activity anchor for the "developmentally derived inflammatory states are disease-relevant" argument; see also [[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]].