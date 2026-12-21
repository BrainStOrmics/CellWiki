---
id: cardiac_cell_type_tf_motif_dictionary_231
type: feature
feature_kind: program
title: Cardiac Cell-Type TF Motif Dictionary (231 chromVAR signatures)
aliases: [231 chromVAR signatures, cardiac TF motif dictionary, cardiac chromVAR motif activity, heart TF regulon dictionary]
modalities: [chromatin]
key_cells: [atrial_cardiomyocyte, ventricular_cardiomyocyte, fibroblast, macrophage, endothelial_cell]
---

# Cardiac Cell-Type TF Motif Dictionary (231 chromVAR signatures)

> A reference dictionary of **231 cell-type-dependent transcription-factor motif signatures** built from chromVAR over 870 motifs, plus chamber-specific motif enrichments within cardiomyocyte and fibroblast compartments[r1].

## Composition / Mapping

- **Method**: **chromVAR** over **870 motifs**; cell-type-dependent signatures selected at **Bonferroni P < 1e-11**; **HOMER** used for de novo motif confirmation[r1].
- **Cardiomyocyte (both chambers)**: **MEF2A/B**, **NKX2.5**, **THR-β** (NR2C2-like nuclear receptor)[r1].
- **Cardiac fibroblast**: **TCF21**[r1].
- **Macrophage**: **SPI1 / PU.1** — motif activity and `SPI1` expression are **exclusive to macrophages**, the cleanest single-cluster signature in the atlas[r1].
- **Chamber-specific motifs**: atrial CM = **TBX5** (strong in RA and LA), plus **GATA4** and **TGIF1**; ventricular CM = **NFAT**, **ERRG**, **HAND1/2**, with **NFAT5** top in LV and **TBX20** strongly enriched in RV; RA fibroblast = **FOX** motifs; LA fibroblast = **CUX1** homeobox[r1].
- **GATA paralog subsetting** is handled separately — see [[gata_combinatorial_code_cardiac_chambers]].

## Cross-modal Behavior

- **Motif activity ≠ marker expression**: the dictionary is a chromatin-only readout. Where `SPI1` is exclusive to macrophages in both motif activity and expression, that concordance is the exception the authors highlight, not the rule[r1].
- **Motif similarity across cell types is high relative to expression similarity**: the paper's framing point — so use the dictionary to *describe programs*, not to *classify cells*[r1].
- **Chapter mapping to chamber DA cCREs**: chamber motif enrichments are computed over the chamber differential-accessibility cCRE sets (16,451 atrial-vs-ventricular; 12,962 LA/LV; 11,159 RA/RV) — see [[chamber_da_ccre_asymmetry_atrial_ventricular]][r1].

## Specificity & Pitfalls

- **Uncorrected figure P-values — the paper's own stated caveat**: motif P-values reported in figures are **not corrected for multiple testing** (hypergeometric tests). The reliable tier is the 231-signature list at Bonferroni P < 1e-11[r1].
- **Motif ≠ TF identity, ≠ TF activity**: motif enrichment cannot distinguish a paralog with an identical PWM, cannot detect post-translational regulation, and does not show the TF is bound. Do not report "NFAT5 is a left-ventricular TF" — report "`NFAT5` motif is the top differentiating motif in LV cardiomyocytes".
- **Dictionary is derived from healthy adult heart**: applicability to fetal heart, DCM, or non-cardiac tissues is unestablished[r1].
- **Depth/bias inheritance**: motif activity inherits the cCRE-calling and clustering choices of [[sci_atac_seq_polyploid_nucleus_workflow]]; re-calling peaks with different thresholds changes the signature list.
- **Do not use as a deconvolution panel**: the dictionary was built within-assay; transferring it to bulk chromatin or a different modality (e.g. [[snrna_seq]] TF expression) is not validated[r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]].
- Companion feature: [[gata_combinatorial_code_cardiac_chambers]], [[chamber_da_ccre_asymmetry_atrial_ventricular]].
- **Ranking readout of the dictionary**: CM = `MEF2`/`NKX2.5` (sarcomere-muscle program) vs fibroblast `TCF21` (ECM/interstitial identity) vs macrophage `SPI1` (myeloid, exclusive) — the three least-overlapping signatures in the atlas[r1].