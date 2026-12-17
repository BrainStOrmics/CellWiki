---
id: sci_atac_frozen_tissue_pan_tissue_workflow_zhang2021
type: assay
title: sci-ATAC-seq Semi-Automated Pan-Tissue Nuclei Workflow (flash-frozen primary tissue; SnapATAC) — Zhang 2021
modality: chromatin
aliases: [Zhang 2021 sci-ATAC workflow, pan-tissue sci-ATAC-seq, frozen tissue sci-ATAC, sci-ATAC-seq 30-tissue protocol, CATLAS sci-ATAC pipeline]
---

# sci-ATAC-seq Semi-Automated Pan-Tissue Nuclei Workflow (Zhang 2021)

> A **semi-automated, pan-tissue sci-ATAC-seq** protocol for **flash-frozen primary (postmortem) tissue**, paired with the **SnapATAC** analysis stack with batch correction. The design target is throughput **beyond 1M nuclei** without a per-cell microfluidic cost ceiling — the practical prerequisite for a 30-organ adult human atlas[r1].

## Protocol Architecture

- **Assay class**: **sci-ATAC-seq** — split-pool **combinatorial indexing of nuclei**, so no droplet/microfluidic instrument is needed and per-cell cost does not scale the run[r1]. This page is the **pan-tissue / frozen-tissue deployment** of the assay class; the polyploid-heart and pancreas-islet deployments are documented in [[sci_atac_seq_polyploid_nucleus_workflow]].
- **Input material**: **flash-frozen primary tissue**. Nuclei are extracted from frozen postmortem material rather than from live single cells — which is what makes GTEx/ENTEx-type biobank collections usable[r1].
- **Scale achieved**: **615,998** high-quality nuclei across **30** adult tissues in this arm; the combined adult + fetal dataset reaches **1,323,041** nuclei[r1].
- **Clustering engine**: **SnapATAC** on 5-kbp bins with **batch correction**, explicitly engineered to scale to millions of cells[r1]. Two-round clustering (30 major groups → 111 cell types) is described in [[two_round_hierarchical_snatac_clustering]].
- **Annotation**: **promoter accessibility as a gene-activity proxy**, with marker sets taken from **PanglaoDB** — no matched expression data are generated in this workflow[r1].
- **Downstream layers**: [[abc_activity_by_contact_promoter_capture_hic_linkage]] for distal cCRE–gene linkage, then stratified LDSC / deltaSVM / Bayesian fine-mapping for variant interpretation (see [[stratified_ldsc_celltype_trait_associations_3220_zhang2021]])[r1].

## Detection Biases

- **Frozen-tissue, nuclei-only**: this workflow never sees cytoplasm, so it inherits the full [[snrna_seq]] bias profile — mitochondrial and short-lived cytoplasmic transcripts are not observable *at all* (there is no expression modality), and **cell composition is a nuclear composition**[r1].
- **Postmortem donor eligibility filter**: donors with metastatic cancer or chemotherapy within 2 years were excluded; residual postmortem interval and agonal-state effects are not modelled, so an organ's cell composition cannot be read as population prevalence[r1].
- **Nucleus isolation favours recoverable nuclei over fragile or anucleate cells**: rare populations near the detection floor (enterochromaffin 0.060%, tuft 0.050%, Paneth 0.045%) are recovered but their proportions inherit this bias[r1].
- **Depth is per-nucleus and heterogeneous**: median **2,822** unique fragments per nucleus means **per-nucleus accessibility is binary and sparse**, and a small population's cCRE can only be called from its aggregate[r1].
- **Duplication is high and expected**: median duplication **44.88%** for a combinatorial indexing library — low complexity is the failure mode to screen for, but ~45% duplication is the operating point here, not an artifact flag[r1].
- **Accessibility-only readout**: TF "activity" from this workflow is **motif accessibility**, not TF occupancy, expression, or binding — see [[tf_motif_module_master_regulator_dictionary_zhang2021]][r1].
- **No spatial layer**: donor tissue is the finest positional label; there is no imaging or spot-level readout in the workflow[r1].

