---
id: e06_ratio_therapeutic_selection_axis
type: feature
feature_kind: program
title: "E02-tip-CXCR4 : E06-veins-SELE Ratio as AAT vs ICB Selection Biomarker"
aliases:
  - E02:E06 ratio
  - E06:E02 ratio
  - TEC balance axis
  - angiogenic-proinflammatory EC balance
  - AAT vs ICB selection axis
modalities: [rna, spatial]
key_cells: [endothelial_tip_cxcr4_angiogenic, endothelial_vein_sele_proinflammatory]
---

# E02-tip-CXCR4 : E06-veins-SELE Ratio as AAT vs ICB Selection Biomarker

> A **proposed cellular biomarker of therapy selection**: the balance between the two tumor endothelial poles — angiogenic **E02-tip-CXCR4** and proinflammatory **E06-veins-SELE** — stratifies benefit along **orthogonal** axes: **high E02/low E06 → anti-angiogenic therapy (AAT)**; **low E02/high E06 → immune checkpoint blockade (ICB)** [r1]. Critically, the signal exists **only at subset resolution** — compartment-level (tip vs vein) signatures show **no** clinical association [r1].

## Composition / Mapping

**The two poles** [r1]:
- **Numerator for AAT — E02-tip-CXCR4**: `CXCR4/ACKR3/KDR/ESM1/COL4A1`; top angiogenesis AUCell score **0.098**; T-enriched (residual **+28**); malignant-cell-adjacent
- **Numerator for ICB — E06-veins-SELE**: `SELE/ICAM1/VCAM1/CCL2`, MHC-II-high (`HLA-DMA/DMB/DOA/DPA1/DPB1/DQA1/DRA/DRB1/DRB5`); top leukocyte–endothelial adhesion AUCell score **0.43**; NT-enriched (residual **−23**); T-cell-adjacent

**Clinical wiring (subset abundance vs trial ORR, Pearson, 11 cancer types for AAT)** [r1]:

| Endpoint | **E02 (angiogenic)**: | **E06 (proinflammatory)** |
|---|---|---|
| **AAT ORR** | **+R = 0.72, p = 0.012** | **R = −0.63, p = 0.037** |
| **ICB ORR** | R = −0.54, p = 0.055 (negative trend) | **+R = 0.72, p = 0.0051** |
| **OS** | poor, pooled **HR 1.45 (1.18–1.77)** | favourable; **E06:E02 ratio pooled HR 0.75 (0.59–0.96)** |

- **Reading the ratio**: high **E06:E02** ratio → favorable OS (pooled HR **0.75**, 0.59–0.96); KM better in three queried cancers (p = 0.017 / 0.0017 / 0.00013) [r1]
- **Mechanistic interpretation**: proinflammatory E06 ECs are **collaterally inhibited by AAT** — an E06-rich tumor may therefore fare *worse* on anti-angiogenic therapy, explaining the negative E06–AAT-ORR correlation [r1]
- **E06 as the AAT–ICB crossroad**: E06 is positioned as the candidate target to overcome **vasculature-associated T-cell exclusion** — the same subset that marks ICB benefit is the one lost under AAT [r1]
- **Stage dynamics mirror the ratio**: E02 ↑ early→late; E06 ↓ early→late and depleted NT→T, declining further with progression — so the ratio drifts **toward E02** in advanced disease [r1]
- **Spatial orthogonality** (`MERFISH`, public ROIs): E02 in the malignant-adjacent tumor core vs E06 (ICAM1⁺ veins) in the T-cell niche — paired residual tests **p = 0.019 / 0.012**, i.e. the two poles are anatomically separable [r1]

## Cross-modal Behavior

- **RNA** (`scRNA-seq`, pan-cancer compendium; 149,854 ECs / 19 cancers / 723 T/NT samples, **no prior sorting**): subset abundances are the input; two-round clustering (compartment → subset) is what makes the E02/E06 split available [r1]
- **Compartment-level signatures FAIL**: **tip vs vein compartment signatures showed NO significant clinical association** — the clinical signal is subset-specific, so any bulk or compartment-level proxy must be re-derived at the E02/E06 level [r1]
- **Bulk / TCGA deconvolution**: E06 signature correlates with T-cell / CD8 signatures (**R ≈ 0.45–0.62**, the strongest of the EC subsets); an independent **deep-learning–based BEC/EC composition deconvolution** confirms the favorable-prognosis direction of E06 [r1]
- **ICB scRNA cohorts**: responders show **higher E06 frequency** — NR 0.9 vs R 1.0 (**p = 0.099**) and NR 1.15 vs R 1.45 (**p = 0.12**) [r1]
- **Bulk AAT non-responders**: **higher E06 signature** — 0.62 vs 1.1 (**p = 0.052**) and 0.56 vs 0.88 (**p = 0.016**) [r1]
- **Spatial** (`MERFISH`, colon/liver/melanoma/uterine, 1000×1000 ROIs): niche separation of the two poles (p < 2.2e-16 for each co-localization; residual tests p = 0.019 / 0.012) [r1]
- **Survival** (TCGA, Cox age/gender/stage-adjusted, BH-corrected; log-rank KM): E02 pooled HR **1.45 (1.18–1.77)**; E06:E02 ratio pooled HR **0.75 (0.59–0.96)** [r1]

