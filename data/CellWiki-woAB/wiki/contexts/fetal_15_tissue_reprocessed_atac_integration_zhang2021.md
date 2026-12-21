---
id: fetal_15_tissue_reprocessed_atac_integration_zhang2021
type: context
title: Reprocessed Fetal 15-Tissue Chromatin Accessibility Arm (Domcke 2020 integrated; 802,025 fetal cCREs, 111 fetal cell types, 222 combined)
species: Homo sapiens
tissue: Multi-tissue
uberon_id: null
aliases: [Zhang 2021 fetal ATAC arm, reprocessed Domcke 2020, fetal 15-tissue chromatin accessibility atlas, CATLAS fetal arm]
conditions: [fetal]
---

# Reprocessed Fetal 15-Tissue Chromatin Accessibility Arm (Zhang 2021)

> The **fetal arm** of the cross-life-stage human chromatin atlas: **15 fetal tissues** from the **Domcke 2020** sci-ATAC-seq dataset, **reprocessed with the identical QC, clustering and annotation pipeline** used on the adult 30-tissue arm so the two are directly comparable. Fetal-only cCREs: **802,025**; **111 fetal cell types**; combined adult+fetal: **1,154,611 cCREs** across **222 cell types**, spanning **14.8% of the human genome**[r1].

## Study Design & Sampling

| Modality | Platform | Scope | Yield | Key QC |
|---|---|---|---|---|
| **Chromatin** | [[sci_atac_frozen_tissue_pan_tissue_workflow]] (sci-ATAC-seq) | 15 fetal tissues | ~**707,000** integrated nuclei; **111 fetal cell types** | identical gate/QC parameters to the adult arm[r1] |
| **cCRE catalogue** | same per-cluster peak union | fetal-only | **802,025 cCREs** | ENCODE-blacklist filtered |
| **Combined** | identical clustering + annotation | fetal + adult | **1,154,611 cCREs**, **222 cell types**, **14.8%** of the genome | — |

- **Why reprocess rather than union the published calls**: the adult and fetal arms must sit on one feature space before any fetal-vs-adult contrast (correlation, DA testing, entropy restriction, motif dictionaries) is interpretable. The fetal arm is therefore an **integration artifact of this paper**, not a new dataset[r1].
- **Combined nucleus count**: **1,323,041** high-quality nuclei across both arms[r1].
- **Accessibility-only modality**: no expression, histone-mark, methylation, 3D-conformation or spatial readout in either arm[r1].
- **Element distribution**: the combined catalogue covers **69.7%** of the ENCODE cCRE registry and **58.5%** of EpiMap, with **51.0%** / **34.8%** of those registries' elements previously unannotated — see [[cell_type_restricted_ccre_entropy_framework]][r1].

## Spatial Compartments

> Dissociation-based, no spatial readout; **life stage** (fetal) plus donor **tissue** are the only positional labels. Fetal-specific human development is the axis this arm contributes — the adult arm has no developmental timepoint.

- **Fetal–adult conserved compartments**: immune (lymphoid, myeloid) and endothelial cells retain high fetal–adult accessibility correlation and cluster **adjacent to their adult counterparts** — regulatory programs already established in utero[r1].
- **Remodeled compartments**: **neurons, glial cells and skeletal myocytes** show low fetal–adult correlation and extensive differential accessibility; these three lineages dominate the **72,648 fetal-vs-adult DA cCREs** — see [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]][r1].
- **Fetal skeletal myocyte regulatory niche**: MRF-family motif enrichment with DA cCREs at **MYH3** / **MYH8** (embryonic/fetal myosin) versus the adult MEF/AP-1 program at **MYH6/7** (type I slow) and **MYH1/2** (type II fast)[r1].
- **Gastric epithelium**: fetal **Module 92** (ESRR, P = 1e-357) versus adult **Module 93** (FOX, P = 1e-255) — a life-stage module swap inside one epithelial identity[r1].
- **Adrenal cortex**: FOS/JUN-enriched Modules 135–138 recovered in **both** fetal and adult adrenal cortex[r1].

