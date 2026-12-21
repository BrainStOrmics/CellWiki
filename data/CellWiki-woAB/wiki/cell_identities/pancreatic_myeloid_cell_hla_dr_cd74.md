---
id: pancreatic_myeloid_cell_hla_dr_cd74
type: cell_identity
granularity: cell_type
title: Pancreas Macrophage (CD74+ PTPRC+ ZEB2+ HLA-DRA/DRB1/DPA1+)
aliases: [Pancreatic macrophage, Pancreas macrophage, Islet macrophage, HLA-DR+ pancreas macrophage, CD74+ myeloid cell]
cl_id: CL:0000235
parent: macrophage
confused_with: [monocyte, dendritic_cell]
core_signature:
  rna:
    pos: [CD74, PTPRC, ZEB2, HLA-DRA, HLA-DRB1, HLA-DPA1]
    neg: [EPCAM, PECAM1]
---

# Pancreas Macrophage (CD74+ PTPRC+ ZEB2+ HLA-DRA/DRB1/DPA1+)

> Pancreatic resident macrophage with an MHC class II antigen-presentation program; the dominant immune cell type of the adult human pancreas at only **0.7% of nuclei**, and the immune end of a neonatal macrophage–endothelium signalling axis.

## Contexts

### Homo sapiens · Pancreas (normal / adult, 30–77 y)
- **RNA** (`snRNA`): +CD74[r1], +PTPRC[r1], +ZEB2[r1], +HLA-DRA[r1], +HLA-DRB1[r1], +HLA-DPA1[r1]
- **Abundance**: **0.7% of adult nuclei** — the adult pancreas is a paucicellular immune organ in this atlas[r1]
- **MHC-II program**: `HLA-DRA`/`HLA-DRB1`/`HLA-DPA1` plus the invariant-chain `CD74` are the marker backbone, i.e. the population is read as **antigen-presenting**[r1]

### Homo sapiens · Pancreas (normal / neonatal, 1 day)
- **RNA** (`snRNA`): *inherits Pancreas (normal / adult)* + +CD14[r1], +CD86[r1], +CSF2RA[r1]
- **Neonatal ligands/partners** (`CellPhoneDB` → angiogenetic endothelium)[r1]:
  - **TAM axis**: macrophage `AXL`, `MERTK`, `GAS6`[r1]
  - **NOTCH axis**: macrophage `NOTCH2` engaged by endothelial `DLL4`, `JAG1`, `JAG2`[r1]
  - **`CD74`–`APP`**[r1]
- **Neonatal lymphocyte neighbours**: follicular B (`CD19`, `CR2`, `CD22`, `FCER2`) and T (`CD247`/`CD3Z`, `CD3G`, `IL7R`) cells are present in the neonatal pancreas — i.e. the neonatal pancreas has an organised immune compartment that the adult lacks[r1]

## Annotation Pitfalls

- **`CD74` alone is not macrophage-specific**: `CD74` is the MHC-II invariant chain and is expressed by B cells and by antigen-presenting epithelial populations; the macrophage gate requires `PTPRC` + the HLA-II trio and exclusion of `CD19`/`CR2` (B) and `CD3G` (T)[r1].
- **`ZEB2` is a myeloid transcription factor**, not a tissue-residency proof; no `LYVE1`/`CX3CR1`/`FOLR2` resident-macrophage panel is reported in this atlas[r1].
- **`CD14`/`CD86`/`CSF2RA` are neonatal-enriched, not neonatal-exclusive**: do not build a separate neonatal macrophage type — they are markers on the same population[r1].
- **CellPhoneDB output ≠ cell-specific expression**: the TAM/NOTCH2/`CD74`–`APP` interactions are predicted from the neoangiogenic endothelial and macrophage clusters; the individual ligand calls are cluster-level, not verified on protein[r1].
- **Do not import tumour-macrophage labels**: this atlas has no PDAC arm, so `SPP1`/`TREM2` macrophage state terminology is unsupported here[r1].

## References

- [r1] Tosti, L., et al. (2021). Single-Nucleus and In Situ RNA–Sequencing Reveal Cell Topographies in the Human Pancreas. Gastroenterology. 10.1053/j.gastro.2020.11.010 | year: 2021 | if: 25.7 | weight: 23.2

## Notes

- **Parent**: `parent: macrophage` (`CL:0000235`); this is the pancreas-resident state of that lineage[r1].
- **Endothelial partner**: [[pancreatic_neonatal_lymphatic_endothelial]] and the neonatal angiogenetic endothelial state[r1].
- **Context page**: [[tosti2021_human_pancreas_snucseq_iss_atlas]].