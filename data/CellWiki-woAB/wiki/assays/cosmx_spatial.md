---
id: cosmx_spatial
type: assay
title: NanoString CosMx Spatial Molecular Imager (SMI)
modality: spatial
aliases: [CosMx, CosMx SMI, Spatial Molecular Imager]
---

# NanoString CosMx Spatial Molecular Imager (SMI)

> High-plex subcellular in situ imaging of 1,000–6,000+ RNAs and/or 60+ proteins on FFPE or fresh-frozen tissue sections.

## Detection Biases

- **Panel-bounded visibility**: High sensitivity within the probed gene/protein panel, but absent non-panel genes cannot be used for exclusion gating[r1].
- **Field-of-view (FOV) sampling bias**: Tissue profiling depends on selected FOV placements, which can skew global tissue cell-type proportions unless whole-slide coverage is acquired[r1].

## QC & Artifact Signals

- **Segmentation bleeding & FOV edge effects**: Tight cell packing causes transcript assignment spillover across adjacent cells; filter low-count cells and inspect FOV border artifacts[r1].

## Cross-modal Alignment

- Complements [[scrna_10x_3p]] / [[visium_spatial]] by resolving subcellular `near:` cell-cell contact and paired spatial protein staining[r1].

## References

- [r1] He, S., Bhatt, R., Brown, C., et al. (2022). High-plex imaging of RNA and proteins at subcellular resolution in fixed tissue by spatial molecular imaging. Nature Biotechnology, 40(12), 1794-1806. 10.1038/s41587-022-01483-z | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- Pair CosMx FOV analyses with whole-slide histology to guard against FOV selection bias.
