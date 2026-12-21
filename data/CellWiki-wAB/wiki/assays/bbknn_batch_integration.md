---
id: bbknn_batch_integration
type: assay
title: BBKNN Batch-Effect Removal via k-Nearest-Neighbor Graph Construction (batch_key=patient, 40 PCs)
modality: multiome
aliases: [BBKNN, Batch-Balanced k-Nearest Neighbors, bbknn, batch-balanced kNN graph]
---

# BBKNN Batch-Effect Removal via k-Nearest-Neighbor Graph Construction

> Graph-based, **embedding-preserving** batch integration: instead of correcting the expression matrix or learning a shared latent space, BBKNN **builds the kNN graph within each batch** and merges the neighbor sets, so downstream Leiden/UMAP operate on a batch-balanced graph.

## Detection Biases

- **No expression correction**: BBKNN modifies only the neighbor graph, not the PCA/UMAP coordinates — batch-associated expression differences (e.g. dissociation stress, ambient RNA) remain visible in the corrected embedding and can still drive marker interpretation[r2].
- **Batch-balanced neighborhoods flatten biology shared within a batch**: because neighbors are drawn **per batch**, a state present in only one patient cannot reach its natural k; rare or patient-private states are under-connected and tend to fragment into small clusters[r2].
- **`neighbors_within_batch` sets the per-batch k**: too small → each cell's neighborhood is dominated by its own batch and local structure is lost; too large → clusters merge across distinct states. The choice is a free parameter with no expression-level diagnostic[r2].
- **Embedding-quality dependency**: BBKNN operates on a fixed PCA basis (in the Tang 2023 atlas, **40 PCs**), so strongly over- or under-specified dimensionality propagates directly into the graph[r1].
- **Order/scale invariance caveats**: results depend on the batch key granularity — using `patient` (as in the Tang 2023 atlas) removes donor effects but **retains cancer-type structure**; using cancer type as batch would instead erase the biology of interest[r1].

## QC & Artifact Signals

- **Cluster granularity is a graph-density artifact**: two-round Leiden at different resolutions (Tang 2023: 1.0 then 0.6) on a BBKNN graph gives subset boundaries that shift with resolution — treat subset counts as operational, not biological, unless stable across resolutions[r1].
- **Small-batch cells get unstable neighbors**: patients contributing few NK cells (common in the pan-cancer atlas, 716 patients / 160,011 NK cells) produce sparse per-batch neighborhoods, so their cluster assignment has low confidence[r1].
- **Do not interpret UMAP distances as biology**: BBKNN changes the graph, not the embedding metrics, so inter-cluster UMAP distances are not comparable to unintegrated UMAP[r2].
- **Doublet screening must precede integration**: heterotypic doublets bridge batches and become shared neighbors, inflating mixed clusters — in the Tang 2023 atlas doublet removal was done by Scrublet before clustering (see [[computational_cell_gating_scrna]])[r1].

## Cross-modal Alignment

- BBKNN is **RNA-only** here (10x 5′ v3 GEX, new data) and requires **one modality's PCA basis**; it does not produce a shared multimodal space, so protein validation (mIF/FACS) is separate[r1].
- Comparisons with **Harmony**-based integration (common in tumor-immune atlases, e.g. [[scrna_tcr_10x_5p_paired]]) are not interchangeable: Harmony corrects a low-dimensional embedding, BBKNN corrects the graph — cluster labels and composition percentages can differ between the two[r2].
- When transferring Tang 2023 subset labels to another cohort, re-run BBKNN on the target cohort's own batch key and verify subset identity by markers, not by label name[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44
- [r2] Polański, K., Young, M. D., Miao, Z., Meyer, K. B., Teichmann, S. A., & Park, J.-E. (2020). BBKNN: fast batch alignment of single cell transcriptomes. Bioinformatics, 36(3), 964-965. | year: 2020 | if: 4.4 | weight: 0

## Notes

- Implementation as used in the Tang 2023 atlas: [[scrna_10x_3p]] 5′ v3 counts → PCA **40 PCs** → `bbknn` with `batch_key = patient` → **two-round Leiden** (resolution **1.0**, then **0.6**) → UMAP[r1].
- Canonical use case: large multi-patient compendia (716 patients, 24 cancer types) where per-patient harmonization is mandatory and expression-matrix correction is undesirable[r1].
- Cohort frame: [[pan_cancer_nk_atlas_tang2023]].
- **Chosen alternative to expression correction** because the atlas pools heterogeneous public compendia with different chemistries; the authors accept residual platform differences in exchange for not distorting marker levels[r1].