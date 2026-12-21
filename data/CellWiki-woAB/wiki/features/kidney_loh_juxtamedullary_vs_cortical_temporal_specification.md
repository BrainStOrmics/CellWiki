---
id: kidney_loh_juxtamedullary_vs_cortical_temporal_specification
type: feature
feature_kind: program
title: Loop of Henle Temporal Specification — Juxtamedullary vs Cortical
aliases: [LoH Temporal Specification, Juxtamedullary vs Cortical LoH, Long vs Short Loop Nephrons]
modalities: [rna]
key_cells: [kidney_loop_of_henle_slc12a1]
---

# Loop of Henle Temporal Specification — Juxtamedullary vs Cortical

> Zero transcriptional overlap exists between early-formed juxtamedullary (long-loop) and late-formed cortical (short-loop) nephrons, reflecting distinct temporal specification programs resolved by genetic lineage tracing.

## Composition / Mapping

- **Juxtamedullary Nephrons (Early; Wnt4-CRE E15.5 tdT+)**: Long multi-state loops traversing outer stripe → inner stripe → inner medulla [r1].
  - *Outer Stripe S3*: `Aqp1+`, `Slc7a13+`
  - *Inner Stripe tDL (Cluster 17)*: `Aqp1+`, `Fst+`
  - *Medullary Transition*: Cluster 12 (`Aqp1+`, `Slc39a8`-high) → Cluster 6 (`Aqp1+`, `Slc39a8`-low) → Clusters 4 & 14 (`Aqp1−`, `Sptssb+`; mixed `Clcnka−/+`)
  - *Thin Ascending Limb (tAL, Cluster 15)*: `Clcnka+`, `Sptssb+`, `Crlf1+`
- **Cortical Nephrons (Late; Wnt4-CRE P2 / Gdf15-CRE tdT+)**: Short peripheral loops [r1].
  - *Short Loop tDL (Cluster 13)*: `Aqp1−`, `Fst−`; defined by `Gdf15+`, `Corin+`. Enriched TFs: `Id1`, `Id3`, `Foxc1`, `E2f2`. Signaling: `Jag1`, `Spry1`, `Fstl1`.
  - *Inner Stripe Transition*: `Slc14a2+` before connecting to thick ascending limb.

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: Clear bifurcation into juxtamedullary vs cortical clusters with zero overlap; validated by RNAscope multiplex FISH [r1].
- **Lineage Tracing**: Wnt4-CRE-ERTM pulse at E15.5 labels juxtamedullary only; P2 pulse or Gdf15-CRE labels cortical only [r1]. See [[genetic_lineage_tracing_cre_reporter_kidney]].

## Specificity & Pitfalls

- **Transition Zone Complexity**: The descending-to-ascending transition (Clusters 4/14) contains mixed `Clcnka−/+` cells, representing a continuous molecular gradient rather than discrete types [r1].
- **Corin GWAS Link**: `Corin` expression restricted to cortical short-loop tDL connects human hypertension/preeclampsia GWAS variants to this specific subpopulation [r1]. See [[kidney_corin_cortical_loh_hypertension_link]].
- **Temporal Resolution**: Lineage tracer timing is critical; intermediate pulses may label mixed populations.

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Juxtamedullary nephrons are established first during development; cortical nephrons form postnatally in mice.
- Low nephron endowment diseases preferentially impact later-arising cortical nephrons.
