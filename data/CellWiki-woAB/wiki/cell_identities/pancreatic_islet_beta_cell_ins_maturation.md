---
id: pancreatic_islet_beta_cell_ins_maturation
type: cell_identity
granularity: cell_type
title: Pancreatic Islet Beta Cell (INS+; neonatal→adult maturation)
aliases: [Beta cell, β cell, B cell (islet), INS+ endocrine cell, beta_cell, beta-cell]
cl_id: CL:0000169
parent: epithelial_cell
confused_with: [pancreatic_islet_alpha_cell_gcg, pancreatic_islet_epsilon_cell_ghrl]
core_signature:
  rna:
    pos: [INS, IAPP, SCG2, CD99]
    neg: [GCG, SST, PPY, GHRL]
---

# Pancreatic Islet Beta Cell (INS+; neonatal→adult maturation)

> Insulin-producing islet endocrine cell (`INS+`, negative for the other islet hormones `GCG`/`SST`/`PPY`/`GHRL`). In this atlas, beta cells are resolved as a **maturation continuum** (neonatal → adult) rather than a discrete subtype split.

## Contexts

### Homo sapiens · Pancreas (normal / neonatal, 1 day)
- **RNA** (`snRNA`): +INS[r1], +IAPP[r1], -GCG[r1], -SST[r1], -PPY[r1]
- **Abundance**: beta = **48% of the neonatal endocrine compartment** (neonatal endocrine ≈ 22% of all nuclei; adult endocrine ≈ 6%)[r1]
- **Neonatal-high maturation pole**: +PDZD2[r1], +IGFBP5[r1], +CDK6[r1] (proliferation), +PLAG1[r1] — i.e. the immature pole is a *proliferative* pole[r1]
- **Trajectory root**: diffusion-map pseudotime (DPT) **roots in the neonatal beta cells**; the neonatal sample therefore anchors the origin of the maturation axis[r1]

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): *inherits Pancreas (normal / neonatal)* + +INS[r1], +IAPP[r1]
- **Adult-high maturation pole**: +CD99[r1], +RASD1[r1], +SYT16[r1], +SCG2[r1], +SCG5[r1], +CHGB[r1] — the adult pole is biased to **secretory-granule / stimulus-secretion coupling** genes[r1]
- **Maturation axis modelling**: 105 pseudotime-dependent genes fitted with a **GAM** (generalised additive model)[r1]
- **Contamination control**: `CFTR`, `BICC1`, `ANXA4` (ductal/ambient) were **regressed out before** the diffusion-map/DPT modelling, so the axis is not driven by ductal contamination[r1]

### Homo sapiens · Pancreas (juvenile, 1.5 y — ISS spatial)
- **Spatial** (`ISS + SSAM`): beta cells sit in the **islet core** in the juvenile donor, with alpha cells in the mantle (first ~40 µm); this **core–mantle segregation diminishes with age**[r1]
- **Spatial** (`vortex neighbourhood`): beta cells are mutually proximate to alpha cells; delta and gamma cells are the 2nd/3rd nearest endocrine neighbours (20–80 µm)[r1]
- **Spatial** (`vortex neighbourhood`): the **closest non-epithelial neighbour** of the islet is endothelium, not immune or stromal cells[r1]

## Annotation Pitfalls

- **Do not read `CD99` / `RASD1` as beta identity markers** — they are the **adult maturation pole** of the same continuum; `PDZD2`/`IGFBP5`/`CDK6`/`PLAG1` are its neonatal pole[r1]. A binary `CD99±` cut is a pseudotime coordinate, not a cell-type test.
- **`CDK6`-high beta cells are immature, not cycling-tumour-like**: the neonatal pole of the axis is proliferative by design[r1].
- **Ambient/ductal bleed-through**: `CFTR`/`BICC1`/`ANXA4` appear in beta cells of the raw matrix; they were removed before trajectory inference and must not be used as ductal→beta transitional evidence[r1].
- **Donor-age confounds**: the axis is built from a **1-day neonatal** donor vs an adult panel (30–77 y); it is therefore an age axis, **not** a diabetes or dedifferentiation axis[r1].
- **snRNA caveat**: nuclei-only data under-represent cytoplasmic transcripts; the secretory-granule pole (`SCG2`/`SCG5`/`CHGB`) is read from nuclear pre-mRNA and may be compressed relative to whole-cell scRNA-seq[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Sister endocrine pages**: [[pancreatic_islet_alpha_cell_gcg]], [[pancreatic_islet_epsilon_cell_ghrl]]; the delta/gamma clusters described in this atlas were **not** built as standalone pages in this batch.
- **Maturation continuum, not subtypes**: no `cell_state` children were split off — the neonatal-high and adult-high poles are two ends of one diffusion component[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]] — assay/QC details (citric acid–sucrose nuclei buffer; SoupX PRSS1-based ambient correction) are recorded there.