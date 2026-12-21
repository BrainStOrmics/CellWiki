---
id: endothelial_tip_cxcr4_angiogenic
type: cell_identity
granularity: cell_state
title: CXCR4+ Tip Cell (E02-tip-CXCR4; Angiogenic Pole)
aliases: [E02-tip-CXCR4, tip-CXCR4, CXCR4+ tip cell, E02_tip_CXCR4, CXCR4+ ACKR3+ tip EC, angiogenic tip EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_esm1_tumor_angiogenic, endothelial_artery_col1a1_activated, endothelial_hypoxia_mt1x_stress, endothelial_vein_sele_proinflammatory]
core_signature:
  rna:
    pos: [CXCR4, ACKR3, KDR, ESM1, COL4A1, PECAM1, CDH5]
    neg: [SELP, SELE, ICAM1, VCAM1, PTPRC, EPCAM, PROX1]
  protein:
    pos: [CD31, CD144]
    neg: [CD45]
---

# CXCR4+ Tip Cell (E02-tip-CXCR4; Angiogenic Pole)

> The **angiogenic pole** of the pan-cancer tumor endothelial cell (TEC) taxonomy: a tip-cell state defined by `+CXCR4/+ACKR3/+KDR/+ESM1/+COL4A1` on a pan-endothelial backbone, carrying the **highest angiogenesis AUCell score of all EC subsets (0.098, conserved across 19 cancers)**, tumor-enriched, spatially apposed to malignant epithelium, and the single TEC subset whose abundance predicts **poor overall survival** and **anti-angiogenic therapy (AAT) response**[r1].

## Contexts

### Homo sapiens · Pan-cancer solid tumors (pan-cancer TEC atlas)
- **RNA** (`scRNA-seq`, 10x, unsorted public compendium; 149,854 ECs / 723 T-NT samples / 19 cancers / 575 patients): +CXCR4[r1], +ACKR3[r1], +KDR[r1], +ESM1[r1], +COL4A1[r1], +PECAM1[r1], +CDH5[r1], -SELP[r1], -SELE[r1], -ICAM1[r1], -VCAM1[r1], -PTPRC(CD45)[r1], -EPCAM[r1], -PROX1[r1]
- **Protein** (pan-endothelial gating on the same backbone; no tip-specific antibody in the MERFISH panel): +CD31[r1], +CD144[r1], -CD45[r1]
- **Cluster identity**: `E02-tip-CXCR4` — the top-scoring member of the five tip subsets (`E01-tip-KDR`, `E02-tip-CXCR4`, `E03-tip-DNAJB1`, `E04-tip-ATP5E`, `E05-tip-STMN1`) resolved by two-round unsupervised clustering (major compartment → within-compartment) [r1]
- **Functional axis (`AUCell` angiogenesis)**: **0.098**, the maximum across all EC subsets, and conserved in every cancer type analyzed[r1]
- **Cross-check on the others**: `E05-tip-STMN1` (cycling tip) is the only tip subset with *low* angiogenesis (~0.085), so the "tip = angiogenic" equation is not automatic — score, don't assume[r1]
- **Collagen axis**: high collagen-formation score, consistent with the pan-cancer angiogenesis↔collagen coupling (see [[angiogenesis_collagen_formation_coupling]])[r1]
- **Cytokine program (`Cytosig`)**: TGFB1, GDF11, BMP4, Activin A, WNT3A, CXCL12, VEGFA activity — i.e. a **TGFβ/BMP/WNT + CXCL12** microenvironment; **lacks IL / IFN inflammatory signalling**, which is the sharpest contrast with the venous pole [[endothelial_vein_sele_proinflammatory]][r1]
- **T/NT composition (`residual`)**: **+28** tumor-enriched — one of the strongest tumor-positive residuals in the atlas, matching the compartment-level rule that **tip cells and veins expand NT→T** while arteries, capillaries, lymphatics and hypoxia-state ECs fall[r1]
- **Stage dynamics**: frequency **rises early→late stage** in most cancers (shown for LIHC, SKCM, KIRP); the exception is PAAD, where the late-stage rise is already maximal[r1]

### Homo sapiens · Tumor core (MERFISH spatial validation: colon, liver, melanoma, uterus)
- **Spatial** (`MERFISH`, 1000×1000 µm ROIs): CXCR4⁺ tip ECs are **dispersed through the tumor core** and co-localize with epithelial/malignant cells — **Wilcoxon p < 2.2 × 10⁻¹⁶**; the paired residual test confirms the malignant-adjacent niche (p = 0.019)[r1]
- **Orthogonality**: this niche is **territorially distinct** from the T-cell-adjacent `ICAM1`⁺ venous niche (p = 0.012) — i.e. **vessels of different states occupy orthogonal territories** rather than being interleaved[r1]

### Homo sapiens · Pan-cancer bulk cohorts (TCGA survival / trial-response correlation)
- **Survival** (`Cox`, age/gender/stage-adjusted, BH-corrected): high E02 abundance → **poor overall survival**, pooled **HR 1.45 (95% CI 1.18–1.77)**; significant per-cancer KM in **STAD (p = 0.00039)**, **KIRP (p = 0.00011)**, **LIHC (p = 0.0093)**[r1]
- **AAT response** (Pearson correlation of subset abundance with ORR, 11 cancers): **positive, R = 0.72, p = 0.012** — E02-dominated tumors are the ones that benefit from anti-angiogenic therapy[r1]
- **ICB response**: **negative trend, R = −0.54, p = 0.055** (borderline — treat as a trend, not a validated association)[r1]
- **Ratio readout**: the **E06:E02** balance is favorable for OS (**pooled HR 0.75, 0.59–0.96**); see [[e02_e06_ratio_therapeutic_selection_axis]][r1]

