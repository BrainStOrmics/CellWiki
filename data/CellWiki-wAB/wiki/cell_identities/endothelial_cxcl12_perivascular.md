---
id: endothelial_cxcl12_perivascular
type: cell_identity
granularity: cell_state
title: CXCL12+ Endothelial Cell (Endo-CXCL12)
aliases: [Endo-CXCL12, CXCL12+ EC, CXCL12+ endothelial cell, perivascular EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_ackr1_hev_like, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [CXCL12, PECAM1]
    neg: [ACKR1, LYVE1, SELP, SELE]
  protein:
    pos: [CD31]
---

# CXCL12+ Endothelial Cell (Endo-CXCL12)

> Tumor endothelial subset defined by `CXCL12` expression on a `PECAM1/CD31+` backbone, lacking the `ACKR1/SELP/SELE/MADCAM1` adhesion-recruitment module. Its frequency **does not** track [[cd8_t_tem_ifng]] abundance, and it is interpreted as a presumptive **pro-motogenic / anergic** EC state — the functional counterpart, not the partner, of the recruitment endothelium.

## Contexts

### Homo sapiens · Rectum (LARC / total neoadjuvant therapy)
- **RNA** (`10x 5' scRNA + scTCR-seq`): +CXCL12[r1], +PECAM1(CD31)[r1], -ACKR1[r1], -LYVE1[r1], -SELP[r1], -SELE[r1]
- **Cluster**: `Endo-CXCL12` — one of three tumor EC clusters together with [[endothelial_ackr1_hev_like]] (`Endo-ACKR1`) and [[endothelial_lyve1_lymphatic]] (`Endo-LYVE1`); all three are `PECAM1/CD31+`[r1]
- **Distinction from recruitment endothelium**: this subset lacks the `ACKR1/SELP/SELE/IL33/MADCAM1` program and is **not** the subset carrying the strongest APC-activation signature or the strongest receptor–ligand interaction with IFNG+CD8+ Tem[r1]
- **No coupling to the effector axis**: `Endo-CXCL12` frequency **does NOT correlate** with IFNG+CD8+ Tem frequency — in direct contrast to `Endo-ACKR1`[r1]
- **Treatment dynamics**: unlike `Endo-ACKR1`, which increases only post-TNT, this subset does not show the TNT-specific expansion; the TNT-induced rise in total ECs is driven by the ACKR1+ subset[r1]
- **Interpretation**: presumptive pro-motogenic / anergic EC state — an EC program that, by analogy with `CXCL12`-high stromal niches elsewhere, would be predicted to retain rather than recruit effector T cells[r1]
- **Context on proliferation**: global proliferation signals fall across cell types post-treatment, so any EC compositional shift (including this subset) reflects recruitment/retention or selective loss rather than local expansion[r1]

### Homo sapiens · Rectum (LARC / nCT and nRT arms)
- **RNA** (`10x 5' scRNA`): no significant shift in `Endo-CXCL12` frequency after nCT (FOLFOXIRI) or nRT (5 × 5 Gy) — parallel to the null result for `Endo-ACKR1` in these arms[r1]

## Distinguishing

- **vs [[endothelial_ackr1_hev_like]]**: `ACKR1+` subset is `+ACKR1/+SELP/+SELE/+IL33/+MADCAM1/+CHST4-`, expands specifically post-TNT, and correlates with IFNG+CD8+ Tem; this subset is `+CXCL12` and shows none of those[r1].
- **vs [[endothelial_lyve1_lymphatic]]**: `Endo-LYVE1` is `+LYVE1` with a lymphatic identity (`CL:0002138`) and is likewise uncorrelated with IFNG+CD8+ Tem; `Endo-CXCL12` is blood/venous rather than lymphatic[r1].
- **vs tumour fibroblasts / pericyte-derived perivascular cells**: `CXCL12` is also expressed by CAFs and pericytes — `Endo-CXCL12` must retain `+PECAM1(CD31)` and `-DCN`, `-ACTA2` to stay in the EC compartment (see [[mycaf_lrrc15_terminal]], [[pericyte]])[r1].
- **vs `CXCL12+` reticular cells in TLS**: TLS-type reticular cells are `CD31-` and lack `PECAM1`; the two share only the chemokine[r1].

## Annotation Pitfalls

- **`CXCL12` is not EC-exclusive**: it is a common CAF / pericyte / reticular-cell transcript; an unqualified `CXCL12+` gate will pull in stroma. Require `+PECAM1` and check `-DCN/-ACTA2`[r1].
- **Low-magnitude markers**: the `Endo-CXCL12` cluster is separated mainly by one chemokine, so cluster boundaries in 10x 5' scRNA-seq are sensitive to dropout and to BBKNN batch correction; sub-clustering stability was not reported per-arm[r1].
- **No protein validation**: the mIF panel was `CD8, CD31, DARC/ACKR1, IFNG, CD69` — it validates `CD31+` ECs and `ACKR1+` ECs only; there is **no** CXCL12 antibody in the panel, so this subset's *in situ* existence is scRNA-only[r1].
- **"Pro-motogenic/anergic" is inference, not measurement**: the label is derived from the absence of correlation with the effector axis, not from a CXCL12 blockade experiment[r1].
- **Small cohort**: n=26 patients across three arms, with the CR/non-CR post-TNT stratum very small; the null correlation for `Endo-CXCL12` is therefore under-powered rather than proven absent[r1].

## References

- [r1] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- Child state of [[endothelial_cell]]; one of three LARC tumor EC subsets with [[endothelial_ackr1_hev_like]] and [[endothelial_lyve1_lymphatic]].
- Defined negatively in this study — the EC subset that is *not* coupled to [[cd8_t_tem_ifng]]; useful as the internal negative control for the ACKR1+ recruitment axis described in [[ifng_endothelial_feedforward_antigen_presentation]].
- Cohort design and treatment arms: [[larc_total_neoadjuvant_therapy_gao2025]].