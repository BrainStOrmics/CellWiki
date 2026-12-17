---
id: angiogenesis_collagen_formation_coupling
type: feature
feature_kind: program
title: Angiogenesis–Collagen Formation Coupling (Coupled EC State Transitions)
aliases:
  - angiogenesis-collagen coupling
  - coupled EC state transitions
  - angiogenesis collagen formation axis
  - collagen-formation coupling
modalities: [rna, spatial]
key_cells: [endothelial_tip_cxcr4_angiogenic, endothelial_artery_col1a1_activated, endothelial_vein_igfbp5_ephb4, endothelial_vein_sele_proinflammatory]
---

# Angiogenesis–Collagen Formation Coupling (Coupled EC State Transitions)

> A pan-cancer vascular **program-level coupling**: the endothelial **angiogenesis** score (AUCell) is **positively correlated** with the **collagen-formation** score despite **minimal gene-set overlap** between the two gene sets — i.e. endothelial angiogenic activation and endothelial matrix deposition move together as **coupled state transitions**, not as independent modules [r1]. This motivates **collagen-targeting as a complementary/alternative anti-angiogenic strategy** [r1].

## Composition / Mapping

**Three functional axes scored by AUCell on the pan-cancer EC compendium** (149,854 ECs, 19 cancers, 723 T/NT samples) [r1]:
1. **Angiogenesis** — highest in **tip cells**; [[endothelial_tip_cxcr4_angiogenic]] (E02-tip-CXCR4) carries the top score **0.098**, conserved across cancers
2. **Collagen formation** — positively coupled to angiogenesis; `E04-tip-ATP5E` carries the highest collagen-formation score (**0.07**) among tip subsets
3. **Leukocyte–endothelial adhesion** — highest in **veins**; `E06-veins-SELE` carries the top score **0.43**

**The coupling** [r1]:
- **Across all ECs**: angiogenesis vs collagen-formation **R = 0.49, p < 2.2e-16**
- **Across cancer types**: **R = 0.6, p = 0.007**
- **Gene-set overlap is minimal** — so the correlation is *not* a trivial consequence of shared genes, but evidence of **coupled state transitions** (cells that adopt an angiogenic program concurrently adopt a matrix-depositing one) [r1]

**State-level pattern** [r1]:
- **Tip cells** = highest **angiogenesis** *and* **high collagen** — the two programs co-peak in the same compartment
- **Veins** = highest **adhesion** (the third, orthogonal axis)
- **Collagen-high arterial/venous states** exist as the matrix-heavy end: [[endothelial_artery_col1a1_activated]] (`COL1A1+`, tumor-enriched) and [[endothelial_vein_igfbp5_ephb4]] (`EPHB4`-hi, collagen-hi, tumor-enriched); their **counterparts** [[endothelial_artery_clu_low_collagen]] (`CLU`-high, **collagen-low**, lowest angiogenesis, NT-enriched) show the opposite polarity — collagen polarity is a *state* property, not a compartment property [r1]

**Conserved matrix arm of the tumor program**: **heightened collagen formation is conserved in the tumor** endothelium — the collagen genes (`COL4A1` highest mean rank, plus `COL4A2`, `COL15A1`, `COL18A1`, `LAMA4`, `LAMB1`, `LAMC1`, `NID1`, `VWA1`, `SPARC`, `HTRA1`) are members of [[pan_cancer_tec_signature]] [r1]

## Cross-modal Behavior

- **RNA** (`scRNA-seq`, AUCell scores on the integrated EC embedding): the coupling is an **RNA-level, per-cell score correlation** — it does not require protein or matrix measurement [r1]
- **Component-resolved `scRNA-seq` / deconvolution**: because the collagen genes are strongly expressed by fibroblasts, pericytes and smooth-muscle cells, whole-tissue up-regulation of the collagen axis cannot be attributed to endothelium; EC-level attribution requires EC-restricted scoring or deconvolution [r1]
- **Bulk (`TCGA`)**: the angiogenic/proinflammatory signatures were correlated with TCGA bulk signatures (T-cell/CD8, **R ≈ 0.45–0.62** for the E06 arm) and validated with a deep-learning BEC/EC composition model — the coupling itself was quantified on single-cell AUCell scores, not on bulk [r1]
- **Spatial** (`MERFISH`, public ROIs: colon, liver, melanoma, uterine; 1000×1000 ROIs): provides the tissue-level frame — angiogenic CXCR4⁺ tip cells in the malignant-adjacent tumor core, ICAM1⁺ proinflammatory veins in the T-cell niche (both p < 2.2e-16) [r1]