## Distinguishing

- **vs [[endothelial_esm1_tumor_angiogenic]]**: `ESM1` is a **shared** tip/angiogenic marker and that page is anchored on `ESM1` in a single-tumor (vestibular schwannoma) VEGFA-driven setting; the anchor here is the **CXCR4/ACKR3/KDR tip-state** with pan-cancer conservation and the clinical AAT/ICB associations. Keep the two pages distinct and cross-linked; do not merge on the basis of `ESM1` alone[r1].
- **vs [[endothelial_vein_sele_proinflammatory]]**: the opposite pole — `+SELE/+ICAM1/+VCAM1/+CCL2`, MHC-II high, top leukocyte-adhesion score, T-cell-adjacent, NT-enriched, **favorable** OS; E02 is `-SELE/-ICAM1`, lacks inflammatory signalling, and is **adverse**[r1].
- **vs [[endothelial_artery_col1a1_activated]]**: `COL1A1` marks the collagen-high *arterial* state (`+JAG1/+EFNB2/+HEY1/+HES1`), while E02 carries **basement-membrane `COL4A1`**, not fibrillar collagen, plus `CXCR4/ACKR3/KDR`[r1].
- **vs [[endothelial_hypoxia_mt1x_stress]]**: the metallothionein-high hypoxia subset (`MT1X/MT1E/MT2A`, `UNC5B/ROBO3`) has the **lowest** angiogenesis (~0.058) and is **depleted** in tumor — a hypoxia *state* that is not the same thing as the tip state[r1].
- **vs [[endothelial_lyve1_lymphatic]]**: lymphatic ECs are `+PROX1/+LYVE1/+CCL21` (`CL:0002138`) and are depleted NT→T; E02 is blood-vascular and `-PROX1/-LYVE1`[r1].
- **vs [[endothelial_cxcl12_perivascular]]**: `CXCL12` is an *input* here (Cytosig `CXCL12` activity, i.e. the CXCL12–CXCR4 axis acting on the tip cell), whereas the `Endo-CXCL12` state is defined by endothelial `CXCL12` transcription and is uncoupled from the effector axis[r1] — the shared token is the ligand–receptor pair, not the cell identity.

## Annotation Pitfalls

- **`CXCR4` is not EC-specific**: it is high in lymphocytes, monocytes and many malignant cells; gate the tip state on `+PECAM1/+CDH5/+KDR` with `-PTPRC/-EPCAM` before reading `CXCR4`[r1].
- **`ACKR3` (= CXCR7) is a scavenger receptor for CXCL12** and is often co-listed with `CXCR4`; do not treat the pair as two independent lineage markers — they describe the same CXCL12-axis tip program[r1].
- **Tip cells are a minor fraction**: all five tip subsets plus E02 being "<10% of TECs in some tumors" is the stated reason a tip-cell-directed therapy alone is insufficient; do not convert the impressive angiogenesis score into a claim of numerical dominance[r1].
- **Angiogenesis score ≠ all tip cells**: E05-tip-STMN1 (cycling) has low angiogenesis; conversely `E04-tip-ATP5E` tops the collagen axis. Always report the subset id, not just "tip"[r1].
- **Residual enrichment is a compositional statistic**: the +28 residual comes from an unsorted, imbalanced public compendium with platform variability in rare-cell capture; residual integration bias is an acknowledged caveat, so treat effect sizes as rank-order evidence[r1].
- **Borderline ICB association**: p = 0.055 with R = −0.54 across ~11 trial-linked cancer types is a **trend**; the AAT association (p = 0.012) is the stronger of the two[r1].
- **Compartment-level collapse destroys the signal**: tip/vein-level (compartment) signatures showed **no** significant clinical association — the clinical associations exist only at subset resolution. Any pipeline that merges `E01`–`E05` into "tip" for a biomarker readout is not reproducing this result[r1].
- **Hypoxia attribution**: `HIF`-driven programs are shared with [[endothelial_hypoxia_mt1x_stress]]; the authors note hypoxia-state EC identity may partly reflect organ- or cancer-associated factors, so a `hypoxia+` EC annotation is not interchangeable with the tip annotation[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); tip/angiogenic pole of the pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Clinical role**: adverse-prognosis pole; the numerator of the proposed E02:E06 AAT-vs-ICB selection axis ([[e02_e06_ratio_therapeutic_selection_axis]]).
- **Coupling**: high angiogenesis + high collagen → [[angiogenesis_collagen_formation_coupling]]; tumor-up signatures overlap the shared TEC program ([[pan_cancer_tec_signature]]).
- **Spatial pole**: malignant-cell-adjacent (tumor core) — the mirror image of the T-cell-adjacent venous pole.
- **Open question**: whether `E02-tip-CXCR4` converts to the stalk/arterial states along a real lineage trajectory, or is a stable per-tumor-zone state; the atlas is a static snapshot (no lineage tracing, no pseudotime causality).