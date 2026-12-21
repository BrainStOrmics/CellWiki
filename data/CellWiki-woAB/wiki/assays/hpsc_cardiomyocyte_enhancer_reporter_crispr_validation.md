---
id: hpsc_cardiomyocyte_enhancer_reporter_crispr_validation
type: assay
title: hPSC-CM Enhancer Validation Pipeline (reporter + CRISPR-RNP deletion + patch-clamp APD90)
modality: multiome
aliases: [hPSC-CM enhancer validation, H9 hPSC cardiomyocyte reporter assay, enhancer CRISPR deletion APD90, allele-specific luciferase hPSC-CM]
---

# hPSC-CM Enhancer Validation Pipeline

> Three-tier functional validation of a candidate cis-regulatory element in a human cardiomyocyte background: **allele-specific reporter activity → CRISPR-RNP deletion of the endogenous element → electrophysiological phenotype**. Used in Hocker 2021 to close the loop from GWAS variant to repolarization[r1].

## Composition / Mapping

1. **Cell system**: **H9-hTnnTZ-pGZ-D2** human pluripotent stem cell line, carrying a cardiac reporter[r1].
2. **Differentiation**: **Wnt-modulated monolayer** protocol — **CHIR99021 (day 0–1)**, **IWP2 (day 3–5)**; spontaneous beating appears around **day 7–8**; cardiomyocytes enriched by a **Miltenyi PSC-CM isolation** kit[r1].
3. **Tier 1 — allele-specific reporter**: enhancer fragment cloned into **pGL4.23 (`luc2` / minimal promoter)** with **TK:Renilla** as internal control; transfected at **day 15** of differentiation[r1].
4. **Tier 2 — endogenous deletion**: **paired CRISPR-Cas9 RNP** cutting around the cCRE, generating heterozygous and homozygous deletion clones; assayed at **day 25**[r1].
5. **Tier 3 — electrophysiology**: **current-clamp**, **1 Hz pacing at 35 °C**, readout **APD90** (action potential duration at 90% repolarization)[r1].
6. **Molecular readout**: RT-qPCR, normalized to **TBP**[r1].

## Cross-modal Behavior

- **Allele direction is the test**: for the KCNH2 intronic AF enhancer, the **risk G/G** allele gave **significantly weaker** reporter activity than the non-risk A/A (P < 0.001) — i.e. the regulatory effect is **loss-of-function**, matching the decreased `KCNH2` seen after endogenous deletion[r1].
- **Endogenous deletion is dose-dependent and matches reporter direction**: heterozygous and homozygous cCRE-deleted clones show a graded decrease in `KCNH2` transcript[r1].
- **Electrophysiology integrates the whole cascade**: cCRE-deleted hPSC-CMs show **significantly prolonged APD90**, the expected consequence of reduced `KCNH2`/hERG — a **LQT-like repolarization phenotype**[r1].
- **Cross-species conservation as a prior, not proof**: the same element overlaps VISTA element **hs2192**, which drives LacZ in the **mouse embryonic heart**; conservation supports but does not substitute for the human-cell reporter/CRISPR readouts[r1].
- **Developmental accessibility as a prior**: H3K27ac at the cCRE rises during hPSC-CM differentiation in step with `KCNH2` expression, marking it as a differentiation-coupled cardiac enhancer[r1].

## Specificity & Pitfalls

- **Reporter ≠ endogenous regulatory logic**: a pGL4.23 fragment tests enhancer *competence* out of context; only the CRISPR deletion tests necessity at the native locus, and only the patch clamp tests the trait-relevant consequence. Report all three tiers separately[r1].
- **hPSC-CM immaturity**: day 15–25 monolayers remain electrophysiologically immature (spontaneous beating, low `KCNJ2`/IK1); APD90 is a *relative* comparison between isogenic clones, never an absolute adult-CM measure.
- **Indel/mosaicism at CRISPR clones**: paired RNP deletion must be confirmed by genotyping both alleles; homozygous clones require clonal isolation.
- **Assay-matched normalization**: RT-qPCR is normalized to `TBP`, not to a generic housekeeping panel; changing the normalizer changes fold-change claims.
- **A single validated element is not a pathway**: e.g. [[kcnh2_intronic_af_enhancer_rs7789146]] is one of 38 AF credible variants in cardiomyocyte cCREs — the other 37 are untested[r1].
- **Variant doublets**: the fine-mapped signal at this element spans two variants in near-complete LD (`rs7789146`/`rs7789585`, combined PPA 28%) — the reporter tests the haplotype, not a single causal base.

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Apply after [[cell_type_stratified_ldsc_gwas_enrichment]] has nominated a cell-type cCRE containing a fine-mapped variant.
- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- **Transferable design note**: the strongest form of this pipeline is **isogenic allele swap** (risk vs non-risk in the same genetic background). The Hocker version used transient reporter transfections for the allelic comparison and RNP deletion for necessity — a reporter allele test on a non-isogenic background is a weaker linkage between variant and phenotype.