## Cell Roster

### fetal
- **Cardiomyocyte**: [[cardiomyocyte_atrial_ventricular_chromatin_enhancer_states]] — fetal atrial and ventricular counterparts of the adult cardiac clusters; both are atrial-fibrillation-GWAS enriched (FDR < 0.001)[r1]
- **Remodeled lineages**: fetal neurons, glial cells and skeletal myocytes — the three low-correlation groups contributing most fetal-vs-adult DA cCREs[r1]
- **Conserved lineages**: lymphoid, myeloid and endothelial cell types, clustering next to their adult equivalents[r1]
- **Epithelial**: gastric epithelium (fetal Module 92, ESRR-driven) and fetal adrenal cortex (Modules 135–138, FOS/JUN)[r1]
- **Fibroblast**: fetal fibroblast populations carry the **birth-weight GWAS** signal (FDR < 0.01), which is **absent from adult fibroblasts** — see [[fibroblast_adult_seven_subtype_cross_tissue_chromatin]] and [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]][r1]
- **Full roster**: 111 fetal cell types, named through the same annotation vocabulary as the adult 111[r1]

### fetal · life-stage-specific genetic signal
- **Birth weight** → **fetal fibroblasts only** (FDR < 0.01); no enrichment in adult fibroblasts[r1]
- **Atrial fibrillation** → fetal **and** adult atrial + ventricular cardiomyocytes, an example of a **life-stage-conserved** cardiac program despite the fetal origin of the tissue[r1]

## Annotation Pitfalls

- **Do not read the fetal arm as an independent study**: it is the Domcke 2020 data re-clustered under Zhang 2021's pipeline. Any difference from the original Domcke publication is a **pipeline** difference, not a biological one[r1].
- **Life stage is not a covariate you can regress out**: fetal-vs-adult accessibility differences are the object of study here; the arms were kept separate through clustering and only then compared on the shared cCRE space[r1].
- **Two discrete timepoints only**: "fetal" and "adult" are single snapshots with no intermediate developmental series, so a fetal–adult contrast cannot distinguish gradual from switch-like remodeling[r1].
- **Accessibility-only modality**: fetal-vs-adult "remodeling" means **cCRE accessibility** remodeling; no transcriptional or histone validation is included in either arm[r1].
- **Cross-arm comparability depends on the identical pipeline**: the 72,648 DA cCREs and the correlation axis are only meaningful because both arms share the QC gate, the [[two_round_hierarchical_snatac_clustering]] scheme and the annotation vocabulary[r1].
- **Fetal tissue sampling is incomplete** relative to the 30 adult sites (15 vs 30); organ coverage, not biology, limits which lineages can be compared[r1].

## References

- [r1] Zhang, K., Wu, S., Zhang, Z., Zhang, L., Zhang, K., ... & Zhang, M. Q. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Relationship to sibling contexts**: this page is a **parentless context**, running parallel to the adult arm [[adult_30_tissue_sciatac_atlas_zhang2021]]. Neither page's clusters should be merged into one roster; the union exists only as the 1,154,611-cCRE / 222-cell-type feature space.
- **Upstream dataset**: Domcke et al. (2020) fetal sci-ATAC-seq, reprocessed here; the original publication is **not** a separate reference in this batch — attribute the fetal data to [r1] with the reprocessing noted.
- **Companion feature pages**: [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]], [[cell_type_restricted_ccre_entropy_framework]], [[tf_motif_module_master_regulator_dictionary_zhang2021]], [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]].
- **Companion assay pages**: [[sci_atac_frozen_tissue_pan_tissue_workflow]], [[two_round_hierarchical_snatac_clustering]], [[abc_activity_by_contact_promoter_capture_hic_linkage]].
- **Reuse rule**: any life-stage claim must state the arm — `fetal` (this page) or `adult` ([[adult_30_tissue_sciatac_atlas_zhang2021]]). "Human cCRE" without an arm label is ambiguous in this atlas[r1].