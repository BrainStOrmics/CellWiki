---
id: genetic_lineage_tracing_cre_reporter_kidney
type: assay
title: Temporal Genetic Lineage Tracing (Kidney CRE Reporters)
modality: multiome
aliases: [Wnt4-CRE-ERTM, Six2-GFP-CRE, tgHoxb7-Venus, Gdf15-CRE-ERTM, Kidney Lineage Tracing]
---

# Temporal Genetic Lineage Tracing (Kidney CRE Reporters)

> Suite of temporal and constitutive genetic lineage tracers used to resolve developmental origins of kidney cell types, including juxtamedullary vs cortical nephron specification and dual nephron/ureteric origin of collecting duct cells.

## Detection Biases

- **Temporal Resolution**: Tamoxifen-inducible CRE-ERTM systems (Wnt4, Gdf15) provide pulse-chase capability; labeling efficiency depends on tamoxifen dose, timing, and target gene expression window [r1].
- **Constitutive vs Inducible**: Constitutive reporters (Six2-GFP-CRE, tgHoxb7-Venus) label all descendants regardless of timing; cannot distinguish early vs late specification events without intersectional strategies [r1].
- **Reporter Sensitivity**: tdTomato generally brighter than Venus/GFP; weak promoters may yield subthreshold signal in scRNA-seq despite protein-level positivity [r1].

## QC & Artifact Signals

- **tgHoxb7-Venus Leakiness**: Weak vascular and distal tubule leakiness observed in early development; unambiguous at adult collecting duct junctions but requires caution when interpreting embryonic timepoints [r1].
- **Incomplete Recombination**: Mosaic labeling is common; negative cells within a labeled population may reflect incomplete recombination rather than true lineage exclusion [r1].
- **Tamoxifen Toxicity**: High-dose or repeated tamoxifen can perturb kidney development; controls with vehicle-only littermates are essential [r1].
- **Doublet Artifacts**: <0.5% of PC/IC transitional doublets identified as dissociation artifacts; dual-positive cells should be validated by imaging before biological interpretation [r1].

## Cross-modal Alignment

- **scRNA-seq Integration**: Reporter fluorescence enables FACS sorting or computational demultiplexing of lineage-labeled cells for transcriptomic profiling; however, reporter mRNA may not correlate perfectly with protein due to post-transcriptional regulation [r1].
- **RNAscope Validation**: Multiplex FISH confirms spatial localization of lineage-traced populations; essential for validating scRNA-seq cluster assignments [r1].
- **Immunofluorescence**: Protein-level co-staining validates reporter specificity and identifies cell types missed by RNA-based detection [r1].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Key tracer combinations used in Ransick 2019:
  - Wnt4-CRE-ERTM x R26-tdTomato: E15.5 pulse → juxtamedullary LoH; P2 pulse → cortical LoH
  - Six2-GFP-CRE x R26-tdTomato: Pan-nephron progenitor lineage
  - tgHoxb7-Venus: Pan-ureteric epithelium lineage
  - Gdf15-CRE-ERTM x R26-tdTomato: Cortical short-loop nephrons
- Data resource: Kidney Cell Explorer (cello.shinyapps.io/kidneycellexplorer/)
