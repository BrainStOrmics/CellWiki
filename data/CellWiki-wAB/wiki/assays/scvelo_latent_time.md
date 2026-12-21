---
id: scvelo_latent_time
type: assay
title: scVelo RNA-Velocity Latent Time (and spatially-registered latent-time surface derivative)
modality: multiome
aliases: [scVelo, latent time, RNA velocity latent time, LT]
---

# scVelo RNA-Velocity Latent Time

> Per-cell ordering derived from spliced/unspliced RNA-velocity (scVelo) and named **latent time (LT)**. In [[slideseqv2_spatial]] data it is computed per bead (or per cluster-centroid pseudocell) and then **registered back onto array coordinates**, which makes LT a *spatial* field testable against gene expression and against the derivative map of [[spatial_latent_time_derivative_map]].

## Detection Biases

- **Needs unspliced reads**: latent time is only as good as the spliced/unspliced ratio, which requires intron-aware alignment and reasonable depth; low-UMI beads (see QC in [[slideseqv2_spatial]]) inflate velocity noise[r1].
- **Model dependence**: LT inherits scVelo's assumptions (constant transcriptional-state kinetics, no full dynamical solve unless `dynamical` mode is used); on short, synchronous developmental windows this compresses the ordering into a monotonic axis even where biology branches[r1].
- **Directionality prior**: LT runs from a stemness-annotated root toward terminal states, so the sign is set by the root choice, not by the data — never interpret the LT gradient as a causal claim[r1].
- **Spatial smoothing**: because bead-level LT is noisy, LT was fit as a **2D surface on an 80 μm grid** before taking derivatives. The 80 μm scale is a choice, not a physical boundary; smaller structures are averaged away[r1].

## QC & Artifact Signals

- **Trajectory gene count is the unit of evidence**: in the E15.5 mouse neocortex, the LT-associated trajectory gene set contains **179 genes**, of which **76.5% (137/179)** show significant spatial correlation with the LT surface (pFDR < 0.005) — use this fraction as a quality gate on the LT axis[r1].
- **Concordance with an independent ordering**: 75.6% (285/377) of [[monocle3_pseudotime]] trajectory genes also correlate with spatial LT, and both orderings recapitulate the radial **VZ → SVZ → IZ → CP** axis. Disagreement between the two orderings is a red flag on the velocity layer rather than on biology[r1].
- **Global spatial-LT association**: **1,043 of 1,349** spatially non-random genes ([[spatial_nonrandomness_permutation_test]]) correlate with spatial LT at pFDR < 0.005 — i.e. LT explains most, but not all, spatially structured expression[r1].
- **Sign/root flips**: re-running scVelo with a different root reverses the LT surface; recompute the derivative map and the DD-gene loading direction ([[dd_risk_gene_spatial_latent_time_enrichment]]) after any root change.

## Cross-modal Alignment

- **vs [[monocle3_pseudotime]]**: both recover the same radial cortex trajectory; scVelo contributes directionality from unspliced reads, Monocle3 contributes graph-based ordering without splicing information. The two gene sets (179 vs 377) are not nested and should be reported separately[r1].
- **vs histology / laminar anatomy**: the spatial LT surface aligns with canonical VZ/SVZ/IZ/CP compartments defined by marker expression, providing an external check on the velocity ordering[r1].
- **vs [[slide_seq_capture_efficiency_scaling]]**: LT is depth-sensitive; arrays with lower capture degrade the unspliced layer first.
- **Applied contexts in this library**: E15.5 developing neocortex and E12.5 developing eye ([[lens_placode_to_lens_trajectory]]), both part of [[slideseqv2_stickels2021_benchmark_arrays]].

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6

## Notes

- Two distinct objects are often conflated: (a) **latent time as a cell-level ordering** (assay output) and (b) **the fitted LT surface + its spatial derivative** (a derived spatial field, documented as [[spatial_latent_time_derivative_map]]). Cite them separately.