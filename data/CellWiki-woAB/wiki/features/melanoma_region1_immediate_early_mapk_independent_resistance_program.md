---
id: melanoma_region1_immediate_early_mapk_independent_resistance_program
type: feature
feature_kind: spatial_niche
title: Mel79 Region-1 Spatial Heterogeneity Program (229 genes FDR<0.05; ATF3/FOS/FOSB/JUN/JUNB, MCL1, EGR1-3, NDRG, HSPA1B, NFKBIZ)
aliases: [Mel79 Region-1 program, Region-1 spatial program, Mel79 regional heterogeneity program]
modalities: [rna, protein]
key_cells: [cd8_t_cell]
---

# Mel79 Region-1 Spatial Heterogeneity Program

> A **resection-region-restricted** transcriptional program found in one treatment-naive melanoma (Mel79): 468 malignant cells sampled across **4 resection regions** yielded a **229-gene** Region-1 program (FDR<0.05) built from immediate-early / CREB–cAMP-regulated stress genes plus **MAPK-independent** resistance modules. The same program is detected in **Region-1 T cells**, i.e. it is a regional, multi-cell effect rather than a clone-specific malignant property.

## Composition / Mapping

- **Gene count & statistics**: 229 genes at FDR<0.05 (Region 1 vs other regions; 468 malignant cells, 4 regions)[r1]
- **Immediate-early / CREB–cAMP-regulated members**: `ATF3`, `FOS`, `FOSB`, `JUN`, `JUNB` [r1]
- **Stress / other members**: `MCL1`, `EGR1`/`EGR2`/`EGR3`, `NDRG`, `HSPA1B`, `NFKBIZ` [r1]
- **Interpreted modules**: immediate-early inflammatory/stress response **and** MAPK-independent resistance[r1]
- **Not clone-private**: the program appears in **Region-1 T cells** too — a multi-cell, region-level effect (see [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]] for the other stroma–immune coupling in this cohort)[r1]

## Cross-modal Behavior

- **RNA (`10x droplet scRNA-seq`, region-barcoded sampling)**: the program is a differential-expression signature of Region-1 malignant cells[r1]
- **Protein (`immunohistochemistry`)**: **NF-κB** and **JunB** protein are higher in Region 1, corroborating the transcriptional program at the protein level in situ[r1]
- **Region-level, not cell-level, evidence**: the comparison unit is the resection region, so the program describes a spatial compartment, not a heritable state[r1]

## Specificity & Pitfalls

- **Dissociation stress is a live confounder.** The program's leading genes (`FOS`, `FOSB`, `JUN`, `JUNB`, `ATF3`, `EGR1–3`, `HSPA1B`) are the canonical dissociation/[[dissociation_stress_signature]] module; the cohort controlled dissociation to ~45 min, but a Region-1 immediate-early signature must still be checked against processing-time confounding before being read as biology[r1].
- **One tumor, four regions.** Detection of this program is a single-tumor observation in treatment-naive Mel79; it is not established as a recurrent regional axis across melanomas[r1].
- **Region ≠ state.** Do not annotate Region-1 malignant cells as a distinct `cell_state` on this signature alone; the malignant MITF/AXL axis is separate, and the region effect is superimposed on it[r1].
- **"MAPK-independent resistance" is an interpretation**, not a perturbational result: no RAF/MAPK-inhibitor test was performed in this region-resolved design[r1].
- **Small per-region cell numbers** limit the power to exclude other region-specific programs at FDR<0.05[r1].

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- The closest conceptual contrast inside the cohort is the *cell-intrinsic* malignant state axis (MITF-high vs AXL-high) versus this *region-intrinsic* axis; the AXL-high state page is not present in this batch of the KB.
- Practical read: report the 229-gene signature together with the IHC NF-κB/JunB confirmation, and flag the immediate-early/dissociation overlap explicitly.