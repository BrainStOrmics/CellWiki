# Slide-seqV2: Near-Cellular Spatial Transcriptomics (Stickels et al. 2021, *Nature Biotechnology*)

## Overview

Slide-seqV2 is a bead-array spatial transcriptomics technology that profiles genome-wide gene expression at **10 μm near-cellular resolution** with **~50% of droplet scRNA-seq RNA capture efficiency** (~10× greater than Slide-seq v1). The platform is built on split-pool phosphoramidite barcode synthesis on 10 μm polystyrene beads packed into "pucks," with array indexing performed by open-source **monobase sequencing-by-ligation** using offset primers — replacing the proprietary SOLiD di-base scheme while preserving equivalent indexing performance using commercial reagents.

The manuscript is primarily a **methods/capability paper** with four biological demonstration applications: (1) dendritic mRNA localization in adult mouse hippocampus, (2) developmental trajectory in E15.5 mouse neocortex, (3) lens-like radial trajectory in E12.5 developing eye, and (4) spatial enrichment of neurodevelopmental-disorder (DD) risk genes.

## Technical Performance Benchmarks

| Metric | Slide-seqV2 | Comparator |
|---|---|---|
| UMIs/bead (E12.5 embryo, median) | 550 | 59 (Slide-seq v1; ~9.3×) |
| UMIs/bead (adult hippocampus) | ~8.9× over v1 | (4.6× from 2nd-strand synthesis; rest from barcode synthesis) |
| Replicate reproducibility | ρ = 0.98 | — |
| Genome-wide capture | ~44% ± 26% of Drop-seq counts (CA1 neurons, median ± MAD) | — |
| Total UMIs (adult hippocampus) | 45,772 | 27,952 (Visium, equal feature size) |
| Spatial resolution | 10 μm | 55 μm (Visium; 30× better by area) |
| Transcripts per 10 μm feature (olf. bulb) | 494 | 11.5 (HDST; 44.9×) |
| CA1 markers (Atp2b1/Ociad2/Slc17a7) | 15.7 / 2.3 / 1.9 | scRNA-seq 33.5 / 2.1 / 1.2 (patterns concordant with HCR smFISH) |

**HCR v3.0 smFISH validation** (20 probe pairs/gene, Starfish pipeline) confirms the spatial distributions.

## Biological Application 1 — Dendritic mRNA Localization (CA1, Adult Hippocampus)

- 1D analysis perpendicular to the CA1 soma layer (stratum oriens → pyramidale → radiatum), N = 4 sections.
- Genes restricted to CA1-expressed (>0.5 TPM) and filtered against microglial/astrocyte markers.
- **213 genes with >2-fold dendritic enrichment** (proximal s.r. neuropil vs s.p. soma; unpaired t-test; hypergeometric overlap with prior dendritic RNA catalogs p < 10⁻¹⁶).
- k-means spatial clustering (**gap statistic, K = 4**) of the 213 genes:
  - **Clusters 1–2**: cellular respiration machinery and ubiquitin ligases.
  - **Clusters 3–4**: ribosomal subunits.
- Dendritic genes are broadly expressed (depleted for CA1-vs-other pyramidal DE genes, Wilcoxon p < 0.05) — not cell-type markers.
- **Buffering**: CA1 vs CA3 soma fold-change variance ≫ dendrite fold-change variance (F-test p = 3×10⁻⁹); soma fold change explains only 13% of dendritic variance.

## Biological Application 2 — Developing Neocortex (E15.5)

