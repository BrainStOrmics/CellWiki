---
id: visium_spatial
type: assay
title: 10x Visium Spatial Transcriptomics
modality: spatial
aliases: [Visium, Visium HD, Spatial Transcriptomics]
---

# 10x Visium Spatial Transcriptomics

> Array-based whole-transcriptome spatial profiling on tissue sections (55 µm capture spots in standard Visium; 2 µm bins in Visium HD).

## Detection Biases

- **Multicellular spot mixing**: Standard 55 µm spots average ~1–10 cells across lineages; raw spot signatures are mixtures requiring matched scRNA-seq deconvolution (`RCTD`, `cell2location`, `SPOTlight`)[r1].
- **FFPE probe panel vs Fresh-Frozen poly(A)**: FFPE Visium relies on targeted hybridization probes (missing unprobed isoforms/genes), whereas Fresh-Frozen poly(A) suffers from RNA degradation in archived tissues[r1].

## QC & Artifact Signals

- **Lateral mRNA diffusion**: Permeabilization can diffuse abundant transcripts across adjacent spots/bins, blurring sharp tissue borders[r1].
- **Tissue folding & low-UMI edge spots**: Inspect H&E morphology alongside UMI density before calling niche-specific states[r1].

## Cross-modal Alignment

- Best used to map `niche:` and `near:` spatial co-localization of cell states anchored by [[scrna_10x_3p]] or [[xenium_spatial]][r1].

## References

- [r1] Rao, A., Barkley, D., França, G. S., & Yanai, I. (2021). Exploring tissue architecture using spatial transcriptomics. Nature, 596(7871), 211-220. 10.1038/s41586-021-03634-9 | year: 2021 | if: 50.5 | weight: 48

## Notes

- Visium HD 2 um bins reduce spot mixing but remain sparser per bin, typically aggregated to 8 um or cell-segmented polygons.
