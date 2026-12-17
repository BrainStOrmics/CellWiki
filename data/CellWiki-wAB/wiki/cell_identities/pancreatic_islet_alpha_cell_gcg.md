---
id: pancreatic_islet_alpha_cell_gcg
type: cell_identity
granularity: cell_type
title: Pancreatic Islet Alpha Cell (GCG+; juvenile mantle-enriched, first 40 µm)
aliases: [Pancreatic alpha cell, Alpha cell (islet), GCG+ alpha cell, Islet glucagon-secreting cell]
cl_id: CL:0000171
parent: epithelial_cell
confused_with: [pancreatic_islet_beta_cell_ins_maturation, pancreatic_islet_epsilon_cell_ghrl, pancreatic_acinar_cell_reg1a]
core_signature:
  rna:
    pos: [GCG, TTR, IRX2]
    neg: [INS, SST, PPY, PRSS1]
---

# Pancreatic Islet Alpha Cell (GCG+)

> Glucagon-secreting islet cell: `GCG+`, `-INS`, `-SST`. Tosti 2021 places the endocrine compartment at **~6% of adult nuclei but ~22% of neonatal nuclei**, with alpha cells comprising **21% of the neonatal endocrine** pool, and uses the juvenile ISS donor to show **alpha enrichment in the islet mantle** (first 40 µm) — a pattern that diminishes with age.

## Contexts

### Homo sapiens · Pancreas (normal, adult)
- **RNA** (`snRNA-seq`, >120,000 adult nuclei): `+GCG`-defined endocrine cluster, resolved as one of the four core endocrine types alongside beta (`INS`), delta (`SST`), gamma (`PPY`); `-INS`, `-SST`, `-PPY`[r1]
- **Composition** (`snRNA-seq`): the endocrine compartment is **~6% of adult nuclei**; alpha accounts for ~21% of the endocrine pool (neonatal share, see below)[r1]
- **Spatial** (`ISS / SSAM`, 83-gene panel, 800 µm radius / 200 distance rings, vortex observed/expected): **alpha–beta mutual proximity** is the dominant islet interaction; **delta and gamma are the 2nd/3rd nearest** neighbours, at **20–80 µm**[r1]
- **Spatial** (`ISS`, adult islets): the juvenile alpha-mantle/beta-core segregation is **not maintained** in adult islets — alpha and beta are **admixed** as age increases[r1]
- **Spatial** (`ISS`, islet geometry): **islet-centroid minimum spacing ~400 µm** in both juvenile and adult tissue; small islets (radius <40 µm) are more frequent in the juvenile[r1]

### Homo sapiens · Pancreas (neonatal, 1-day)
- **RNA** (`snRNA-seq`, ~10,528 nuclei): the endocrine compartment expands to **~22% of nuclei**; alpha is **21% of the endocrine** pool; delta **29%** (vs 15% adult), beta **48%**; **no gamma (`PPY+`) cluster** is recovered[r1]
- **Composition** (`snRNA-seq`): the neonatal endocrine cells are enriched relative to adult — a direct contrast with the exocrine-dominated adult sample[r1]

### Homo sapiens · Pancreas (juvenile, 1.5 y / ISS donor)
- **Spatial** (`ISS / SSAM`): alpha cells are **enriched in the mantle** — the **first 40 µm** from the islet periphery — while beta cells occupy the **core**[r1]
- **Spatial** (`ISS`): this cytoarchitecture **diminishes with age**, so the mantle/core pattern is a **juvenile** feature rather than an adult one[r1]

## Distinguishing

- **vs [[pancreatic_islet_beta_cell_ins_maturation]]**: beta is `+INS`; alpha is `+GCG`, `-INS`. In the juvenile they are also **spatially** separated (beta core vs alpha mantle), but that axis is age-dependent[r1].
- **vs [[pancreatic_islet_epsilon_cell_ghrl]]**: epsilon is `+GHRL`, and appears in the **neonatal** panel only (42 cells), with `ACSL1`, `ANXA13`, `TRPC4`, `ASGR1`; alpha is `-GHRL`[r1].
- **vs delta / gamma**: delta = `+SST` (and 29% of neonatal endocrine, the 2nd largest neonatal type); gamma = `+PPY` and is **absent in the neonate**[r1].
- **vs [[pancreatic_acinar_cell_reg1a]]**: acinar cells are `-GCG`, `+PRSS1/+CPA1`; do not confuse with the acinar-REG+ state, which is merely *adjacent* to delta/gamma islet cells[r1].

## Annotation Pitfalls

- **The mantle/core rule is age-specific**: in **adult** islets alpha/beta are admixed. Using "alpha in mantle, beta in core" as an adult islet descriptor is wrong — it is a 1.5-year-juvenile readout in this study[r1].
- **`GCG` is not alpha-exclusive**: `GCG` is also expressed in intestinal L-cells (see [[intestinal_eec_sila_ghrl_gcg_cck]]). Without pancreas context, `+GCG` alone is a cross-organ trap.
- **Neonatal proportions are not adult proportions**: endocrine share (22% vs 6%), alpha (21%), delta (29%), beta (48%) are all **neonatal** figures except where the adult counterpart is stated[r1].
- **Distance statistics are not cell distances**: the 2nd/3rd nearest-neighbour distances (20–80 µm) come from the ISS neighbourhood analysis on **signature-mapped pixels** with SSAM spot exclusion (51–65% of spots discarded). Treat them as relative spatial ordering, not absolute inter-cell distances (see [[iss_padlock_probe_ssam_segmentation_free]])[r1].
- **Islet recovery bias**: single-nucleus capture favours **exocrine** cells and under-represents endocrine cells relative to scRNA-seq (the study integrated with 5 prior scRNA-seq islet datasets by Seurat v3 CCA precisely because the snRNA-seq is exocrine-heavy). Do not read the 6%/22% figures as absolute in-tissue proportions without that caveat[r1].
- **`TTR`/`IRX2` caution**: alpha-cell markers beyond `GCG` are not uniformly reported across studies; the alpha signature above lists only `GCG` as the paper-level anchor and should not be inflated into a long marker panel without a supporting reference.

## References

- [r1] Tosti, L., Hang, Y., Debnath, O., Maroun, A., Dehghani, Z., Schlesinger, M., ... & Kaestner, K. H. (2021). Single-nucleus and in situ RNA-sequencing reveal cell topographies in the human pancreas. Gastroenterology, 160(4), 1330-1344.e11. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]]; assays: [[iss_padlock_probe_ssam_segmentation_free]], [[citric_acid_sucrose_nuclei_isolation_pancreas]].
- **Sister islet pages**: [[pancreatic_islet_beta_cell_ins_maturation]], [[pancreatic_islet_epsilon_cell_ghrl]].
- **Neighbour biology**: the closest non-epithelial neighbour of islets is **endothelium** (oxygen/glucose-sensing support) — see the endothelial context of [[tosti2021_human_pancreas_snucseq_iss_atlas]]; the acinar-REG+ state is neighbourhood-enriched for delta/gamma cells and macrophages, and delta/gamma are the 2nd/3rd nearest islet neighbours to alpha.
- **Minimal islet spacing ~400 µm** (juvenile and adult) implies islets tile the tissue at a characteristic density — a useful constraint for any spatial-deconvolution prior.
- **Open question**: whether the juvenile mantle arrangement reflects islet maturation (alpha-beta sorting) or simply smaller islets in the juvenile (small islets, radius <40 µm, are more frequent in the juvenile) is not resolved by this dataset.