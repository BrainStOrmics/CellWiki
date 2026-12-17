---
id: activation_dependent_vs_independent_exhaustion_programs
type: feature
feature_kind: program
title: Activation-Dependent vs Activation-Independent Exhaustion Program Dichotomy in Tumor-Infiltrating CD8+ T Cells
aliases: [activation-dependent exhaustion program, activation-independent exhaustion program, exhaustion dichotomy]
modalities: [rna, protein]
key_cells: [cd8_t_cell]
---

# Activation-Dependent vs Activation-Independent Exhaustion Program Dichotomy

> Across **2,068 T cells from 15 melanomas**, the five co-inhibitory receptors (`PDCD1`, `TIGIT`, `HAVCR2`, `LAG3`, `CTLA4`) are co-expressed in individual cells **and** track with cytotoxicity/activation — an *activation-dependent exhaustion program* that makes checkpoint positivity alone insufficient to call exhaustion. An *activation-independent* program, separable from cytotoxicity, was isolated in **Mel75** with a **28-gene core signature**.

## Composition / Mapping

- **T-cell subsets resolved**: CD4+, Treg (`CD25+ FOXP3+`), CD8+ — 2,068 T cells, 15 melanomas[r1]
- **Activation states by PCA**: PCA of **naive** vs **cytotoxic** gene sets separated activation states[r1]
- **Activation-dependent branch**: `PDCD1` (PD-1), `TIGIT`, `HAVCR2` (TIM-3), `LAG3`, `CTLA4` co-expressed per cell **and coincident with cytotoxicity genes**; PD-1/TIM-3 co-expression confirmed by immunofluorescence[r1]
- **Activation-independent branch**: isolated by deconvolving **Mel75** CD8+ T cells (314 cells) — one PCA module carries **all five** co-inhibitory receptors **without** cytotoxicity genes; core signature = **28 genes**, including `TIGIT`, `TNFRSF9` (4-1BB), `CD27` [r1]
- **Operational definition of exhaustion**: ratio of **exhaustion score to cytotoxicity score** relative to a **LOWESS fit** (Mel75 plus 4 CD8-rich tumors, 68–214 cells each)[r1]
- **Tumor-variable genes**: 272/300 exhaustion genes significant in ≥1 tumor (P<0.001 permutation); `CTLA4` is strong in Mel75, weak in 3 tumors, and **decoupled in Mel58** (ipilimumab response → resistance)[r1]
- **Candidate driver of variability**: `NFATC1` preferentially marks the activation-independent program in Mel75 (see [[melanoma_nfatc1_driver_activation_independent_exhaustion]])[r1]

## Cross-modal Behavior

- **RNA (`10x droplet scRNA-seq`)**: both programs are module/PCA-level readouts; the dichotomy is a **scoring** result, not a cluster boundary[r1]
- **Protein (`immunofluorescence`)**: multiplexed PD-1/TIM-3 positivity on individual cells confirms that receptor co-expression is real — and therefore that receptor positivity is compatible with an activated, cytotoxic state[r1]

## Specificity & Pitfalls

- **Checkpoint expression alone ≠ exhaustion.** This is the central pitfall the feature exists to record: in most tumors the receptors track cytotoxicity/activation[r1]
- **The activation-independent module is a single-tumor isolation** (Mel75). Its generality is untested; the tumor-variable genes are evidence that per-tumor exhaustion composition differs[r1]
- **`CTLA4` must not be a required member** — decoupled in Mel58, weak in 3 tumors[r1]
- **Exhaustion is a ratio against a LOWESS fit**: absolute scores are not comparable across tumors without the same reference; two tumors can have similar exhaustion scores by different cytotoxicity denominators[r1]
- **No causal claim for `NFATC1`** — association and a candidate-driver hypothesis only[r1]
- **Cross-cohort vocabulary mismatch**: exhaustion states defined elsewhere by `LAYN`, `ENTPD1`, `CXCL13`, or `GZMK`/`NR4A2` gating are **different operational definitions** and cannot be merged with these two programs[L1: cross-cohort mapping unestablished]
- **Treg vs activated CD4+ boundary** relies on `CD25`/`FOXP3` protein-level co-expression; droplet transcript dropout for `FOXP3` will blur it[r1]

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- The isolated activation-independent module has its own page: [[melanoma_nfatc1_driver_activation_independent_exhaustion]].
- The clonal-expansion correlate of the exhausted subset: [[melanoma_tcr_clonal_expansion_exhausted_enrichment]].
- Contrast of record: [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]] links T-cell infiltration (CD8) to the stromal complement program in the same cohort — infiltration ≠ exhaustion.