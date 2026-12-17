---
id: transcription_factor_grammar_136_tf_atlas_entanglement
type: feature
feature_kind: program
title: Transcription-Factor Grammar of Cell Types — 1,016 TFs Expressed, 136 TFs Suffice, Entanglement 0.11
aliases: [TF grammar, TF entanglement, transcription factor grammar, 136 TFs, Tabula Muris TF framework]
modalities: [rna]
key_cells: [endothelial_cell, t_cell, epithelial_cell, b_cell, hepatocyte, satellite_cell, oligodendrocyte]
---

# Transcription-Factor Grammar of Cell Types (1,016 TFs → 136 TFs; Entanglement 0.11)

> The most transferable analytical result of Tabula Muris 2018: **1,016 transcription factors** are expressed somewhere in the 20-organ atlas, and a **TF-only** view of averaged per-cell-type profiles reproduces the cell-ontology dendrogram far better than surface markers or splicing factors — with **136 TFs sufficient to define all cell types across all organs**[r1].

## Composition / Mapping

- **TF universe**: 1,016 TFs expressed across the atlas (mouse TF annotation)[r1].
- **TF-only clustering quality**: hierarchical clustering of averaged cell-type TF profiles reproduces the cell-ontology dendrogram with **entanglement = 0.11**, vs **0.22** for cell-surface markers, **0.25** for RNA-splicing factors, and **0.34** for surface markers + splicing factors combined[r1].
- **Minimal set**: **random-forest variable selection** yields **136 TFs** sufficient to define **all cell types across all organs**[r1].
- **Per-type distinguishing TF sets**: range from **2 to 813 TFs** and are **not unique to each type** — i.e. a shared, **combinatorial** TF grammar rather than private marker codes per type[r1].
- **Reprogramming corollary**: published reprogramming cocktails are recapitulated by the data, and for **hepatocytes, satellite cells and oligodendrocytes** the published reprogramming TFs are the **top variables** segregating those cell types → [[tf_set_reprogramming_factor_nomination]][r1].
- **Organ-distinguishing TF sets** for the four cross-organ shared types (epithelial, endothelial, B, T) enable systematic comparison of organ-specific regulatory programs within one cell type[r1].

## Cross-modal Behavior

- **RNA only in this paper**: the framework is built on averaged scRNA-seq cell-type profiles (both plate-based and droplet arms of [[tabula_muris_dual_facs_droplet_paired_platform]])[r1].
- **No chromatin arm**: motif accessibility was not assayed (no scATAC in Tabula Muris 2018), so "TF grammar" is a **transcript-level** statement about TF expression, not a regulatory-network or motif-activity statement[r1].
- **Depth dependence**: TF expression is sparse in droplet 3′ data; the entanglement result is computed on averaged profiles (a pooling step that mitigates per-cell dropout) — do not expect the same signal from per-cell TF detection ([[tabula_muris_gene_detection_platform_organ_confound]])[r1].

## Specificity & Pitfalls

- **Entanglement is a tree-similarity metric, not an accuracy score**: 0.11 vs 0.22 means TF profiles align better with the ontology tree than surface-marker profiles; it does **not** prove TFs are uniquely determining or that any single TF is a cell-type marker[r1].
- **"136 TFs suffice" is a compressed-panel claim, not a marker panel**: it is the number required to *separate all cell types in this atlas* by random-forest variable selection; it does not transfer as a fixed list to new tissues/species without refitting[r1].
- **Per-type TF sets are non-exclusive by design**: distinguishing sets of 2–813 TFs overlap across types. Do **not** treat a type's TF set as a specific marker list, and do not read "not unique" as a failure — it is the combinatorial-grammar claim[r1].
- **Cell-type averaging hides states**: the analysis is on *cell-type* averages; state-level TF programs (e.g. the MHC-II program of [[activated_t_cell_mhc_class_ii_expression]]) are not the target unit here[r1].
- **Cluster-level annotation inherited**: the atlas's clusters are annotated at cluster level (<4% mis-annotation confined to <30-cell populations; see [[tabula_muris_celltype_identity_dominates_batch]]), so the dendrogram being reproduced inherits that annotation granularity[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., et al. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Reuse pattern**: cite this page for any claim of the form "TFs encode cell-type identity better than surface markers" / "a small TF panel suffices to separate cell types" — always with the mouse whole-body atlas scope and the averaged-profile caveat.
- **Child page**: [[tf_set_reprogramming_factor_nomination]] (the actionable reprogramming corollary).
- **Context page**: [[tabula_muris_2018_20_organ_mouse_atlas]].
- **Open question**: whether the 0.11 entanglement replicates in an independent mouse multi-organ dataset and in human multi-organ atlases, and whether motif-accessibility (scATAC) reproduces the same grammar.