---
id: annotation_granularity_level1_vs_level2
type: feature
feature_kind: program
title: Annotation Granularity Control (Level-1 Broad vs Level-2 Fine Labels) in Integration Benchmarking
aliases: [level-1 annotation, level-2 annotation, annotation granularity, cell-type-match level 1 / level 2]
modalities: [rna, chromatin, protein]
key_cells: []
---

# Annotation Granularity Control (Level-1 Broad vs Level-2 Fine Labels) in Integration Benchmarking

> Fu 2025 derived **level-1 (broad)** cell-type labels from the original **level-2 (fine-grained)** annotations in [[bmmc_multiome_citeseq_benchmark]] (BMMC Multiome and BMMC CITE-seq) to test integration accuracy across annotation granularity levels. This makes "cell-type-match" a **level-dependent** score — directly relevant to how deep the KB's cell-identity hierarchy should be to score integration [r1].

## Composition / Mapping

- **Level-2 (fine-grained)** — the original, author-provided annotations [r1]
- **Level-1 (broad)** — derived by collapsing level-2 labels within the same lineage [r1]
- **Scored accordingly**: cell-type-match at **level 1** and at **level 2** are reported as separate alignment metrics [r1]
- **Datasets used**: BMMC Multiome and BMMC CITE-seq — the only granularity-controlled benchmarks in the paper [r1]

## Cross-modal Behavior

- Level-1 matching is **strictly easier** than level-2; subtype-level mixing can pass level-1 while failing level-2 [r1]
- Alignment metrics scored this way include cell-type-match alongside FOSCTTM and cell-match rate (see [[pseudo_unpaired_benchmark_paradigm]]) [r1]
- Granularity interacts with modality: ADT (tens–hundreds of features, [[cite_seq]]) versus scATAC peak space (hundreds of thousands of regions, [[scatac_seq]]) differ in how finely they can resolve subtypes [r1]

## Specificity & Pitfalls

- **A level-1 pass is not evidence of correct subtype integration**: report the level with every cell-type-match number [r1]
- **Derived level-1 labels are not independent ground truth** — they inherit the original study's level-2 decisions [r1]
- **KB hierarchy depth matters**: mapping benchmark labels onto [[cell_identity]] granularity (`lineage` / `cell_type` / `cell_state`) requires matching depth, or scores become incomparable [r1]
- **Cross-dataset incomparable**: granularity control was applied only to BMMC; other benchmark datasets used their original annotation depth [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Dataset context: [[bmmc_multiome_citeseq_benchmark]]; paper context: [[multimodal_integration_benchmark_fu2025]].
- Related: [[pseudo_unpaired_benchmark_paradigm]], [[cross_modality_imputation_benchmark_metrics]].
- No new cell identities are defined at either level by this paper [r1].