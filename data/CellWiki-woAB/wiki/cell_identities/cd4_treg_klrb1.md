---
id: cd4_treg_klrb1
type: cell_identity
granularity: cell_state
title: KLRB1+ Regulatory T Cell (CD4-Treg-KLRB1)
aliases: [CD4-Treg-KLRB1, KLRB1+ Treg, c12_CD4_Treg_KLRB1, CD161+ Treg]
cl_id: CL:0000815
parent: cd4_treg
confused_with: [cd4_treg_tnfrsf9, cd8_nk_like_tyrobp, cd4_t_tem_cxcr4]
core_signature:
  rna:
    pos: [FOXP3, KLRB1, IL2RA, CTLA4, CD4]
    lo: [TNFRSF9, IL7R]
    neg: [CD8A]
---

# KLRB1+ Regulatory T Cell (CD4-Treg-KLRB1)

> `KLRB1` (CD161)-expressing Treg state; one of the **two dominant Treg clusters** in locally advanced rectal cancer tumors, the resting/`KLRB1` counterpart of the activated [[cd4_treg_tnfrsf9]] state.

## Contexts

### Homo sapiens · Rectum (LARC / treatment-naive → nCT, nRT, TNT)
- **RNA** (`10x 5' scRNA + scTCR-seq`, paired pre/post): +FOXP3[r1], +KLRB1[r1], +IL2RA[r1], +CTLA4[r1], +CD4[r1], lo:TNFRSF9[r1], lo:IL7R[r1], -CD8A[r1]
- **Abundance**: one of two dominant tumor Treg clusters alongside `CD4-Treg-TNFRSF9` ([[cd4_treg_tnfrsf9]])[r1]
- **Clonal dynamics**: **expanded TCR clonotypes post-nRT**; clone abundance **decreased post-nCT and post-TNT**[r1]
- **Frequency dynamics**: Tregs as a whole rise post-nRT and fall in paired pre/post TNT samples — the post-TNT fall is driven mainly by the `TNFRSF9`+ subset, so `KLRB1`+ Tregs are the more stable of the two[r1]
- **Ratio context**: removal of the TNFRSF9+ denominator is what raises the CD8/Treg ratio post-TNT ([[cd8_treg_ratio_tnt_response_axis]])[r1]
- **Counterpart to effector immunity**: the KLRB1+ Treg pool behaves in the opposite direction to the effector [[cd8_t_tem_ifng]] under TNT[r1]

## Distinguishing

- **vs [[cd4_treg_tnfrsf9]]**: `TNFRSF9` (4-1BB)+ activated tumor Treg is `hi:TNFRSF9` with `lo:KLRB1`, expands post-nRT and is the prognostic/ratio-relevant subset; this page is the `+KLRB1`/`lo:TNFRSF9` state[r1].
- **vs [[cd4_treg]] (parent)**: parent page covers pan-Treg gate (`FOXP3`/`IL2RA`/`CTLA4`/`IKZF2`); `KLRB1` vs `TNFRSF9` is the tumor-intrinsic split recorded here[r1].
- **vs [[cd8_nk_like_tyrobp]]**: both are NK-associated (`KLRB1`/`KLR` family vs `TYROBP`) but this cell is `+FOXP3/+CD4/-CD8A` and the NK-like subset is `+CD8A/+TYROBP`[r1].
- **vs [[cd4_t_tem_cxcr4]]**: conventional `CXCR4+` effector-memory CD4 T cells lack `FOXP3`[r1].

## Annotation Pitfalls

- **`KLRB1`/CD161 is not Treg-specific**: it is also expressed by NK cells, MAIT cells and NK-like CD8+ T cells, so `FOXP3`/`IL2RA` co-gating is mandatory[r1].
- **`KLRB1` vs `TNFRSF9` split is a continuum**: Treg subclustering separated on a marker panel, and the two states co-exist within the same tumor; do not treat the labels as mutually exclusive functional classes[r1].
- **Treatment snapshot**: the reported decrease post-nCT/post-TNT is compositional (proportion of Tregs) rather than a demonstrated survival/cytotoxicity difference[r1].
- **Small paired n** for the TNT dynamics (paired n=4 in the ratio analysis) — directional only[r1].
- **Cluster prefix must not leak into the identity id**: `CD4-Treg-KLRB1` is a cohort label and belongs in `aliases`[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[cd4_treg]]; sibling of [[cd4_treg_tnfrsf9]].
- Its differential dynamics vs the TNFRSF9+ subset underpin [[cd8_treg_ratio_tnt_response_axis]].
- Cohort frame: [[larc_total_neoadjuvant_therapy_gao2025]].