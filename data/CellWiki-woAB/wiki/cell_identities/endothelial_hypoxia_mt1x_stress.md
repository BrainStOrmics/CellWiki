---
id: endothelial_hypoxia_mt1x_stress
type: cell_identity
granularity: cell_state
title: Hypoxia/Oxidative-Stress EC (E17-hypoxia-MT1X)
aliases: [E17-hypoxia-MT1X, E17_hypoxia_MT1X, hypoxia-MT1X EC, metallothionein-high EC, hypoxia-state EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_tip_cxcr4_angiogenic, endothelial_capillary_tmem100_scavenging, endothelial_artery_col1a1_activated]
core_signature:
  rna:
    pos: [MT1X, MT1E, MT2A, UNC5B, ROBO3, PECAM1, CDH5]
    neg: [CXCR4, ACKR3, SELE, ICAM1, PROX1, PTPRC, EPCAM]
---

# Hypoxia/Oxidative-Stress EC (E17-hypoxia-MT1X)

> A **hypoxia/oxidative-stress state** of tumor endothelium defined by a metallothionein-high program (`+MT1X/+MT1E/+MT2A`) plus the netrin/slit-family guidance receptors `+UNC5B/+ROBO3`. It carries the **lowest angiogenesis AUCell score of all EC subsets (~0.058)** and is **depleted in tumor relative to normal tissue** — the opposite T/NT polarity to the tip pole[r1].

## Contexts

### Homo sapiens · Pan-cancer solid tumors (pan-cancer TEC atlas)
- **RNA** (`scRNA-seq`, 10x, unsorted public compendium; 149,854 ECs / 723 T-NT samples / 19 cancers / 575 patients): +MT1X[r1], +MT1E[r1], +MT2A[r1], +UNC5B[r1], +ROBO3[r1], +PECAM1[r1], +CDH5[r1], -CXCR4[r1], -ACKR3[r1], -SELE[r1], -ICAM1[r1], -PROX1[r1], -PTPRC[r1], -EPCAM[r1]
- **Cluster identity**: `E17-hypoxia-MT1X` — the single hypoxia-state cluster of the pan-cancer EC taxonomy, resolved as a non-compartment state in the second clustering round[r1]
- **Functional axis (`AUCell` angiogenesis)**: **~0.058** — the **minimum** across EC subsets, and lower than the cycling tip `E05-tip-STMN1` (~0.085)[r1]
- **T/NT composition**: **depleted in tumor vs normal tissue**, alongside the other depleted compartments (arteries, capillaries, lymphatics)[r1]
- **Cancer-type enrichment**: notably enriched in **PRAD** (prostate adenocarcinoma) and **RCC** (renal cell carcinoma)[r1]
- **Interpretation caveat (author-stated)**: the hypoxia state may partly reflect **cancer- or organ-associated factors** (tissue-of-origin hypoxia/stress physiology) rather than a purely tumor-driven program — do not read `E17` enrichment as a tumor-progression marker without per-cancer re-testing[r1]

## Distinguishing

- **vs [[endothelial_tip_cxcr4_angiogenic]]**: the tip state (`+CXCR4/+ACKR3/+KDR/+ESM1/+COL4A1`) is **angiogenesis-maximum, tumor-enriched, malignant-adjacent**; E17 is angiogenesis-**minimum** and **depleted** in tumor. Hypoxia is a *stress* program, not the angiogenic tip state — the two are not interchangeable despite the intuitive "hypoxia → angiogenesis" link[r1].
- **vs [[endothelial_capillary_tmem100_scavenging]]**: E11 is a capillary scavenging state (`+TMEM100/+HPGD`, complement + MHC-I high) that is likewise NT-enriched/-depleted in tumor, but its program is scavenging/organ-specific rather than metallothionein stress[r1].
- **vs [[endothelial_artery_col1a1_activated]]**: `COL1A1` marks a collagen-high arterial state that is **tumor-enriched**; E17's metallothionein module is unrelated collagen-level readout[r1].
- **vs other hypoxia-high EC annotations elsewhere**: the `MT1X`-module is a metallothionein/oxidative-stress signature, not a `HIF1A`-direct transcriptional readout; co-expression of `+UNC5B/+ROBO3` (angiogenic-suppressive guidance receptors) is consistent with the low angiogenesis score[r1].

## Annotation Pitfalls

- **Metallothioneins are a stress module, not an EC identity**: `MT1X/MT1E/MT2A` are induced by metal ions, glucocorticoids and oxidative stress across many cell types; require the `+PECAM1/+CDH5` EC backbone and `-PTPRC/-EPCAM` before naming the cell an EC state[r1].
- **Hypoxia is often a technical readout**: dissociation-induced stress signatures and tissue-of-origin differences can mimic a hypoxia state; the authors themselves flag that the hypoxia state may reflect cancer/organ-associated factors[r1].
- **`UNC5B`/`ROBO3` are guidance receptors** shared with neurons and other stromal cells — not endothelial-specific[r1].
- **Lowest angiogenesis ≠ no biology**: `~0.058` places E17 at the bottom of a 0.098-max spread, but the score is a gene-set AUCell ranking, not a functional tube-formation assay[r1].
- **Enrichment in PRAD/RCC is organ-confounded**: both are tissues with distinct baseline oxygenation and metallothionein biology; do not generalize the enrichment to other histologies[r1].
- **Depletion in tumor is compositional**: as with all residual-based claims in this atlas, imbalanced sample sizes and platform variability in rare-cell capture are acknowledged caveats[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); stress/hypoxia state of the pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Position in the atlas axes**: angiogenesis-minimum; sits at the far end of the antitumoral/angiogenic spectrum from [[endothelial_tip_cxcr4_angiogenic]].
- **Not a clinical pole**: no survival or therapy-response association is claimed for E17 in this study — the clinical payload of the atlas rests on [[endothelial_tip_cxcr4_angiogenic]] and [[endothelial_vein_sele_proinflammatory]].
- **Open question**: whether `MT1X`-high ECs are a hypoxia-responsive state of capillary ECs or an organ-restricted resident population; a spatial + per-organ re-analysis is needed.