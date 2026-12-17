---
id: hepatic_fibroblast_mes2_aox1_tgfb1
type: cell_identity
granularity: cell_type
title: Liver Fibroblast (AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+; complement cascade; periportal) — Mes2
aliases: [Mes2, Liver fibroblast, Hepatic fibroblast, AOX1+ hepatic fibroblast, Periportal hepatic fibroblast, Human liver fibroblast Mes2]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hepatic_stellate_cell, myofibroblast_hepatic_mes4_acta2_timp1, hepatic_bileduct_fibroblast_clic5_reln, hepatic_cv_fibroblast_mfap4_svep1, hepatic_portal_fibroblast_desmin_human, smooth_muscle_cell]
core_signature:
  rna:
    pos: [AOX1, PDE3D, PDE4D, TGFB1, TGFBR2]
    neg: [RBP1, LRAT, ACTA2, TIMP1, COL1A1, PTPRC, EPCAM, PECAM1]
---

# Liver Fibroblast (AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+) — Mes2

> The **non-activated, non-stellate** hepatic fibroblast of the human liver mesenchymal compartment: gating `AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+`, `-RBP1 -LRAT` (HSC) and `-ACTA2 -TIMP1 -COL1A1` (myofibroblast)[r1]. Represents **24% of mesenchymal nuclei** in the paired scRNA/snRNA atlas, is **periportally** localized, and **correlates with the murine liver fibroblast signature** rather than with HSC[r1].

## Contexts

### Homo sapiens · Liver (neurologically normal donor)
- **RNA** (`snRNA-seq`, 10x nuclei + GRCh38 with introns): +AOX1[r1], +PDE3D[r1], +PDE4D[r1], +TGFB1[r1], +TGFBR2[r1], -RBP1[r1], -LRAT[r1], -ACTA2[r1], -TIMP1[r1], -PTPRC/CD45[r1]
- **Cluster identity**: **Mes2** — one of seven mesenchymal clusters (Mes1–7) resolved from **1,069 mesenchymal nuclei**; the mesenchymal compartment is **2.5% of nuclei vs 1.0% of cells**, i.e. nuclei-favoured[r1]
- **Frequency**: **24% of mesenchymal nuclei** — the second-largest mesenchymal cluster after the quiescent HSC clusters Mes1/Mes5 (~70% combined)[r1]
- **Program**: **lipid processing** (`AOX1`, `PDE3D`, `PDE4D`) plus the **complement cascade** and `TGFB1`/`TGFBR2` signalling — i.e. a metabolic/paracrine fibroblast, **not** a collagen-depositing one[r1]
- **Negative gating is the discriminator**: **lacks HSC markers** (`RBP1`, `LRAT`) and **lacks myofibroblast markers** (`ACTA2`, `TIMP1`, collagens)[r1]
- **Spatial**: **periportal** (all four mesenchymal fibroblast/VSMC clusters Mes2/Mes3/Mes4/Mes6 map periportally; the zonation signatures were validated by Visium)[r1]
- **Cross-species anchor**: correlates with the **mouse liver fibroblast** signature in the FACS-sorted mouse liver correlation (healthy, acute and chronic CCl4)[r1]
- **Assay caveat**: most mesenchymal differentially expressed genes reached significance **only in snRNA-seq** — read this cluster's signature as a nuclei-derived profile[r1]

## Distinguishing

