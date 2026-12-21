---
id: multiome_10x
type: assay
title: 10x Multiome (Paired snRNA + scATAC)
modality: multiome
aliases: [10x Multiome, ARC, Paired RNA+ATAC, SHARE-seq]
---

# 10x Multiome (Paired snRNA + scATAC)

> Joint single-nucleus profiling of gene expression (snRNA) and open chromatin (scATAC) from the exact same nucleus.

## Detection Biases

- **Joint regulatory resolution**: Directly links cell-state-specific enhancers (`open:`) and TF motifs (`motif:`) to target transcripts without computational label-transfer assumptions[r1].
- **Dual-modality depth trade-off**: Typically lower per-nucleus UMI count than standalone [[scrna_10x_3p]] and inherits all nuclear RNA biases of [[snrna_seq]] (intronic enrichment, cytoplasmic depletion)[r1,r2].
- **Extreme asymmetry between the two modalities**: the paired scATAC arm carries hundreds of thousands of binary regions while the snRNA arm carries thousands of genes; scATAC non-zero ratio is <0.5 at cell level[r3].

## QC & Artifact Signals

- **Asymmetric modality failure**: A barcode can pass snRNA QC while failing scATAC TSS enrichment (or vice versa); enforce joint QC thresholds on both modalities[r1].

## Cross-modal Alignment

- Anchor cell identity with snRNA markers and refine regulatory state transitions (`chromatin potential`) with paired [[scatac_seq]] peak/motif modules[r1].
- **Benchmark task placement**: 17 paired scRNA+scATAC integration tasks; **Seurat v4 WNN** is SOTA on biological conservation (best on BMMC p10, HSPC p10 and 10x mouse brain, weaker on 10x PBMC); scMDC and scMVP also strong, and batch removal is best for Seurat v4, scDEC and scMVP[r3].
- **Metric validity**: because the scATAC arm is cell-level sparse (non-zero ratio <0.5), imputation/AUC scoring must use AUPR at cell level and AUROC only at cell-type level[r3]. See [[cross_modality_imputation_benchmark_metrics]].
- **When pairing is not available**: unpaired ("diagonal") analogues of this assay require an externally computed gene activity matrix in 9/14 methods, which does not scale to 500,000 cells[r3]. See [[gene_activity_matrix_requirement]].
- **Peak dimensionality can break methods**: high-dimensional ATAC inputs (e.g., 344,592 peaks in [[share_seq_skin_benchmark]]) cause MIDAS to fail despite strong performance on [[bmmc_multiome_citeseq_benchmark]][r3].

## References

- [r1] Ma, S., Zhang, B., LaFave, L. M., et al. (2020). Chromatin potential identified by shared single-cell profiling of RNA and chromatin. Cell, 183(4), 1103-1116. 10.1016/j.cell.2020.09.056 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7
- [r3] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Ideal for constructing direct enhancer-to-gene regulatory programs in frozen clinical biopsies.
- Benchmark context: [[multimodal_integration_benchmark_fu2025]]; paired-BMMC dataset context: [[bmmc_multiome_citeseq_benchmark]].
- 8 scRNA+scATAC mosaic tasks in the same benchmark legitimately mix paired and unpaired cells; multi-modal pairing is not required for every cell in a mosaic design[r3].
