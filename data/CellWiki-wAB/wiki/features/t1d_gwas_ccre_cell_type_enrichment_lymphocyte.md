---
id: t1d_gwas_ccre_cell_type_enrichment_lymphocyte
type: feature
feature_kind: program
title: T1D GWAS cCRE Cell-Type Enrichment — Lymphocyte Dominance
aliases:
- T1D cCRE enrichment
- T1D GWAS chromatin enrichment
- T1D heritability cell type enrichment
modalities:
- chromatin
key_cells:
- naive_t_cell_chromatin_t1d_enriched
- memory_cd8_t_cell_chromatin_rorc
- cd4_treg_tnfrsf9
- adaptive_nk_cell_chromatin
- plasmacytoid_dendritic_cell
- pancreatic_beta_cell
- pancreatic_acinar_cell_reg1a
- pancreatic_ductal_cell_cftr
---

# T1D GWAS cCRE Cell-Type Enrichment — Lymphocyte Dominance

> The central statistical read-out of the Chiou 2021 atlas: **T1D risk concentrates in lymphocyte chromatin**, with a secondary but real pancreatic parenchymal signal and **no enrichment in pancreas-resident immune cells**[r1].

## Composition / Mapping

**Fine-mapped credible-set overlap with cell-type-specific cCREs** (per-cluster Z, FDR)[r1]:

| Cluster | Z | FDR |
|---|---|---|
| [[naive_t_cell_chromatin_t1d_enriched]] | **5.57** | 2.26×10⁻⁵ |
| [[memory_cd8_t_cell_chromatin_rorc]] | 4.80 | — |
| activated CD4+ T | 4.62 | — |
| cytotoxic CD8+ T | 4.49 | — |
| [[adaptive_nk_cell_chromatin]] | 3.50 | — |
| [[cd4_treg_tnfrsf9]] | 3.26 | — |
| pancreatic CD8+ T | 0.65 | 1.0 |
| [[pancreatic_resident_macrophage_c1qb]] | **−0.56** | 1.0 |

**Cell-type-specific cCRE ln-enrichment** (a separate, complementary read-out)[r1]: activated CD4+ T **4.25** · cytotoxic CD8+ T **4.04** · [[plasmacytoid_dendritic_cell]] **4.00** · classical monocyte **3.78** · INS-high [[pancreatic_beta_cell]] **3.58** · [[pancreatic_acinar_cell_reg1a]] **3.35** · [[pancreatic_ductal_cell_cftr]] **3.28**.

**Control GWAS specificity** (the same cCRE set, different traits)[r1]:
- **Other autoimmune diseases** → enrich **lymphocyte** cCREs.
- **T2D and glycemic traits** → enrich **pancreatic endocrine, acinar and ductal** cCREs.

That inversion is the load-bearing control: the tissue split is a property of *the disease*, not of the cCRE collection.

## Cross-modal Behavior

- **Chromatin-only read-out**: this is an enrichment of *accessible chromatin* at credible-set variants — it identifies the cell type whose **regulatory elements** harbour risk, not the cell type that is destroyed[r1].
- **Not a GWAS of expression**: MAGMA-style expression-set enrichment is a different layer; here the unit is a cCRE, and specificity is what carries information (most cCREs are shared across clusters)[r1].
- **Cell-type-specificity is required**: **75% of signals** land in *some* cCRE, so only the **specific** subset discriminates — see [[chou2021_t1d_ccre_variant_annotation]][r1].

## Specificity & Pitfalls

- **"T-cell disease" is an over-read**: the ranking is *enrichment*, not exclusivity. Exocrine cCREs also carry credible-set variants and a directional test ties them to pancreatic disease risk — see [[pancreatic_exocrine_intrinsic_t1d_risk_model]][r1].
- **Negative result in pancreas-resident immune cells is not "no immune involvement"**: Z=0.65 / −0.56 for pancreatic CD8+ T and macrophages says these clusters' *specific* cCREs carry no excess credible variants — unlike their circulating counterparts. It does not say islet-infiltrating T cells are irrelevant to pathogenesis[r1].
- **Circulating ≠ tissue-resident**: the same nominal cell type (CD8+ T) is strongly enriched in blood and null in pancreas-resident. Never transfer a PBMC enrichment to a tissue-resident cluster of the same name[r1].
- **ln-enrichment and Z-score rank different things**: pDC (4.00) and classical monocytes (3.78) rank high on ln-enrichment despite not topping the Z list; report which statistic is quoted[r1].
- **Assay confound**: pancreas = sci-ATAC-seq, PBMC = 10x scATAC; Harmony regresses assay, but platform differences remain a caveat for cross-tissue ranking[r1].
- **Donors are non-diabetic**: this is a regulatory prior, not a disease-state measurement[r1].
- **fine-mapping granularity**: median credible set = 31 variants, so per-signal cCRE assignment is rarely a single-variant statement[r1].

## References

- [r1] Chiou, J., Geusz, R. J., Okino, M.-L., Han, J. Y., Miller, M., Melton, R., ... & Gaulton, K. J. (2021). Interpreting type 1 diabetes risk with genetics and single-cell epigenomics. Nature, 594(7863), 398-402. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **GWAS arm**: 520,580 European-ancestry samples (18,942 cases / 501,638 controls); 92 loci / **136 credible signals**; 448,142 cCREs across 28 clusters, 25,436 cell-type-specific[r1].
- **Genetic correlations** situate the lymphocyte dominance: RA rg=0.44, SLE 0.35, ulcerative colitis −0.18; T2D only 0.10, fasting insulin 0.18[r1].
- Companion context: [[chiou2021_t1d_gwas_snatac_pancreas_pbmc]].
- Companion features: [[chou2021_t1d_ccre_variant_annotation]], [[pancreatic_exocrine_intrinsic_t1d_risk_model]].
- Sibling method precedent (same statistical idea, different trait): [[cell_type_stratified_ldsc_gwas_enrichment]].