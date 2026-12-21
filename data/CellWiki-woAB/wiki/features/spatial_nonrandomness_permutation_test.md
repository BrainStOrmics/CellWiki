---
id: spatial_nonrandomness_permutation_test
type: feature
feature_kind: program
title: Spatial Non-Randomness Test (pairwise transcript-distance permutation, spatially variable gene calling)
modalities: [spatial]
aliases: [spatial non-randomness, spatially variable gene test, transcript-distance permutation test, SV gene calling]
key_cells: []
---

# Spatial Non-Randomness Test

> Custom Matlab framework that calls **spatially variable genes** by comparing an observed distribution of **pairwise transcript-to-transcript distances** against **1,000 permutations**. Introduced with [[slideseqv2_spatial]]; it is the gate that defines the spatially-variable gene sets used for all downstream spatial-latent-time analysis.

## Composition / Mapping

- **Statistic**: for a given gene's transcripts, take all pairwise distances between transcript positions on the puck; compare to the distribution obtained by permuting transcript positions 1,000 times. A gene whose transcripts are *closer together than chance* is spatially non-random[r1].
- **Inclusion thresholds**: **p ≤ 0.005** and **≥1 transcript on ≥10 beads** — the second criterion prevents single-bead hyper-abundant genes (rRNA-like, ambient) from dominating[r1].
- **Implementation**: bespoke Matlab code in the paper's analysis; not part of the public `slideseq-tools` release described in [[open_source_slideseq_tools_pipeline]][r1].
- **Output**: a per-gene boolean; spatially non-random gene sets of **1,349 genes** in the E15.5 neocortex and **>1,000 genes** in the E12.5 eye[r1].

## Cross-modal Behavior

- **Spatial ↔ trajectory**: the non-randomness call is the denominator for the latent-time correlation analysis — **1,043 / 1,349** non-random genes correlate with the spatial [[scvelo_latent_time]] surface (pFDR < 0.005), capturing 76.5% of scVelo and 75.6% of [[monocle3_pseudotime]] trajectory genes[r1].
- **Spatial ↔ compartment**: in the adult CA1 hippocampus the same logic separates **soma-restricted** (stratum pyramidale) from **dendrite-enriched** transcripts, yielding the 213-gene program of [[dendritic_mrna_localization_ca1]].
- **Spatial ↔ disease**: the spatially non-random gene set (plus LT correlation) is what DD risk genes were intersected against, giving the 1.87× enrichment in [[dd_risk_gene_spatial_latent_time_enrichment]].
- **Spatial ↔ assay depth**: because transcripts are the unit of testing, a 10× capture gain ([[slide_seq_capture_efficiency_scaling]]) increases both the number of genes passing and the power per gene; results are not comparable across Slide-seq versions without the threshold restated.

## Specificity & Pitfalls

- **Not a variance/autocorrelation test**: this is not Moran's I / SpatialDE style autocorrelation — it tests *pairwise-distance aggregation of transcripts of one gene*, which is why the ≥10-bead filter and p ≤ 0.005 cut-off are the operative definitions. A gene can be spatially non-random while having no cell-type identity (broadly expressed, positionally graded)[r1].
- **Permutation framework is fit to bead geometry**: permutations assume transcripts are exchangeable over the observed bead layout; tissue-edge beads and rare tissue areas can bias the null. No correction for multiple testing across genes is described in the primary text (5‰ per-gene threshold is used instead)[r1].
- **Beware the "spatially variable ⇒ cell-type marker" inference**: dendritic-localized genes in CA1 are explicitly *depleted* for CA1-vs-other-pyramidal markers (Wilcoxon p < 0.05) — spatial structure can be compartmental rather than cellular ([[dendritic_mrna_localization_ca1]])[r1].
- **Threshold re-use**: downstream counts (1,043, 1,349, 213) are tied to these exact thresholds; quoting them with different filters is unsupported[r1].

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6

## Notes

- Applied to the arrays catalogued in [[slideseqv2_stickels2021_benchmark_arrays]]. For a re-implementation, match (i) permutation count 1,000, (ii) ≥10 beads, (iii) p ≤ 0.005, or the published gene counts are not reproducible.