---
id: pancreatic_stellate_cell_activated
type: cell_identity
granularity: cell_type
title: Activated Pancreatic Stellate Cell (aPSC; COL5A2+ COL6A3+ LAMA2+ LAMB1+ SLIT2+ LUM+)
aliases: [aPSC, Activated PSC, Myofibroblast-like stellate cell, Fibrogenic pancreatic stellate cell]
cl_id: CL:0002410
parent: fibroblast
confused_with: [pancreatic_stellate_cell_quiescent, fibroblast, pericyte]
core_signature:
  rna:
    pos: [COL5A2, COL6A3, LAMA2, LAMB1, SLIT2, LUM, COL4A1, COL4A2]
    neg: [FABP4, SPARCL1, EPCAM, PTPRC]
---

# Activated Pancreatic Stellate Cell (aPSC; myofibroblast-like)

> Fibrogenic, myofibroblast-like pancreatic stellate cell (`COL5A2+ COL6A3+ LAMA2+ LAMB1+ SLIT2+ LUM+`), the transcriptional precursor pool for fibrotic stroma; mapped to connective tissue and interlobular septae in situ.

## Contexts

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): +COL5A2[r1], +COL6A3[r1], +LAMA2[r1], +LAMB1[r1], +SLIT2[r1], +LUM[r1]
- **Shared with quiescent state**: +COL4A1[r1], +COL4A2[r1] — basement-membrane collagens are pan-stellate and non-discriminatory[r1]
- **Program**: ECM synthesis / **fibrogenesis** plus a **migration** module; the state is described as **myofibroblast-like**[r1]

### Homo sapiens · Pancreas (normal / adult — ISS spatial)
- **Spatial** (`ISS + SSAM`): activated stellate cells localise to **connective tissue and interlobular septae**, alongside the quiescent state[r1]
- **Spatial** (`vortex neighbourhood`): the stroma is not the islet's closest non-epithelial partner — that position is held by **endothelium**[r1]

## Annotation Pitfalls

- **`COL4A1`/`COL4A2` do not denote activation**: they are shared with [[pancreatic_stellate_cell_quiescent]]; use the fibrillar/network collagens `COL5A2`, `COL6A3`, `LAMA2`, `LAMB1` and `SLIT2`/`LUM` as the activated panel[r1].
- **`LUM` is not stellate-specific**: it is a canonical pan-fibroblast proteoglycan; within pancreas it discriminates aPSC from qPSC but not aPSC from other mesenchymal cells[r1].
- **"Myofibroblast-like" ≠ myofibroblast**: the label is a transcriptional resemblance; no `ACTA2`-based protein confirmation or in vitro myofibroblast assay is reported in this atlas[r1].
- **No injury arm**: the normal-only context means the word "activated" here describes the transcriptome state, **not** an observed response to pancreatitis or PDAC stroma[r1].
- **snRNA caveat**: collagen pre-mRNAs are abundant nuclear transcripts, so the fibrogenic module is well captured; conversely the migration/secreted module is read at pre-mRNA level only[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Quiescent partner**: [[pancreatic_stellate_cell_quiescent]] (qPSC) — `SPARCL1-hi PDGFRB+ FABP4+ DES+ ITGA1+`[r1].
- **Parent choice**: `parent: fibroblast` is the nearest existing mesenchymal anchor in this workspace; the primary source does not assert a fibroblast-subtype relationship[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].