---
id: circulating_cd8_mhc2_predictive_signature
type: feature
feature_kind: program
title: Baseline Circulating CD8+ MHC-II Predictive Signature (HLA-DRA/HLA-DQA1/HLA-DQB1/CD74)
aliases:
  - MHC-II signature
  - CD8 MHC-II signature
  - peripheral CD8 MHC class II score
  - HLA-DRA/HLA-DQA1/HLA-DQB1/CD74 signature
modalities: [rna, protein]
key_cells: [cd8_t_ttr_like_blood_associated]
---

# Baseline Circulating CD8+ MHC-II Predictive Signature (HLA-DRA/HLA-DQA1/HLA-DQB1/CD74)

> **Lasso-reduced 4-gene, blood-only baseline predictor** of complete vs partial response to neoadjuvant anti-PD-1 in colorectal cancer; the only element of the Chen 2024 model intended for pre-treatment patient stratification.

## Composition / Mapping

- Gene set (GO "MHC class II protein complex" derived, Lasso-reduced): **HLA-DRA, HLA-DQA1, HLA-DQB1, CD74**[r1].
- Measured on **peripheral blood CD8+ T cells at baseline (Pre)**; higher score → complete response (CR)[r1].
- Biology: CD8+ T cells expressing MHC-II are antigen-experienced `GZMK/GZMH/CCL4/IFNG`-high cells — the blood-associated arm of the [[cd8_t_ttr_like_tumor_reactive]] compartment, i.e. [[cd8_t_ttr_like_blood_associated]][r1].
- Preceding GSEA on baseline circulating Ttr-like cells: MHC class II antigen processing/presentation **up (NES 2.2–2.6)**; ECM/collagen also up (NES 2.7–2.8); translation regulator activity down[r1].

## Cross-modal Behavior

- **RNA** (`10x 3' scRNA-seq`, baseline blood): CR median score **0.19** vs PR **0.02** (P=0.022)[r1].
- **Discrimination**: CRC CR vs PR **AUC 0.798**; external **HNSCC AUC 0.743**[r1].
- **Dynamics**: CR Pre 0.20 → Post 0.08; PR Pre 0.03 → Post **0.12** (P=0.04) — i.e. PR *raises* the score during therapy[r1].
- **Protein** (`flow cytometry`, CD3+CD8+ HLA-DR MFI): CR 120 → 145 (P=0.014); PR 92 → 190 (P=0.0012)[r1].

## Specificity & Pitfalls

- **Blood-only by design**: this is not a tumor-tissue signature; the same genes in non-blood tissues were not identical across lung/breast/HNSCC[r1].
- **Directionality trap**: a *post-treatment* score rise occurs in **PR**, so the score is interpretable as a predictor **only at baseline**[r1].
- **External validation limits**: HNSCC re-analysis gave AUC 0.743 but lacked CR/PR labels, so the external test is weaker than the CRC discovery[r1].
- **Small strata**: only n=3 SD and n=22 total, and CR vs PR was classified post hoc[r1].
- **Correlational**: no mechanistic evidence that MHC-II on CD8+ T cells is causal for response[r1].

## Notes

- Complement to imaging/composition readouts ([[tme_program_tumor_enriched_nmf4]], [[tls_program_nmf2]]) that require **post-treatment tumor tissue**, which the blood signature does not.
- Related baseline blood observation: circulating `c50_Mono_FCGR3A` (non-classical monocytes) higher at baseline in favorable-regression patients[r1].
- Also correlated: responders show higher circulating CD8+ clone diversity (median ~580 vs 360 clonotypes, P=0.0058) and expanded+newly-emerged circulating clone counts tracking tumor regression (r=0.58, P=0.0069)[r1].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8