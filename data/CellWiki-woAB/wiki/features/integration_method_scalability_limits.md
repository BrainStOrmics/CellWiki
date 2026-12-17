---
id: integration_method_scalability_limits
type: feature
feature_kind: program
title: Scalability Ceilings of Single-Cell Integration Methods (Cell-Count & Memory Limits)
aliases: [scalability ceiling, memory limit, runtime limit, integration benchmark scalability]
modalities: [rna, chromatin, protein]
key_cells: []
---

# Scalability Ceilings of Single-Cell Integration Methods

> Empirically measured cell-count, memory and runtime ceilings reported by Fu 2025 for single-cell multi-modal integration methods. **GLUE is the only unpaired diagonal method scalable to 500,000 cells**; Seurat v4 WNN and bindSC exceed **500 GB** at 500,000 cells in RNA+ADT mode [r1].

## Composition / Mapping

### Cell-count ceilings
- **DCCA** — ≤ 5,000 cells [r1]
- **scMVAE** — ≤ 10,000 cells (GPU memory) [r1]
- **scAI** — fails at ≥ 50,000 cells (runtime) [r1]
- **CiteFuse** — index error at ≥ 50,000 cells [r1]
- **scVAEIT** — ~1,000 paired + 1,000 unpaired [r1]
- **Multigrate** — gradient explosion at 100,000–500,000 cells [r1]
- **GLUE** — only unpaired diagonal method scalable to 500,000 cells [r1]

### Memory / runtime ceilings
- **Seurat v4 WNN** and **bindSC** — exceed **500 GB** at 500,000 cells (RNA+ADT) [r1]
- **MIDAS** — >10 h and 80 GB on the largest RNA+ADT mosaic; also fails on [[share_seq_skin_benchmark]] (344,592 ATAC peaks) [r1]
- **StabMap** — ~2 min / 5 GB [r1]

### Excluded for code usability
- **scMM, DeepMAPS, GCN-SC, scVAEIT** — excluded from accuracy/robustness scoring for code usability reasons [r1]

## Cross-modal Behavior

- **Rankings are size-dependent**: methods that lead on small tasks (DCCA, scMVAE, scAI) cannot be scored on the largest tasks at all, so benchmark tables are assembled from partly disjoint method sets [r1]
- **Two distinct ceilings**: *cell count* (the above) versus *feature dimensionality* (ATAC peak count, e.g., the SHARE-seq 344,592-peak failure) — the paper does not resolve the latter [r1]
- **Input-space dimensionality is an unresolved factor** in Fu 2025's own words, and it can break an otherwise SOTA method (MIDAS) [r1]

## Specificity & Pitfalls

- **Do not quote a ceiling as a quality verdict**: a wall-clock limit is a compute constraint, not evidence of poor integration [r1]
- **500,000-cell answers are almost always GLUE** in the unpaired diagonal setting; there is no runner-up at that scale [r1]
- **Paired vs unpaired ceilings differ**: Seurat v4 WNN's 500 GB problem is reported for RNA+ADT mode [r1]
- **Downsample-AUC robustness is used to fill gaps** — leaders there are GLUE, Seurat v4 RPCA, bindSC; and Multigrate, scMVAE, Seurat v4 WNN for the paired RNA+ATAC robustness axis [r1]
- **Optional batch labels change scores** (see [[integration_batch_label_supply_effect]]) but do not lift these ceilings [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Benchmark context: [[multimodal_integration_benchmark_fu2025]]; largest benchmark datasets reach 700,000 cells and 143 batches [r1].
- Complementary caveat: [[gene_activity_matrix_requirement]] (also fails at 500,000 cells).
- Related: [[integration_batch_label_supply_effect]], [[cross_modality_imputation_benchmark_metrics]].