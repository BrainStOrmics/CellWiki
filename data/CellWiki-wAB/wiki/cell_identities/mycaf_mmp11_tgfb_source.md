---
id: mycaf_mmp11_tgfb_source
type: cell_identity
granularity: cell_state
title: MMP11+ Myofibroblastic CAF (TGFβ1-High, CD138+ FAP^hi)
aliases: [F01_myCAF-MMP11, F01, myCAF-MMP11, MMP11+ myCAF, CD138+ FAP-high CAF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast, tcell_caf_mme, progenitor_caf_dpt, fibroblast_nrp2_endoneurial]
core_signature:
  rna:
    pos: [MMP11, COL1A1, COL1A2, FAP, TGFB1]
    neg: [DPT, CFD, PI16, EPCAM]
  protein:
    pos: [CD138, FAP]
    neg: [CD45, CD31]
---

# MMP11+ Myofibroblastic CAF (TGFβ1-High, CD138+ FAP^hi)

> Matrix-remodelling myofibroblastic CAF of the pancreatic tumor stroma (`MMP11+`, MMP/collagen/adhesion-migration program); a **major perineural TGFβ1 source** and a hallmark of the **invaded**-nerve niche.

## Contexts

### Homo sapiens · Pancreas (PDAC / invaded nerve)
- **RNA** (`10x 3' scRNA-seq`): +MMP11[r1], +COL1A1[r1], +COL1A2[r1], +FAP[r1], +TGFB1[r1] — enriched (GO) for matrix metalloproteinase activity, collagen/fibrillar ECM organization, focal adhesion and cell migration[r1]
- **Ligand readout**: **major `TGFB1` source by proportion** — ~25% of cells `TGFB1`+ by cluster proportion, and 40% of cells expressing at avg ~0.6, alongside [[macro_nlrp3_il1b]] (~60% of cells, avg 1.0); smaller contributions from `F03_tCAF-MME` and [[macro_apoc1]]; malignant ductal cells are near-zero[r1] — see [[tgfb1_nerve_invasion_axis]]
- **Protein in situ** (`mIHC`): **CD138+ FAP^high**[r1]
- **Niche** (`MISTy` / juxta-neural windows): enriched around **invaded** nerves, where the `N05_CAF-enriched` niche rises toward the nerve; co-enriched with `F03_tCAF-MME`, `F08_pro-mCAF-IGFBP5`, [[macro_nlrp3_il1b]], [[macro_apoc1]], `M11_Neutrophil-CXCL8`, [[spp1_macrophage]], `M12_Myeloid-proliferating-MKI67`[r1]
- **Cell–cell communication** (`CellChat`): strong **TGFβ signalling toward [[schwann_tgfbi_transforming]]** (`S02_Schwann-TGFBI`)[r1]

### Homo sapiens · Pancreas (PDAC / high-NI TME)
- **RNA** (`10x 3' scRNA-seq`): *inherits Pancreas (PDAC / invaded nerve)* — the CAF arm of the **high-NI** TME association (`Ro/e`), together with `F03_tCAF-MME`, `F04_hspCAF-HSPA1A`, `F06_Fibro-MALAT1`[r1]

## Distinguishing

- **vs [[fibroblast]] (generic)**: retains `+COL1A1/+COL1A2/+DCN/+PDGFRA` lineage markers and `-EPCAM/-PECAM1/-PTPRC`, but is distinguished by `+MMP11` with a myofibroblastic `FAP^hi`/collagen-remodelling program and CD138 positivity by mIHC[r1,r3].
- **vs `F03_tCAF-MME` ([[tcell_caf_mme]])**: the telocyte/angiogenic CAF is `+MME(CD10)/+VEGFA` and hypoxia/angiogenesis-loaded, and contributes less `TGFB1`; the MMP11+ myCAF is the higher-TGFβ1 stromal source with MMP/collagen genes[r1].
- **vs `F02_Progenitor-CAF-DPT` ([[progenitor_caf_dpt]])**: the progenitor CAF (`+DPT/+CFD/+PI16`) **dominates low-NI** tumors and non-invaded perineural zones, i.e. the opposite end of the NI axis; MMP11+ myCAF is `-DPT/-CFD/-PI16` and invaded-nerve-enriched[r1].
- **vs [[fibroblast_nrp2_endoneurial]]**: the endoneurial fibroblast is `+NRP2/+NGFR/+APOD/+LUM/+CD34` with the highest `NGFR/AUTS2/RGMA/LAMA2` among fibroblast clusters and secretes `CXCL12` to recruit CXCR4+ B cells; it is a **non-invaded**-nerve partner, not a myCAF[r1].

## Annotation Pitfalls

- **Two `TGFB1` metrics are quoted**: "~25% (proportion)" and "40% of cells, avg 0.6" come from different tabulations in the study; report both rather than averaging, and note that neither is an absolute protein output[r1].
- **`TGFB1` is not a specific marker**: `TGFB1` is broadly expressed; the perineural TGFβ1 axis is assigned by comparing source proportions across clusters (M07 > F01 > F03/M09 >> ductal)[r1].
- **CD138 (SDC1) is not CAF-exclusive**: syndecan-1 marks plasma cells and some epithelium; the `CD138+ FAP^high` gate must be paired with `-CD45/-EPCAM` in mIHC[r1].
- **`F08_pro-mCAF-IGFBP5` is a separate invaded-nerve CAF state** — do not merge it with `F01_myCAF-MMP11` on the basis of shared invaded-nerve enrichment[r1].
- **Deconvolution limits**: `N05_CAF-enriched` and nerve-spot CAF fractions come from RCTD on Visium spots (multi-cell, median 8,705 UMIs / 4,220 genes) and cannot resolve neighbouring CAF states within one spot — see [[rctd_deconvolution]][r1].

## References

- [r1] Chen, M., et al. (2025). Integrated single-cell and spatial transcriptomics uncover distinct cellular subtypes involved in neural invasion in pancreatic cancer. Cancer Cell. 10.1016/j.ccell.2025.06.020 | year: 2025 | if: 48.8 | weight: 48.3
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`[r2]. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Synthesis position**: with [[macro_nlrp3_il1b]] it forms the **TGFβ1 supply arm** that drives conversion of myelinating [[schwann_abca8_myelinating]] into [[schwann_tgfbi_transforming]] (TGFBI/FN1 induction + ABCA8 repression, blockable by TGFβRI inhibitor SB505124 in sNF96.2) and the expansion of [[schwann_serpina3_repair_like]]; high `S02_Schwann-TGFBI` signature predicts worse OS in TCGA-PDAC (N=136)[r1].
- Experimental evidence is from **sNF96.2 Schwann-line coculture / conditioned-medium** systems, not from CAF-specific perturbation — the causal CAF→Schwann step rests on CellChat plus neighbourhood statistics[r1].
- Cohort-level context: [[pdac_neural_invasion_cohort]].