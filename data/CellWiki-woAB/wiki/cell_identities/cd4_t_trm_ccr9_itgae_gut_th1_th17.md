---
id: cd4_t_trm_ccr9_itgae_gut_th1_th17
type: cell_identity
granularity: cell_state
title: CD4+ Tissue-Resident Memory T Cell (Trm Th1 / Th17) — CCR9+ ITGAE+ ITGA1+, Gut and Lung
aliases: [Trm Th1/Th17, CD4 Trm, Trm_Th1_Th17, CCR9+ CD4 Trm, ITGAE+ CD49a+ CD4 T cell]
cl_id: CL:0000905
parent: cd4_t_cell
confused_with: [cd4_t_cell, cd4_treg, cd8_t_trm_znf683]
core_signature:
  rna:
    pos: [CCR9, ITGAE, ITGA1, CD69, CD4, RORC, TBX21]
    lo: [CCR7, SELL, TCF7]
    neg: [CD8A, FOXP3]
---

# CD4+ Tissue-Resident Memory T Cell (Trm Th1 / Th17) — CCR9+ ITGAE+ ITGA1+

> Gut- and lung-anchored, non-recirculating CD4+ T cell defined by the mucosal-homing/retention triad **`CCR9` + `ITGAE`(CD103) + `ITGA1`(CD49a)** with `CD69`, carrying a Th1/Th17 effector polarity. It hosts **the dominant clonal expansion of the CD4 compartment**, yet most of its largest clones (>20 cells) are **shared across ≥5 tissues** — the systemic nature of human tissue-resident memory.

## Contexts

### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/TCR, 16 tissues, 12 organ donors, 357,211 QC-passed cells): +CCR9[r1], +ITGAE[r1], +ITGA1[r1], +CD69[r1], +CD4[r1], +RORC[r1], +TBX21[r1], lo:CCR7[r1], lo:SELL[r1], -CD8A[r1], -FOXP3[r1]
- **Cluster label**: the curated cross-tissue type `Trm_Th1_Th17` (CD4+ Trm); the cluster string is retained in `aliases` while the identity `id` is the biological descriptor[r1]
- **Tissue geography**: **jejunum and ileum** (gut) and **lung**; the jejunum lamina propria fraction (JEJLP) — not the epithelium (JEJEPI) — carries this load, together with the plasma-cell compartment[r1]
- **Clonal expansion**: this is the compartment in which **clonal expansion concentrates** in the CD4 compartment; the CD4 compartment's most expanded clones (>20 cells) are nonetheless **shared across ≥5 tissues**, i.e. resident-memory clones are systemic rather than locally private[r1]
- **TCR architecture**: 50–60% of cells yielded a single productive αβ pair, 5–20% orphan chains, 5–10% extra chains — so clone-level statements are made on the paired subset only[r1]
- **Cross-lineage clonal sharing is rare**: rare CD4+ clones are shared between Treg and effector phenotypes; mixed-isotype clones are similarly rare in the B compartment[r1]
- **Companion CD4 states**: naive/central memory (`CCR7+ SELL+`, lymphoid-enriched), Tfh (`CXCR5+`), Treg (`FOXP3+ CTLA4+`), and effector memory CD4+[r1]
- **Cohort caveat**: 6 donors uniform protocol vs 6 tissue-adapted protocol; critical-illness donors (e.g. multitrauma); no healthy-donor baseline for compartment comparisons; the `Trm_Tgd` (γδ Trm) population could not be TCR-confirmed due to sample availability[r1]

## Distinguishing

- **vs [[cd4_t_cell]] naive/central memory**: naive/Tcm are `CCR7+ SELL+ TCF7+` and lymphoid-enriched; this state is `CCR9+ ITGAE+ ITGA1+ CD69+` with `lo:CCR7/SELL/TCF7`[r1].
- **vs [[cd4_treg]]**: Treg is `FOXP3+ CTLA4+`; this state is `FOXP3-` with a Th1/Th17 effector polarity (`TBX21`/`RORC`)[r1].
- **vs [[cd8_t_trm_znf683]] / gut CD8 Trm**: the CD8 counterparts use the same retention triad (`CCR9`/`ITGAE`/`ITGA1`) in the gut, so the residency program is shared — separate on `CD4` vs `CD8A/CD8B` and on `FOXP3-` (CD4 Trm) vs the `ZNF683`-anchored CD8 Trm program[r1].
- **vs Tfh**: Tfh is `CXCR5+` and lymphoid-follicle-associated; this state is `CXCR5-`/`CCR9+` and mucosal[r1].
- **Residence ≠ one marker**: `ITGAE`(CD103) alone is expressed by other activated/effector states in other cohorts; require the `CCR9` + `ITGA1` + `CD69` co-panel[r1].

## Annotation Pitfalls

- **`CCR9` is the gut-homing anchor but not gut-exclusive here**: the same state is reported in lung, so `CCR9+` should not be read as "gut-only" — the authors' type spans gut and lung[r1].
- **`ITGAE`(CD103) is also used by CD8 Trm and by tumour-reactive exhausted CD8 states** in other cohorts; never gate CD4 Trm on `ITGAE` alone (co-require `CD4`, `-CD8A`, `-FOXP3`)[r1].
- **Expansion ≠ local**: clone expansion is highest here, but the largest CD4 clones are ≥5-tissue shared — do not convert "most expanded" into "tissue-private"; the opposite reading (local humoral/T memory) applies to the B-lineage plasma-cell clones ([[bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing]])[r1].
- **Sampling asymmetry**: jejunum was split into epithelium (JEJEPI) and lamina propria (JEJLP); Trm cells sit in the LP fraction, so gut Trm frequency depends on how the fraction was dissociated[r1].
- **Critical-illness and protocol confounds**: 6/12 donors tissue-adapted protocol, several donors acutely ill — effector/resident-memory proportions are sensitive to both, and no healthy-donor baseline exists[r1].
- **TCR ascertainment limits**: only 50–60% of cells give a single productive pair; orphan (5–20%) and extra (5–10%) chains mean clone counts are lower bounds[r1].
- **The γδ Trm counterpart (`Trm_Tgd`, `CCR9+ ITGAE+ ITGA1+`, gut) is NOT TCR-confirmed** in this atlas — do not merge γδ Trm into this αβ CD4 state[r1].
- **Cluster string must not leak into `id`**: `Trm_Th1_Th17` belongs in `aliases`[r1].
- **Annotation transfer**: this type is one of the 41 curated cross-tissue immune types in the 101-label [[celltypist_logistic_regression_annotation]] reference[r1].

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Child state of [[cd4_t_cell]]; the CD4 arm of the gut/lung tissue-resident memory compartment.
- Its clone-sharing geometry (≥5 tissues for the largest clones) is the T-lineage counter-example to the 2-tissue-restricted plasma-cell clones — see [[bc_plasma_cell_tissue_restricted_vs_memory_b_multitissue_clonal_sharing]].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].