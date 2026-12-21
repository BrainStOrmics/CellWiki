---
id: cell_type_stratified_ldsc_gwas_enrichment
type: assay
title: Cell-Type-Stratified LD Score Regression + Bayesian Fine Mapping (cCRE-level heritability enrichment)
modality: chromatin
aliases: [stratified LDSC, cell-type LDSC, sLDSC cCRE enrichment, LD score regression cell type, gchromVAR-style enrichment]
---

# Cell-Type-Stratified LD Score Regression + Bayesian Fine Mapping

> Analytical pipeline that intersects **cell-type-specific cCREs** (from single-cell chromatin accessibility) with **GWAS summary statistics** to test whether trait heritability is enriched in a given cardiac cell type's regulatory elements; then fine-maps individual loci to credible variant sets[r1].

## Composition / Mapping

1. **Annotation units**: cell-type-specific cCRE sets derived from [[sci_atac_seq_polyploid_nucleus_workflow]] (e.g. per-cluster differential-accessibility peaks from the 287,415-cCRE consensus atlas)[r1].
2. **Heritability partitioning**: stratified LD score regression partitions SNP heritability across the annotation and reports a **coefficient Z-score** per cell type; significance by **FDR**[r1].
3. **Bayesian fine mapping**: variant-level posterior inclusion probabilities (PPA) computed over credible sets at GWAS loci; variants are then intersected with cell-type cCREs[r1].
4. **Comparator control**: run the same annotation against **pseudo-bulk (all-cell) heart** chromatin and against **non-cardiac tissues/endothelium** to show cell-type stratification is what creates the signal[r1].

## Cross-modal Behavior

- **Why stratifying is the whole point**: signals can be **completely invisible in pseudo-bulk heart** chromatin, where the causal cell type's cCREs are diluted by the (usually majority) cardiomyocyte peak set[r1].
- **Results in the healthy adult human heart**:

| Trait | Enriched cell type | Z | FDR |
|---|---|---|---|
| Atrial fibrillation | atrial cardiomyocyte | 5.61 | 1.9×10⁻⁶ |
| Atrial fibrillation | ventricular cardiomyocyte | 6.80 | 2.8×10⁻⁹ |
| Varicose vein | endothelial cell | 4.36 | 3.9×10⁻⁴ |
| Coronary artery disease | cardiac fibroblast | 3.29 | 1.7×10⁻² |

- **AF is enriched in BOTH atrial and ventricular cardiomyocytes** — the ventricular signal is *stronger* (Z=6.80 vs 5.61), i.e. AF heritability is not confined to the atrium[r1].
- **Varicose vein enrichment is replicated in non-cardiac endothelium**, i.e. it is a *vascular-endothelial* rather than heart-specific signal; the other traits are not enriched in noncardiac tissues or human lung[r1].
- **Fine-mapping yield**: 111 AF loci → **6,014 credible variants** → 216 with PPA > 0.1 → **38 AF variants with PPA > 10% inside cardiomyocyte cCREs**, including known `HCN4` and `SCN10A`/`SCN5A` loci[r1].

## Specificity & Pitfalls

- **Power floor — negative results are not evidence of absence**: **no heritability enrichment of heart failure** variants in any cardiac cell type, attributed to too few HF loci for LDSC[r1]. Do not report this as "HF is not genetically regulatory".
- **Annotation dependence**: enrichment inherits the cCRE-calling thresholds (peak width, accessibility cut, DA FDR) and the reference LD panel; changing the annotation changes the Z-scores.
- **Cell-type resolution ceiling**: enrichment can only be as sharp as the snATAC partition — traits whose causal cells are snATAC-unresolved (endocardium, myofibroblast) cannot be assigned from this atlas[r1].
- **Fine-mapping PPA is not causality**: credible sets are posteriors under a prior; a PPA>10% variant in a cCRE is a candidate, requiring the kind of reporter/CRISPR validation in [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]] — as done for [[kcnh2_intronic_af_enhancer_rs7789146]][r1].
- **Not the same as tier-based non-coding variant ranking**: whereas [[ad_pd_gwas_non_coding_variant_tier_framework]] orders variants into additive/constitutive **tiers** by whether they are accessible in the relevant cell type, LDSC **partitions heritability statistically** across annotations. Tiers give a per-variant ranking; LDSC gives a per-cell-type enrichment statistic. The two are complementary, not alternatives.

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- Standard practice guard: any cell-type LDSC claim should state (i) the annotation source and thresholds, (ii) the pseudo-bulk control result, and (iii) the number of trait loci available, since the HF negative here demonstrates that the last factor alone can null an analysis.