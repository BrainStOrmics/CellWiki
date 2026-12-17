---
id: nnls_gene_activity_cluster_matching_atac_to_rna
type: assay
title: NNLS Gene-Activity Cluster Correspondence — ATAC Louvain clusters matched to matched-tissue RNA clusters by non-negative least squares, then refined at marker loci
modality: chromatin
aliases: [NNLS cluster matching, gene-activity NNLS annotation, RNA-anchored ATAC annotation, sci-ATAC to sci-RNA cluster matching]
---

# NNLS Gene-Activity Cluster Correspondence (ATAC → RNA)

> The annotation pipeline of the fetal chromatin atlas: **annotate in RNA first**, then match each **sci-ATAC Louvain cluster** to **matched-tissue sci-RNA-seq3 clusters** by **non-negative least squares (NNLS)** on **gene-activity scores**, and finish by **manual inspection of the accessibility landscape at marker loci**[r1].

## Composition / Mapping

1. **RNA-first reference**: cell types are annotated in the **matched-tissue sci-RNA-seq3** data (~5 M cells, ~4 M high-quality) from marker-gene expression — the RNA arm is the source of labels, never the ATAC arm[r1].
2. **Per-tissue ATAC clustering**: sci-ATAC-seq3 nuclei are **Louvain-clustered within each tissue**; no cross-tissue joint embedding is required for annotation[r1].
3. **Gene-activity score**: for each gene, count **transposition events in the gene body + 2 kb upstream of the TSS** — the chromatin analogue of expression[r1].
4. **NNLS matching**: each ATAC cluster's gene-activity vector is regressed on the per-cluster RNA cluster profiles with **non-negativity constraints**; the fitted coefficients say which RNA cluster(s) the ATAC cluster is composed of[r1].
5. **Manual refinement**: the cluster's accessibility landscape at **marker loci** is inspected and the NNLS call may be overridden or merged[r1].
6. **Compression to a roster**: 172 initial clusters → **124 annotations** → **54 main cell-type annotations** (54–59 including low-confidence) — labels are intentionally broad / "preliminary"[r1].

## Cross-modal Behavior

- **Worked example of the manual step**: an initially **unannotated cluster 8** showed specific accessibility at ***TTR*** and was **merged into cluster 3 (hepatoblasts)** — i.e. a chromatin-only call that NNLS alone did not resolve[r1].
- **Labels are 1:1 with RNA "main cell types"**: the 54 annotations correspond to the RNA arm's main cell types rather than to finer ATAC-only states[r1].
- **Cluster grouping is by cell type, not batch or individual**: related cell types (blood lineages; secretory epithelium; PNS/CNS neurons) colocalize in the global UMAP of **790,957 cells**, while tissue of origin does not drive the embedding[r1].
- **Broadly distributed lineages emerge without a lineage-first clustering step**: stromal (9 organs), endothelial (13/15 organs), lymphoid (7), myeloid (10)[r1].
- **The RNA arm can miss what ATAC sees**: an unannotated placental cluster with **GATA1::TAL1** motif enrichment co-clustered with erythroblasts and was called an **erythroblast** — a cell type **absent from the matching placental RNA data**[r1]. See [[maternal_cell_detection_placenta_y_read_ratio_souporcell]].
- **Chromatin out-resolves expression at motif level**: motif enrichment on cell-type-specific peaks is computed per annotation, so a finer ATAC motif program (e.g. NFE2 vs NFYB/KLF1 in erythroblasts) is visible even where the label is broad — see [[erythroblast_subclusters_gata1_tal1_nfe2_klf1_succession]][r1].

## Specificity & Pitfalls

- **The method is reference-dependent by construction**: without a matched-tissue RNA dataset there is no annotation — NNLS is a **label-transfer** step, not an unsupervised discovery step[r1].
- **NNLS gives a mixture, not a single label**: the coefficients are non-negative and need not be sparse; a cluster that is a mix of two RNA types is reported as such, so a "pure" annotation is a compression decision, not an NNLS output[r1].
- **Gene body + 2 kb is a proxy with known decoupling**: distal regulatory elements dominate accessibility variance, so a cluster defined at a distal element can match the wrong RNA profile — hence the mandatory marker-locus manual pass[r1].
- **Depth limits small clusters**: the ATAC arm has ~0.8 M nuclei versus the RNA arm's ~4 M, so **small clusters may be missed** and absence from the ATAC roster is a power statement[r1].
- **Do not read the 54 labels as a full taxonomy**: they are explicitly preliminary and broad; 9 unannotated clusters are likely **doublets**, and 54–59 includes low-confidence calls[r1].
- **Not the same as promoter-proxy annotation** used in the frozen-tissue CATLAS workflow ([[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]]), which has **no paired expression data** and annotates with PanglaoDB marker sets on **promoter** accessibility[r1].
- **Cluster labels are not canonical cell-identity ids**: the atlas labels are tissue-level names; map them to `cell_identity` pages before using them as gating claims[r1].

## References

- [r1] Domcke, S., Hill, A. J., Ameen, R., Girtman, S. J., Shendure, J., Trapnell, C., ... & Cusanovich, D. A. (2020). A human cell atlas of fetal chromatin accessibility. Science, 370(6518), eaba7612. 10.1126/science.aba7612 | year: 2020 | if: 44.7 | weight: 41.7

## Notes

- **Companion context**: [[domcke2020_human_fetal_chromatin_accessibility_atlas]].
- **Companion assay pages**: [[sci_atac_seq3_three_level_ligation_indexing]] (the assay that produced the clusters), [[tf_motif_expression_correlation_activator_repressor_classification]] (the downstream TF layer that also uses the sci-RNA-seq3 arm).
- **Transferable rule**: any ATAC cluster annotation derived this way must state **(i) which RNA reference**, **(ii) the gene-activity window** (gene body + 2 kb), and **(iii) whether a manual marker-locus pass was applied**[r1].
- **Alternative in the same atlas**: motif-enrichment / site-cluster analyses operate on the cCRE space directly and do not require the RNA reference — see [[ccre_site_cluster_promoter_11_ctcf_loop_anchor_1_region_umap]][r1].