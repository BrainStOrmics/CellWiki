---
id: cross_modality_imputation_benchmark_metrics
type: feature
feature_kind: program
title: "Cross-Modality Imputation in Benchmark Integration: AUPR/AUROC Validity Rules & Sparsity Caveats"
aliases: [cross-modality imputation, AUPR vs AUROC, imputation benchmark, MultiVI imputation, StabMap k-NN imputation]
modalities: [chromatin, rna, protein]
key_cells: []
---

# Cross-Modality Imputation in Benchmark Integration: AUPR/AUROC Validity Rules & Sparsity Caveats

> Fu 2025 metric-validity rules for scoring imputed modalities: **AUPR when the scATAC non-zero ratio is <0.5 at cell level; AUROC when >0.5 at cell-type level**. Two imputation scoring traps are documented (MultiVI's 99.99% non-zero output vs k-NN-smoothed ground truth; StabMap's k-NN imputation vs raw cell-level data). MIDAS is SOTA for imputation in both mosaic tasks, but the conclusion rests on only a **6-method** comparison [r1].

## Composition / Mapping

- **AUPR validity rule** — used when the scATAC target has **non-zero ratio <0.5 at cell level** (extreme sparsity makes AUROC optimistic) [r1]
- **AUROC validity rule** — used when the **cell-type-level non-zero ratio is >0.5** [r1]
- **Imputed-modality targets** — scATAC↔RNA (mosaic scRNA+scATAC) and ADT↔RNA (mosaic scRNA+ADT) [r1]
- **Ground-truth construction is itself a variable** — k-NN smoothing vs raw cell-level values produce different scores [r1]

## Cross-modal Behavior

- **MultiVI imputation could not be evaluated**: its output is **99.99% non-zero**, incompatible with k-NN-smoothed ground truth [r1]
- **StabMap k-NN imputation** was evaluated against **raw cell-level** data instead [r1]
- **MIDAS SOTA** for cross-modality imputation in **both** mosaic tasks, and comparable to paired imputation methods at **10% target-modality depth**; it also beat totalVI, previously reported best in a 14-method comparison that lacked MIDAS [r1]

## Specificity & Pitfalls

- **The SOTA claim is under-powered**: only **6 methods** entered the imputation comparison — do not read it as a 65-method verdict [r1]
- **Imputation scores are not comparable across methods with different output sparsity**: a dense output (99.99% non-zero) cannot be scored against sparse ground truth on the same axis [r1]
- **Dense-output methods can look good for the wrong reason**: k-NN smoothing inflates apparent accuracy relative to raw cell-level scoring [r1]
- **Cell-level vs cell-type-level aggregation flips the metric**: applying AUROC where AUPR is mandated (or vice versa) invalidates the comparison [r1]
- **Scalability of the winning method**: MIDAS needs **>10 h / 80 GB** on the largest RNA+ADT mosaic and fails on [[share_seq_skin_benchmark]] (344,592 peaks) [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Sparse-modality assay pages: [[scatac_seq]], [[cite_seq]], [[multiome_10x]].
- Related caveats: [[gene_activity_matrix_requirement]], [[integration_method_scalability_limits]], [[annotation_granularity_level1_vs_level2]].
- Benchmark context: [[multimodal_integration_benchmark_fu2025]].