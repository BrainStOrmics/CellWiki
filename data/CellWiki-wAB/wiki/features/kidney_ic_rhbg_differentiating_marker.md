---
id: kidney_ic_rhbg_differentiating_marker
type: feature
feature_kind: gene
title: Rhbg as Differentiating Marker for Nephron vs Ureteric IC-B
aliases: [Rhbg IC-B Subtype Marker, NonA-nonB IC Marker]
modalities: [rna]
key_cells: [kidney_intercalated_cell_atp6v1b1]
---

# Rhbg as Differentiating Marker for Nephron vs Ureteric IC-B

> Among `Slc26a4+` Type B intercalated cells, `Rhbg` expression distinguishes nephron-derived IC-B (`Rhbg+`, tdT+, `Hoxd10+`) from ureteric-derived IC-B (`Rhbg`-differentiating pattern, Venus+, `Hoxd10−`). Approximately 20% of nephron-derived `Slc26a4+`/tdT+ cells are `Rhbg−`, representing NonA-nonB ICs.

## Composition / Mapping

- **Nephron-Derived IC-B**: `Slc26a4+`, `Rhbg+`, Six2-tdT+, `Hoxd10+` (Cluster 3) [r1].
- **Ureteric-Derived IC-B**: `Slc26a4+`, `Rhbg`-differentiating (distinct pattern), tgHoxb7-Venus+, `Hoxd10−` (Cluster 7) [r1].
- **NonA-nonB ICs**: Exclusively nephrogenic lineage; `Slc26a4+`, `Rhbg+`, tdT+. ~20% of `Slc26a4+`/tdT+ cells are `Rhbg−`, indicating nephron progenitors generate both standard IC-B and NonA-nonB subtypes [r1].
- **Fate Determinants**: `Jag1` (IC-B restricted) and `Tfcp2l1` (broad IC) operate identically across lineages; `Rhbg` status reflects origin rather than fate specification [r1].

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: `Rhbg` expression level and pattern distinguish nephron vs ureteric IC-B clusters; however, "differentiating pattern" in ureteric IC-B may require protein-level validation for definitive classification [r1].
- **Lineage Tracing**: Intersectional Six2-tdT / tgHoxb7-Venus tracing confirms lineage assignment independent of `Rhbg` status [r1]. See [[genetic_lineage_tracing_cre_reporter_kidney]].

## Specificity & Pitfalls

- **NonA-nonB Overlap**: `Rhbg` alone cannot cleanly separate IC-B from NonA-nonB ICs within the nephron lineage; additional markers or functional assays needed [r1].
- **Pattern vs Level**: Ureteric IC-B shows a "differentiating pattern" of Rhbg rather than simple absence; RNA-seq quantification may not capture spatial/subcellular distribution differences [r1].
- **Developmental Plasticity**: Lineage-independent fate determinants suggest `Rhbg` status is locked early and not modifiable by adult signals [r1].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Rhbg (Rhesus B glycoprotein) mediates ammonia transport; differential expression may reflect lineage-specific metabolic specialization.
- NonA-nonB ICs remain poorly characterized functionally; their exclusive nephrogenic origin suggests distinct developmental programming.
