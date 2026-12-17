---
id: nk_proliferative_mki67
type: cell_identity
granularity: cell_state
title: Proliferative NK Cell (c5-MKI67; MKI67+ STMN1+ CD56dim CD16hi)
aliases: [c5-MKI67, MKI67+ NK, proliferating NK, cycling NK, STMN1+ NK, NK-c5-MKI67]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_cd56dim_cd16hi_cytotoxic, nk_nr4a3_adjacent_cytotoxic, cd8_t_tex_proliferative, cd4_t_treg_proliferating]
core_signature:
  rna:
    pos: [MKI67, STMN1, FCGR3A, NCAM1, NKG7, KLRF1]
    lo: [GZMK, IL7R]
    neg: [CD3D, CD3E, CD3G]
---

# Proliferative NK Cell (c5-MKI67; MKI67+ STMN1+ CD56dim CD16hi)

> The **cycling** state of the CD56^dim CD16^hi cytotoxic NK compartment: `MKI67`- and `STMN1`-high on a `FCGR3A`-high NK backbone, and one of the nine subsets of that compartment in the pan-cancer NK atlas[r1]. Its identity is a **cell-cycle program**, not a separate lineage or a distinct effector program.

## Contexts

### Homo sapiens · Pan-cancer (tumor / adjacent non-tumor / blood)
- **RNA** (`10x 5' v3 scRNA`, 160,011 NK cells, 716 patients, 24 cancer types, 1,223 samples + 60 healthy donors; BBKNN-integrated, two-round Leiden): +MKI67[r1], +STMN1[r1], +FCGR3A[r1], +NCAM1[r1], +NKG7[r1], +KLRF1[r1], lo:GZMK[r1], lo:IL7R[r1], -CD3D[r1], -CD3E[r1], -CD3G[r1]
- **Cluster label**: `c5-MKI67`, a subset of the **CD56^dim CD16^hi (FCGR3A^hi)** compartment ([[nk_cd56dim_cd16hi_cytotoxic]]); the parent compartment carries the cytolytic module (`PRF1`, `GZMB`, `GZMA`, `GZMH`-dominated) while `GZMK` is exclusive to the [[nk_cd56bright_cd16low]] compartment[r1]
- **Gating frame**: NK cells are defined computationally as `CD3⁻` (`CD3D/CD3G/CD3E` absent) plus `NCAM1` or `KLRF1` positive; `KLRF1` (NKp80) is preferred over `EOMES`, which is shared with T cells and ILC1 (see [[computational_cell_gating_scrna]])[r1]
- **Integration**: BBKNN with `batch_key = patient`, 40 PCs, then Leiden res 1.0 → 0.6 and UMAP (see [[bbknn_batch_integration]])[r1]
- **Compartment composition**: the CD56^dim CD16^hi compartment holds nine subsets — `c1-IL-32`, [[nk_cx3cr1_tissue_enriched|c2-CX3CR1]], [[nk_nfkbia_inflammatory|c4-NFKBIA]], **c5-MKI67**, [[nk_tank_dnajb1_hsp40|c6-DNAJB1]], [[nk_nr4a3_adjacent_cytotoxic|c7-NR4A3]], [[nk_klrc2_adaptive_mhc2|c8-KLRC2]] and the remaining subsets — with mature members expressing the KIR family, `FCGR3A` and `B3GAT1` (CD57)[r1]
- **No reported tissue or cancer-type preference**: unlike the tumor-type-biased subsets of the same compartment (`c2-CX3CR1` in pancreatic/breast/melanoma) or the adjacent-tissue-biased `c7-NR4A3`, this subset is not called out as Ro/e-skewed, and no cancer-type cluster is defined by it[r1]
- **Not a stress or dysfunction state**: the stress-high, cytotoxicity-low tumor-associated state is [[nk_tank_dnajb1_hsp40|c6-DNAJB1]] (DNAJB1/HSPA1A-high); c5-MKI67 is the proliferation axis of the same compartment[r1]
- **Cohort**: [[pan_cancer_nk_atlas_tang2023]] (portal: pan-nk.cancer-pku.cn)[r1]

## Distinguishing