## Specificity & Pitfalls

- **Correlation, not a shared gene set**: the coupling explicitly survives despite **minimal gene-set overlap**; but a correlation of two AUCell scores is still a **co-occurrence observation**, not a demonstrated causal dependency (no perturbation of collagen deposition was performed) [r1]
- **Two different correlation levels with two different N**: R = 0.49 is the per-cell correlation over all ECs (p < 2.2e-16); R = 0.6 is the across-cancer-type correlation on 19 cancer types (p = 0.007) — these are not interchangeable statistics [r1]
- **Matrix genes are not EC-exclusive**: `COL4A1/COL4A2`, `COL1A1`, `COL15A1`, `COL18A1`, `SPARC`, `HTRA1`, `MMP2`, `LAMC1`, `NID1` are made by fibroblasts, pericytes and VSMCs too — bulk collagen-formation signal is dominated by stroma; endothelial attribution requires EC-level data [r1]
- **"Collagen-low" is relative**: [[endothelial_artery_clu_low_collagen]] is described as *collagen-low* (not collagen-negative), and holds the **lowest angiogenesis** scores — the polarity contrast with [[endothelial_artery_col1a1_activated]] is a within-artery, relative comparison [r1]
- **`E04-tip-ATP5E` is the collagen-formation peak, not E02**: the top collagen-formation score (0.07) sits in a *metabolic* tip subset, whereas the top angiogenesis score (0.098) sits in E02 — "tip" covers both, but the two maxima are in different subsets [r1]
- **`E05-tip-STMN1` breaks the equation**: a cycling tip subset with **low** angiogenesis (0.085) shows the coupling is a tendency across the compartment, not a rule per subset [r1]
- **Therapeutic inference is a proposal**: "collagen-targeting as an alternative anti-angiogenic strategy" is an argument, not an experimental result — no anti-collagen intervention was tested here [r1]
- **Derived from public data with EC scarcity**: median EC abundance ≈ 2.8% of TME cells (highest LIHC ~6.6%, lowest NPC ~0.5%); residual integration bias (imbalanced sample sizes, platform variability in rare-cell capture) affects score estimation [r1]
- **Hypoxia state is on the low end**: [[endothelial_hypoxia_mt1x_stress]] (E17) has the lowest angiogenesis (~0.058) — high hypoxia/stress transcriptome does not equal a high angiogenic score [r1]
- **Clinical associations live at subset, not program level**: compartment-level tip/vein signatures showed **no** clinical association; only subset (E02/E06) abundances correlated with AAT/ICB response — so the coupling must not be assumed to carry prognostic weight by itself (see [[e02_e06_ratio_therapeutic_selection_axis]]) [r1]

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- **Atlas context**: [[pan_cancer_tec_atlas_li2024]]; portal `http://pan-endo.cancer-pku.cn/`.
- **Program partner**: the collagen arm is the matrix core of [[pan_cancer_tec_signature]].
- **Cell states in the coupling**: [[endothelial_tip_cxcr4_angiogenic]] (angiogenesis peak), [[endothelial_artery_col1a1_activated]] (collagen-high artery), [[endothelial_vein_igfbp5_ephb4]] (collagen-high vein), [[endothelial_vein_sele_proinflammatory]] (adhesion peak — the orthogonal axis).
- **Counter-states**: [[endothelial_artery_clu_low_collagen]] (collagen-low, lowest angiogenesis) and [[endothelial_hypoxia_mt1x_stress]] (lowest angiogenesis) anchor the low end.
- **Translational read**: the coupling is the rationale for **collagen-targeting as a complementary anti-angiogenic strategy** — and, together with the finding that tip cells are <10% of TECs in some tumors, part of the argument that targeting angiogenic tip cells alone is insufficient [r1].
- **Cross-atlas note**: the LARC cohort's ACKR1⁺ post-capillary venule ([[endothelial_ackr1_hev_like]]) carries the strongest adhesion/APC program in that cohort — an independent instance of the "veins = adhesion" arm described here.