- Unsupervised clustering resolves **VZ, SVZ, IZ, CP, early layers (L5/6), Cajal-Retzius (CR) cells**, plus striatum.
- **scVelo latent time (LT)** and **Monocle3 pseudotime** both recapitulate the radial VZ→SVZ→IZ→CP axis.
- Spatial derivative of LT (80 μm surface fit): highest rate of change at early stages (VZ), decreasing toward SVZ/IZ, terminating in CP.
- Trajectory genes: scVelo = 179, Monocle3 = 377.
- **Spatially non-random genes: 1,349** (p ≤ 0.005; ≥1 transcript on ≥10 beads; 1000 pairwise-distance permutation samples).
- **Spatial LT correlation: 1,043/1,349 significant** (pFDR < 0.005), capturing **76.5% of scVelo** (137/179) and **75.6% of Monocle3** (285/377) trajectory genes. Examples: *Sema5b*, *Nrp1* (axon guidance).

## Biological Application 3 — Developing Eye (E12.5)

- Radial trajectory **lens placode → developing lens**; >1000 uniquely spatially variable genes.
- Markers: *Pax6* (lens placode), *Vax2* (primordial optic cup), *Crybb3* (crystallin), *Aldh1a1*; disease-associated *Aldh1a3*, *Col9a1*.

## Biological Application 4 — Neurodevelopmental Disorder (DD) Risk Gene Enrichment

- 299 DD-associated genes (exome-sequencing trios) → **74 in spatial LT gene set** (1.87-fold enrichment, p = 3.2×10⁻⁸).
- DD genes load at **later average LT** and have **higher average expression** than all spatial LT genes.
- 74 DD genes cluster into 5 spatial groups (70 μm box filter, 2D cross-correlation, k-means; methods note k = 6) → distinct GO terms spanning chromatin modification through neuronal state establishment.

## Software

Open-source pipeline: `github.com/MacoskoLab/slideseq-tools` — imaging + short-read merging, QC stats, gene expression matrix generation, spatial barcode coordinates. Custom Matlab for spatial non-randomness testing; Matlab/Python for latent-time surface fitting and derivative; Starfish for HCR smFISH counting.

## Notable Methodological Elements

- **Monobase sequencing-by-ligation** indexing (offset primers) — openly reproducible alternative to proprietary dual-base SOLiD chemistry.
- **Second-strand synthesis** added after reverse transcription accounts for 4.6× of the UMI/bead gain.
- **Spatial non-randomness statistical framework** — permutation of pairwise transcript-distance distributions, spatially-variable gene calling.
- **Latent-time surface-derivative mapping** — converting scVelo/Monocle3 ordering into spatially registered differentiation-rate maps.

---

