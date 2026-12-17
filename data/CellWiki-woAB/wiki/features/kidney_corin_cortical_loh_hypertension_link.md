---
id: kidney_corin_cortical_loh_hypertension_link
type: feature
feature_kind: gene
title: Corin Expression Restricted to Late-Forming Cortical LoH
aliases: [Corin Cortical LoH, Corin Hypertension Link, Prss2]
modalities: [rna]
key_cells: [kidney_loop_of_henle_slc12a1]
---

# Corin Expression Restricted to Late-Forming Cortical LoH

> Corin (serine peptidase regulating blood pressure and volume homeostasis) is specifically enriched in late-forming cortical nephron short-loop thin descending limb (Cluster 13, `Gdf15+`), linking human GWAS variants for hypertension, cardiac hypertrophy, and pre-eclampsia to this precise subpopulation.

## Composition / Mapping

- **Expressing Population**: Cortical short-loop tDL (Cluster 13), defined by `Gdf15+`, `Corin+`, `Aqp1−`, `Fst−` [r1].
- **Developmental Origin**: Late-formed cortical nephrons labeled by Wnt4-CRE P2 or Gdf15-CRE-ERTM; absent from early juxtamedullary nephrons [r1]. See [[kidney_loh_juxtamedullary_vs_cortical_temporal_specification]].
- **Enriched TFs/Signaling**: `Id1`, `Id3`, `Foxc1`, `E2f2`, `Jag1`, `Spry1`, `Fstl1` co-expressed with `Corin` [r1].

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: `Corin` expression highly specific to Cluster 13; validated by RNAscope [r1].
- **Human GWAS**: Variants in human *CORIN* associated with hypertension, cardiac hypertrophy, and pre-eclampsia map to this cell type's functional homolog [r1].

## Specificity & Pitfalls

- **Species Translation**: Mouse `Corin` and human *CORIN* are orthologous but regulatory landscapes may differ; direct extrapolation of variant effects requires validation [r1].
- **Temporal Restriction**: Expression limited to late-forming nephrons; disease associations may reflect developmental programming rather than adult plasticity [r1].
- **Low Nephron Endowment**: Conditions reducing cortical nephron number (e.g., prematurity, IUGR) may disproportionately reduce Corin-expressing cells, potentially contributing to long-term BP dysregulation [r1].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Corin activates natriuretic peptides; loss-of-function variants impair salt excretion.
- Pre-eclampsia link suggests placental-kidney axis involvement via shared CORIN regulation.
