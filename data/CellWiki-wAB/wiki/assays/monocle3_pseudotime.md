---
id: monocle3_pseudotime
type: assay
title: Monocle3 Pseudotime Trajectory Inference (compared against scVelo latent time)
modality: multiome
aliases: [Monocle3, Monocle 3, pseudotime, Monocle3 pseudotime]
---

# Monocle3 Pseudotime Trajectory Inference

> Graph-based pseudotime ordering used in [[slideseqv2_spatial]] as the **splicing-independent** counterpart to [[scvelo_latent_time]]. In the E15.5 mouse neocortex, Monocle3 pseudotime is concordant with the scVelo latent-time axis and with the anatomical radial trajectory **VZ → SVZ → IZ → CP**.

## Detection Biases

- **No directional evidence**: pseudotime is a traversal of a learned principal graph; unlike velocity-based latent time it carries no information about transcript kinetics or mechanistic direction. Root choice and graph layout determine the axis[r1].
- **Graph geometry vs tissue geometry**: pseudotime orders cells in expression space, so a spatially smooth tissue can produce a folded graph — do not read branching as biological lineage branching without marker confirmation[r1].
- **Depth and dropout**: with ~44% ± 26% of Drop-seq counts ([[slide_seq_capture_efficiency_scaling]]) and per-bead capture heterogeneity ([[slideseqv2_spatial]]), low-UMI beads shrink toward the graph centre and can appear "intermediate".
- **Gene-set asymmetry**: Monocle3's trajectory gene set is definitionally larger than scVelo's, so cross-method overlap percentages are not directly interpretable without normalising which gene sets are compared[r1].

## QC & Artifact Signals

- **Reported counts (E15.5 neocortex)**: **377 Monocle3 trajectory genes** vs **179 scVelo latent-time trajectory genes**; **75.6% (285/377)** of the Monocle3 set is significantly spatially correlated with the LT surface (pFDR < 0.005)[r1].
- **Concordance check**: the Monocle3 ordering and the scVelo latent-time ordering both reproduce the radial lamina sequence; large disagreement between them indicates a velocity-layer (unspliced) problem rather than a pseudotime problem[r1].
- **Spatial association rate** should be interpreted relative to the denominator set: **1,043 of 1,349** spatially non-random genes ([[spatial_nonrandomness_permutation_test]]) correlate with spatial LT[r1].
- **Sign flip after root change**: re-verify spatial correlation after any root re-selection, as the correlation sign follows the ordering direction.

## Cross-modal Alignment

- **vs [[scvelo_latent_time]]**: complementary, not redundant — Monocle3 does not require unspliced reads and therefore survives lower-depth arrays and snRNA-type input; scVelo adds kinetics. Report the two gene sets separately rather than merging them into one "trajectory gene set"[r1].
- **vs anatomical compartments**: laminar assignment of VZ, SVZ, IZ, CP, early L5/6 and Cajal-Retzius cells comes from unsupervised clustering of the same arrays; pseudotime must be consistent with that laminar order (it is)[r1].
- **vs [[spatial_latent_time_derivative_map]]**: the derivative/rate map was built on the scVelo latent time, not on Monocle3 pseudotime; transferring the rate interpretation requires re-fitting the surface on Monocle3 output[r1].
- **Applied contexts**: E15.5 developing neocortex; E12.5 developing eye radial trajectory ([[lens_placode_to_lens_trajectory]]); datasets listed in [[slideseqv2_stickels2021_benchmark_arrays]].

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6

## Notes

- When a study reports "pseudotime" for Slide-seq arrays without naming the tool, assume Monocle3 only if the method section says so; the paper also uses scVelo latent time, and the two numbers (377 vs 179 genes) are easily mis-quoted as one another.