- **vs [[hepatic_stellate_cell]]** (Mes1/Mes5, ~70% of mesenchymal nuclei): HSCs are `RBP1+ LRAT+ PDE3B+ HGF+`; Mes2 is `AOX1+ PDE3D+ PDE4D+` and `RBP1- LRAT-`. In the mouse correlation, **Mes1 ↔ HSC** while **Mes2 ↔ fibroblast** — do not merge them[r1]
- **vs [[myofibroblast_hepatic_mes4_acta2_timp1]]** (Mes4): the activated fibroblast/myofibroblast carries `ACTA2+ SPARC+ TAGLN+ COL1A1+ TIMP1+` plus an inflammatory module (`IL-32`, `CSF1`, `TNFSF10`, `CCL2`, `IL6ST`); Mes2 is **negative for all of these** and is the non-activated counterpart[r1]
- **vs [[smooth_muscle_cell]]** (Mes3/Mes6): VSMC clusters carry `ACTA2+ MYL9+ TAGLN+` and contractile machinery; `ACTA2` is the clean split between Mes2 and Mes3/Mes6[r1]
- **vs [[hepatic_bileduct_fibroblast_clic5_reln]] / [[hepatic_cv_fibroblast_mfap4_svep1]]** (mouse portal vs central-vein fibroblasts): the mouse partition is `Clic5+ Reln+` (bile duct) vs `Mfap4+ Svep1+` (central vein); the human Mes2 signature is `AOX1+` and **no cross-species marker equivalence was shown** — the correlation is a signature-level match, not an orthologue claim[r1]
- **vs [[hepatic_portal_fibroblast_desmin_human]]**: that human `DESMIN+` portal fibroblast is visible by MICS protein imaging and was **missed by snRNA-seq**; Mes2 is an snRNA-seq cluster and the two are different assay regimes — no equivalence claim[r1]
- **`AOX1` is not fibroblast-exclusive**: `AOX1` is also carried by the hepatocyte-like cholangiocyte ([[cholangiocyte_cv_hepatocyte_like_cyp3a4]]) in the same atlas; require the `-EPCAM`/`-KRT19` veto plus the HSC/myofibroblast negatives[r1]

## Annotation Pitfalls

- **"Fibroblast" is not a fallback label here**: this atlas separates HSC (Mes1/5), fibroblast (Mes2/4) and VSMC (Mes3/6) as **three distinct mesenchymal lineages**. Calling any `COL1A1+` liver stromal cell a fibroblast, or any `ACTA2+` one an activated HSC, is precisely the conflation the FACS mouse correlation was run to fix[r1]
- **Significance is modality-bound**: the mesenchymal DE analysis was underpowered in scRNA-seq; a marker that fails to reach significance in the single-cell arm is **not** evidence against this cluster[r1]
- **Proportion accounting**: 24% is a share of the **1,069 mesenchymal nuclei**, not of all liver cells — and mesenchymal cells are 2.5% of nuclei / 1.0% of cells, so the absolute tissue fraction is very small[r1]
- **Periportal is a localization statement, not a subtype**: the periportal address was assigned from spatial validation (Visium) of the expression signatures; it does not license splitting the cluster by lobule position[r1]
- **TGFB1/TGFBR2 positivity is not an activation call**: `TGFB1`/`TGFBR2` mark a *signalling-competent* fibroblast; conflicting with the `ACTA2- TIMP1- COL1A1-` negative panel, it argues against reading Mes2 as a myofibroblast[r1]

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X.-Z., Thoeni, C., ... & MacParland, S. A. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **Atlas**: paired 10x Chromium 3′ **scRNA-seq** (29,432 cells) + **snRNA-seq** (43,863 nuclei) = **73,295 cells/nuclei, 4 neurologically normal donors, caudate lobe**; per-dataset scaling followed by **Harmony** (native scRNA/snRNA co-clustering fails) — see [[andrews2022_human_liver_paired_sc_sn_rna_atlas]] and [[harmony_batch_integration_paired_sc_sn]][r1]
- **Why Mes2 was only resolved in nuclei**: the mesenchymal compartment is 2.5% of nuclei vs 1.0% of cells, i.e. snRNA-seq recovers ≥50% more stroma — the same modality effect documented in [[snrna_vs_scrna_cell_recovery_modality_stratification]][r1]
- **Doublet handling in the same compartment**: the smallest mesenchymal cluster **Mes7** co-expressed `RBP1`/`HGF`/`LRAT`/`DCN` together with lymphocyte transcripts and was judged a **probable doublet and excluded** — a useful caution when a mesenchymal cluster looks hybrid[r1]
- **Priority for follow-up**: (i) a protein/surface marker for the human fibroblast compartment (this atlas is transcriptome-only); (ii) an explicit test of whether human Mes2 corresponds to the mouse `Clic5+ Reln+` (bile duct) or `Mfap4+ Svep1+` (central vein) fibroblast[r1]
- Related: [[hepatic_stellate_cell]], [[myofibroblast_hepatic_mes4_acta2_timp1]], [[smooth_muscle_cell]], [[cholangiocyte_cv_hepatocyte_like_cyp3a4]], [[fibroblast]]