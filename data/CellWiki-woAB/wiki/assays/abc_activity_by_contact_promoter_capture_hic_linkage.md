---
id: abc_activity_by_contact_promoter_capture_hic_linkage
type: assay
title: Activity-by-Contact (ABC) Model with Promoter Capture Hi-C (15 adult tissues) — 5,723,307 distal cCRE–gene linkages
modality: chromatin
aliases: [ABC model, Activity-by-Contact, ABC linkage, promoter capture Hi-C cCRE linkage, ABC score linkage, activity-by-contact enhancer-gene map]
---

# Activity-by-Contact (ABC) Model with Promoter Capture Hi-C

> Linking **gene-distal cCREs to their target genes** by combining **chromatin activity** (from the single-cell atlas) with **physical contact** (promoter capture Hi-C from **15 adult tissues**). Applied across the **111 adult cell types**, the model yields **5,723,307 unique distal cCRE–gene linkages** and is the target-gene step of the atlas's variant-to-function pipeline[r1].

## Protocol Architecture

- **Inputs**: (i) per-cell-type cCRE **activity** from the [[sci_atac_frozen_tissue_pan_tissue_workflow]] atlas; (ii) **promoter capture Hi-C** contact frequencies from **15 adult tissues**[r1].
- **Model**: ABC score = enhancer **activity** × **contact frequency** to the promoter, normalized over the candidate element set — i.e. it converts an accessibility-only atlas into a **gene-level regulatory map** without any expression measurement[r1].
- **Output scale**: **5,723,307** unique distal cCRE–gene linkages; **median 726,514 linkages total per cell type**; **6,804 cell-type-specific linkages per cell type**[r1].
- **Why distal linkage is mandatory here**: **80.94%** of the atlas's cCREs lie >2 kbp from any annotated TSS, so promoter-proximal gene assignment would leave most of the catalogue unassigned — see [[cell_type_restricted_ccre_entropy_framework]][r1].
- **Position in the variant pipeline**: ABC is the **first** of three filters in the atlas's variant-to-function chain; the final prioritized set is defined below.

## The 361-variant variant-to-function chain

| Step | Filter | Yield |
|---|---|---|
| 1 | **ABC linkage** (this page) — cCRE linked to a target gene | ABC map above, per cell type |
| 2 | **Bayesian fine-mapping** over **48 GWAS**, posterior inclusion probability **PPA > 0.1** | **3,096** likely causal variants in cCREs; **2,096** with an ABC-linked target gene |
| 3 | **deltaSVM** with **94 TF models** — variant predicted to alter TF binding | **527** variants |
| **Final** | all three filters together (cell-type cCRE **and** altered TF binding **and** linked target gene) | **361 prioritized variants** |

- The prioritization is **conjunctive**: a variant must be accessible in a specific cell type, alter a predicted TF binding site, and have a linked target gene. Dropping any one filter enlarges the set by ~6–9× (3,096 → 527 → 361)[r1].
- **Cell-type resolution of the prioritization** is the atlas's own 111-cluster partition — a variant's "cell type" is the cluster whose cCRE contains it, not a cell-type assignment of the gene[r1].

## Detection Biases

- **Contact is measured in 15 tissues, activity in 111 cell types**: the contact matrix is a **tissue-level** input (promoter capture Hi-C) while the activity term is **cell-type-level**. In cell types with no matching capture Hi-C tissue, the ABC score leans on the activity term — an asymmetry that is invisible in the final linkage count[r1].
- **Contact frequency is not a cell-type-specific measurement**: promoter capture Hi-C pools cells from a tissue, so "cell-type-specific linkage" arises from the **activity** term only[r1].
- **ABC scores are relative within a candidate set**: the score is normalized over candidate elements per promoter, so scores are not comparable across genes — a threshold such as **ABC score > 0.015** (used for [[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]]) is only meaningful against the same normalization[r1].
- **A linkage is a prioritization, not a functional demonstration**: neither CRISPR deletion nor reporter assays are part of this pipeline — see the two worked variant cases for what is and is not measured[r1].
- **Accessibility-only upstream**: the activity term inherits every bias of [[sci_atac_frozen_tissue_pan_tissue_workflow]] (nuclei-based, frozen tissue, no expression)[r1].
- **Gene-distal elements carry more variance than promoters**: the atlas shows gene-distal cCREs have larger cross-cell-type accessibility variance, which is exactly the signal ABC is designed to capture — but it also means distal linkages are the least stable across datasets[r1].

## QC & Artifact Signals

- **Linkage count per cell type is the sanity check**: a cell type far below the **6,804** cell-type-specific median suggests an under-clustered or shallow cluster rather than a biology result[r1].
- **Distal fraction**: with **80.94%** of cCREs >2 kbp from a TSS, a linkage map that assigns most cCREs to their nearest promoter is not using the contact term — the ABC assumption should be audited against the distance distribution[r1].
- **Fine-mapping PPA is prior-dependent**: the **3,096** variants at PPA > 0.1 are posteriors under a prior; low locus power in a GWAS shrinks credible sets, so "no ABC-linked variant" in a trait is not evidence of no regulatory mechanism[r1].
- **deltaSVM is a prediction, not an assay**: the **94 TF models** give a sequence-based binding-change score; a disrupted or created site still needs a footprint/EMSA/reporter test — the two curated cases ([[rs75621460_tgfb1_osteoarthritis_immune_ccre_erg1]], [[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]]) are predictions of this class[r1].
- **Heritability enrichment is a separate axis**: ABC linkages are **not** the enrichment statistic — cell-type–trait heritability comes from stratified LDSC over the same cCRE sets ([[stratified_ldsc_celltype_trait_associations_3220_zhang2021]])[r1].

## Cross-modal Alignment

- **ABC bridges accessibility to genes without expression**: the contact term substitutes for co-expression, which matters because this atlas has **no RNA arm** — the same logic that promoter accessibility uses as a gene-activity proxy downstream[r1].
- **Comparison with co-accessibility linkage**: this atlas uses **promoter capture Hi-C** rather than within-modality co-accessibility correlation (cf. Cicero-style linkage used in the cardiac atlas [[human_heart_sci_atac_snrna_hocker2021]]). The two answer the same question from different evidence — contact (physical) vs co-variation (statistical); they are not interchangeable[r1].
- **Downstream consumers**: [[rs16940186_irf8_ulcerative_colitis_gut_epithelial_enhancer]] (ABC score > 0.015 to the **IRF8** TSS) and [[rs75621460_tgfb1_osteoarthritis_immune_ccre_erg1]] (predicted target **TGFB1**); the prioritization set as a whole is summarized in [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]].
- **Sibling method pages**: [[cell_type_stratified_ldsc_gwas_enrichment]] (the heritability axis, same cCRE sets), [[tf_motif_module_master_regulator_dictionary_zhang2021]] (the motif dictionary that deltaSVM's 94 models draw on).

## References

- [r1] Zhang, K., Wu, S., Zhang, Z., Zhang, L., Zhang, K., ... & Zhang, M. Q. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Companion contexts**: [[adult_30_tissue_sciatac_atlas_zhang2021]] (the 111 adult cell types the linkages are computed over) and [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] (fetal arm; ABC contact input is the 15 **adult** tissues).
- **Companion assay pages**: [[sci_atac_frozen_tissue_pan_tissue_workflow]], [[two_round_hierarchical_snatac_clustering]].
- **Transferable rule**: a variant-to-gene claim from an accessibility-only atlas requires three separate statements — which cell type's cCRE, what the predicted effect on the motif is, and how the target gene was linked. The atlas's own answer is the three-filter 361-variant set[r1].