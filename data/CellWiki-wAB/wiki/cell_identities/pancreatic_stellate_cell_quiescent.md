---
id: pancreatic_stellate_cell_quiescent
type: cell_identity
granularity: cell_type
title: Quiescent Pancreatic Stellate Cell (qPSC; SPARCL1-hi PDGFRB+ FABP4+ DES+ ITGA1+)
aliases: [qPSC, Quiescent PSC, Resting pancreatic stellate cell, SPARCL1-hi stellate cell]
cl_id: CL:0002410
parent: fibroblast
confused_with: [pancreatic_stellate_cell_activated, fibroblast, pericyte]
core_signature:
  rna:
    pos: [SPARCL1, PDGFRB, FABP4, DES, ITGA1, COL4A1, COL4A2]
    neg: [COL5A2, COL6A3, LAMA2, EPCAM, PTPRC]
---

# Quiescent Pancreatic Stellate Cell (qPSC; SPARCL1-hi)

> Vitamin-A-storing, non-fibrogenic periacinar/perivascular stellate cell of the human pancreas (`SPARCL1-hi PDGFRB+ FABP4+ DES+ ITGA1+`), carrying a shared basement-membrane collagen program with the activated state.

## Contexts

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): +SPARCL1[r1], +PDGFRB[r1], +FABP4[r1], +DES[r1], +ITGA1[r1]
- **Shared with activated state**: +COL4A1[r1], +COL4A2[r1] — the basement-membrane collagens are expressed by **all** pancreatic stellate cells and therefore do **not** discriminate quiescent from activated[r1]
- **Retinoid program**: `FABP4` marks retinoid (vitamin A) lipid-droplet storage, the canonical quiescence readout of pancreatic stellate cells[r1]
- **Abundance reference**: the stromal/vascular compartment of the adult pancreas is small (endothelial 1.9% of adult nuclei; macrophage 0.7%)[r1]

### Homo sapiens · Pancreas (normal / adult — ISS spatial)
- **Spatial** (`ISS + SSAM`): stellate cells are mapped to **connective tissue and interlobular septae**, i.e. the periacinar/interlobular stromal tracks rather than the islet interior[r1]
- **Spatial** (`vortex neighbourhood`): the islet's closest non-epithelial neighbour is **endothelium**, not stellate cells; qPSC are stromal-compartment residents[r1]

## Annotation Pitfalls

- **`COL4A1`/`COL4A2` are pan-stellate**: using them to gate "activated" stroma will pull in the quiescent population. Discriminate with `COL5A2`/`COL6A3`/`LAMA2`/`LAMB1`/`SLIT2`/`LUM` (activated-only) and `SPARCL1`/`FABP4` (quiescent)[r1].
- **`DES`/`PDGFRB`/`ITGA1` are lineage-level**: they mark stellate cells generally and cannot separate the two states[r1].
- **vs [[fibroblast]] (interlobular)**: both are stromal and `COL1A1+`; `FABP4` + `SPARCL1-hi` + `PDGFRB` favor stellate identity, but the boundary is not cleanly resolved in this atlas[r1].
- **snRNA caveat**: lipid-droplet biology (`FABP4`) is cytoplasmic; nuclear detection underestimates the retinoid-storage readout[r1].
- **No disease arm**: this context contains normal adult and neonatal pancreas only — no chronic pancreatitis or PDAC tissue, so qPSC "activation state" is inferred from transcriptome, not from an observed transition[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Activation partner**: [[pancreatic_stellate_cell_activated]] (aPSC) — myofibroblast-like, `COL5A2+ COL6A3+ LAMA2+ LAMB1+ SLIT2+ LUM+`[r1].
- **Parent choice**: `parent: fibroblast` is the closest **existing** cell-identity anchor for a mesenchymal stromal cell in this workspace; the lineage is not asserted to be a fibroblast subtype by the primary source[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].