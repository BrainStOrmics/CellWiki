---
id: kidney_lineage_convergence_nephron_ureteric_dual_origin
type: feature
feature_kind: program
title: Kidney Lineage Convergence — Nephron and Ureteric Dual Origin
aliases: [Dual Origin CD Cells, Nephron-Ureteric Convergence, In Vivo Reprogramming CD]
modalities: [rna]
key_cells: [kidney_principal_cell_aqp2, kidney_intercalated_cell_atp6v1b1, kidney_collecting_duct_cell]
---

# Kidney Lineage Convergence — Nephron and Ureteric Dual Origin

> Collecting duct principal cells and intercalated cells derive from both mesenchymal (nephron/Six2+) and epithelial (ureteric/Hoxb7+) lineages via in vivo reprogramming during the S-shape body stage, producing morphologically and functionally identical cell types.

## Composition / Mapping

- **Nephron-Derived CD Cells** (`Six2-tdT+`, `Hoxd10+`):
  - Principal-like Cells (PLCs): Cluster 2, `Aqp2+` [r1]
  - IC-A: Cluster 5, `Slc4a1+` [r1]
  - IC-B: Cluster 3, `Slc26a4+`, `Rhbg+` [r1]
  - NonA-nonB ICs: Exclusively nephrogenic, `Slc26a4+`, `Rhbg+`, tdT+ [r1]
- **Ureteric-Derived CD Cells** (`tgHoxb7-Venus+`, `Hoxd10−`):
  - PLCs: Cluster 1, `Aqp2+` [r1]
  - IC-A: Cortical, `Slc4a1+`, `Hoxd10−` [r1]
  - IC-B: Cluster 7, `Slc26a4+`, `Rhbg`-differentiating pattern [r1]
- **Connecting Segment**: `Calb1+`, `Hsd11b2+`, `Aqp2+` (Cluster 20); physical site of lineage convergence [r1].
- **Fate Determinants**: `Jag1` (IC-B restricted) and `Tfcp2l1` (broad IC specification) operate identically regardless of embryonic origin [r1].

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: Transcriptomically indistinguishable between lineages for matched cell types; only `Hoxd10` and lineage tracer expression differentiate origin [r1].
- **Genetic Lineage Tracing**: Intersectional tracing with `Six2-GFP-CRE x R26-tdTomato` (pan-nephron) and `tgHoxb7-Venus` (pan-ureteric) definitively proves dual origin [r1]. See [[genetic_lineage_tracing_cre_reporter_kidney]].

## Specificity & Pitfalls

- **Reprogramming Window**: Distal nephron precursors adopt ureteric signatures (including `Tfcp2l1`) upon physical connection to UE during S-shape body stage; this is a transient developmental event not recapitulated in adult injury [r1].
- **Rhbg Heterogeneity**: ~20% of nephron-derived `Slc26a4+`/tdT+ cells are `Rhbg−`, indicating nephron progenitors generate both standard IC-B and NonA-nonB ICs [r1]. See [[kidney_ic_rhbg_differentiating_marker]].
- **Doublet Exclusion**: <0.5% of PC/IC transitional doublets were excluded as dissociation artifacts; true hybrid states are extremely rare [r1].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- This dual-origin mechanism challenges the classical view that collecting duct is purely ureteric-bud derived.
- Functional equivalence suggests lineage history does not constrain mature cell physiology in homeostasis.
