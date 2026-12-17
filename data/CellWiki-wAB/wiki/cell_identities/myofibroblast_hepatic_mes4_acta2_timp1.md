---
id: myofibroblast_hepatic_mes4_acta2_timp1
type: cell_identity
granularity: cell_state
title: Activated Hepatic Fibroblast / Myofibroblast (ACTA2+ SPARC+ TAGLN+ COL1A1+ TIMP1+; IL-32/CSF1/TNFSF10/CCL2/IL6ST) — Mes4
aliases:
- Mes4
- Activated hepatic fibroblast
- Liver myofibroblast
- Hepatic myofibroblast
- ACTA2+ hepatic fibroblast
- TIMP1+ hepatic fibroblast
cl_id: CL:0000057
parent: hepatic_fibroblast_mes2_aox1_tgfb1
confused_with:
- hepatic_fibroblast_mes2_aox1_tgfb1
- hepatic_stellate_cell
- sames_scar_associated_mesenchymal_pdgfra
- smooth_muscle_cell
core_signature:
  rna:
    pos:
    - ACTA2
    - SPARC
    - TAGLN
    - COL1A1
    - TIMP1
    neg:
    - RBP1
    - LRAT
    - MYH11
    - CNN1
    - PTPRC
    - EPCAM
---

# Activated Hepatic Fibroblast / Myofibroblast (Mes4)

> The **matrix-depositing, inflammatory** hepatic fibroblast state of the human liver mesenchymal compartment: gating `ACTA2+ SPARC+ TAGLN+ COL1A1+ TIMP1+`, `-RBP1 -LRAT` (HSC), `-MYH11 -CNN1` (mature VSMC)[r1]. Equally captured by scRNA-seq and snRNA-seq, localized **periportally**, and **correlated with the mouse fibroblast signature (not activated HSC)**[r1].

## Contexts

### Homo sapiens · Liver (neurologically normal donor)
- **RNA** (`scRNA-seq` + `snRNA-seq`, 10x): +ACTA2[r1], +SPARC[r1], +TAGLN[r1], +COL1A1[r1], +TIMP1[r1], -RBP1[r1], -LRAT[r1], -PTPRC/CD45[r1]
- **Cluster identity**: **Mes4** — one of seven mesenchymal clusters (Mes1–7) from **1,069 mesenchymal nuclei**; the mesenchymal compartment is **2.5% of nuclei vs 1.0% of cells**[r1]
- **Recovery**: **equally captured by scRNA-seq and snRNA-seq** — the one mesenchymal cluster without a nuclei enrichment, in contrast to the stroma as a whole[r1]
- **Program (three modules)**[r1]:
  - **ECM / matrix**: collagen formation, extracellular matrix and integrin pathways (`COL1A1`, `SPARC`, `TIMP1`)[r1]
  - **Senescence module**[r1]
  - **Inflammatory module**: `IL-32`, `CSF1`, `TNFSF10`, `CCL2`, `IL6ST`[r1]
- **Spatial**: **periportal** (Visium-validated zonation signature)[r1]
- **Cross-species anchor**: in the FACS-sorted mouse liver correlation (healthy, acute and chronic CCl4) **Mes4 ↔ mouse fibroblast**, *not* activated HSC — this is the dataset's explicit correction of the common "myofibroblast = activated HSC" conflation[r1]
- **Assay caveat**: most mesenchymal DE genes reached significance **only in snRNA-seq**, despite Mes4 being captured in both modalities[r1]
- **No disease arm**: this is the **steady-state** donor liver; an expansion in fibrosis/cirrhosis is **not** demonstrated here and must be imported from a disease context[r1]

## Distinguishing

