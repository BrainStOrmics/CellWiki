---
id: tabula_muris_endothelial_cell_crossorgan_cluster
type: cell_identity
granularity: cell_type
title: Cross-Organ Endothelial Cell Cluster (Tabula Muris FACS Clusters 3 & 48; >=5 Organs)
aliases: [Tabula Muris endothelial cluster 3, Tabula Muris endothelial cluster 48, cluster 3 endothelial, cluster 48 endothelial, cross-organ endothelial cluster, pan-organ EC cluster (TM)]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [tabula_muris_brain_endothelial_heterogeneous, tabula_muris_lec_chodl_limb_muscle, endothelial_cell, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [Pecam1, Cdh5, Vwf, Cldn5]
    neg: [Ptprc, EPCAM]
---

# Cross-Organ Endothelial Cell Cluster (Tabula Muris FACS Clusters 3 & 48; ≥5 Organs)

> The empirical anchor for cross-organ EC aggregation: in the **pooled FACS tSNE** of the 20-organ adult mouse survey, **clusters 3 and 48** are endothelial cells contributed by **≥5 organs**[r1]. This is the evidence that **cell-type identity dominates tissue-of-origin** in the atlas — aorta EC ≈ brain EC ≈ lung EC[r1].

## Contexts

### Mus musculus · Multi-organ (normal, adult ~3 months, perfused; 20 organs)
- **RNA** (`scRNA`, FACS plate-based full-length): endothelial identity +Pecam1[r1], +Cdh5[r1], +Cldn5[r1], -Ptprc[r1] — the defining claim is **cross-organ co-clustering**, not a private marker panel
- **Cluster evidence**: **clusters 3 and 48** of the **54** pooled-FACS clusters contain endothelial cells from **≥5 organs**[r1]; **25 of the 54** clusters contain cells from **≥5 organs** in total[r1]
- **Cluster 3 size / composition**: **n = 2,379** cells, of which **10 thymus cells annotated "leukocyte"** are in fact **`Pecam1+` endothelium** — the paper's worked mis-annotation example[r1]
- **Design that makes the comparison valid**: all 20 organs from the **same 7 mice** (3 female, 4 male; C57BL/6JN, 10–15 weeks); organs **perfused before dissociation** — batch, tissue-of-origin and dissociation effects are controlled by design rather than by modelling[r1]
- **Heterogeneity control**: biologically coherent mixed-organ clusters score **low** on heterogeneity, whereas **cluster 53** (astrocytes admixed with epithelial cells) scores highest — the atlas's annotation warning case[r1]
- **Contrast clusters in the same tSNE**: **clusters 1 and 24** = mesenchymal/stromal cells across **≥4 organs**; **cluster 2** = B cells from fat, limb muscle, lung, spleen, marrow and liver, plus cells annotated leukocyte/lymphocyte from thymus, heart and limb muscle[r1]
- **Consequence for annotation**: treat the atlas as a **cell-type-first reference** rather than organ-first — cross-organ "clusters" are the design, not a defect[r1]

### Mus musculus · Per-organ EC entry points (derived pages)
- **Brain**: the brain contribution to this cross-organ EC compartment, and the survey's **transcriptional heterogeneity among brain endothelial cells**, is recorded at [[tabula_muris_brain_endothelial_heterogeneous]][r1]
- **Limb muscle**: the novel **`Chodl`-expressing limb-muscle population** — one of the four notable discoveries — is recorded at [[tabula_muris_lec_chodl_limb_muscle]][r1]

## Distinguishing

- **vs [[tabula_muris_brain_endothelial_heterogeneous]]**: that page holds the **brain-specific** reading (in-vivo transcriptional heterogeneity); this page holds the **cross-organ aggregation** (clusters 3 & 48). A brain EC is (i) an EC in this cross-organ cluster *and* (ii) a member of the heterogeneous brain EC pool — the two pages are not alternatives[r1].
- **vs [[tabula_muris_lec_chodl_limb_muscle]]**: the `Chodl+` limb-muscle population is a **marker-defined, organ-restricted** entity called out by the authors; membership in the cross-organ cluster is an orthogonal property. Do **not** infer `Chodl+` from cluster membership, nor cluster membership from `Chodl+`[r1].
- **vs [[endothelial_cell]]**: the pan-endothelial gate (`PECAM1`, `CDH5`, `VWF`, `CLDN5`, `KDR`) is inherited from the lineage page; this page adds the **cross-organ cluster fact**, not new markers[r1].
- **vs the lymphatic EC pages** ([[endothelial_lyve1_lymphatic]], [[cardiac_lymphatic_ec_prox1_flt4_pdpn_tucker]], [[pancreatic_neonatal_lymphatic_endothelial]]): those are `LYVE1/PROX1/PDPN/FLT4`-gated lymphatic identities from tumour, human heart and human neonatal pancreas. Tabula Muris pooled ECs by **organ origin**, not by blood-vs-lymphatic split — the cross-organ EC cluster should **not** be assumed to be blood-vascular only[r1].
- **vs the mesenchymal/stromal analogue (clusters 1 & 24, ≥4 organs)**: same phenomenon, different lineage; note the cross-organ threshold differs (≥4 organs for mesenchymal vs ≥5 for endothelial) — these are counts from the same clustering, not a graded claim[r1].
- **vs the B-cell cross-organ cluster (cluster 2)**: cluster 2 is B cells from fat, limb muscle, lung, spleen, marrow and liver **plus** thymus/heart/limb-muscle "leukocyte"/"lymphocyte"-annotated cells — i.e. even the cleanest cross-organ cluster carries mixed annotations[r1].

## Annotation Pitfalls

- **Cluster membership is not a cell-type call per cell**: the paper's annotation is **cluster-level, not per-cell**[r1]. **10 of the 2,379** cells in cluster 3 are mis-annotated as thymus "leukocyte" and are actually `Pecam1+` endothelium — the reverse direction (a "leukocyte" label on a `Pecam1+` cell) is the trap[r1]. Conversely, mis-annotation in this atlas is confined to populations **<30 cells** (<4% of the dataset)[r1].
- **Tissue-of-origin and dissociation effects remain**: cell-type identity is the **dominant** axis, not the only one. Mixed-organ clusters are the design, but **organ covariates are still required** in differential models — cross-organ DEG lists will contain organ-specific dissociation structure (IEG/dissociation-associated transcripts are organ-specific in magnitude, including in limb muscle)[r1].
- **Platform-by-organ gene-detection confound**: FACS yields **~2× more genes/cell** than droplet in seven organs (bladder, liver, lung, mammary gland, trachea, tongue, spleen), but is **comparable in heart and marrow**; libraries were near saturation, so depth does not explain the gap[r1] → [[tabula_muris_gene_detection_platform_organ_confound]]. Never read the genes/cell difference as biological.
- **This page describes the FACS pooled tSNE specifically**: clusters 3 and 48 are **FACS** clusters[r1]. The 44,949 FACS cells and 55,656 droplet cells were retained as separate analytical tracks with only 33 shared populations compared (Pearson r = 0.74–0.90)[r1] — do not quote "cluster 3" against a droplet cluster.
- **Perfused organs deplete circulating ECs**: intended for resident-immune recovery, but it means **blood-associated EC states** are under-represented; absence of a circulating-EC cluster is a design consequence[r1].
- **No sample-size justification / no randomization / no blinding**: the authors were aware of all metadata; the atlas is a descriptive reference[r1].
- **A high cross-organ cluster count is not a licence to merge organs**: 25/54 clusters span ≥5 organs, but the survey explicitly retains organ-specific state information (see the organ-distinguishing TF sets for the four cross-organ shared types — epithelial, endothelial, B, T)[r1].

## References

- [r1] Schaum, N., Karkanias, J., Neff, N. F., May, A. P., Quake, S. R., Wyss-Coray, T., Darmanis, S., Batson, J., Botvinnik, O., Chen, M. B., ... & Wyss-Coray, T. (2018). Single-cell transcriptomics of 20 mouse organs creates a Tabula Muris. Nature, 562(7727), 367-372. 10.1038/s41586-018-0590-4 | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- **Parent**: `parent: endothelial_cell` (`CL:0000115`); `granularity: cell_type`. This page is a **cross-organ aggregation entry**, i.e. an EC identity defined by cluster-level co-clustering rather than by a private marker.
- **Claim to quote verbatim**: endothelial cells from **≥5 organs** co-cluster in **clusters 3 and 48**; **10** of the 2,379 cluster-3 cells are mis-annotated thymus "leukocyte" cells that are `Pecam1+` endothelium[r1].
- **Wider frame**: the atlas-wide statement (54 FACS clusters; 25 spanning ≥5 organs; <4% mis-annotation; heterogeneity scoring) lives at [[tabula_muris_celltype_identity_dominates_batch]]; the platform/detection confound lives at [[tabula_muris_gene_detection_platform_organ_confound]]; the TF-based organ-distinguishing sets for the four cross-organ shared types live at [[transcription_factor_grammar_136_tf_atlas_entanglement]].
- **Platform design**: dual-platform rationale (FACS full-length + 10x droplet 3′ on the same tissue) is at [[tabula_muris_dual_facs_droplet_paired_platform]]; dataset resources are tabula-muris.ds.czbiohub.org, Figshare, **GEO GSE109774**, GitHub[r1].
- **Open questions**: ① the exact per-organ cell counts inside clusters 3 and 48 (the paper reports only the ≥5-organ threshold and cluster-3 total n = 2,379)[r1]; ② whether the two endothelial clusters (3 and 48) differ in arterial/venous/lymphatic content — not resolved by the paper's cluster-level annotation; ③ a cross-dataset EC embedding against the dedicated brain/whole-body EC taxonomies ([[endothelial_tm4sf1_slc38a5_a_v_gradient]], [[endothelial_lyve1_lymphatic]]) has not been attempted[r1].