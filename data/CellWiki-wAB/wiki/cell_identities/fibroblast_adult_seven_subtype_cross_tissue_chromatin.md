---
id: fibroblast_adult_seven_subtype_cross_tissue_chromatin
type: cell_identity
granularity: cell_type
title: Adult Fibroblast Cross-Tissue Chromatin Subtypes (7 subtypes; shared core fibroblast cCREs + 7 subtype-unique element sets)
aliases: [adult fibroblast chromatin subtypes, fibroblast subtypes (chromatin atlas), 7 fibroblast clusters, cross-tissue fibroblast chromatin subtypes]
cl_id: CL:0000057
parent: fibroblast
confused_with: [pericyte, smooth_muscle_cell, cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation, cardiac_activated_fibroblast_fb4_postn]
core_signature:
  rna:
    pos: [COL1A1, COL1A2, DCN, LUM, PDGFRA]
    neg: [EPCAM, PECAM1, PTPRC]
  chromatin:
    motifs: [PRRX1, TWIST1, AP1, TEAD1]
---

# Adult Fibroblast Cross-Tissue Chromatin Subtypes (7 subtypes)

> Fibroblasts are the **one group in the 30-tissue chromatin atlas that resolves by both subtype and tissue origin**: accessibility clustering yields **7 fibroblast subtypes** spanning diverse tissues, built from a **shared core fibroblast cCRE set** plus **7 subtype-unique regulatory element sets**[r1]. By contrast, endothelial and myeloid cells cluster **by cell type, not by tissue or donor**[r1].

## Contexts

### Homo sapiens · Multiple tissues (adult, 30 sites, postmortem GTEx/ENTEx) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq` + SnapATAC two-round clustering, 615,998 nuclei / 111 cell types): the fibroblast major group splits in round 2 into **7 subtypes**, the only lineage in the atlas that subdivides along **both** subtype and tissue origin[r1].
- **Chromatin** (`cCRE` architecture): a **shared core fibroblast cCRE set** is accessible across all 7 subtypes, and each subtype carries its own **subtype-unique element set** — the general atlas pattern of restricted cCREs applied within a single lineage (see [[cell_type_restricted_ccre_entropy_framework]])[r1].
- **Chromatin** (`gene-activity proxy`, promoter accessibility): the shared core is read out through promoter-accessibility gene-activity scores for the pan-fibroblast module `+COL1A1`, `+COL1A2`, `+DCN`, `+LUM`, `+PDGFRA`, with mesenchymal exclusion of the epithelial/endothelial/immune gates `-EPCAM`, `-PECAM1`, `-PTPRC`[r1].
- **Chromatin** (`motif`): the fibroblast clusters' accessible cCREs carry mesenchymal/ECM motif programs — `PRRX1`, `TWIST1`, `AP1` and `TEAD1` — the shared motif backbone of the lineage, while the discriminating accessibility signal between the 7 subtypes lies in their subtype-unique element sets rather than in this core motif program[r1].
- **Chromatin** (`GWAS stratified LDSC`): **standing-height** GWAS variants enrich in **all adult fibroblast populations (FDR < 0.001)** — a pan-fibroblast signal, not subtype-specific (see [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]])[r1].
- **Chromatin** (`GWAS stratified LDSC`): **balding** enriches in **adult dermal fibroblasts specifically (FDR < 0.001)** — the atlas example of a trait resolved to one fibroblast subtype[r1].
- **Chromatin** (`GWAS stratified LDSC`): **myocardial fractal dimensions** enrich in **adult cardiac fibroblasts only (FDR < 0.1)** — a weaker, single-subtype signal[r1].
- **Chromatin** (`GWAS stratified LDSC`): **coronary artery disease** additionally enriches in fetal **and** adult fibroblasts alongside pericytes and endothelial cells (FDR < 0.01), with the strongest CAD signal in adult vascular smooth muscle (FDR < 0.001)[r1].

### Homo sapiens · Multiple tissues (fetal, reprocessed Domcke 2020 arm) <!-- r1 -->
- **Chromatin** (`sci-ATAC-seq`, reprocessed with identical QC/clustering): **birth-weight** GWAS variants enrich in **fetal fibroblasts (FDR < 0.01)** and **not** in adult fibroblasts — the sharpest life-stage restriction reported for any fibroblast signal[r1].
- **Chromatin** (`cCRE` cross-life-stage): fibroblasts sit on the **conserved** side of the fetal–adult divergence axis (unlike neuron, glia, skeletal myocyte), i.e. no extensive fetal-vs-adult chromatin remodeling is reported for this lineage (see [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]])[r1].
- **Coverage** (`ENCODE bulk DNase-seq`): the atlas-wide gap applies — 44/111 adult cell types correlate with **no** ENCODE bulk DNase-seq biosample, so fibroblast subtypes that are a small fraction of any tissue cannot be substituted by bulk references (see [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]])[r1].