```json entity-manifest
[
  {
    "type": "assay",
    "id": "slideseqv2_spatial",
    "action": "create",
    "title": "Slide-seqV2 Bead-Array Spatial Transcriptomics (10 μm; monobase SBL indexing; ~50% scRNA capture)",
    "cl_id": null,
    "parent": null,
    "notes": "Stickels 2021 Nat Biotechnol. 10 μm polystyrene beads, split-pool phosphoramidite barcoding, monobase sequencing-by-ligation with offset primers (replaces SOLiD di-base). ~550 UMIs/bead E12.5 embryo (~9.3× v1), ~8.9× UMI/bead adult hippocampus, ρ=0.98 replicates, ~44% of Drop-seq counts genome-wide. 45,772 UMIs adult HC vs 27,952 Visium; 30× resolution gain; 494 vs 11.5 UMIs/feature vs HDST. Validated with HCR v3.0 smFISH. Pipeline: MacoskoLab/slideseq-tools."
  },
  {
    "type": "feature",
    "id": "monobase_sequencing_by_ligation_indexing",
    "action": "create",
    "title": "Monobase Sequencing-by-Ligation Bead Indexing (offset-primer, open reagent; SOLiD di-base replacement)",
    "cl_id": null,
    "parent": null,
    "notes": "Open-source spatial array indexing strategy introduced with Slide-seqV2. Uses offset primers and commercial ligation reagents rather than proprietary SOLiD di-base chemistry; equivalent performance. Reproducible bead barcode decoding backbone of Slide-seqV2."
  },
  {
    "type": "assay",
    "id": "scvelo_latent_time",
    "action": "create",
    "title": "scVelo RNA-Velocity Latent Time (and spatially-registered latent-time surface derivative)",
    "cl_id": null,
    "parent": null,
    "notes": "Used in Stickels 2021 on E15.5 mouse neocortex (179 LT-associated trajectory genes) and E12.5 eye. Latent-time surface fit on 80 μm grid; derivative recovers differentiation-rate maps (highest rate at VZ, declines toward CP). 1,043/1,349 spatially non-random genes correlate with spatial LT (pFDR<0.005), capturing 76.5% of scVelo genes."
  },
  {
    "type": "assay",
    "id": "monocle3_pseudotime",
    "action": "create",
    "title": "Monocle3 Pseudotime Trajectory Inference (compared against scVelo latent time)",
    "cl_id": null,
    "parent": null,
    "notes": "Monocle3 pseudotime concordant with scVelo radial VZ→SVZ→IZ→CP trajectory (Stickels 2021, E15.5 cortex). 377 trajectory genes; 75.6% (285/377) spatially correlated with LT."
  },
  {
    "type": "feature",
    "id": "spatial_nonrandomness_permutation_test",
    "action": "create",
    "title": "Spatial Non-Randomness Test (pairwise transcript-distance permutation, spatially variable gene calling)",
    "cl_id": null,
    "parent": null,
    "notes": "Custom Matlab permutation framework: transcript sets tested against 1,000 pairwise-distance permutations to identify spatially variable genes (p≤0.005, ≥1 transcript on ≥10 beads). Applied to E15.5 neocortex (1,349 genes) and E12.5 eye (>1,000 genes); basis for spatial latent-time correlation analysis."
  },
  {
    "type": "feature",
    "id": "dendritic_mrna_localization_ca1",
    "action": "create",
    "title": "CA1 Dendritic mRNA Localization Program (213 dendrite-enriched genes; respiration/ubiquitin vs ribosomal K=4 clusters; soma-independent buffering)",
    "cl_id": null,
    "parent": null,
    "notes": "Stickels 2021 CA1 hippocampus. 213 genes >2-fold enriched in stratum radiatum neuropil vs stratum pyramidale soma (hypergeometric p<10⁻¹⁶). k-means gap-statistic K=4: clusters 1-2 cellular respiration + ubiquitin ligases; clusters 3-4 ribosomal subunits. Dendritic genes are broadly expressed (depleted for CA1-vs-other pyramidal markers). Buffering: CA1-vs-CA3 soma fold-change variance >> dendrite (F-test p=3×10⁻⁹); soma fold change explains only 13% of dendritic variance."
  },
  {
    "type": "feature",
    "id": "dendritic_soma_expression_buffering",
    "action": "create",
    "title": "Dendritic Compartment Expression Buffering from Soma (F-test p=3×10⁻⁹; 13% explained variance)",
    "cl_id": null,
    "parent": null,
    "notes": "Variance comparison across CA1 vs CA3 pyramidal cells: soma fold-change variance far exceeds dendrite fold-change variance, so dendritic mRNA levels are largely decoupled from somatic cell-identity differences. Only 13% of dendritic variance explained by somatic fold change."
  },
  {
    "type": "feature",
    "id": "spatial_latent_time_derivative_map",
    "action": "create",
    "title": "Spatial Latent-Time Derivative Map (80 μm surface fit; VZ→SVZ→IZ→CP differentiation-rate gradient)",
    "cl_id": null,
    "parent": null,
    "notes": "Methodological fusion of scVelo latent time with spatial coordinates: 2D surface fit of LT on 80 μm grid, derivative recovers spatial rate-of-change. Highest differentiation rate in VZ, declining toward SVZ/IZ, terminating in CP. Enables DD gene-loading-vs-LT analysis."
  },
  {
    "type": "feature",
    "id": "dd_risk_gene_spatial_latent_time_enrichment",
    "action": "create",
    "title": "Neurodevelopmental Disorder (DD) Risk Gene Spatial Latent-Time Enrichment (74/299, 1.87×, p=3.2×10⁻⁸; late-LT loading; 5 spatial GO groups)",
    "cl_id": null,
    "parent": null,
    "notes": "299 exome-sequencing DD genes → 74 in spatial LT gene set (1.87-fold, p=3.2×10⁻⁸). DD genes load at later average LT and have higher average expression than all spatial LT genes. 74 genes form 5 spatial groups (70 μm box filter, 2D cross-correlation, k-means; methods note k=6) spanning chromatin modification through neuronal state establishment."
  },
  {
    "type": "feature",
    "id": "lens_placode_to_lens_trajectory",
    "action": "create",
    "title": "E12.5 Developing-Eye Lens Placode → Lens Radial Trajectory (Pax6/Vax2/Crybb3/Aldh1a1; disease-linked Aldh1a3, Col9a1)",
    "cl_id": null,
    "parent": null,
    "notes": "Stickels 2021 E12.5 mouse eye application. >1000 uniquely spatially variable genes. Markers: Pax6 (lens placode), Vax2 (primordial optic cup), Crybb3 (crystallin), Aldh1a1; DD-relevant Aldh1a3 and Col9a1. Demonstrates Slide-seqV2 resolving organogenesis-scale radial differentiation."
  },
  {
    "type": "feature",
    "id": "slide_seq_capture_efficiency_scaling",
    "action": "create",
    "title": "Slide-seq Capture-Efficiency Scaling (10× over v1; 4.6× from second-strand synthesis; remainder from bead barcode synthesis)",
    "cl_id": null,
    "parent": null,
    "notes": "Decomposition of the ~10× UMI/bead gain in Slide-seqV2 vs v1: 4.6× attributable to adding second-strand synthesis after reverse transcription; remainder from improved split-pool phosphoramidite barcode synthesis. ~50% of scRNA capture efficiency; 44% ± 26% of Drop-seq counts genome-wide (median ± MAD)."
  },
  {
    "type": "assay",
    "id": "hcr_v3_smfish_validation",
    "action": "create",
    "title": "HCR v3.0 smFISH Spatial Validation (20 probe pairs/gene, Starfish counting)",
    "cl_id": null,
    "parent": null,
    "notes": "Used in Stickels 2021 to validate Slide-seqV2 spatial gene patterns on adult mouse hippocampus (CA1 markers Atp2b1, Ociad2, Slc17a7). Standardized 20 probe pairs/gene, Starfish-based quantification."
  },
  {
    "type": "context",
    "id": "slideseqv2_stickels2021_benchmark_arrays",
    "action": "create",
    "title": "Slide-seqV2 Validation Datasets — E12.5 & E15.5 Mouse Embryo, Adult Hippocampus CA1, Olfactory Bulb (Stickels 2021)",
    "cl_id": null,
    "parent": null,
    "notes": "Datasets underlying the Slide-seqV2 methods paper: E12.5 whole embryo and E12.5 eye, E15.5 developing neocortex, adult mouse CA1 hippocampus (N=4 sections), mouse olfactory bulb (vs HDST comparison). Benchmark comparators: 10x Visium (adult hippocampus), HDST (olfactory bulb), Drop-seq/scRNA-seq (CA1 neurons), and HCR v3.0 smFISH."
  },
  {
    "type": "feature",
    "id": "open_source_slideseq_tools_pipeline",
    "action": "create",
    "title": "slideseq-tools Open-Source Pipeline (imaging+short-read merge, QC, gene expression matrix, spatial barcode coordinates)",
    "cl_id": null,
    "parent": null,
    "notes": "github.com/MacoskoLab/slideseq-tools — end-to-end Slide-seqV2 pipeline: image registration and barcode merging, QC statistics, gene expression matrix construction, spatial coordinate assignment. Companion to the 2021 technology release."
  }
]
```