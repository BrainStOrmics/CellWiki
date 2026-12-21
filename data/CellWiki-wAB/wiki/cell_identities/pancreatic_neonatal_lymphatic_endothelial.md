---
id: pancreatic_neonatal_lymphatic_endothelial
type: cell_identity
granularity: cell_type
title: Lymphatic Endothelial Cell — Neonatal Pancreas (LYVE1+ PDPN+ FLT4+ PROX1+)
aliases: [Pancreatic lymphatic endothelial cell, LEC, LYVE1+ endothelial cell, Neonatal lymphatic EC]
cl_id: CL:0002138
parent: endothelial_cell
confused_with: [endothelial_cell, pancreatic_stellate_cell_quiescent]
core_signature:
  rna:
    pos: [LYVE1, PDPN, FLT4, PROX1, FLT1, PLVAP, VWF]
    neg: [EPCAM, PTPRC]
---

# Lymphatic Endothelial Cell — Neonatal Pancreas (LYVE1+ PDPN+ FLT4+ PROX1+)

> Lymphatic endothelial state of the human pancreas, recovered **only in the neonatal dataset**; part of a neonatal endothelial compartment that also contains adult-like and angiogenetic states.

## Contexts

### Homo sapiens · Pancreas (normal / neonatal, 1 day)
- **RNA** (`snRNA`): +LYVE1[r1], +PDPN[r1], +FLT4[r1], +PROX1[r1]
- **Pan-endothelial backbone** (shared with the other endothelial states): +FLT1[r1], +PLVAP[r1], +VWF[r1], +CD36[r1], +SLCO2A1[r1]
- **Neonatal endothelial heterogeneity**: three states are resolved — an **adult-like**, an **angiogenetic** (morphogenesis / ECM-remodelling) and a **lymphatic** (`LYVE1+ PDPN+ FLT4+ PROX1+`) state[r1]
- **Niche role**: endothelium is the **closest non-epithelial neighbour of the islets**, read as oxygen/glucose-sensing support[r1]
- **Neonatal immune cross-talk**: a **CellPhoneDB** analysis links the pancreatic macrophage to the **angiogenetic** endothelium (TAM axis `AXL`/`MERTK`/`GAS6`, `NOTCH2` vs `DLL4`/`JAG1`/`JAG2`, `CD74`–`APP`)[r1]

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): **no lymphatic endothelial state recovered**[r1]
- **Endothelial fraction**: endothelium = **1.9% of adult nuclei**[r1]

## Annotation Pitfalls

- **"Neonatal-only" is a detection statement, not an absence claim**: this is a ~10,528-nucleus neonatal dataset vs >120,000 adult nuclei, so a rare lymphatic cluster can easily fall under detection in the adult panel[r1].
- **`FLT1`, `PLVAP`, `VWF`, `CD36`, `SLCO2A1` are pan-endothelial** — they cannot identify the lymphatic state; the lymphatic gate is `LYVE1`/`PDPN`/`FLT4`/`PROX1`[r1].
- **`PDPN` is not exclusive**: it is also a fibroblast/stromal proteoglycan marker; require endothelial co-markers before calling a lymphatic EC[r1].
- **The "adult-like" endothelial state is a neonatal cluster**, i.e. adult-like by transcriptome only — do not rename it into [[endothelial_cell]] wholesale[r1].
- **Angiogenetic ≠ lymphatic**: keep the morphogenesis/ECM-remodelling state separate; it is the macrophage's CellPhoneDB partner, not the lymphatic state[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Parent**: `parent: endothelial_cell` (`CL:0000115`); this page is the pancreas/neonatal lymphatic state of that lineage[r1].
- **Immune partner**: [[pancreatic_myeloid_cell_hla_dr_cd74]] (the macrophage side of the CellPhoneDB TAM/NOTCH2/CD74–APP axis)[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].