---
id: ransick2019_mouse_kidney_scrna_anatomy_guided
type: context
title: Anatomy-Guided Adult Mouse Kidney scRNA-seq Atlas (Ransick 2019)
species: Mus musculus
tissue: Kidney
aliases: [Ransick 2019 Kidney Atlas, Kidney Cell Explorer]
conditions: [normal]
---

# Anatomy-Guided Adult Mouse Kidney scRNA-seq Atlas (Ransick 2019)

> High-resolution transcriptional map of the adult mouse kidney integrating droplet scRNA-seq (31,265 cells), RNAscope validation, and genetic lineage tracing to resolve segment-specific heterogeneity, sexual dimorphism, and dual developmental origins of collecting duct cells.

## Spatial Compartments

- **Cortex (Zone 1)**: [[kidney_proximal_tubule_s1_s2_s3]] (S1–S3), [[kidney_dct_slc12a3_wnk]], Cortical Collecting Duct ([[kidney_principal_cell_aqp2]], [[kidney_intercalated_cell_atp6v1b1]] IC-A/B), Connecting Segment [r1]
- **Outer Medulla (Zone 2)**: Juxtamedullary S3 → Thin Descending Limb (`Fst+`); Cortical Short Loop tDL (`Gdf15+`, `Corin+`); Ascending Thin Limb (`Clcnka+`, `Crlf1+`) [r1]
- **Inner Medulla (Zone 3)**: Long Thin LoH Transition (`Slc39a8` high→low → `Aqp1-`/`Sptssb+`); Inner Medullary CD (`Lamb3+`, `Plat+` PLCs); Medullary IC-A [r1]

## Cell Roster

### normal
- **Proximal Tubule**: [[kidney_proximal_tubule_s1_s2_s3]] (S1 `Spp2+`; S2 sex-dimorphic `Cyp2e1`/`Cyp4a14`; S3 extreme sex disparity `Cyp7b1` vs `Slc7a12`) [r1]
- **Loop of Henle**: [[kidney_loop_of_henle_slc12a1]] (Juxtamedullary long-loop `Fst+`; Cortical short-loop `Gdf15+`/`Corin+`) [r1]
- **Distal Nephron**: [[kidney_dct_slc12a3_wnk]] (`Slc12a3+`, `Calb1+`; novel `Ckb+` subset) [r1]
- **Collecting System**: [[kidney_collecting_duct_cell]], [[kidney_principal_cell_aqp2]] (dual-origin: nephron `Hoxd10+` vs ureteric `Hoxd10-`), [[kidney_intercalated_cell_atp6v1b1]] (IC-A/IC-B/NonA-nonB; lineage convergence) [r1]
- **Glomerular**: [[kidney_podocyte_nphs1_nphs2]] (severely underrepresented due to dissociation resistance) [r1]

## Annotation Pitfalls

- **Male S3 Underrepresentation**: Male S3 PT cells suffer ~90% loss during tissue dissociation due to intrinsic ischemia/stress vulnerability; female S3 is more resistant [r1]. See [[kidney_male_s3_ischemia_stress_vulnerability]].
- **Podocyte Dropout**: Strong cell-cell junctions resist enzymatic dissociation; podocytes are severely depleted in scRNA-seq output relative to histology [r1].
- **Non-Epithelial Bias**: Psychrophilic protease protocol optimized for epithelia yields poor recovery of stromal, vascular, and immune compartments [r1]. See [[psychrophilic_protease_dissociation_protocol]].
- **Estrus Cycle Variance**: Female PC clusters show high replicate divergence attributable to estrus cycle stage rather than technical noise [r1].
- **Lineage Tracer Leakiness**: `tgHoxb7-Venus` exhibits weak vascular/distal tubule leakiness in early development but is unambiguous at adult collecting duct junctions [r1]. See [[genetic_lineage_tracing_cre_reporter_kidney]].

## References

- [r1] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, J., Alvarado, G. F., ... & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- Data accessible via Kidney Cell Explorer: cello.shinyapps.io/kidneycellexplorer/
- 4 mice profiled: 2 male, 2 female, 8–10 week C57BL/6J.
- Platform: 10x Genomics Chromium (Illumina HiSeq).
- Orthogonal validation: RNAscope multiplex FISH, immunofluorescence, qPCR.