### Homo sapiens · Multiple tissues (adult, eQTL overlay) <!-- r1 -->
- **QTL** (`GTEx eQTL` × cCRE, 49 adult tissues): eQTLs are most accessible in **prevalent** cell types (endothelial, smooth muscle); fibroblast subtype-level eQTL enrichment is not separately reported[r1].

## Distinguishing

- **vs [[fibroblast]]**: the lineage page carries expression/protein-level fibroblast identity; this page is the **chromatin-space partition into 7 subtypes** produced by accessibility clustering alone. Subtypes here are **not** the tumor/fibrosis `iCAF`/`myCAF`/`PI16` states — the atlas sampled **postmortem non-malignant** tissue (donors excluded metastatic cancer)[r1].
- **vs [[pericyte]] / [[smooth_muscle_cell]]**: mural cells are a **separate** major group in the atlas lineage tree; they carry their own cCRE sets and their own GWAS enrichments (COPD → stromal smooth muscle; CAD strongest in vascular smooth muscle)[r1]. Do not read the pan-fibroblast height signal as mural.
- **vs cardiac fibroblast states ([[cardiac_fibroblast_fb4_adamts4_vcan_noncanonical_activation]], [[cardiac_activated_fibroblast_fb4_postn]])**: those are **expression-space activation states** in diseased/LV-side human hearts, defined by mutually incompatible marker panels (`ADAMTS4/VCAN/AXL` vs `POSTN/TNC/TGFBR1`); this page's 7 subtypes are **accessibility-space clusters** in non-malignant postmortem tissue with no activation axis. Reported GWAS signals (height, balding, cardiac fractal dimension) must not be used to relabel those states.
- **Naming caution**: the paper labels fibroblast subtypes by chromatin cluster; **no consensus `FB-S1..7`-style nomenclature is fixed by this atlas page**, and subtype indices must not be carried across papers/datasets (cCRE-defined clusters are dataset-specific).

## References

- [r1] Zhang, K., Hocker, J. D., Miller, M., Hou, X., Chiou, J., Poirion, O. B., ... & Ren, B. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001.e19. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Modality caveat**: sci-ATAC-seq is **accessibility-only** — no RNA, histone mark, methylation, 3D conformation, TF occupancy or spatial readout. The 7 subtypes are therefore defined by **cCRE accessibility and TF motif content**, with promoter accessibility used as a gene-activity proxy; they are not transcript-level subtypes[r1].
- **Why fibroblasts split this way**: the atlas reports no tissue-restricted fibroblast cluster — every donor tissue contributes fibroblast nuclei and the lineage resolves by **both** subtype and tissue origin, which the authors contrast with endothelial/myeloid clustering by cell type alone[r1].
- **Signal-level reading of the four fibroblast GWAS results** (all from the same stratified LDSC run; FDR < 0.1 threshold for significance):
  - **height** → all adult fibroblast populations (FDR < 0.001): pan-fibroblast, **cannot** localize to a subtype;
  - **balding** → adult **dermal** fibroblast specifically (FDR < 0.001): the only dermal-restricted signal;
  - **myocardial fractal dimensions** → adult **cardiac** fibroblast only (FDR < 0.1): weakest tier, single subtype;
  - **birth weight** → **fetal** fibroblast (FDR < 0.01), absent in adult: life-stage-restricted.
- **`cl_id` 说明**: `CL:0000057` (fibroblast) is borrowed as the ontology anchor; `parent: fibroblast`. This is a **multi-subtype chromatin record** (7 clusters), not a single CL term — individual subtypes are not given standalone pages.
- **Donor eligibility caveat**: donors excluded metastatic cancer and chemotherapy within 2 years; tissue is postmortem GTEx/ENTEx. Fibroblast culture/activation artefacts from dissociation are not separately modelled[r1].
- **Caveat on "7"**: the subtype count is a property of the atlas's **two-round hierarchical clustering** (30 major groups → 111 cell types) at its chosen resolution; a finer or coarser resolution would return a different number of fibroblast clusters, and no stability analysis across resolutions is reported for this lineage[r1].
- **Related pages**: [[fibroblast]] (lineage anchor), [[adult_30_tissue_sciatac_atlas_zhang2021]], [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]], [[sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021]], [[two_round_hierarchical_snatac_clustering]], [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]], [[fetal_vs_adult_chromatin_remodeling_divergence_axiscode]], [[cell_type_restricted_ccre_entropy_framework]], [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]].