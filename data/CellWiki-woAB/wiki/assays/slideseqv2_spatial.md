---
id: slideseqv2_spatial
type: assay
title: Slide-seqV2 Bead-Array Spatial Transcriptomics (10 μm; monobase SBL indexing; ~50% scRNA capture)
modality: spatial
aliases: [Slide-seqV2, Slide-seq V2, Slide-seq v2, SlideSeqV2, Slide-seq 2]
---

# Slide-seqV2 Bead-Array Spatial Transcriptomics

> Bead-array (puck) spatial transcriptomics at **~10 μm near-cellular resolution** with **~50% of droplet scRNA-seq RNA-capture efficiency** — roughly **10×** the UMIs/bead of Slide-seq v1. Beads are barcoded by split-pool phosphoramidite synthesis and array positions are decoded by open-source [[monobase_sequencing_by_ligation_indexing]].

## Detection Biases

- **Bead ≠ cell**: the array has no cell boundary. Each 10 μm bead reads the local RNA soup, so a "spot" is a mixture of processes (neuropil, dendrites, axons) rather than one cytoplasm; cell-type calls must be made on neighbourhoods or with deconvolution, not per bead[r1].
- **Sensitivity ceiling**: genome-wide capture reaches ~44% ± 26% (median ± MAD) of the Drop-seq counts obtained from the same neurons, i.e. about half of scRNA-seq efficiency and still short of saturation[r1]. The gain over v1 is decomposed in [[slide_seq_capture_efficiency_scaling]].
- **Readout is ~3′ UMI-based**: 3′ capture with molecular barcodes; no isoform/splice information, and short genes plus low-complexity transcripts under-called (same class of bias as droplet 3′ [[scrna_10x_3p]]).
- **Tissue loss during processing**: pucks are thin cryosectioned tissue overlays; cell bodies and fragile processes can be lost or smeared, and the sub-diffusive positional jitter of ~1 bead makes sub-10 μm claims unsupported[r1].
- **No protein channel**: pure RNA assay; comparators with epitope readout (e.g. [[cite_seq]]) are not directly substitutable.

## QC & Artifact Signals

- **Per-bead UMI distributions**: E12.5 whole embryo median **≈550 UMIs/bead** vs **59** for Slide-seq v1 (~**9.3×**); adult hippocampus shows ~**8.9×** over v1[r1]. Low-UMI beads (< ~50) behave as background and should be removed before any spatial statistic.
- **Replicate reproducibility**: **ρ = 0.98** between replicate pucks — use this as the sanity threshold; lower correlation between replicate arrays implies registration or capture failure[r1].
- **Registration / barcode-decoding failures**: mis-merged images or mis-decoded barcodes appear as beads with incoherent coordinates or invalid barcode decodes — check the imaging↔short-read merge with [[open_source_slideseq_tools_pipeline]] before analysis[r1].
- **Spatial statistics floors**: spatially-variable-gene calling requires **≥1 transcript on ≥10 beads**, so extremely low-abundance transcripts are systematically invisible to downstream tests ([[spatial_nonrandomness_permutation_test]])[r1].
- **Ambient/shot noise in neuropil**: dendrite-appearing signal must be checked against the absence of a soma-dominant cell-type marker; otherwise dendritic enrichment can be confused with spill-over (see [[dendritic_mrna_localization_ca1]]).

## Cross-modal Alignment

- **vs [[scrna_10x_3p]] / Drop-seq**: the drop in sensitivity is gene-specific; comparing per-gene counts on matched neurons is the correct way to quantify loss (median ± MAD ≈44% on CA1 neurons)[r1]. Do not treat absent transcripts as negative lineage evidence.
- **vs 10x Visium** (adult hippocampus): Slide-seqV2 recovers **45,772** UMIs vs **27,952** UMIs at **10 μm** vs **55 μm** feature size — a ~**30×** gain in spatial resolution by area at higher total UMI yield[r1].
- **vs HDST** (olfactory bulb): **494** vs **11.5** transcripts per 10 μm feature (~**45×**) [r1].
- **Orthogonal spatial validation**: patterns were confirmed by [[hcr_v3_smfish_validation]] (20 probe pairs/gene, Starfish counting) for CA1 markers `Atp2b1`, `Ociad2`, `Slc17a7`; Slide-seqV2 gives 15.7 / 2.3 / 1.9 counts per 10 μm feature vs scRNA-seq 33.5 / 2.1 / 1.2 — the *patterns* agree even though absolute counts are lower[r1].
- **Cross-modal notes**: Slide-seqV2 arrays are the spatial substrate for transcript-distance non-randomness testing, latent-time surface fitting ([[scvelo_latent_time]], [[spatial_latent_time_derivative_map]]) and dendritic/soma compartment comparisons ([[dendritic_soma_expression_buffering]]).

## Platform Composition

- **Substrate**: ~10 μm polystyrene beads packed into a monolayer "puck" and immobilized; barcodes synthesized by split-pool phosphoramidite chemistry (same chemistry family as Slide-seq v1, improved yield)[r1].
- **Barcode architecture**: bead barcode + UMI + poly(T); positions decoded by sequencing-by-ligation indexing [[monobase_sequencing_by_ligation_indexing]] (offset primers, commercial reagents — replaces the proprietary SOLiD di-base scheme with equivalent indexing performance)[r1].
- **Library prep improvement**: **second-strand synthesis** added after reverse transcription accounts for **4.6×** of the ~10× UMI/bead gain; the remainder comes from better bead barcode synthesis[r1].
- **Software**: `github.com/MacoskoLab/slideseq-tools` — imaging + short-read merging, QC statistics, gene expression matrix construction, spatial barcode coordinates ([[open_source_slideseq_tools_pipeline]])[r1].

## References

- [r1] Stickels, R. R., Murray, E., Kumar, P., Li, J., Marshall, J. L., Di Bella, S., ... & Chen, F. (2021). Highly sensitive spatial transcriptomics at near-cellular resolution with Slide-seqV2. Nature Biotechnology, 39(3), 313-319. 10.1038/s41587-020-0739-1 | year: 2021 | if: 33.1 | weight: 30.6

## Notes

- Choose **Slide-seqV2** when 10 μm resolution + unbiased genome-wide coverage matter; choose [[scrna_10x_3p]]-derived deconvolution-based platforms when dissociation-free enzymatic-free cell-level cell-type purity is the priority. Visium remains preferable for larger tissue areas when 55 μm is acceptable.