---
id: doublet_heterotypic_artifacts
type: feature
feature_kind: program
title: Heterotypic Doublets & Hybrid Artifacts
modalities: [rna, protein, spatial]
aliases: [Multiplet artifact, Doublet cluster, T-myeloid doublet, Segmentation spillover]
---

# Heterotypic Doublets & Hybrid Artifacts

> Two cells co-captured in one droplet (or neighboring transcripts misassigned during spatial cell segmentation) create artificial co-expression of mutually exclusive lineage markers.

## Composition / Mapping

- **Classic impossible pairs**: `CD3E+CD68+` (T-macrophage doublet), `CD3E+MS4A1+` (T-B doublet), `EPCAM+PTPRC+` (epithelial-immune doublet), `PECAM1+COL1A1+` (endothelial-fibroblast doublet), accompanied by elevated UMI/gene counts[r1].

## Cross-modal Behavior

- Driven by Poisson droplet co-encapsulation in [[scrna_10x_3p]]/[[scrna_10x_5p]] and by physical membrane-segmentation bleeding in [[xenium_spatial]]/[[cosmx_spatial]][r1,r2].

## Specificity & Pitfalls

- **Rule out before naming novel hybrids**: Check `DoubletFinder` / `Scrublet` scores, UMI distribution, and spatial adjacency before proposing a trans-lineage cell type[r1,r2].

## References

- [r1] McGinnis, C. S., Murrow, L. M., & Gartner, Z. J. (2019). DoubletFinder: Doublet detection in single-cell RNA sequencing data using artificial nearest neighbors. Cell Systems, 8(4), 329-337. 10.1016/j.cels.2019.03.003 | year: 2019 | if: 9.0 | weight: 5.5
- [r2] Janesick, A., Shelansky, R., Gottscho, A. D., et al. (2023). High resolution mapping of the tumor microenvironment using integrated single-cell, spatial and in situ analysis. Nature Communications, 14, 8353. 10.1038/s41467-023-43458-x | year: 2023 | if: 14.7 | weight: 13.2

## Notes

- In [[tcr_bcr_repertoire]], simultaneous productive TCR + BCR contigs in one barcode provide orthogonal proof of a T-B doublet.
