---
id: pseudo_unpaired_benchmark_paradigm
type: feature
feature_kind: program
title: Pseudo-Unpaired Benchmarking Paradigm (Withheld Cell Matches as Alignment Gold Standard)
aliases: [pseudo-unpaired, withheld cell matches, cell-match rate, FOSCTTM, diagonal benchmark design]
modalities: [multiome, rna, chromatin, spatial]
key_cells: []
---

# Pseudo-Unpaired Benchmarking Paradigm

> Fu 2025 design in which **all or part of the cell-match information in paired datasets is removed** to simulate unpaired conditions, while the **retained matches serve as gold-standard ground truth** for alignment accuracy (FOSCTTM, cell-match rate, cell-type-match at level 1/2). This enables fair scoring of diagonal and mosaic methods without external ground truth [r1].

## Composition / Mapping

- **Paired dataset** (cell measured in both modalities) → **withhold matches** → **pseudo-unpaired ("diagonal") task** [r1]
- **Partial withholding** → **mosaic task** (paired + unpaired cells mixed in one task) [r1]
- **Retained matches** → gold standard for alignment metrics [r1]
- Metrics used for alignment accuracy [r1]:
  - **FOSCTTM** (fraction of samples closer to their true match)
  - **Cell-match rate**
  - **Cell-type-match at level 1 / level 2** (see [[annotation_granularity_level1_vs_level2]])

## Cross-modal Behavior

- Applies to the **unpaired scRNA+scATAC diagonal** task family (14 tasks) and the **mosaic** families (8 scRNA+scATAC, 8 scRNA+ADT) [r1]
- Spatially anchored tasks ([[spatial_citeseq_benchmark]]) use coordinates rather than withheld matches [r1]
- Requires GAM bridging for the 9/14 diagonal methods that cannot compare peaks to genes directly (see [[gene_activity_matrix_requirement]]) [r1]

## Specificity & Pitfalls

- **The ground truth is perfect by construction**: withheld matches are exact, so alignment scores here are an *upper-bound-favourable* setting relative to truly unpaired data that contains no matched cells at all [r1]
- **Not a substitute for real unpaired datasets**: real unpaired multiomics have systematic modality/batch differences that the pseudo-unpaired split does not create [r1]
- **Level choice changes the score**: cell-type-match scored at level-1 is much easier than at level-2 [r1]
- **Task counts are small per family** (14 diagonal, 8 + 8 mosaic), limiting per-task statistical resolution [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Benchmark context: [[multimodal_integration_benchmark_fu2025]].
- Instantiated on: [[bmmc_multiome_citeseq_benchmark]], [[share_seq_skin_benchmark]].
- The parallel design idea for annotation granularity is documented in [[annotation_granularity_level1_vs_level2]].