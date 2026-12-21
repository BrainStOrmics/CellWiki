---
id: b_cell_liver_resident_mzb1
type: cell_identity
granularity: cell_state
title: Liver-Resident MZB1+ B Cell (DERL3+ SSR4+ IGHG4+) vs Circulating MS4A1+ CD37+ B Cell
aliases: [Liver-resident B cell, MZB1+ B cell, DERL3+ SSR4+ B cell, IGHG4+ liver B cell, Circulating MS4A1+ CD37+ B cell, Liver B cell]
cl_id: CL:0000236
parent: b_cell
confused_with: [b_cell, plasma_cell, b_plasma_mzb1_xbp1, b_memory_classical_txnip]
core_signature:
  rna:
    pos: [MZB1, DERL3, SSR4, IGHG4]
    neg: [CD3E, SDC1]
  protein:
    pos: [CD20, CD19]
---

# Liver-Resident MZB1+ B Cell

> Two liver B-cell poles in the non-diseased human liver: a **liver-resident secretory** `MZB1+ DERL3+ SSR4+ IGHG4+` population versus a **circulating** `MS4A1+ CD37+` population that is **MHC-II-upregulating**[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, resident pole): +MZB1[r1], +DERL3[r1], +SSR4[r1], +IGHG4[r1]
- **RNA** (`mCEL-Seq2`, circulating pole): +MS4A1 (CD20)[r1], +CD37[r1], with **MHC class II up-regulation**[r1]
- **Axis**: the split is *resident-secretory* (`MZB1/DERL3/SSR4/IGHG4`) vs *circulating* (`MS4A1/CD37`, MHC-II-high) — not a naive/memory split[r1]
- **Caveat on granularity**: this page is a `cell_state`-level pair entry that keeps both poles together because the atlas presents them as two poles of one liver B-cell compartment; if a later source gives a stable surface-protein taxonomy, re-split into two pages via `parent`[r1]

## Distinguishing

- **vs [[b_cell]]** (generic): both poles satisfy the canonical `MS4A1/CD79A/B/CD19/PAX5` B-cell program; the liver-specific content is the **secretory resident pole** `+MZB1 +DERL3 +SSR4 +IGHG4`[r1]
- **vs [[plasma_cell]]** and **[[b_plasma_mzb1_xbp1]]** (critical confusion): `MZB1` is a canonical plasma-cell/ASC transcript. Here the MZB1+ cell is still annotated **within the B-cell compartment** of the liver and is paired with `MS4A1+` circulating B cells; a `MZB1`-single-gene call would over-assign these to plasma cells. Require the absence of the full secretory-ASC program (`SDC1/CD138`, high `XBP1/PRDM1`) before reassigning[r1]
- **vs [[b_memory_classical_txnip]]**: memory B cells are `TXNIP+`; the liver-resident pole is defined by `DERL3/SSR4/IGHG4` secretory machinery instead[r1]
- **vs [[hepatic_stellate_cell]] / [[kupffer_cell_cd163_vsig4]]**: `-PTPRC`-independent — B cells are hematopoietic `+PAX5/+CD79A`; not a stromal identity[r1]
- **MHC-II-high circulating B cells are not DCs**: `+MS4A1/+CD37` keeps them in the B lineage even when HLA-II is high[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells, 9 donors, non-diseased resection margins[r1]
- **`IGHG4` is a class-switch readout, not a clonal one**: the resident pole's IgG4 bias is a transcript observation with no clonal/BCR-repertoire evidence in this dataset (plate-based, no targeted VDJ enrichment)[r1]
- **No protein-level validation** of the resident vs circulating split in this paper (RNA-only), and no spatial confirmation of a portal/central niche assignment for the resident pole[r1]
- **Conflict to watch (logged)**: `MZB1+` B cells vs plasma cells — the boundary between "MZB1+ resident B cell" and "`MZB1+` plasma cell/ASC" is not settled in this atlas (no `SDC1`/`XBP1` gate reported for the liver B-cell clusters). Both statements kept; see `contradictions.md`[r1]
- Related: [[b_cell]], [[plasma_cell]], [[b_plasma_mzb1_xbp1]], [[nk_nkt_cd56_cd8a_liver]], context [[aizarani2019_human_liver_atlas]]