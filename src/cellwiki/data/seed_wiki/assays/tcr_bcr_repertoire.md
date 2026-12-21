---
id: tcr_bcr_repertoire
type: assay
title: Single-cell TCR / BCR Repertoire Sequencing (V(D)J)
modality: repertoire
aliases: [scTCR-seq, scBCR-seq, 10x V(D)J, VDJ-seq]
---

# Single-cell TCR / BCR Repertoire Sequencing (V(D)J)

> Paired alpha/beta (TCR) or heavy/light (BCR) chain reconstruction linked by cell barcode to [[scrna_10x_5p]] transcriptomes.

## Detection Biases

- **Clonal lineage & state-transition tracking**: Shared CDR3 clonotypes prove developmental linkage across states (e.g., `cd8_t_cell` effector-memory to exhausted transitions via STARTRAC)[r1].
- **Chain dropout & productive filtering**: Single-chain recovery occurs in a fraction of cells; restrict clonal sharing analyses to high-confidence productive contigs[r1].

## QC & Artifact Signals

- **Dual-receptor vs doublet**: Genuine dual-TCRalpha T cells exist (~10–15%), whereas >2 beta chains or mixed TCR+BCR contigs strongly indicate a multiplet ([[doublet_heterotypic_artifacts]])[r1].

## Cross-modal Alignment

- Always pair with [[scrna_10x_5p]] gene expression; use `tcr:` / `bcr:` inline annotations on `cell_identity` pages to record clonal expansion and sharing patterns[r1].

## References

- [r1] Zhang, L., Yu, X., Zheng, L., et al. (2018). Lineage tracking reveals dynamic relationships of T cells in colorectal cancer. Nature, 564(7735), 268-272. 10.1038/s41586-018-0694-x | year: 2018 | if: 50.5 | weight: 46.5

## Notes

- Public or tissue-resident TCR motifs complement transcriptome states when distinguishing bystander vs tumor-reactive T cells.
