---
id: classic_potts_model_rare_population_preservation
type: feature
feature_kind: program
title: Constant-Potts-Model Leiden for Resolution-Limit-Free Rare Population Recovery
aliases: [constant Potts model clustering, CPM Leiden, resolution limit rare clusters, two-round Leiden clustering, Leiden-CPM]
modalities: [chromatin]
key_cells: [cardiac_endocardial_cell_nrg3_npr3, cardiac_myofibroblast_myh10_mesenchymal]
---

# Constant-Potts-Model Leiden for Resolution-Limit-Free Rare Population Recovery

> A **two-round clustering strategy** for single-cell chromatin data: round-1 modularity Leiden to get coarse structure, round-2 **constant Potts model** (CPM) Leiden to recover rare populations that the modularity resolution limit suppresses[r1].

## Composition / Mapping

- **Round 1**: standard **Leiden with the modularity objective** on the SnapATAC/Nyström kNN graph (5-kbp bins, k = 50, MNN batch-corrected) → the 9 major cardiac snATAC clusters[r1].
- **Round 2**: **constant Potts model** Leiden on the same graph, which replaces modularity's degree-normalized objective with a **constant penalty γ per unit of internal density** — explicitly labeled by the authors as **resolution-limit-free**, and used to **preserve rare cell populations**[r1].
- **Why it matters for the heart**: rare cardiac populations (and the snATAC-under-resolved identities: endocardium, myofibroblast — see [[cardiac_endocardial_cell_nrg3_npr3]], [[cardiac_myofibroblast_myh10_mesenchymal]]) are small enough that modularity-based Leiden tends to merge them into a large neighbour cluster.
- **Caveat that limits the recovery**: even CPM cannot recover populations with no distinguishable accessibility signal — the two snATAC-unresolved identities remain unresolved after the two-round scheme[r1].

## Cross-modal Behavior

- **Graph-based, modality-agnostic**: the two-round trick applies to any kNN graph clustering (scATAC or [[snrna_seq]]).
- **Cluster count is a parameter of the objective, not of the biology**: modularity Leiden makes the number of clusters an implicit function of graph size (the resolution limit); CPM makes it an explicit, directly settable parameter — the trade-off is that the CPM γ must be chosen and reported.
- **Two-round reporting discipline**: a two-round scheme means the "major cluster" labels and the "subpopulation" labels come from different objectives, so a subpopulation's parent is not guaranteed to be the round-1 cluster it sits in — verify by membership, not by intuition.
- **Cross-modal concordance unaffected**: the atlas's 93% snATAC↔snRNA annotation agreement was computed after clustering, i.e. it measures the label transfer, not the clustering objective[r1].

## Specificity & Pitfalls

- **"Resolution-limit-free" ≠ "no free parameter"**: CPM still requires a γ (resolution parameter); the claim is that the objective does not *implicitly* impose a size scale, not that the outcome is parameter-free. Any reproduction must report γ and the node-edge density assumptions.
- **Does not fix sparsity**: rare populations can be missed because their nuclei were never captured or because their accessibility signal is too shallow — clustering cannot recover what is not in the graph[r1].
- **Sub-clustering can fragment real types**: the mirror of rare-population preservation is oversplitting; CPM at high resolution splits a continuum (e.g. pericyte vs arterial SMC, [[cardiac_pericyte_acta2_tagln_low]]) into many small clusters, so a co-expression/DA check must follow.
- **Not a replacement for the coarse partition**: do not use the CPM round-2 clusters for cross-study comparison — published cardiac taxonomies use different objectives, so only the round-1/modular standard is comparable across datasets.
- **Documented in this atlas only as a methodological choice**, with no head-to-head benchmark against alternative rare-population methods (no ground-truth rare population was available)[r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- Companion assay: [[sci_atac_seq_polyploid_nucleus_workflow]].
- **Transferable analytic rule**: when a rare population's absence is reported in a scATAC/snATAC atlas, check the clustering objective before reading it as biological absence — modularity-based Leiden in particular has a documented resolution limit that preferentially erases small populations[r1].