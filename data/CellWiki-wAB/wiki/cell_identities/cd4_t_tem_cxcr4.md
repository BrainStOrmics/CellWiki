---
id: cd4_t_tem_cxcr4
type: cell_identity
granularity: cell_state
title: CXCR4+ Tem CD4+ T Cell / CD8-Tem-CXCR4 Effector Memory Precursor
aliases: [CD8-Tem-CXCR4, CXCR4+ effector memory T cell, CXCR4+ Tem, Tem-CXCR4]
cl_id: CL:0000624
parent: cd8_t_cell
confused_with: [cd8_t_tem_ifng, cd8_t_tm_gpr183, cd4_treg_klrb1]
core_signature:
  rna:
    pos: [CXCR4, CD8A, CD3D, IL7R, GZMK]
    lo: [IFNG, LAYN]
    neg: [CCR7, FOXP3]
---

# CXCR4+ Tem CD4+ T Cell / CD8-Tem-CXCR4 Effector Memory Precursor

> `CXCR4`-expressing effector-memory T cell that **seeds the tumor effector state**: `scVelo` RNA velocity places it immediately upstream of [[cd8_t_tem_ifng]] on the LARC CD8+ trajectory.

## Contexts

### Homo sapiens · Rectum (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, paired pre/post): +CXCR4[r1], +CD8A[r1], +CD3D[r1], +IL7R[r1], +GZMK[r1], lo:IFNG[r1], lo:LAYN[r1], -CCR7[r1], -FOXP3[r1]
- **Trajectory position**: **upstream of [[cd8_t_tem_ifng]]** by `scVelo` 'dynamical' velocity — `CD8-Tem-CXCR4` → `CD8-Tem-IFNG` → `CD8-Tex-CXCL13` ([[cd8_t_exhausted_layn]])[r1]
- **Identity**: the `CXCR4+` effector-memory state, i.e. the reservoir that supplies the `IFNG`-high effector apex rather than being the effector apex itself[r1]
- **Nomenclature caveat**: the cohort names this axis `CD8-Tem-CXCR4`; the paired `CXCR4+` Tem CD4 population is registered under the same cl_id anchor (CL:0000624) and is **not** the velocity ancestor of the CD8 trajectory[r1]
- **Treatment dynamics**: follows the effector-memory compartment (↓ post-nRT, partial rebound post-TNT), in line with the recruitment/retention interpretation of post-TNT increases[r1]

## Distinguishing

- **vs [[cd8_t_tem_ifng]]**: the downstream daughter state is `hi:IFNG`, `+CD69`, `+GZMH`, `+HLA-DRA` with AP-1 regulon activity; this precursor is `lo:IFNG` and `CXCR4`-marked[r1].
- **vs [[cd8_t_tm_gpr183]]**: `GPR183`+ memory CD8+ cells are a **blood/recruitment partner** sharing TCRs with tumor effectors; the `CXCR4`+ Tem sits *on* the intratumoral velocity trajectory[r1].
- **vs [[cd8_t_temra_cx3cr1]]**: `CX3CR1`+ Temra is terminally differentiated and blood-resident, not the tumor-trajectory precursor[r1].
- **vs [[cd4_treg_klrb1]]**: `FOXP3`+ Treg state, `-CD8A`, expands differently across arms[r1].

## Annotation Pitfalls

- **`CXCR4` is broadly expressed** (including on naive B/T cells and many stromal cells); it must be read together with `CD8A`/`CD3D` and memory markers, not used as a standalone identity marker[r1].
- **Velocity is a computational inference**: the `CXCR4 → IFNG → CXCL13` direction comes from `scVelo` on a snapshot cohort with no lineage tracing; small populations and low UMIs make directionality soft[r1].
- **Naming collision (CD4 vs CD8)**: the cohort label prefix `CD8-Tem-CXCR4` refers to the CD8 trajectory — do not merge it with `CXCR4+` conventional CD4 Tem cells when counting cells[r1].
- **`GZMK` overlap** with the precursor-exhausted state means the `CXCR4`+ Tem cannot be separated on `GZMK` alone[r1].
- **Proliferation is globally suppressed post-treatment**, so trajectory-adjacent abundance changes reflect recruitment/retention rather than local expansion[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[cd8_t_cell]]; velocity predecessor of [[cd8_t_tem_ifng]] and grand-predecessor of [[cd8_t_exhausted_layn]].
- Cohort frame: [[larc_total_neoadjuvant_therapy_gao2025]].