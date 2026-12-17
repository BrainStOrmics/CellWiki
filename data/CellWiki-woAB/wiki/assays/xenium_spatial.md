---
id: xenium_spatial
type: assay
title: 10x Xenium In Situ Spatial Imaging
modality: spatial
aliases: [Xenium, In Situ Sequencing, Padlock-probe ISS]
---

# 10x Xenium In Situ Spatial Imaging

> Subcellular-resolution in situ spatial transcriptomics using padlock probes and rolling-circle amplification on fixed tissue sections.

## Detection Biases

- **Targeted gene panel**: Profiles ~300–5,000 pre-selected genes with high transcript sensitivity; markers outside the panel are unmeasured (never treat unprobed markers as negative!)[r1].
- **True single-cell niche fidelity**: Preserves rare, fragile, and spatially polarized cells (e.g., nerves, vessels, tumor-stroma border) lost during scRNA dissociation[r1].

## QC & Artifact Signals

- **Cell segmentation spillover**: Imperfect nuclear-expansion or membrane segmentation assigns neighboring-cell transcripts (e.g., epithelial `EPCAM`/`KRT` into adjacent `t_cell` or `macrophage`), mimicking doublets[r1].
- **Negative control probes**: Monitor blank/negative codeword rates to bound false-positive decoding[r1].

## Cross-modal Alignment

- Validate panel coverage before applying `core_signature` gates; cross-check surprising co-expression against neighboring cell types in the physical tissue image[r1].

## References

- [r1] Janesick, A., Shelansky, R., Gottscho, A. D., et al. (2023). High resolution mapping of the tumor microenvironment using integrated single-cell, spatial and in situ analysis. Nature Communications, 14, 8353. 10.1038/s41467-023-43458-x | year: 2023 | if: 14.7 | weight: 13.2

## Notes

- Confirm gene-panel membership before applying negative gating markers from scRNA-seq references.
