---
id: lam2_apoe_lipid_associated_macrophage
type: cell_identity
granularity: cell_state
title: Lipid-Associated Macrophage LAM2 (APOE+ TREM2+ FABP5+ CCL18+; 30–40% of breast myeloid cells; PD-L1/PD-L2 protein+; co-localized with CD4/CD8 T cells)
aliases: [LAM2, LAM APOE (Wu 2021), myeloid cluster Mac APOE/c2, APOE+ lipid-associated macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [lam1_fabp5_lipid_associated_macrophage, macro_cxcl10_breast_tam_pdl1_tcell_colocalized, dc_lamp3_mregdc_breast_pdl1_pdl2, macro_pl2g7_egr2_egr3_m2_resident]
core_signature:
  rna:
    pos: [APOE, TREM2, FABP5, CCL18]
    neg: [CXCL10, SIGLEC1]
  protein:
    pos: [CD274, PDCD1LG2]
---

# Lipid-Associated Macrophage LAM2 (APOE+)

> The `APOE`-anchored member of the breast-cancer **lipid-associated macrophage (LAM)** compartment, resolved as myeloid cluster **Mac: APOE/c2**[r1]. LAM2 shares the `TREM2+ CCL18+` lipid/fatty-acid-metabolism program and **CITE-seq-confirmed PD-L1/PD-L2 protein** with LAM1, and together the two states make up **30–40% of breast myeloid cells**[r1]. LAM2 is distinguished by **positive correlation with CD4+/CD8+ T-cell co-localization** and by **PD-L1–PD-1 / PD-L2–PD-1 interaction potential**, and it occupies **invasive-region, high-stroma, adipose and lymphocyte-rich zones** of the tumor — the mirror image of LAM1's spatial exclusivity[r1].

## Contexts

### Homo sapiens · Breast (Breast cancer / treatment-naïve primary)
- **RNA** (`10x Genomics Chromium 3' and 5' v2 scRNA-seq`; 26 treatment-naïve primary breast cancers — 11 ER+, 5 HER2+, 10 TNBC — plus 3 normal breast; 130,246 cells): +APOE[r1], +TREM2[r1], +FABP5[r1], +CCL18[r1]
- **Cluster identity**: myeloid cluster `Mac: APOE/c2`; LAM2 + LAM1 together = **30–40% of the myeloid compartment**[r1]
- **Program**: `prog:lipid metabolism`, `prog:fatty-acid metabolism`, `prog:TREM2 signaling`, `prog:chemokine (CCL18)`[r1]
- **Protein** (`CITE-seq`, TotalSeq-A, 157 antibodies on 4 tumors + anchor transfer to the full cohort): **PD-L1 (CD274)+ / PD-L2 (PDCD1LG2)+**[r1]
- **Spatial** (`Visium ST`, 55 µm spots, 6 tumors + 2 independent TNBC samples, Stereoscope against subtype-matched references): localized to **invasive regions**, with high abundance in **high-stroma, adipose and lymphocyte-rich** spots[r1]
- **T-cell coupling**: **positive correlation with CD4+ and CD8+ T-cell co-localization**, and with **PD-L1–PD-1 and PD-L2–PD-1 receptor–ligand interaction potential** (ligand–receptor scoring on the deconvolved spot compositions)[r1]
- **vs LAM1 spatial relationship**: LAM1 and LAM2 are **mutually exclusive in space** (modest **negative** correlation)[r1]
- **Composition classes**: the immune-rich composition class (ecotype E4) is enriched for exhausted CD8 `LAG3/c8`, Th1 `IL7R/c1` and central-memory `CCR7/c0` CD4 T cells — the T-cell states whose niches LAM2 co-occupies (see [[metabric_ecotype_cellular_composition_classes_e1_e9]])[r1]

### Homo sapiens · Breast (normal)
- **RNA** (`scRNA-seq`, 3 normal breast tissues): the `APOE-high TREM2+ CCL18+` program is a tumor-associated state; resident breast macrophages show remodeling-like programs, so `APOE` alone (a broadly expressed lipid-transport gene) must not be used as the LAM2 gate[r1]

## Distinguishing

- **vs [[lam1_fabp5_lipid_associated_macrophage]]**: same `TREM2/APOE/FABP5/CCL18` core; separated by the dominant anchor (`APOE` here, `FABP5` there). The **decisive** differences are spatial (mutually exclusive) and immunological: LAM2, not LAM1, correlates with **CD4/CD8 co-localization** and **PD-L1/PD-L2–PD-1 interaction potential**; LAM1 alone carries the METABRIC worse-survival association[r1].
- **vs [[macro_cxcl10_breast_tam_pdl1_tcell_colocalized]]**: the CXCL10+ TAM is the IFN/chemokine pole with `CD274/PDCD1LG2`-high **RNA** and CD8 T-cell correlation; LAM2 is the `TREM2/APOE/CCL18` lipid-metabolism pole with **protein-level** PD-L1/PD-L2 and CD4 **and** CD8 correlation. Both touch the PD-1 axis — do not merge them[r1].
- **vs [[dc_lamp3_mregdc_breast_pdl1_pdl2]]**: `LAMP3+` mregDC is also `CD274/PDCD1LG2`-high and T-cell-interacting; myeloid lineage must be resolved on `CD68/C1QA` versus `LAMP3/CCR7`, not on checkpoint ligand expression[r1].
- **vs "M2-like" `SIGLEC1+` macrophages (c5)**: `SIGLEC1` marks the M2-like breast cluster; LAM2 is defined by a `TREM2`-anchored lipid program instead, and the M1/M2 proxy axis does not cleanly map onto LAM states (see [[m1_m2_coexpression_caveat]])[r1].
- **vs monocytes**: `CD14+` monocytes (`S100A9/c8`, `IL1B/c12`, `FCGR3A/c7`) are `CCL18-lo TREM2-lo`[r1].

## Annotation Pitfalls

- **`APOE` is not specific**: `APOE` is widely expressed in macrophages and in other stromal compartments; it cannot be a standalone LAM2 gate. Use the composite `TREM2 + APOE-high + CCL18` plus the `FABP5`-high exclusion of LAM1[r1].
- **"Interaction potential" is a scoring inference**: PD-L1–PD-1 / PD-L2–PD-1 enrichment comes from **ligand–receptor scoring on deconvolved Visium spot compositions** — it is not evidence of physical engagement, nor of T-cell dysfunction causality[r1].
- **Spot-level co-localization**: 55 µm spots preclude cell–cell adjacency claims; "co-localized with CD4/CD8 T cells" is a spot-proportion correlation[r1].
- **LAM1/LAM2 pooling is invalid**: the two are negatively correlated in space; a summed "LAM score" erases the only spatial discriminator[r1].
- **CITE-seq coverage**: protein-level PD-L1/PD-L2 derives from **4 of 26** tumors with anchor transfer; per-state protein claims are compartment-level[r1].
- **Adipose under-sampling**: the dissociation protocol under-recovers **adipocytes** (and mast cells; granulocytes were not recovered), which directly limits interpretation of an "adipose-zone" LAM2 signal[r1].
- **No LAM1-type survival signal reported for LAM2**: do not transfer the LAM1 METABRIC survival association onto LAM2[r1].

## References

- [r1] Wu, S. Z., Al-Eryani, G., Roden, D. L., Junankar, S., Harvey, K., Andersson, A., ... & Swarbrick, A. (2021). A single-cell and spatially resolved atlas of human breast cancers. Nature Genetics, 53(9), 1334-1347. 10.1038/s41588-021-00911-1 | year: 2021 | if: 31.7 | weight: 29.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Evidence stack**: 10x scRNA-seq (26 tumors) + CITE-seq protein (PD-L1/PD-L2) + Visium spatial deconvolution + ligand–receptor scoring[r1].
- Cohort context: [[wu2021_human_breast_cancer_sc_spatial_atlas]]. Sibling state: [[lam1_fabp5_lipid_associated_macrophage]]. Composition classes: [[metabric_ecotype_cellular_composition_classes_e1_e9]].
- **Design note**: LAM1/LAM2 are the first-reported breast-cancer LAM states and are the largest single non-monocyte macrophage contribution (30–40% of myeloid cells) in this atlas[r1].