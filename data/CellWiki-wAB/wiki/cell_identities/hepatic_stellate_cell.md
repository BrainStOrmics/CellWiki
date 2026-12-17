---
id: hepatic_stellate_cell
type: cell_identity
granularity: cell_type
title: Hepatic Stellate Cell / Myofibroblast (non-diseased liver)
aliases: [Hepatic stellate cell, HSC, Ito cell, Perisinusoidal cell, Liver myofibroblast, Hepatic stellate cell / myofibroblast]
cl_id: CL:0000632
parent: fibroblast
confused_with: [fibroblast, mavec_cd34_aqp1, lssec_clec4g_lyve1, pericyte]
core_signature:
  rna:
    pos: [COL1A1, COL1A2, DCN, ACTA2, DES]
    neg: [PECAM1, PTPRC, EPCAM, ALB]
  protein:
    pos: [ACTA2, DES]
    neg: [CD31, CD45, CD326]
---

# Hepatic Stellate Cell / Myofibroblast (non-diseased liver)

> Perisinusoidal mesenchymal cell of the **non-diseased** human liver, resolved by Aizarani 2019 as a **distinct non-parenchymal population** rather than a fibroblast contaminant; gating `COL1A1+ DCN+ ACTA2+ DES+`, `-PECAM1 -PTPRC -EPCAM`[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`): +COL1A1[r1], +COL1A2[r1], +DCN[r1], +ACTA2[r1], +DES[r1], -PECAM1[r1], -PTPRC[r1], -EPCAM[r1]
- **Status in the atlas**: resolved as a **distinct non-parenchymal population**, i.e. this is a stromal identity rather than a doublet/ambient read-through of endothelial or hepatocyte signal[r1]
- **Naming scope**: the authors label this compartment **hepatic stellate cell / myofibroblast** — the label deliberately covers both the quiescent, vitamin-A-storing perisinusoidal cell and an activated, `ACTA2+` myofibroblastic state; in the **non-diseased** liver this is the resting/steady-state compartment, not a fibrotic scar cell[r1]
- **Sorting**: the stromal fraction appears in the unbiased-sorting output (hepatocytes + immune cells dominate); only the **endothelial and EPCAM+ compartments required enrichment sorting**[r1]
- **Spatial reference**: perisinusoidal (space of Disse) position, between the [[lssec_clec4g_lyve1]]-lined sinusoid and the [[hepatocyte]] cord, along the portal triad → periportal → midzonal → central axis[r1]

## Distinguishing

- **vs [[fibroblast]]** (generic): shared `+COL1A1/+DCN/+LUM` collagen-ECM program; the hepatic perisinusoidal identity is marked by the combination of `+DES` and `+ACTA2` with a liver-restricted position statement, and **must not** be assumed absent just because `FAP`/`PDGFRA` are generic fibroblast markers[r1]
- **vs [[mavec_cd34_aqp1]] / [[lssec_clec4g_lyve1]]**: endothelial cells are `+PECAM1 +CD34`; stellate cells are `-PECAM1 -CD34` and `+ACTA2`[r1]
- **vs [[kupffer_cell_cd163_vsig4]]**: macrophages are `+CD163 +VSIG4 +PTPRC/CD45`; stellate cells are `-PTPRC`[r1]
- **vs [[hepatocyte]]**: parenchymal cells are `+ALB +PCK1 +CPS1`; no stellate cell expresses the hepatocyte metabolic program[r1]
- **`ACTA2` is not a fibrosis readout here**: `ACTA2` positivity in a *non-diseased* liver atlas does not license calling this cell a classical `myCAF`-type myofibroblast — treat "myofibroblast" as the second half of a compound label, not as an activation claim[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Sampling frame**: 9 donors, non-diseased resection margins (colorectal metastasis / cholangiocarcinoma resections, no chronic liver disease) — a fibrotic/cirrhotic HSC activation axis is **not** addressed by this dataset[r1]
- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells total[r1]
- **Conflict to watch (logged)**: the compound label "stellate cell / myofibroblast" leaves the quiescent-vs-activated partition unresolved in this atlas; a later disease-liver atlas that splits `quiescent HSC (LRAT+ DES+)` from `activated myofibroblast (ACTA2hi COL1A1hi)` should inherit this page via `parent` and be logged in `contradictions.md`[r1]
- Related: [[fibroblast]], [[lssec_clec4g_lyve1]], [[kupffer_cell_cd163_vsig4]], context [[aizarani2019_human_liver_atlas]]