- **vs [[hepatic_fibroblast_mes2_aox1_tgfb1]]** (Mes2, 24% of mesenchymal nuclei): Mes2 is the non-activated `AOX1+ PDE3D+ PDE4D+ TGFB1+ TGFBR2+` fibroblast, **`ACTA2- TIMP1- COL1A1-`**; Mes4 is the `ACTA2+ TIMP1+ COL1A1+` activated counterpart. Same lineage, different activation state[r1]
- **vs [[hepatic_stellate_cell]]** (Mes1/Mes5, ~70% of mesenchymal nuclei): HSCs are `RBP1+ LRAT+ PDE3B+ HGF+`; Mes4 is `RBP1- LRAT-`. The mouse correlation maps **Mes1 → HSC** and **Mes4 → fibroblast**, so an `ACTA2+ TIMP1+` liver cell here is a *fibroblast-derived* myofibroblast, not an activated HSC[r1]
- **vs [[sames_scar_associated_mesenchymal_pdgfra]]** (cirrhosis SAMes; `PDGFRA+ COL1A1hi COL1A2hi COL3A1hi TIMP1+`, HSC-derived, scar-restricted): Mes4 is from **non-diseased** donor liver and is periportal rather than scar-localized; the origin claim differs (fibroblast vs HSC) and the disease context differs — do not substitute one for the other[r1]
- **vs [[smooth_muscle_cell]]** (Mes3/Mes6): `ACTA2` and `TAGLN` are **shared** with VSMC clusters; the split requires the VSMC-restricted contractile machinery (`MYH11`, `CNN1`, `MYL9`, `CNN2`) which Mes4 lacks, plus Mes4's collagen/TIMP1 output[r1]
- **`ACTA2` alone cannot make this call**: `ACTA2` is positive in Mes3, Mes4 and Mes6 in this atlas; use the `COL1A1/TIMP1/SPARC` gain vs `MYH11/CNN1/MYL9` contractile module to separate myofibroblast from VSMC[r1]
- **Do not read Mes4 as "activated HSC"**: that is the reading the cross-species FACS correlation was specifically run to test, and it returned **fibroblast**, not HSC[r1]

## Annotation Pitfalls

- **"Myofibroblast" here is a state, not a lineage**: Mes4 sits inside the fibroblast arm (Mes2 → Mes4) and is annotated as a state of the fibroblast lineage; `parent` is set to the Mes2 fibroblast page rather than to [[hepatic_stellate_cell]][r1]
- **Inflammatory module ≠ inflammatory disease**: `IL-32`, `CSF1`, `TNFSF10`, `CCL2` are expressed in **neurologically normal donor liver**; the module is a baseline state, and no cytokine-driven recruitment is demonstrated[r1]
- **Senescence module ≠ senescent cell**: the senescence program is a transcriptional enrichment; no SA-β-gal or `CDKN2A` protein validation is reported[r1]
- **Equal capture does not mean equal significance**: Mes4 is equally recovered by both modalities, yet most mesenchymal DE genes still reach significance only in nuclei — do not treat scRNA-seq negative results as evidence[r1]
- **Periportal is a localization statement, not a subtype**: `ACTA2+` periportal signal is not by itself proof of periportal activation; the Visium signature is a population-level assignment[r1]
- **Doublet warning from the same compartment**: the smallest mesenchymal cluster **Mes7** (`RBP1`/`HGF`/`LRAT`/`DCN` + lymphocyte transcripts) was judged a **probable doublet and excluded**; check for lymphocyte-transcript admixture before calling a high-`ACTA2` cluster Mes4[r1]

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X.-Z., Thoeni, C., ... & MacParland, S. A. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **Atlas**: paired 10x Chromium 3′ **scRNA-seq** (29,432 cells) + **snRNA-seq** (43,863 nuclei) = **73,295 cells/nuclei, 4 neurologically normal donors, caudate lobe**; per-dataset scaling + **Harmony** integration — see [[andrews2022_human_liver_paired_sc_sn_rna_atlas]] and [[harmony_batch_integration_paired_sc_sn]][r1]
- **Mesenchymal lineage taxonomy of this atlas**: HSC **Mes1/Mes5** (~70%, `RBP1+ LRAT+ PDE3B+`; Mes5 additionally antigen-presentation genes plus fat/water-soluble vitamin and lipid transport — a possibly subtly activated HSC state), fibroblast **Mes2** (24%, `AOX1+`), activated fibroblast **Mes4** (this page), VSMC **Mes3** (less activated) and fibrogenic contractile **Mes6**, plus the excluded doublet Mes7[r1]
- **Granularity rationale**: recorded as `cell_state` because Mes4 is the activated state of the Mes2 fibroblast lineage; the page is linked to [[hepatic_fibroblast_mes2_aox1_tgfb1]] via `parent`[r1]
- **Where the myofibroblast population goes missing**: unlike Mes2 (fibroblast) and Mes3/Mes6 (VSMC), Mes4 shows **no nuclei enrichment**, so modality-stratified recovery does not bias its frequency — see [[snrna_vs_scrna_cell_recovery_modality_stratification]][r1]
- **Open questions**: (i) does Mes4 expand in human fibrosis/cirrhosis, and does it then become the scar myofibroblast; (ii) is the senescence module functional (protein-level validation); (iii) are `IL-32`/`CSF1`/`CCL2` outputs able to recruit the inflammatory macrophage state described in the same atlas ([[hepatic_macrophage_inflammatory_vs_noninflammatory_zonal]])[r1]
- Related: [[hepatic_fibroblast_mes2_aox1_tgfb1]], [[hepatic_stellate_cell]], [[smooth_muscle_cell]], [[sames_scar_associated_mesenchymal_pdgfra]], [[fibroblast]]