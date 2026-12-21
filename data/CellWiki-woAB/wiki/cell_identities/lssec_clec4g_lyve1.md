---
id: lssec_clec4g_lyve1
type: cell_identity
granularity: cell_type
title: Liver Sinusoidal Endothelial Cell (LSEC; CLEC4G+ LYVE1+ FCN3+; 67% genes zonated)
aliases: [LSEC, Liver sinusoidal endothelial cell, LSECs, CLEC4G+ LYVE1+ endothelial cell, FCN3+ sinusoidal EC]
cl_id: CL:0000180
parent: endothelial_cell
confused_with: [mavec_cd34_aqp1, kupffer_cell_cd163_vsig4, endothelial_lyve1_lymphatic]
core_signature:
  rna:
    pos: [CLEC4G, LYVE1, FCN3, PECAM1]
    lo: [CD34]
    neg: [CD45, PTPRC]
  protein:
    pos: [CLEC4G, LYVE1, PECAM1]
---

# Liver Sinusoidal Endothelial Cell (LSEC)

> Liver-resident sinusoidal endothelium; gating `CLEC4G+ LYVE1+ FCN3+ PECAM1+ CD34lo`, `-PTPRC`; **67% (806/1,198) of expressed genes significantly zonated**[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`, enrichment-sorted): +CLEC4G[r1], +LYVE1[r1], +FCN3[r1], +PECAM1[r1], lo:CD34[r1], -PTPRC/CD45[r1]
- **Zonation axis** (`BH-ANOVA`, 806/1,198 genes significantly zonated, P<0.01)[r1]:
  - **Central / midzonal pole**: `hi:FCN3`, `hi:CLEC4G`[r1]
  - The LSEC zonation fraction (67%) exceeds that of hepatocytes (41%), i.e. zonation is the dominant axis of LSEC transcriptional identity too[r1]
- **Cross-lineage coupling**: scavenger-receptor ligand binding and uptake genes are **co-zonated** with midzonal hepatocytes — a shared, cross-lineage functional module (see [[hepatocyte_lsec_cozonation_scavenger_module]])[r1]
- **Sorting caveat (critical)**: the endothelial compartment required **enrichment sorting**; unbiased sorting returns almost exclusively hepatocytes + immune cells[r1]
- **Shared program with Kupffer cells**: LSEC gene expression/pathways overlap with [[kupffer_cell_cd163_vsig4]] subpopulations[r1]

### Homo sapiens · Liver (HCC)
- **Tumor endothelium**: loses `CLEC4G` (the LSEC marker) and shifts to a MaVEC-like state — `+COL4A2`, `+SPARC` (ECM organization), `+PECAM1`, `+AQP1`, `+CD34`, `+PLVAP`[r1]
- **Interpretation**: a less-permeable, continuous-type endothelium with possible lymphocyte/antigen exclusion; annotate as [[mavec_cd34_aqp1]]-like rather than LSEC[r1]

### Homo sapiens-derived · FRG humanized mouse liver (engraftment)
- **RNA** (`mCEL-Seq2`, 311 cells): human ECs engraft retaining `+CLEC4G`, `+PECAM1`, `+CD34` — i.e. core LSEC identity is retained in the model[r1]

## Distinguishing

- **vs [[mavec_cd34_aqp1]]**: MaVECs are `CD34+ PECAM1hi AQP1+` and `-CLEC4G`; LSECs are `CLEC4G+ LYVE1+ FCN3+ CD34lo`. This is the second, opposing endothelial pole in the same atlas[r1]
- **vs [[endothelial_lyve1_lymphatic]]**: `LYVE1` is shared with lymphatic endothelium; in liver, require the `CLEC4G+ FCN3+` sinusoidal program (and `-CD34`) to avoid calling a lymphatic EC an LSEC[r1]
- **vs [[kupffer_cell_cd163_vsig4]]**: both are sinusoidal and share gene programs/pathways in this dataset; separate on `-PTPRC/-CD163/-VSIG4` (EC) vs `+CD163 +VSIG4` (macrophage)[r1]
- **Zonation is not a subtype claim**: the 67% zonated fraction is a *continuous* porto-central axis, not evidence for discrete periportal/central LSEC types[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells from 9 donors of non-diseased resection margins (colorectal-metastasis / cholangiocarcinoma margins, no chronic liver disease)[r1]
- **Zonation quantification**: `BH-ANOVA P<0.01` on expressed genes, per compartment; 806/1,198 (67%) for LSEC vs 1,384/3,395 (41%) for hepatocyte[r1]
- **Micro-anatomy reference axis**: portal triad (portal vein / hepatic artery / bile duct) → periportal → midzonal → central[r1]
- **Cross-dataset comparison** is DGE-based only (no joint embedding) — see [[aizarani2019_human_liver_atlas]][r1]
- **Fresh vs cryopreserved** suspensions co-clustered without pronounced differential signatures[r1]