---
id: pdac_exhausted_cd8_lag3_eomes_ifng
type: cell_identity
granularity: cell_state
title: PDAC Tumor-Exclusive Exhausted CD8+ T Cell (IFNG-hi LAG3+ EOMES+)
aliases: [PDAC exhausted CD8, tumor-exclusive CD8 subset (Elyada 2019), LAG3+ EOMES+ CD8, IFNG-hi exhausted CD8, Tex]
cl_id: CL:0002054
parent: cd8_t_cell
confused_with: [cd8_t_cell, nk_cell, cd4_treg]
core_signature:
  rna:
    pos: [CD8A, CD8B, CD3D, LAG3, EOMES]
    neg: [CD4]
    lo: [GZMB, PRF1]
---

# PDAC Tumor-Exclusive Exhausted CD8+ T Cell (IFNG-hi LAG3+ EOMES+)

> Human PDAC CD8+ T-cell state that is recovered **only from tumor** and is defined by `IFNG-hi` with `+LAG3` and `+EOMES`, on a background of broadly low `GZMB`/`PRF1` across the whole PDAC CD8 compartment.

## Contexts

### Homo sapiens · Pancreas (PDAC / tumor)
- **RNA** (`10x Chromium v2 scRNA`): +CD8A[r1], +CD8B[r1], +CD3D[r1], -CD4[r1]; state-defining +LAG3[r1], +EOMES[r1], hi:IFNG[r1]; cytotoxic module lo:GZMB[r1], lo:PRF1[r1]
- **Compartment-level context**: the CD8 compartment as a whole in human PDAC is **broadly low** for `GZMB`, `PRF1`, `IFNG`; this tumor-exclusive subset is the one that raises `IFNG` back up (`IFNG-hi`) while **not** restoring granzyme/perforin[r1]
- **Tumor exclusivity**: not recovered from adjacent-normal pancreas in the same dataset[r1]
- **Companion lymphoid findings (same dataset)**: tumor-exclusive `CD4+` T cells and tumor-exclusive [[cd4_treg]] (`CTLA4+ TIGIT+`) also present[r1]

### Homo sapiens · Pancreas (adjacent-normal, PDAC resection margin)
- **RNA** (`10x Chromium v2 scRNA`): this state is **absent**; adjacent-normal T cells do not contribute cells to the `LAG3+ EOMES+ IFNG-hi` cluster[r1]

## Distinguishing

- **vs [[cd8_t_cell]] (bulk / non-exhausted CD8)**: the distinguishing axis is **`+LAG3` and `+EOMES` with `IFNG-hi`**, plus tumor exclusivity — not granzyme content, since both the general PDAC CD8 compartment and this subset are `GZMB-lo PRF1-lo`[r1]. Do **not** apply the canonical "exhausted = granzyme-negative" heuristic here to separate the subset; in this dataset exhaustion is marked by inhibitory receptor (`LAG3`) + TF (`EOMES`)[r1].
- **vs [[nk_cell]] (and the `NKT` label in this dataset)**: PDAC NK cells (`NKG7+`) **retain** activation — `GZMB`, `PRF1`, `IFNG` stay high — the opposite polarity to PDAC CD8 T cells[r1]. The source additionally states that the **`NKT` cluster is an NK subset carrying `CD3D` and `CD8A`**; therefore `+CD3D/+CD8A` in this dataset does **not** by itself assign a CD8 T-cell identity, and `NKG7+ GZMB+ PRF1+ IFNG+` argues for NK lineage[r1]. Any PDAC cluster labelled `NKT` here should be read as [[nk_cell]]-derived, not as a cytotoxic CD8 state.
- **vs [[cd4_treg]]**: Tregs are `+CD4/+CTLA4/+TIGIT` and `-CD8A/-CD8B`; exhaustion markers `LAG3`/`EOMES` can be shared with Tregs, so gate on `CD8A/CD8B` positivity and `CD4` negativity first[r1].
- **Do not** read `EOMES+` as a tissue-resident-memory or effector-lineage claim: in this dataset `EOMES` is reported only as a component of the exhausted subset signature, with no memory/residency panel (`TCF7/IL7R/ITGAE`) co-reported[r1].

## References

- [r1] Elyada, E., Bolisetty, M., Laise, P., Flynn, W. F., Courtois, E. T., Burkhart, R. A., ... & Tuveson, D. A. (2019). Cross-species single-cell analysis of pancreatic ductal adenocarcinoma reveals antigen-presenting cancer-associated fibroblasts. Cancer Discovery, 9(8), 1102-1123. 10.1158/2159-8290.CD-19-0094 | year: 2019 | if: 29.7 | weight: 26.2

## Notes

- **Cross-species caveat**: the mouse KPC tumors in the same study contain **substantially fewer B/T lymphocytes** than human tumors (an immunosuppressive "T-cell exclusion" pattern); this exhausted CD8 state is therefore a **human-only** entry in this batch — do not port the gate to KPC data without re-derivation[r1].
- **Sampling caveat**: the source's viable-cell fractions are immune-dominated (~89% immune in human) with very low fibroblast yield (~2%); lymphoid abundance reported here reflects sorted/dissociated tissue, not in-situ density[r1].
- **Cluster provenance**: the id strips paper-local cluster numbering; the source label "tumor-exclusive exhausted CD8 subset" is retained in `aliases`[r1].
- **Related atlas page**: [[elyada2019_pdac_cross_species_scrna_atlas]].