## Specificity & Pitfalls

- **Subset resolution is mandatory**: pooling into compartment-level tip/vein signatures **abolishes** the association — the single most important caveat of this biomarker [r1]
- **Borderline p-values**: E02–ICB **p = 0.055**; scRNA ICB responder vs non-responder **p = 0.099 / 0.12**; bulk AAT **p = 0.052** — directional consistency across cohorts, but individually non-significant on one arm of each test [r1]
- **Cancer-type heterogeneity in E06 prognosis**: E06 is favorable in **READ / THCA / KIRP / MESO** but **unfavorable** in **LUSC / KIRC / ESCA / HNSC** — the pan-cancer favorable call does not hold per-cancer, so the ratio should not be applied uniformly [r1]
- **Ecological correlation**: the ORR associations are **Pearson correlations of trial-level ORR vs cohort-level subset abundance** — an aggregate, cancer-type-level relationship, not a validated per-patient predictive biomarker; no per-patient AAT/ICB randomisation was analysed [r1]
- **HEV biology is unresolved**: **no lymph-node samples** in the compendium, so the interrogated veins are tumor post-capillary/venous states, not bona fide HEV; the E06 ⊣ AAT / E06 ↔ ICB positioning rests on an unmeasured HEV compartment [r1]
- **Targeting tip cells alone is insufficient**: tip cells are **<10% of TECs in some tumors**, so an E02-directed (anti-angiogenic) strategy has a quantitatively limited target — part of the argument for E06-directed or collagen-directed alternatives [r1]
- **Residual integration bias**: imbalanced sample sizes across cancers and platform variability in rare-cell capture remain; with median EC abundance ≈ 2.8% of TME cells (down to ~0.5% in NPC), subset frequencies are noisy [r1]
- **Clinical heterogeneity prevented stage-modulation testing**: stage effects could not be formally modelled across the pan-cancer cohort, though E02 ↑ and E06 ↓ with stage [r1]
- **Spatial validation is public-data derived**: MERFISH evidence comes from public ROI datasets, not from samples co-assayed in this compendium [r1]
- **Not every fine subset is proven distinct**: the authors flag uncertainty over whether all `E01`–`E18` states have distinct biology; the E02/E06 poles are the two with the strongest functional and clinical support [r1]
- **`E02`/`E06` are compendium labels**: the ratio is defined on **cluster abundance**, not on a clinically deployable staining panel; no IHC/flow assay is offered [r1]

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- **Atlas context**: [[pan_cancer_tec_atlas_li2024]]; portal `http://pan-endo.cancer-pku.cn/`.
- **Pole pages**: [[endothelial_tip_cxcr4_angiogenic]] (E02) and [[endothelial_vein_sele_proinflammatory]] (E06).
- **Bulk proxy**: [[pan_cancer_tec_signature]] supplies the signature-level readout used in the TCGA deconvolution and AAT non-responder comparisons.
- **Mechanistic backdrop**: the collagen-forming arm ties E02 to matrix deposition — [[angiogenesis_collagen_formation_coupling]]; organ identity retained-but-diminished is [[organ_specific_ec_program_retention]].
- **Cross-atlas relation**: E06-veins-SELE is **distinct** from [[endothelial_ackr1_hev_like]] (ACKR1⁺ post-capillary venule in LARC; HEV-like program, `CHST4`—negative) — the two overlap in the adhesion/recruitment module (`SELE`/`ICAM1`) but are defined in different atlases, and this compendium has no lymph-node samples.
- **Cross-atlas relation**: E02-tip-CXCR4 is **distinct** from [[endothelial_esm1_tumor_angiogenic]] (`ESM1` is a shared tip marker; E02's anchor is the `CXCR4/ACKR3/KDR` tip state) [r1].
- **Proposed, not validated**: the E02:E06 ratio is a **hypothesis-generating cellular biomarker** from an integrative re-analysis of public data; prospective validation in randomised AAT/ICB cohorts is required [r1].