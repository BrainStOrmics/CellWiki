---
id: cd8_t_emra_cx3cr1_blood_restricted
type: cell_identity
granularity: cell_state
title: CX3CR1+ Blood-Rich Effector-Memory / EMRA CD8+ T Cell
aliases: [CX3CR1+ CD8 T cell, Tem/emra_CD8, CD8 Temra, CD8 CX3CR1+ Tem, Emra CD8 T cell]
cl_id: CL:0000908
parent: cd8_t_cell
confused_with: [cd8_t_cell, cd8_t_trm_crtam_itgad_wide_tissue, nk_cell]
core_signature:
  rna:
    pos: [CX3CR1, GZMB, PRF1, NKG7, FGFBP2, CD8A]
    lo: [CCR7, SELL, IL7R]
    neg: [CD4, ITGAE]
---

# CX3CR1+ Blood-Rich Effector-Memory / EMRA CD8+ T Cell

> Cytotoxic, `CX3CR1`-high effector-memory / EMRA CD8+ T cell that is **blood-rich** (blood, bone marrow, lung, liver) and **absent from lymph node and gut** — one of three distinct CD8+ memory residence geometries resolved in the human cross-tissue atlas.

## Contexts

### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/TCR, 16 tissues, 12 organ donors, 357,211 QC-passed cells): +CX3CR1[r1], +GZMB[r1], +PRF1[r1], +NKG7[r1], +FGFBP2[r1], +CD8A[r1], lo:CCR7[r1], lo:SELL[r1], lo:IL7R[r1], -CD4[r1]
- **Cluster label**: `Tem/emra_CD8` (the fourth of the CD8+ memory states resolved alongside `Trm_gut_CD8`, `Trm/em_CD8`, and naive/central memory)[r1]
- **Tissue geometry (blood-restricted pole)**: detected in **blood, bone marrow, lung and liver**; **absent from lymph node and jejunum**[r1]
- **Mirror image of the gut-resident pole**: the gut-restricted `Trm_gut_CD8` state (`CCR9+ ITGAE+ ITGA1+`) is the reciprocal presence/absence pattern — the two states are mutually exclusive across tissues[r1]
- **Plasticity evidence**: TCR clone sharing between this `CX3CR1+` Tem/emra pool and the `CRTAM+` `Trm/em_CD8` state ([[cd8_t_trm_crtam_itgad_wide_tissue]]) indicates **Tem→Trm conversion** and a shared naive precursor[r1]
- **TCR architecture**: chain pairing yielded 50–60% single productive αβ pairs, 5–20% orphan chains and 5–10% extra chains; clonal expansion concentrated in the resident-memory compartments rather than in this circulating-leaning state[r1]
- **Contrast with tissue-resident memory clonal behaviour**: the most expanded CD4+ Trm clones (>20 cells) are shared across ≥5 tissues (systemic memory, [[cd4_t_trm_ccr9_itgae_gut_th1_th17]]), whereas this state's clones do not define that compartment[r1]
- **Cohort caveat**: 6 donors uniform protocol vs 6 tissue-adapted protocol; several donors had acute critical illness; no healthy-donor baseline for compartment comparisons[r1]

## Distinguishing

- **vs [[cd8_t_trm_crtam_itgad_wide_tissue]]**: the `CRTAM+` Trm/em state is spleen/BM-enriched with lower LN/lung and absent from jejunum, while this `CX3CR1+` pool is blood-rich and present in lung/liver; clone sharing between the two is the evidence for a **Tem→Trm transition** rather than for identity equivalence[r1].
- **vs gut CD8 Trm (`Trm_gut_CD8`)**: gut residency requires `CCR9+ ITGAE(CD103)+ ITGA1(CD49a)+`; this state is gut-absent and lacks the mucosal-homing module[r1].
- **vs [[cd8_t_cell]] naive/central memory**: naive/Tcm retain `CCR7`/`SELL`/`IL7R` and lack the cytotoxic + `CX3CR1` module[r1].
- **vs [[nk_cell]]**: both are `CX3CR1+ NKG7+ PRF1+ GZMB+` cytotoxic; NK is `-CD3D/-CD3E/-TRAC` and `+NCAM1/+KLRF1/+NCR1`, while this cell retains `CD8A`/`CD3E` and productive TCR chains[r1].
- **EMRA ≠ naive**: EMRA cells re-acquire `CD45RA` while being `CCR7-`/`SELL-`/`GZMB+`; `CD45RA` alone cannot be read as naive status.

## Annotation Pitfalls

- **`CX3CR1` marks a vascular-niche requirement, not just a state**: non-classical `FCGR3A(CD16)+` monocytes are likewise `CX3CR1+` and likewise absent from jejunum — consistent with a `CX3CL1+` vascular-bed (lung, liver) requirement; `CX3CR1+` alone therefore never assigns CD8 identity[r1].
- **`CX3CR1` dropout in droplet data**: chemokine receptors are low-copy; assign with the `GZMB`/`PRF1`/`FGFBP2`/`NKG7` + `lo:CCR7/SELL/IL7R` panel rather than a single receptor[r1].
- **Absence from LN and gut is a sampling statement, not a proof of exclusion from tissue**: jejunum was split into epithelium (JEJEPI) and lamina propria (JEJLP) fractions; the LP fraction carries most of the T-cell load, so "absent from gut" refers to these fractions in these donors[r1].
- **Clone-sharing is correlation-level**: shared clonotypes between `CX3CR1+` Tem and `CRTAM+` Trm do not by themselves orient the transition (Tem→Trm vs Trm→Tem); the authors read it as Tem→Trm plasticity[r1].
- **Compartment comparisons lack a healthy baseline** and donors are critically ill at death — effector/EMRA proportions are particularly sensitive to acute illness and to the tissue-adapted digestion protocol (6/12 donors)[r1].
- **Ambient/`GZMB` spillover**: cytotoxic granules are abundant in droplet soups; verify against `CD8A`/`CD3E` and a productive TCR to avoid pulling NK or doublet events into the cluster[r1].
- **Cluster string must not leak into `id`**: `Tem/emra_CD8` is a cohort label and belongs in `aliases`[r1].
- **Annotation transfer**: this state is one of the 41 curated cross-tissue immune types in the 101-label [[celltypist_logistic_regression_annotation]] reference[r1].

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Child state of [[cd8_t_cell]]; partner state of the Tem↔Trm plasticity pair with [[cd8_t_trm_crtam_itgad_wide_tissue]].
- Its inverse tissue geometry (blood-rich, gut-absent) is the direct counter-example to the gut-restricted Trm pattern — both were resolved as distinct curated types in the same atlas[r1].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].