- **vs [[nk_cd56dim_cd16hi_cytotoxic]] (parent compartment level)**: the compartment gate is `hi:FCGR3A` with the cytolytic module; this page adds the **cell-cycle program** `+MKI67/+STMN1` on that backbone — the cycling vs non-cycling axis is the separator[r1].
- **vs [[nk_tank_dnajb1_hsp40]]**: both are CD56^dim CD16^hi subsets, but TaNK is `DNAJB1/HSPA1A`-high with **low** granzyme B/perforin and high CD158a/CD158e (KIR2DL1/KIR3DL1); c5-MKI67 is anchored on `MKI67`/`STMN1` rather than the heat-shock/stress module[r1].
- **vs [[nk_nr4a3_adjacent_cytotoxic]]**: the adjacent-tissue-enriched, highest-cytotoxicity subset is `NR4A2/NR4A3`-high; use the proliferation module, not the NR4A family, to separate them[r1].
- **vs proliferating CD8⁺/CD4⁺ states ([[cd8_t_tex_proliferative]], [[cd4_t_treg_proliferating]])**: `MKI67`/`STMN1` are shared cell-cycle genes across all lineages; the separation is entirely the NK gate — `-CD3D/-CD3E/-CD3G` with `+NCAM1`/`+KLRF1` and a productive TCR absent[r1].
- **vs [[nk_cd56bright_cd16low]] compartment subsets**: `GZMK` is exclusive to the CD56^bright CD16^lo compartment, so `lo:GZMK` plus `hi:FCGR3A` places cycling cells in the dim compartment[r1].
- **Cycling ≠ effector potency**: `MKI67` marks division, not cytotoxicity; this page must not be read as the most cytolytic NK subset of the atlas[r1].

## Annotation Pitfalls

- **Cell-cycle genes dominate clustering**: `MKI67`/`STMN1` (with the rest of the proliferation program) pull cycling cells of every lineage into a shared "proliferating" neighbourhood; re-gate on the NK markers (`NCAM1`/`KLRF1`, `-CD3D/-CD3E/-CD3G`) before accepting a proliferative NK call (see [[computational_cell_gating_scrna]])[r1].
- **Rare clusters are the first lost to QC**: the study filters `<200` genes, `>10%` mitochondrial UMIs and Scrublet doublet score `>0.3`; cycling NK cells are a small subset and are preferentially depleted by doublet removal, so per-sample counts are low and frequency statements are unstable[r1].
- **Computational gating bias is unassessed**: the authors explicitly caveat that in-silico `CD3⁻/NCAM1+` or `KLRF1+` gating may exclude some NK cells and that bias **across tissue or developmental states is not assessed** — a proliferating NK population with down-regulated `NCAM1` could be systematically missed[r1].
- **KLRF1 vs EOMES**: `EOMES` is shared with T cells and ILC1, so `KLRF1` (NKp80) is the gating marker of choice; a cell called on `EOMES` alone may be an ILC1 or a T cell[r1].
- **Purity argument is indirect**: purity rests on the absence of an ILC signature and uniform `KLRF1` expression across subsets, not on a positive, cycling-specific marker panel[r1].
- **No protein-level validation of this subset**: the mIF/flow validation reported for the atlas targets the TaNK state (`CD56^dim CD16^hi HSP40⁺`) in liver cancer; `MKI67`/`STMN1` cluster member status is transcript-level only in the pan-cancer cohort[r1].
- **Cell-cycle state is a snapshot**: a cross-sectional atlas cannot tell whether cycling NK cells are locally expanded or newly recruited, and the fraction is not linked to any reported hazard ratio or ICB-response association for this subset specifically[r1].
- **Cluster labels are cohort-internal**: the identity `id` drops the `c5-` label; keep the marker basis (`MKI67`/`STMN1` on a CD56^dim CD16^hi backbone) in the claim[r1].

## References

- [r1] Tang, F., et al. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell. 10.1016/j.cell.2023.07.034 | year: 2023 | if: 45.5 | weight: 44

## Notes

- Child state of [[nk_cd56dim_cd16hi_cytotoxic]] (itself a child of [[nk_cell]]); the proliferation axis of the pan-cancer CD56^dim CD16^hi compartment of [[pan_cancer_nk_atlas_tang2023]].
- Compartment siblings: [[nk_cx3cr1_tissue_enriched]], [[nk_nfkbia_inflammatory]], [[nk_tank_dnajb1_hsp40]], [[nk_nr4a3_adjacent_cytotoxic]], [[nk_klrc2_adaptive_mhc2]].
- Resource tools of the atlas: [[bbknn_batch_integration]], [[computational_cell_gating_scrna]]; tissue-preference context: [[rgs1_tissue_infiltrating_nk_marker]].