---
id: pancreatic_islet_epsilon_cell_ghrl
type: cell_identity
granularity: cell_type
title: Pancreatic Epsilon Cell (GHRL+; neonatal-restricted cluster)
aliases: [Epsilon cell, ε cell, GHRL+ islet cell, Ghrelin cell, pancreatic_epsilon_cell]
cl_id: CL:0002108
parent: epithelial_cell
confused_with: [pancreatic_islet_alpha_cell_gcg, pancreatic_islet_beta_cell_ins_maturation]
core_signature:
  rna:
    pos: [GHRL, ACSL1, ANXA13, TRPC4, ASGR1]
    neg: [INS, GCG, SST, PPY]
---

# Pancreatic Epsilon Cell (GHRL+; neonatal-restricted cluster)

> Ghrelin-producing islet endocrine cell, recovered here as a **neonatal-only** cluster of **42 cells**; ghrelin octanoylation is supported by islet-wide `ACSL1` expression.

## Contexts

### Homo sapiens · Pancreas (normal / neonatal, 1 day)
- **RNA** (`snRNA`): +GHRL[r1], +ACSL1[r1], +ANXA13[r1], +TRPC4[r1], +ASGR1[r1]
- **Abundance**: the epsilon cluster comprised **42 cells** and was recovered **only in the neonatal panel**, absent from the adult panel[r1]
- **Sample context**: neonatal endocrine ≈ 22% of all nuclei; neonatal endocrine composition beta 48%, **delta 29%**, alpha 21%[r1]
- **Neighbouring absence**: **no gamma (PPY+) cluster** was recovered in the neonatal dataset[r1]

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): no epsilon cluster recovered[r1]
- **Abundance reference**: in adults, endocrine ≈ 6% of all nuclei, and delta is **15%** of the endocrine compartment (vs 29% neonatal)[r1]

## Annotation Pitfalls

- **`GHRL` is a low-cell-count cluster** (42 cells, single donor batch): treat as a **detection-limited** observation, not proof of adult absence. Adult epsilon cells are rare in every human islet dataset and dropout in nuclei-only data is severe[r1].
- **`ACSL1` is the ghrelin-activating enzyme**, not a generic endocrine marker; its islet-wide expression is the mechanistic link, and the epsilon-specific readout is `GHRL`[r1].
- **Do not merge with alpha**: `GHRL` and `GCG` mark different islet cell types in this atlas; the neonatal alpha fraction (21%) and the epsilon cluster are counted separately[r1].
- **snRNA caveat**: `GHRL` is a short prepropeptide transcript with low nuclear abundance; a negative call in snRNA-seq must not be treated as a negative cell[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Manifest note**: this page carries the **two** neonatal-restricted observations together — the 42-cell epsilon cluster and the absence of a neonatal gamma cluster — both from the same panel[r1].
- **Sister endocrine pages**: [[pancreatic_islet_alpha_cell_gcg]], [[pancreatic_islet_beta_cell_ins_maturation]].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].