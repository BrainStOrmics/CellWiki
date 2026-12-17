---
id: kcnh2_intronic_af_enhancer_rs7789146
type: feature
feature_kind: motif_region
title: KCNH2 Second-Intron Atrial-Fibrillation Enhancer (rs7789146 / rs7789585)
aliases: [rs7789146, rs7789585, KCNH2 intronic enhancer, hERG intronic AF enhancer, hs2192, KCNH2 cCRE]
modalities: [chromatin, rna, protein]
key_cells: [ventricular_cardiomyocyte, atrial_cardiomyocyte]
---

# KCNH2 Second-Intron Atrial-Fibrillation Enhancer (rs7789146 / rs7789585)

> The study's flagship variant-to-function axis: a cardiomyocyte cCRE in the **second intron of KCNH2** (hERG) carrying two fine-mapped AF variants, whose deletion reduces `KCNH2` and prolongs the action potential[r1].

## Composition / Mapping

- **Element**: a **cCRE in intron 2 of KCNH2**, **coaccessible with the KCNH2 promoter** (Cicero link, within the ±250 kbp coaccessibility range)[r1].
- **Variants**: **rs7789146** and **rs7789585**, in near-complete LD, with a **combined posterior inclusion probability (PPA) of 28%** from Bayesian fine mapping of an AF GWAS locus[r1].
- **Prior annotation**: the element overlaps **VISTA element hs2192**, which drives **LacZ in the mouse embryonic heart** — conservation evidence predating the human data[r1].
- **Developmental chromatin**: **H3K27ac at this cCRE rises during hPSC-cardiomyocyte differentiation**, tracking `KCNH2` expression and marking a differentiation-coupled cardiac enhancer[r1].
- **Position in the fine-mapping cascade**: 111 AF loci → 6,014 credible variants → 216 with PPA > 0.1 → **38 variants with PPA > 10% inside cardiomyocyte cCREs** (including `HCN4` and `SCN10A`/`SCN5A` loci); this element is one of the 38[r1].

## Cross-modal Behavior

- **Chromatin → expression (allelic direction)**: at **day 15** hPSC-CMs, the **risk G/G** haplotype drives **significantly weaker** pGL4.23 luciferase activity than the non-risk A/A (P < 0.001) — a **loss-of-function regulation** direction[r1].
- **Chromatin → expression (endogenous necessity)**: **paired CRISPR-Cas9 RNP deletion** of the cCRE in day-25 hPSC-CMs causes a **dose-dependent decrease in KCNH2 transcript** (heterozygous and homozygous clones; RT-qPCR normalized to `TBP`)[r1].
- **Expression → electrophysiology**: cCRE-deleted hPSC-CMs show **significantly prolonged APD90** (current-clamp, 1 Hz pacing, 35 °C) — the expected hERG loss-of-function / **LQT-like repolarization phenotype**[r1].
- **Chamber context**: `KCNH2` is expressed primarily in **atrial and ventricular cardiomyocytes** in this atlas, yet the AF heritability enrichment is **stronger in ventricular than atrial cardiomyocytes** (Z=6.80 vs 5.61) — see [[cell_type_stratified_ldsc_gwas_enrichment]] and [[chamber_da_ccre_asymmetry_atrial_ventricular]][r1].
- **Validation pipeline**: [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]].

## Specificity & Pitfalls

- **Not a single causal base**: the credible set contains **two variants in LD** (`rs7789146`/`rs7789585`) with a combined PPA of 28%. The reporter and deletion experiments test the **element and haplotype**, not which base is causal; the residual 72% posterior mass sits on other variants in the credible set[r1].
- **PPA 28% is a posterior, not a validation**: the fine-mapping prior (LD structure, locus size) drives this number; the functional assays are what upgrade it to "causal element".
- **Allelic reporter ≠ isogenic**: the allelic comparison was made with transient reporter transfections, not an isogenic allele swap of the endogenous locus, so a haplotype effect on regulatory activity cannot be entirely separated from construct/transfection variance[r1].
- **Immature hPSC-CM**: day 15–25 monolayers are electrophysiologically immature; **APD90 prolongation is a relative, within-clone comparison**, not an absolute adult-CM measure, and the cells are mostly ventricular-like rather than an atrial model — relevant because AF is an atrial disease[r1].
- **In vivo support is mouse embryonic LacZ (hs2192) only**: no human endocardial/atrial in vivo enhancer test in this study.
- **Do not use as a gene-level marker**: this is a *regulatory* feature of `KCNH2`; `KCNH2` expression in a chamber is not evidence that this enhancer is active in that chamber.

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- Companion assay: [[hpsc_cardiomyocyte_enhancer_reporter_crispr_validation]], [[cell_type_stratified_ldsc_gwas_enrichment]].
- **Transferable workflow**: GWAS locus → cell-type cCRE (fine-mapped credible set) → conserved enhancer prior (VISTA) → differentiation-coupled H3K27ac → allele-specific reporter → endogenous CRISPR deletion → patch-clamp phenotype. Each step narrows which of the 38 candidate AF variants is *functionally* causal[r1].