## QC & Artifact Signals

| Metric | Threshold / observed value |
|---|---|
| Unique fragments per nucleus | median **2,822** |
| TSS enrichment | mean **12.8 ± 3.2** |
| Raw reads per nucleus | mean **6,464** |
| Duplication rate | median **44.88%** |
| Final purity | **615,998** high-quality nuclei retained (adult arm) |

- **TSS enrichment is the primary signal gate** — the reported distribution (12.8 ± 3.2) is the reference band for a high-quality nucleus; low-TSS nuclei fail before clustering[r1].
- **Blacklist filtering** precedes the non-overlapping cCRE union; the adult arm yields **890,130** non-overlapping cCREs of which **420,152** were previously unannotated[r1].
- **Batch correction is inside the workflow, not an afterthought**: because 30 organs × many donors are pooled, batch correction is applied in the SnapATAC embedding before clustering[r1].
- **Cross-check by registry coverage**: a cCRE call set can be sanity-checked against ENCODE/EpiMap overlap (69.7% / 58.5% of those registries covered) and against the fraction of expected-but-absent elements[r1].

## Cross-modal Alignment

- **No paired expression arm in this atlas**: cross-modality transfer here means mapping the cCREs onto **external** expression atlases, not co-assay. The in-paper bridge is **promoter accessibility → gene activity**, annotated with **PanglaoDB** markers[r1].
- **Bulk-reference alignment is a diagnostic, not a validation**: comparing each cell type's cCREs against **ENCODE bulk DNase-seq** biosamples is the paper's own coverage audit, and **44/111** adult cell types fail to correlate with *any* bulk biosample — see [[bulk_dnase_biosample_enatlas_coverage_gap_rare_cell_types]]. Almost half the cell types this workflow finds are invisible to bulk chromatin references[r1].
- **Promoter accessibility is a proxy with known decoupling**: gene-distal cCREs (**80.94%** of the catalogue, >2 kbp from any TSS) carry the larger cross-cell-type variance, so a distal element can be the cell-type-defining signal while the promoter proxy says nothing — see [[cell_type_restricted_ccre_entropy_framework]][r1].
- **Assay-class sibling**: for the polyploid-tolerant heart version and the intact-islet pancreas version (different depth gates: ≥1,000 unique fragments vs >500 reads), see [[sci_atac_seq_polyploid_nucleus_workflow]]. The pan-tissue workflow here is the **throughput-first** deployment of the same combinatorial indexing principle[r1].
- **Generic platform context**: [[scatac_seq]] for the assay family's general sparsity/binarity behaviour.

## References

- [r1] Zhang, K., Wu, S., Zhang, Z., Zhang, L., Zhang, K., ... & Zhang, M. Q. (2021). A single-cell atlas of chromatin accessibility in the human genome. Cell, 184(24), 5985-6001. 10.1016/j.cell.2021.10.024 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **Relationship to existing assay pages**: this page is the **pan-tissue, flash-frozen deployment**; [[sci_atac_seq_polyploid_nucleus_workflow]] documents the heart (polyploid-tolerant) and pancreas-islet deployments. Both are sci-ATAC-seq, but the **depth gates differ** (median 2,822 fragments/nucleus here vs ≥1,000-unique-fragment / >500-read gates there) — state which deployment a proportion claim comes from[r1].
- **Companion context pages**: [[adult_30_tissue_sciatac_atlas_zhang2021]] (adult, 30 tissues) and [[fetal_15_tissue_reprocessed_atac_integration_zhang2021]] (fetal, 15 tissues, same pipeline).
- **Companion assay pages**: [[two_round_hierarchical_snatac_clustering]], [[abc_activity_by_contact_promoter_capture_hic_linkage]].
- **Transferable rule**: report the **nucleus-based denominator** and the **QC band** together with any composition claim from a frozen-tissue sci-ATAC atlas; a proportion is a nuclear fraction of a postmortem, eligibility-filtered donor set[r1].