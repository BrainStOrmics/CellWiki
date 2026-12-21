---
id: cd8_t_tm_gpr183
type: cell_identity
granularity: cell_state
title: GPR183+ Memory CD8+ T Cell (CD8-Tm-GPR183)
aliases: [CD8-Tm-GPR183, GPR183+ memory CD8 T cell, EBI2+ CD8 memory T cell]
cl_id: CL:0000905
parent: cd8_t_cell
confused_with: [cd8_t_temra_cx3cr1, cd8_t_tem_ifng, cd8_nk_like_tyrobp]
core_signature:
  rna:
    pos: [GPR183, CD8A, IL7R, CCR7, TCF7, SELL]
    lo: [GZMB, CX3CR1, IFNG]
    neg: [CD4, FOXP3]
---

# GPR183+ Memory CD8+ T Cell (CD8-Tm-GPR183)

> `GPR183` (EBI2)+ memory CD8+ T cell of the peripheral blood; a **blood-resident TCR-sharing partner** of intratumoral [[cd8_t_tem_ifng]] and part of the recruitment pool whose tumor-shared clones expand post-TNT.

## Contexts

### Homo sapiens · Peripheral Blood (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 44 blood samples, paired pre/post): +GPR183[r1], +CD8A[r1], +IL7R[r1], +CCR7[r1], +TCF7[r1], +SELL[r1], lo:GZMB[r1], lo:CX3CR1[r1], lo:IFNG[r1], -CD4[r1], -FOXP3[r1]
- **Compartment**: peripheral blood memory pool, distinct from the terminally differentiated [[cd8_t_temra_cx3cr1]][r1]
- **TCR sharing with tumor**: shares clones with intratumoral [[cd8_t_tem_ifng]]; **shared clone number/size ↓ post-nRT** and **↑ post-TNT**[r1]
- **Role in the recruitment pool**: together with [[cd8_t_temra_cx3cr1]] and [[cd8_nk_like_tyrobp]], contributes the clones that repopulate the tumor effector compartment after TNT — the highest proportion of *newly emergent* IFNG+CD8+Tem-related clones is seen post-TNT[r1]
- **Chemotaxis logic**: `GPR183` is a 7α,25-dihydroxycholesterol receptor directing lymphocyte positioning in lymphoid/stromal microdomains, consistent with a non-cytolytic, positioning-competent memory state[r1]

## Distinguishing

- **vs [[cd8_t_temra_cx3cr1]]**: Temra is `CX3CR1+/KLRG1+/GZMB+` with `lo:CCR7/SELL/TCF7`; this memory state retains `+CCR7/+SELL/+TCF7/+IL7R`[r1].
- **vs [[cd8_nk_like_tyrobp]]**: NK-like CD8+ T cells are `TYROBP`+/NK-receptor-high and cytolytic; `GPR183`+ memory cells are not[r1].
- **vs [[cd8_t_tem_ifng]]**: the tumor effector is `hi:IFNG`/`+CD69`/`+HLA-DRA`; this is a circulating `lo:IFNG` memory cell sharing the same TCRs[r1].
- **vs naive CD8+ T**: `+GPR183` with `lo:CCR7`-independent positioning and antigen-experienced `IL7R`/`SELL` profile — naive cells are `GPR183`-low in this annotation scheme[r1].

## Annotation Pitfalls

- **`GPR183` is not T-cell-exclusive**: it is also expressed by B cells (`c42_MemB_GPR183`-type memory B cells) and stromal cells, so the CD8 gate must be explicit[r1].
- **Memory vs naive boundary is soft** in 10x 5' scRNA-seq (both `CCR7+ SELL+ TCF7+`); assignment relies on cluster-level annotation and `GPR183`/`IL7R` levels rather than a hard gate[r1].
- **Blood-only label**: the population is defined by where it was sampled; no tumor counterpart is claimed[r1].
- **Clone-sharing counts are capture-limited** by scTCR-seq depth and undercount the shared repertoire[r1].
- **Arm timing confounded**: nRT vs TNT differ by added chemotherapy and the treatment gap[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[cd8_t_cell]]; blood-side TCR-sharing partner of [[cd8_t_tem_ifng]] (with [[cd8_t_temra_cx3cr1]], [[cd8_nk_like_tyrobp]]).
- Cohort frame: [[larc_total_neoadjuvant_therapy_gao2025]].