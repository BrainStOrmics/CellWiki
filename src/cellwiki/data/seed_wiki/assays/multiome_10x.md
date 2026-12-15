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

## QC & Artifact Signals

- **Asymmetric modality failure**: A barcode can pass snRNA QC while failing scATAC TSS enrichment (or vice versa); enforce joint QC thresholds on both modalities[r1].

## Cross-modal Alignment

- Anchor cell identity with snRNA markers and refine regulatory state transitions (`chromatin potential`) with paired [[scatac_seq]] peak/motif modules[r1].

## References

- [r1] Ma, S., Zhang, B., LaFave, L. M., et al. (2020). Chromatin potential identified by shared single-cell profiling of RNA and chromatin. Cell, 183(4), 1103-1116. 10.1016/j.cell.2020.09.056 | year: 2020 | if: 45.5 | weight: 42.5
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7

## Notes

- Ideal for constructing direct enhancer-to-gene regulatory programs in frozen clinical biopsies.
