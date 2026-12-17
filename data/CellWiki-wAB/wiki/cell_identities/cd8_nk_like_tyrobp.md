---
id: cd8_nk_like_tyrobp
type: cell_identity
granularity: cell_state
title: CD8+ NK-like T Cell (TYROBP+, CD8NKlike-TYROBP)
aliases: [CD8NKlike-TYROBP, CD8 NK-like T cell, TYROBP+ CD8 T cell, NK-like CD8 T cell]
cl_id: CL:0000625
parent: cd8_t_cell
confused_with: [nk_cell, cd8_t_temra_cx3cr1, cd8_t_tm_gpr183]
core_signature:
  rna:
    pos: [TYROBP, CD8A, KLRD1, NKG7, GNLY, FCER1G, CD3D]
    lo: [CCR7, TCF7, SELL]
    neg: [CD4, FOXP3]
---

# CD8+ NK-like T Cell (TYROBP+, CD8NKlike-TYROBP)

> Cytolytic **NK-like CD8+ T cell** defined by `TYROBP`/`FCER1G`/`KLRD1`/`NKG7`/`GNLY`; blood-resident TCR-sharing partner of intratumoral [[cd8_t_tem_ifng]] that contributes newly emergent clones after TNT.

## Contexts

### Homo sapiens · Peripheral Blood (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 44 blood samples, paired pre/post): +TYROBP[r1], +CD8A[r1], +KLRD1[r1], +NKG7[r1], +GNLY[r1], +FCER1G[r1], +CD3D[r1], lo:CCR7[r1], lo:TCF7[r1], lo:SELL[r1], -CD4[r1], -FOXP3[r1]
- **Compartment**: peripheral blood effector-memory pool[r1]
- **TCR sharing with tumor**: shares clones with intratumoral [[cd8_t_tem_ifng]]; **shared clone number/size ↓ post-nRT** and **↑ post-TNT**[r1]
- **Role**: a source of **new** clonotypes entering the tumor effector compartment post-TNT, together with [[cd8_t_temra_cx3cr1]] and [[cd8_t_tm_gpr183]][r1]
- **Effector program**: cytolytic (`NKG7`/`GNLY`/`KLRD1`) but `IFNG`-lower than [[cd8_t_tem_ifng]], consistent with a distinct NK-like program rather than the AP-1-driven Th1-like `IFNG` apex[r1]

## Distinguishing

- **vs [[nk_cell]]**: true NK cells are `-CD3D/-CD3E/-CD8B` (and `-TRAC`); this population retains the T-cell receptor module `+CD3D` alongside `CD8A` and NK-associated `TYROBP/KLRD1`[r1].
- **vs [[cd8_t_temra_cx3cr1]]**: Temra is `CX3CR1+/KLRG1+/FGFBP2+` with `+CD45RA`; NK-like cells are `TYROBP/KLRD1`-dominant[r1].
- **vs [[cd8_t_tm_gpr183]]**: `GPR183`+ memory cells retain `CCR7/SELL/TCF7/IL7R`, which this subset loses[r1].
- **vs [[cd8_t_tem_ifng]]**: the tumor effector is `hi:IFNG`/`+CD69`/`+HLA-DRA`; NK-like cells are cytolytic-gene-dominant[r1].

## Annotation Pitfalls

- **NK doublet / ambient confusion**: NK-like CD8+ T cells are the classic doublet-suspect cluster (NK + T); legit presence requires `+CD3D/+CD8A` **and** the NK module in the same cell, not just `NKG7`[r1].
- **`NKG7` is shared across CD8 effector states** and cannot alone define this population[r1].
- **`TYROBP` is myeloid-typical** (it pairs with ITAM receptors on myeloid cells) — its expression here is NK-receptor-complex biology, but ambient myeloid RNA is a real confounder in blood libraries[r1].
- **Blood-resident only**; no tumor counterpart is claimed, and clone-sharing counts are capped by scTCR-seq capture[r1].
- **Arm timing confounded** (nRT vs TNT differ by chemotherapy plus gap)[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[cd8_t_cell]]; blood-side TCR-sharing partner of [[cd8_t_tem_ifng]] (with [[cd8_t_temra_cx3cr1]], [[cd8_t_tm_gpr183]]).
- Cohort frame: [[larc_total_neoadjuvant_therapy_gao2025]].