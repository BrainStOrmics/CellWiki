---
id: kidney_ureteric_hox_code_posterior_anterior
type: feature
feature_kind: program
title: Ureteric Epithelium Hox Code — Posterior vs Anterior Progenitors
aliases: [UE Hox Code, Hox10 Cortical IC/PLC Signature]
modalities: [rna]
key_cells: [kidney_principal_cell_aqp2, kidney_intercalated_cell_atp6v1b1]
---

# Ureteric Epithelium Hox Code — Posterior vs Anterior Progenitors

> Two distinct Hox profiles exist within the ureteric epithelium: Hox10 paralogs mark posterior/nephron-associated cortical IC-A, IC-B, and PLCs, reflecting independent specification from anterior (Hox10−) progenitors.

## Composition / Mapping

- **Hox10+ (Posterior-Derived)**: Only cortical IC-A (Cluster 11), IC-B (Cluster 8), and PLC (Cluster 9) express Hox10 paralogs [r1].
  - These clusters are spatially restricted to the cortex and associated with nephron-derived counterparts.
- **Hox10− (Anterior-Derived)**: Medullary PCs, medullary IC-A, and inner medullary CD PLCs lack Hox10 expression [r1].
  - Reflects earlier ureteric bud branching or anterior progenitor contribution.
- **Regional Diversity**: Cortical PLCs (`Kcne1+`, `Atp4a+`) are transcriptionally distinct from medullary PCs (`Aqp2+`, `Aqp3+`, `Aqp4+`) and inner medullary PLCs (`Lamb3+`, `Plat+`) [r1].

## Cross-modal Behavior

- **RNA (`10x scRNA-seq`)**: Hox10 paralog expression cleanly segregates cortical vs medullary UE-derived clusters; validated by RNAscope [r1].

## Specificity & Pitfalls

- **Lineage Independence**: Hox10 status correlates with spatial position but not strictly with nephron vs ureteric origin; both lineages contribute to Hox10+ and Hox10− populations [r1]. See [[kidney_lineage_convergence_nephron_ureteric_dual_origin]].
- **Paralog Redundancy**: Multiple Hox10 paralogs may be co-expressed; single-gene markers may miss the full signature.
- **Developmental Timing**: Hox code is established during branching morphogenesis; adult expression reflects developmental history rather than ongoing patterning signals.

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Hox10 paralogs include Hoxa10, Hoxc10, Hoxd10; differential paralog usage across clusters not fully resolved in this dataset.
- This Hox code provides a molecular basis for regional functional specialization along the cortico-medullary axis.
