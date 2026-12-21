---
id: nk_nkt_cd56_cd8a_liver
type: cell_identity
granularity: cell_type
title: Liver NK/NKT Cells — CD56+ NK (c5), CD56− (c3), CD56+CD8A+ NKT (c1)
aliases: [Liver NK cell, Liver NKT cell, CD56+ NK (cluster 5), CD56- NK (cluster 3), CD56+CD8A+ NKT (cluster 1), Hepatic NK/NKT, Liver innate lymphoid]
cl_id: CL:0000623
parent: nk_cell
confused_with: [nk_cell, cd8_t_cell, nk_cd56bright_cd16low, nk_cd56dim_cd16hi_cytotoxic]
core_signature:
  rna:
    pos: [NCAM1, NKG7, KLRD1, GNLY]
    lo: [CD3E]
  protein:
    pos: [CD56]
---

# Liver NK/NKT Cells

> Hepatic innate/innate-like lymphoid compartment resolved into **three poles**: `CD56+` NK (**cluster 5**), `CD56−` NK (**cluster 3**), and `CD56+ CD8A+` NKT (**cluster 1**), with **divergent chemokine ligands, granzymes and KLR genes** between them[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`): +NCAM1 (CD56)[r1], +NKG7[r1], +KLRD1[r1], +GNLY[r1]
- **Cluster structure** (Aizarani cluster labels, retained as `aliases` only):
  - **c5 — `CD56+` NK**: `+NCAM1`[r1]
  - **c3 — `CD56−` NK**: `NCAM1`-negative NK pole[r1]
  - **c1 — `CD56+ CD8A+` NKT**: `+NCAM1 +CD8A`[r1]
- **Divergence between the three poles**: distinct **chemokine ligand** sets, distinct **granzyme** usage, and distinct **KLR** (killer-cell lectin-like receptor) gene usage across c1/c3/c5[r1]
- **Heat-shock-high clusters**: **clusters 12 and 18** are `heat-shock`-high lymphoid clusters — a stress/technical state, not a separate lineage; do not found a new `cell_identity` on them[r1]
- **Sorting**: the immune compartment is recovered by *unbiased* sorting; only the endothelial and EPCAM+ compartments required enrichment sorting, so NK/NKT frequencies here are not distorted by enrichment[r1]

## Distinguishing

- **vs [[nk_cell]]** (generic): same `GNLY/NKG7/KLRD1` core; the liver-specific content is the **three-pole structure** (`CD56+` / `CD56−` / `CD56+CD8A+`) and the divergent chemokine/granzyme/KLR modules between them[r1]
- **vs [[cd8_t_cell]]** (critical): the `CD56+ CD8A+` NKT pole expresses `CD8A`, so `CD8A+` alone would mis-assign it as a cytotoxic CD8 T cell. The atlas's NKT pole is `CD56+`-anchored; require `NCAM1` before calling NKT[r1]
- **vs the blood-NK split ([[nk_cd56bright_cd16low]] / [[nk_cd56dim_cd16hi_cytotoxic]])**: this atlas splits on `CD56` presence/absence in *liver*, not on the classical blood `CD56bright CD16−` vs `CD56dim CD16+` axis and not on `FCGR3A` — do **not** map c5→`CD56bright`, c3→`CD56dim` without protein-level (`CD16`) confirmation, which this dataset does not provide[r1]
- **vs [[kupffer_cell_cd163_vsig4]]**: myeloid `+CD163 +VSIG4`; NK/NKT are lymphoid[r1]
- **Heat-shock clusters are not a type**: c12/c18 `heat-shock`-high signal is a dissociation/technical stress axis[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells, 9 donors, non-diseased resection margins[r1]
- **RNA-only**: no CITE-seq and no protein-level `CD56`/`CD16`/`CD3` gating in this paper, so the `NKT` call rests on `CD56+ CD8A+` co-expression rather than a `CD3` protein readout — treat "NKT" as the authors' label, not a TCR-verified assignment[r1]
- **Granularity caution**: the three poles are kept in **one** page (rather than three `cell_state` children) because the atlas reports divergence in chemokine/granzyme/KLR modules without a stable per-pole marker list suitable for hard gating; a deeper source should split them and inherit via `parent`[r1]
- **Conflict to watch (logged)**: `CD56−` NK (c3) sits in tension with the standard `CD56`-based NK definition; whether c3 is a genuine `NCAM1`-low NK state or a dropout artifact of shallow plate-based chemistry is unresolved. Both readings kept; see `contradictions.md`[r1]
- Related: [[nk_cell]], [[cd8_t_cell]], [[b_cell_liver_resident_mzb1]], context [[aizarani2019_human_liver_atlas]]