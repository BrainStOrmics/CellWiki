---
id: mavec_cd34_aqp1
type: cell_identity
granularity: cell_type
title: Hepatic Macro-Vascular Endothelial Cell (MaVEC; CD34+ PECAM1high AQP1+)
aliases: [MaVEC, Macro-vascular endothelial cell, Macro-vascular EC, CD34+ hepatic endothelial cell, AQP1+ endothelial cell, Liver macrovascular endothelium]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [lssec_clec4g_lyve1, endothelial_cell, hepatic_stellate_cell]
core_signature:
  rna:
    pos: [CD34, PECAM1, AQP1, VWF]
    neg: [CLEC4G, LYVE1, FCN3]
  protein:
    pos: [CD34, CD31]
---

# Hepatic Macro-Vascular Endothelial Cell (MaVEC)

> The **second endothelial pole** of the human liver: macro-vascular (portal vein / hepatic artery / central vein) endothelium gating `CD34+ PECAM1hi AQP1+` and **`-CLEC4G -LYVE1 -FCN3`** — i.e. the explicit inverse of the sinusoidal [[lssec_clec4g_lyve1]] signature[r1].

## Contexts

### Homo sapiens · Liver (non-diseased resection margin)
- **RNA** (`mCEL-Seq2`): +CD34[r1], hi:PECAM1[r1], +AQP1[r1], +VWF[r1], -CLEC4G[r1], -LYVE1[r1], -FCN3[r1]
- **Anatomical assignment**: macro-vascular endothelium of the **portal triad** (portal vein, hepatic artery) and larger vessel walls, as opposed to the sinusoidal bed of [[lssec_clec4g_lyve1]]; the atlas micro-anatomy reference axis is portal triad → periportal → midzonal → central[r1]
- **Sorting**: the **endothelial compartment as a whole required enrichment sorting** — unbiased sorting returns almost only hepatocytes + immune cells, so no endothelial proportion in this atlas reflects tissue composition[r1]
- **Zonation**: unlike LSEC (67% of genes zonated), this population is defined as the *non-sinusoidal* pole; the porto-central zonation program ([[hepatocyte_lsec_cozonation_scavenger_module]]) is a property of the sinusoidal, not the macro-vascular, endothelium[r1]

### Homo sapiens · Liver (HCC)
- **Tumor endothelium** shifts toward a **MaVEC-like** state: up-regulate `+CD34`, `+PECAM1`, `+AQP1`, `+PLVAP`, `+COL4A2`, `+SPARC` (ECM organization) and **lose `CLEC4G`** (the LSEC marker)[r1]
- **Interpretation**: "LSEC capillarization / de-sinusoidalization" — a less-permeable, continuous endothelium with possible lymphocyte/antigen exclusion[r1]
- **Caveat**: this is an inferred, *state-shift* re-readout of the tumor endothelium; the tumor endothelium is not a separate `cell_identity` page in this batch, and the shift is a transcriptome-level analogy to MaVEC, not a demonstrated ontogeny[r1]

### Homo sapiens-derived · FRG humanized mouse liver (engraftment)
- **RNA** (`mCEL-Seq2`, 311 cells): engrafted human endothelial cells retain `+PECAM1` and `+CD34` (and CLEC4G in the sinusoidal fraction) — core identity retained[r1]
- **Caveat**: engrafted human cells up-regulate AKR1B10 and a WNT/Hedgehog + cell-cycle program shared with HCC and organoids; cross-dataset comparison is DGE-based only (no joint embedding)[r1]

## Distinguishing

- **vs [[lssec_clec4g_lyve1]]** (the primary confusion): LSEC are `+CLEC4G +LYVE1 +FCN3`, `-CD34`-low; MaVEC are `+CD34 +AQP1`, `hi:PECAM1`, `-CLEC4G -LYVE1 -FCN3`. Use the `CLEC4G/LYVE1/FCN3` ↔ `CD34/AQP1` **opposed pair**, not `PECAM1` alone (pan-endothelial)[r1]
- **vs [[endothelial_cell]]** (generic): `PECAM1/VWF` is shared by every hepatic EC; the discriminative content is the *sinusoidal veto* (`-CLEC4G`) plus `+CD34/+AQP1`[r1]
- **vs [[hepatic_stellate_cell]]**: perisinusoidal stellate cells/myofibroblasts are `-PECAM1 -CD34` and collagen-rich; endothelium is `+PECAM1`[r1]
- **`PLVAP` is not a discriminator**: PLVAP is a pan-endothelial/fenestration-associated gene in this atlas and is *gained* by tumor EC; do not use it to split MaVEC from LSEC[r1]
- **`AQP1` is not liver-unique**: AQP1 also appears in the cholangiocyte-biased organoid arm; in liver EC context it is a MaVEC pole marker only[r1]

## References

- [r1] Aizarani, N., Saviano, A., Sagar, Mailly, L., Durand, S., Herman, J. S., ... & Grün, D. (2019). A human liver cell atlas reveals heterogeneity and epithelial progenitors. Nature, 572(7768), 199-204. 10.1038/s41586-019-1373-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Assay**: plate-based mCEL-Seq2, ~150–200k reads/cell; 10,372 QC-passed cells, 9 donors, non-diseased resection margins (colorectal metastasis / cholangiocarcinoma margins, no chronic liver disease)[r1]
- **Fresh vs cryopreserved** suspensions co-cluster without pronounced differential signatures[r1]
- **Conflict to watch (logged)**: whether HCC "MaVEC-like" tumor endothelium is a *state shift of LSEC* or an *expansion of pre-existing MaVEC* is unresolved in this dataset — the two readings are both consistent with the observed `CD34+ PLVAP+ CLEC4G-` signature; see `contradictions.md`[r1]
- Related pages: [[lssec_clec4g_lyve1]], [[hepatocellular_carcinoma_cell_akr1b10_il32]], context [[aizarani2019_human_liver_atlas]]