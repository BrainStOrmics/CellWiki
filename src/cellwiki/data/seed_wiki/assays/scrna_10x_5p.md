---
id: scrna_10x_5p
type: assay
title: 10x Genomics 5' scRNA-seq
modality: rna
aliases: [10x 5' scRNA-seq, Chromium 5', 5' GEX]
---

# 10x Genomics 5' scRNA-seq

> Droplet-based 5'-end single-cell RNA sequencing enabling paired full-length TCR/BCR repertoire profiling from the same cDNA pool.

## Detection Biases

- **5'-end capture & V(D)J synergy**: Captures 5' UTRs and pairs directly with [[tcr_bcr_repertoire]] enrichment from identical cell barcodes[r1].
- **Gene-level sensitivity shift vs 3'**: Slightly lower sensitivity for some 3'-annotated transcripts and altered gene-length detection bias relative to [[scrna_10x_3p]]; integrate 3' and 5' datasets with batch correction[r1,r2].

## QC & Artifact Signals

- **Dissociation & ambient RNA**: Shares enzymatic stress ([[dissociation_stress_signature]]) and droplet soup ([[ambient_rna_contamination]]) artifacts with [[scrna_10x_3p]][r2].
- **Doublet checks**: Dual-chain TCR/BCR anomalies help flag T/B doublets alongside transcriptome doublet scoring ([[doublet_heterotypic_artifacts]])[r1].

## Cross-modal Alignment

- Ideal backbone for pairing transcriptome state with clonal expansion ([[tcr_bcr_repertoire]]) and surface epitope ADT ([[cite_seq]])[r1,r2].

## References

- [r1] Zhang, L., Yu, X., Zheng, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature, 564(7735), 268-272. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5
- [r2] Slyper, M., Porter, C. B. M., Ashenberg, O., et al. (2020). A single-cell and single-nucleus RNA-Seq toolbox for fresh and frozen human tumors. Nature Medicine, 26(5), 792-802. 10.1038/s41591-020-0844-1 | year: 2020 | if: 58.7 | weight: 55.7

## Notes

- Prefer 5' GEX whenever clonal T/B repertoire pairing is central to downstream annotation.
