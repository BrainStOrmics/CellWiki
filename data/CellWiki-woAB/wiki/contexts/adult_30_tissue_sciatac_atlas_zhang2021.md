---
id: adult_30_tissue_sciatac_atlas_zhang2021
type: context
title: Adult Human 30-Tissue sci-ATAC-seq Chromatin Atlas (Zhang 2021; 615,998 nuclei, 111 cell types, 890,130 cCREs)
species: Homo sapiens
tissue: Multi-tissue
uberon_id: null
aliases: [Zhang 2021 adult ATAC atlas, CATLAS adult human enhancer atlas, 30-tissue sci-ATAC atlas, adult human chromatin accessibility atlas]
conditions: [normal]
---

# Adult Human 30-Tissue sci-ATAC-seq Chromatin Atlas (Zhang 2021)

> The **adult arm** of the first cross-organ, cross-life-stage human chromatin-accessibility atlas: **615,998 high-quality nuclei** from **30 adult anatomic sites** (postmortem GTEx/ENTEx), clustered by [[two_round_hierarchical_snatac_clustering]] into **30 major groups → 111 cell types**, and called into **890,130 non-overlapping cCREs**, of which **420,152** were previously unannotated[r1].

## Study Design & Sampling

| Modality | Platform | Scope | Yield | Key QC |
|---|---|---|---|---|
| **Chromatin** | [[sci_atac_frozen_tissue_pan_tissue_workflow]] (sci-ATAC-seq, combinatorial indexing of nuclei) | 30 adult anatomic sites, flash-frozen postmortem (GTEx/ENTEx) | **615,998 high-quality nuclei**; **111 cell types** | median **2,822** unique fragments/nucleus; mean **TSS enrichment 12.8 ± 3.2**; mean **6,464** raw reads; median **duplication 44.88%**[r1] |
| **cCRE catalogue** | per-cluster peak union, non-overlapping | pan-adult union | **890,130 cCREs** (58.9% of the ENCODE cCRE registry); **420,152 novel**[r1] | ENCODE-blacklist filtered |
| **Combined with fetal arm** | identical QC/clustering/annotation | adult + fetal | **1,154,611 cCREs** across **222 cell types** = **14.8% of the human genome**[r1] | — |

- **Accessibility-only modality**: nuclei are dissociated, so there is **no RNA, histone-mark, methylation, 3D-conformation or spatial readout** — annotation runs on promoter accessibility as a gene-activity proxy plus PanglaoDB markers[r1].
- **Donor eligibility** excluded metastatic cancer and chemotherapy within 2 years; postmortem tissue means RNA-quality-linked cell loss cannot be assessed[r1].
- **Data access**: Mendeley Data 10.17632/yv4fzv6cnm.1 and CATLAS http://catlas.org/humanenhancer [r1].
- **Element distribution**: **80.94%** of cCREs lie **>2,000 bp from any annotated TSS**; gene-distal elements show the larger cross-cell-type accessibility variance — see [[cell_type_restricted_ccre_entropy_framework]][r1].

## Spatial Compartments

> The adult arm is **dissociation-based**, not spatially resolved: donor **tissue** is the only positional label. Anatomic provenance is therefore recorded per cluster rather than per section. `near:` relations below are expression/accessibility-inferred co-occurrence, not imaging.

- **Parenchymal / organ-restricted niche**: [[cardiomyocyte_atrial_ventricular_chromatin_enhancer_states]] in heart; thyroid follicular cells in thyroid; lung pneumocytes in lung; hepatocytes in liver — each confined to one tissue[r1].
- **GI epithelium**: [[enterocyte_colon_chromatin_atac_three_subclusters]] — 3 colon epithelial clusters, 1 small-intestine enterocyte cluster and 2 goblet clusters (colon vs small intestine)[r1].
- **Ubiquitous stromal compartment**: [[fibroblast_adult_seven_subtype_cross_tissue_chromatin]] — 7 subtypes spanning diverse tissues with a shared core fibroblast cCRE set plus subtype-unique elements[r1].
- **Cross-organ immune and vascular compartments**: myeloid and endothelial populations cluster **by cell type, not by tissue or donor**, i.e. they are prevalent pan-organ compartments[r1].

## Cell Roster

