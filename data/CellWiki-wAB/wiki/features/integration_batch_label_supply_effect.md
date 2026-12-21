---
id: integration_batch_label_supply_effect
type: feature
feature_kind: program
title: Effect of Supplying Batch Labels on Integration Accuracy (Optional-Batch Methods)
aliases: [batch label supply, optional batch labels, iLISI, graph iLISI]
modalities: [rna, chromatin, protein]
key_cells: []
---

# Effect of Supplying Batch Labels on Integration Accuracy (Optional-Batch Methods)

> Fu 2025 **withheld batch labels as input** for fairness across all methods. Where the batch label is an *optional* input, supplying it improved most metrics — totalVI graph iLISI 0.1 → 0.4, ARI 0.37 → 0.62; Multigrate iLISI 0.22 → 0.43, ARI 0.32 → 0.50; sciPENN unchanged [r1].

## Composition / Mapping

### Optional-batch methods (batch label can be given or withheld)
- **RNA+ATAC** — MultiVI, Multigrate [r1]
- **RNA+ADT** — totalVI, Multigrate, sciPENN [r1]

### Measured effect of supplying the batch label
- **totalVI** (RNA+ADT) — graph iLISI 0.1 → 0.4; ARI 0.37 → 0.62 [r1]
- **Multigrate** — iLISI 0.22 → 0.43; ARI 0.32 → 0.50 [r1]
- **sciPENN** — unchanged [r1]

## Cross-modal Behavior

- **Batch removal metrics are annotation-limited**: without curated cell-type annotations, graph-output methods (e.g., Seurat v4 WNN) are scored **solely by graph iLISI** [r1]
- **Most metrics improved** when labels were supplied, so rankings obtained under the withheld-label protocol are *not* the same as rankings obtained with labels given [r1]
- **Fairness protocol**: all reported headline rankings use batch labels withheld [r1]

## Specificity & Pitfalls

- **The label-supply gain is method-specific, not uniform** — sciPENN is unchanged, so the effect cannot be applied as a blanket correction [r1]
- **iLISI gains are large in relative terms on a small scale** (0.1 → 0.4) — interpret absolute iLISI values with care [r1]
- **Comparing labelled vs unlabelled runs across methods is invalid** unless the protocol is matched [r1]
- **ARI requires annotations**; when annotations are uncurated, batch-removal assessment collapses to the graph iLISI proxy [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Benchmark context: [[multimodal_integration_benchmark_fu2025]].
- Related: [[cross_modality_imputation_benchmark_metrics]], [[integration_method_scalability_limits]], [[annotation_granularity_level1_vs_level2]].
- Assay pages: [[cite_seq]] (ADT), [[multiome_10x]] (paired RNA+ATAC), [[scatac_seq]].