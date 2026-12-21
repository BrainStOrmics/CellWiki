---
id: scrna_10x_3p
type: assay
title: 10x Genomics 3' scRNA-seq
modality: rna
aliases: [10x 3' scRNA-seq, Chromium 3', 10x v3]
---

# 10x Genomics 3' scRNA-seq

> Droplet-based poly(A) 3'-end single-cell RNA sequencing; the baseline workhorse for fresh-tissue cellular atlases.

## Detection Biases

- **3'-end transcript capture**: Cannot resolve 5'-proximal splicing isoforms (see [[cd45_isoforms]]) or full-length V(D)J chains[r1].
- **Low-abundance dropout**: Surface receptors (`CD4`, `IL2RA`, `PDCD1`) and TFs often exhibit high zero-inflation despite strong protein expression[r1,r2].
- **Dissociation sensitivity**: Fresh enzymatic digestion introduces immediate-early stress programs (see [[dissociation_stress_signature]]) and under-captures large/fragile cells (e.g., neurons, adipocytes, mature neutrophils)[r2].
- **3' scRNA-seq + scTCR-seq co-profiling**: pairing 3' gene expression with TCR enrichment yields clonotype-to-transcriptome linkage at scale (e.g. 975,275 high-quality cells across 169 matched tumor/normal/blood samples resolved into 91 fine clusters), but clone-origin timing is bounded by TCR capture efficiency — a minor share of circulating cells share a tumor TCR per patient, so "peripherally recruited" states defined by TCR matching are systematically **underestimated**[r3].

## QC & Artifact Signals

- **Ambient RNA**: High-expression tissue transcripts (e.g., `HBB`, `INS`, `PRSS1`, `IGKC`) bleed into empty and non-parent droplets (see [[ambient_rna_contamination]])[r2].
- **Multiplet rate**: Scales linearly with loading density (~0.8% per 1,000 captured cells); screen heterotypic clusters (see [[doublet_heterotypic_artifacts]])[r1].
- **Longitudinal batch structure**: Pre/On/Post designs (e.g. 3 patients × 4 timepoints, 8 patients × 3 timepoints) confound timepoint with library batch; sample-level program scores (NMF loadings, signature scores) must be compared within patient/batch before pooling across response strata[r3].
- **Near-identical phenotypes across genomic strata**: composition and transcriptional phenotype can be indistinguishable between MSI and MSS tumors of the same response status, so cluster-level annotation should not be keyed on genomic stratum[r3].

## Cross-modal Alignment

- Absence of a lowly expressed transcript (`CD4`, `IL2RA`) should be corroborated via co-expressed lineage markers or [[cite_seq]] protein before negative gating[r1,r2].
- **Orthogonal protein validation is standard**: 3' scRNA-seq-derived states in this modality are routinely confirmed by mIF (e.g. CD3/CD8/CD20 follicle architecture, CD3/CD8/CXCL13 exhaustion signal) and by flow cytometry of surface markers such as HLA-DR on CD3+CD8+ cells[r3].
- **Cheap transfer across tissues**: cluster-resolution atlases built on this assay support external re-analysis of independent cohorts (NSCLC, HNSCC) using the same clustering/annotation vocabulary, but response labels may be absent in the external set, limiting validation to continuous strata[r3].

## References

- [r1] Zheng, G. X. Y., Terry, J. M., Belgrader, P., et al. (2017). Massively parallel digital transcriptional profiling of single cells. Nature Communications, 8, 14049. 10.1038/ncomms14049 | year: 2017 | if: 14.7 | weight: 10.2
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7
- [r3] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Canonical baseline assay manual; update incrementally when new chemistry versions alter dropout or multiplet profiles.
- **Paired 3' scRNA-seq + scTCR-seq is the default tumor-immunology configuration** [r3]: see [[crc_neoadjuvant_pd1_blockade]] for a longitudinal Pre/On/Post implementation, and [[cd8_t_ttr_like_tumor_reactive]] / [[cd8_t_ttr_like_blood_associated]] for states that are only definable via clonotype linkage.
- **Program-level readouts are computed on this assay's clusters**, not on genes: see [[tme_program_tumor_enriched_nmf4]], [[tme_program_tissue_reconstruction_nmf5]], [[tls_program_nmf2]].
- **Blood-only baseline predictors** (e.g. [[circulating_cd8_mhc2_predictive_signature]]) are the pragmatic deliverable when tumor tissue is unavailable pre-treatment.