### normal
- **Cardiomyocyte**: [[cardiomyocyte_atrial_ventricular_chromatin_enhancer_states]] — atrial and ventricular clusters with heart-enhancer accessibility z ≈ 1.41 / 1.43[r1]
- **GI epithelium**: [[enterocyte_colon_chromatin_atac_three_subclusters]] (3 colon clusters + 1 SI enterocyte cluster), [[intestinal_goblet_cell]] (2 clusters: colon vs small intestine)[r1]
- **Rare gut populations** (recovered by subclustering): enterochromaffin **0.060%**, tuft **0.050%**, Paneth **0.045%** of nuclei[r1] — see [[two_round_hierarchical_snatac_clustering]]
- **Stromal**: [[fibroblast_adult_seven_subtype_cross_tissue_chromatin]] (7 subtypes)[r1]
- **Immune / endothelial**: pan-organ leukocyte and endothelial clusters; these group by cell identity rather than by tissue or donor[r1]
- **Organ-restricted epithelial**: thyroid follicular cell, lung pneumocyte, hepatocyte — one tissue each[r1]

### normal · bulk-reference coverage gap
- **ENCODE-blind cell types**: **44/111** adult cell types (**40%**) show **no significant correlation with any ENCODE bulk DNase-seq biosample**; their median maximal abundance in any tissue is **3.2%**, and **36/44 (81.8%)** are <10% of cells in any tissue — see [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]][r1]
- **Caveat**: a bulk-blind designation is a property of *biosample coverage*, not of biological uniqueness — read it as "not assayed once, in the right cell type" rather than "absent"[r1]

## Annotation Pitfalls

- **Accessibility ≠ expression**: cluster annotation rests on **promoter accessibility** as a gene-activity proxy and on PanglaoDB marker sets; a cluster can be confidently annotated at the chromatin level while a matched expression readout would disagree. Nothing in this arm was measured transcriptionally[r1].
- **Two-round clustering hierarchy**: the 111 cell types are not a flat partition — 30 major groups were subclustered (22/30, **73%**, split further). Always state whether a label comes from round 1 or round 2; see [[two_round_hierarchical_snatac_clustering]][r1].
- **Composition is nuclei-based, not cell-based**: postmortem flash-frozen tissue plus nucleus dissociation means anucleate and fragile cells are under-recovered and the reported proportions are *nuclear* fractions[r1].
- **Cross-organ clustering is a feature, not leakage**: immune and endothelial clusters merging across tissues is expected because their regulatory programs are shared; conversely, tissue-restricted specialization (e.g. the 7 fibroblast subtypes) is retained. Do not "correct" either pattern[r1].
- **This is an adult-only view**: fetal–adult comparisons require the reprocessed fetal arm [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]], which was run through the *same* QC/clustering/annotation to make the two arms comparable[r1].
- **Registry novelty claims are union-level**: "420,152 novel" is measured against the ENCODE cCRE registry at time of publication (the union covers 69.7% of ENCODE and 58.5% of EpiMap, with 51.0%/34.8% of those registries' elements previously unannotated) — see [[cell_type_restricted_ccre_entropy_framework]][r1].

## References

- [r1] Zhang, K., Wu, S., Zhang, Z., Zhang, L., Zhang, K., ... & Zhang, M. Q. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Relationship to sibling contexts**: this page is a **parentless context**. Its fetal counterpart is [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] (Domcke 2020 arm reprocessed with the same pipeline); the two arms together give 222 cell types and 1,154,611 cCREs.
- **Companion assay pages**: [[sci_atac_frozen_tissue_pan_tissue_workflow]], [[two_round_hierarchical_snatac_clustering]], [[abc_activity_by_contact_promoter_capture_hic_linkage]]; the LDSC and deltaSVM layers are described in [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]].
- **Companion feature pages**: [[cell_type_restricted_ccre_entropy_framework]], [[tf_motif_module_master_regulator_dictionary_zhang2021]], [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]], [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]], [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]].
- **Cell-type pages derived from this arm**: [[cardiomyocyte_atrial_ventricular_chromatin_enhancer_states]], [[enterocyte_colon_chromatin_atac_three_subclusters]], [[fibroblast_adult_seven_subtype_cross_tissue_chromatin]].
- **Scale caveat for reuse**: the atlas is **1.3 M nuclei** pan-atlas, but per-tissue depth is uneven; rare gut types at 0.045–0.060% sit near the detection floor, so absence of an additional rare population is a power statement[r1].