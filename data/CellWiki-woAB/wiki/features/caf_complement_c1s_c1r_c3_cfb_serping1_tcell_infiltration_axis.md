---
id: caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis
type: feature
feature_kind: program
title: CAF-Exclusive Complement Program Correlating with T-Cell Infiltration (C1S, C1R, C3, C4A, CFB, SERPING1)
aliases: [CAF complement program, CAF-exclusive complement factors, C1S/C1R/C3/C4A/CFB/SERPING1 axis]
modalities: [rna, protein]
key_cells: [cd8_t_cell]
---

# CAF-Exclusive Complement Program Correlating with T-Cell Infiltration

> Complement factors **`C1S`, `C1R`, `C3`, `C4A`, `CFB`, `SERPING1`** are expressed by freshly isolated **CAFs** — not by macrophages — and their stromal abundance correlates with **T-cell infiltration** across tumors and across cancer types. Correlation only: causality is unproven.

## Composition / Mapping

- **CAF-exclusive gene set**: `C1S`, `C1R`, `C3`, `C4A`, `CFB`, `SERPING1` [r1]
- **CAF-exclusive means macrophage-negative**: macrophages in the same cohort do **not** express these factors, so the program cannot be assigned to the myeloid compartment[r1]
- **Fresh-isolation dependent**: the complement factors are expressed in **freshly isolated** CAFs and **lost in culture** — cultured fibroblasts are not a valid reference for this program[r1]
- **Shared (non-exclusive) infiltration-correlated genes**: `CXCL12`, `CCL19`, `PDCD1LG2` (PD-L2) are T-cell-infiltration-correlated in **both** CAFs and macrophages — they are *not* CAF-specific and must not be used to prove CAF origin[r1]

## Cross-modal Behavior

- **RNA (`scRNA-seq`)**: the program is defined in freshly isolated CAFs of the melanoma cohort (see [[tirosh2016_metastatic_melanoma_scrna]])[r1]
- **Protein (`dual immunofluorescence` on tissue microarrays)**: `C3` vs `CD8` dual IF across **2 TMAs (308 cores, 90 samples)** gave **R=0.86** for C3 abundance vs CD8 infiltration[r1]
- **Bulk (`TCGA` vs `GTEx`, cross-cancer)**: the CAF-complement ↔ T-cell-infiltration correlation exceeded **R>0.4 in 65% of 26 TCGA cancer types** but in only **14% of 36 GTEx normal tissues** — i.e. the association is a **tumor** phenomenon[r1]

## Specificity & Pitfalls

- **Correlation, not causality.** Every readout here is co-variation (scRNA correlation, TMA IF correlation R=0.86, TCGA rank correlation); no perturbation, no depletion, no reconstitution was performed[r1].
- **Do not attribute the shared genes to CAFs**: `CXCL12`, `CCL19`, `PDCD1LG2` are also macrophage-expressed and infiltration-correlated in macrophages[r1].
- **Cultured-fibroblast references will fail**: the complement program is lost in culture; using culture-derived CAF signatures to score this axis systematically under-calls it[r1].
- **C3 from bulk RNA is not evidence of CAF source**: bulk `C3`/`C4A` can derive from hepatocytes and myeloid cells elsewhere in the body; the CAF restriction in this cohort rests on single-cell compartment comparison in the same tumors[r1].
- **TMA-based R=0.86 is a spatial co-occurrence measure** on 90 samples, not a per-cell measurement, and not an effect-size estimate of T-cell *function*[r1].
- **Tumor-vs-normal asymmetry has a sampling explanation too**: 26 TCGA vs 36 GTEx differ in tissue composition, immune content and collection protocol; the 65% vs 14% contrast is descriptive[r1].

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- Companion stroma–malignant coupling in the same cohort: [[melanoma_caf_axl_mitf_bulk_correlation_axis]].
- The T-cell side of the same coupling is the exhaustion architecture in [[activation_dependent_vs_independent_exhaustion_programs]].