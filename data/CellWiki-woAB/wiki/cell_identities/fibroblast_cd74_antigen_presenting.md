---
id: fibroblast_cd74_antigen_presenting
type: cell_identity
granularity: cell_state
title: CD74+ Antigen-Presenting Fibroblast (c20-CD74)
aliases: [c20-CD74, c20, CD74+ fibroblast, Antigen-presenting fibroblast, apCAF-like fibroblast, TLS-associated fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [icaf_mmp1_inflammatory_myof, mycaf_lrrc15_terminal]
core_signature:
  rna:
    pos: [CD74, CXCL1, CCL2, IL6]
    neg: [EPCAM, PECAM1, PTPRC]
  protein:
    pos: [CD74]
    neg: [CD45]
  chromatin:
    motifs: [NFKB1]
---

# CD74+ Antigen-Presenting Fibroblast (c20-CD74)

> `CD74+` antigen-presenting fibroblast of the NFKB1-hi inflammatory group (with c07-IL6 and c12-MSLN)[r1]; localizes to tertiary lymphoid structures (TLS) and is **favorable** in colon cancer, but behaves as a malignant-state fibroblast in lung and pancreas[r1].

## Contexts

### Homo sapiens · Synovium (RA) / Colon (Crohn's)
- **RNA** (`10x scRNA`, 517 samples, 11 tissues, 269,899 cells): +CD74[r1], +CXCL1[r1], +CCL2[r1], +IL6[r1], -EPCAM[r1], -PECAM1[r1], -PTPRC[r1]
- **Chromatin** (`SCENIC regulon`): motif:NFKB1[r1] — places c20 in the NFKB1-hi inflammatory triad together with c07-IL6 and c12-MSLN[r1]
- **Tissue preference** (`Ro/e`): expands in **inflamed** synovium (rheumatoid arthritis) and inflamed colon (Crohn's disease)[r1]

### Homo sapiens · Lung / Pancreas (Tumor)
- **RNA** (`10x scRNA`): *inherits Synovium (RA) / Colon (Crohn's)* — in lung and pancreas, c20 is found mostly in **malignant** rather than inflamed samples[r1]
- **RNA** (`tumor-state program`): +FN1[r1], +CTHRC1[r1], +POSTN[r1], +SFRP2[r1], +COL1A1[r1], +FAP[r1], +SPP1[r1], +MMP11[r1]
- **Reprogramming axis (inflammation → tumor)**: lo:CXCL1[r1], lo:CCL2[r1], +GREM1[r1], +SFRP2[r1], +INHBA[r1], +LTBP1[r1] — i.e. loss of the leukocyte-recruiting chemokines, gain of WNT (GREM1/SFRP2) and TGFβ-receptor-ligand (INHBA/LTBP1) tone, the same switch seen in [[icaf_mmp1_inflammatory_myof]][r1]

### Homo sapiens · Colon (Cancer / TLS)
- **Spatial / Niche** (`Visium`, `mIHC`): co-localizes with **tertiary lymphoid structures** as part of [[fibroblast_cellular_module_cm4_tls_antigen_presenting]] — immune *activation*, favorable prognosis[r1]

## Distinguishing

- **vs [[icaf_mmp1_inflammatory_myof]]**: c19 is myofibroblast-signature–high (`+MMP1, +ISG15, +SOD2, hi:HIF1A`, regulons ETS2/TGIF1/HIF1A) and forms the immunosuppressive CM7; c20 is `motif:NFKB1`, TLS-associated (CM4) and prognostically favorable[r1].
- **vs [[mycaf_lrrc15_terminal]]**: c20 can express `FAP/SFRP2/MMP11/SPP1` in tumor tissue but does **not** carry the terminal myofibroblast master regulons (SOX4, GLIS2, STAT2, CREB3L1, TEAD1) and is not CM6-forming[r1].
- **vs c07-IL6 / c12-MSLN**: all three are `motif:NFKB1`-hi, but c20 is defined by `+CD74` and TLS localization, c07 by `IL6`, c12 by mesothelial identity[r1].

## Annotation Pitfalls

- **Nomenclature inconsistency in the source.** The paper is internally inconsistent between `c13-HGF` and `c20-CD74` labels across figures; always anchor c20 on `+CD74` / `motif:NFKB1` rather than on figure numbering[r1].
- **CD74 is not APC-exclusive and not c20-exclusive.** `CD74` is also high in [[icaf_mmp1_inflammatory_myof]] and in myeloid cells; use `-PTPRC/-CD45` to exclude macrophages/dendritic cells before assigning a fibroblast as "antigen-presenting", and reserve the apCAF label for HLA-II-program–positive clusters[r1].
- **State depends on tissue.** The same cluster is an inflamed-tissue state in synovium/colon but a tumor state in lung/pancreas — do not annotate it as "homeostatic" anywhere[r1].
- **Prognosis is tissue-conditional.** The favorable signal derives from TLS-rich colon cancer (CM4); it must not be extrapolated to lung/pancreas, where c20 is tumor-enriched[r1].
- **TLS localization is a co-occurrence claim**, from Visium/mIHC, not a demonstrated causal role in TLS formation[r1].

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Part of the [[cross_tissue_human_fibroblast_atlas_gao2024]] context (20 FCs across 11 tissues).
- Kept as `cell_state` rather than a lineage because the same transcriptome readout flips between inflamed and malignant tissue contexts.
- Related niche: CM4 (TLS-associated, favorable); the CM4-specific page is maintained separately.