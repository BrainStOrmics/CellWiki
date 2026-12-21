---
id: smooth_muscle_cell
type: cell_identity
granularity: cell_type
title: Smooth Muscle Cell (SMC)
aliases: [Vascular smooth muscle cell, VSMC, Visceral SMC, Myofibroblast-like SMC, Hepatic VSMC, Liver VSMC, Mes3, Mes6, Fibrogenic VSMC]
cl_id: CL:0000192
parent: null
confused_with: [pericyte, fibroblast, myofibroblast_hepatic_mes4_acta2_timp1, hepatic_fibroblast_mes2_aox1_tgfb1, hepatic_stellate_cell]
core_signature:
  rna:
    pos: [MYH11, ACTA2, TAGLN, CNN1, MYL9, TPM2]
    neg: [PECAM1, EPCAM, PTPRC]
  protein:
    pos: [ALPHA-SMA]
    neg: [CD31, CD45]
  chromatin:
    motifs: [SRF, MYOCD]
---

# Smooth Muscle Cell (SMC)

> Contractile mural and visceral muscle cell wrapping arteries/arterioles and hollow organs, defined by mature contractile apparatus (`MYH11`, `CNN1`, `ACTA2`, `TAGLN`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +MYH11[r1], +ACTA2[r1], +TAGLN[r1], +CNN1[r1], +MYL9[r1], +TPM2[r1], -PECAM1[r1], -EPCAM[r1], -PTPRC[r1]
- **Protein** (`CITE-seq/mIHC`): +ALPHA-SMA[r2], -CD31[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:SRF[r1], motif:MYOCD[r1]

### Homo sapiens · Liver (neurologically normal donor)
- **RNA** (`snRNA-seq`, 10x): +ACTA2[r4], +MYL9[r4], +TAGLN[r4], +CNN2[r4], -COL1A1[r4], -RBP1[r4], -LRAT[r4]
- **Cluster identity**: the liver mesenchymal compartment resolves **two VSMC clusters** — **Mes3** (less activated) and **Mes6** (fibrogenic, contractile) — out of 7 mesenchymal clusters (Mes1–7, 1,069 mesenchymal nuclei; stroma = 2.5% of nuclei vs 1.0% of cells)[r4]
- **Mes3 (less activated VSMC)**: `+ACTA2`, `+MYL9`, `+TAGLN`; **no collagens and no HSC genes**; enriched for **angiogenesis and proliferation** pathways[r4]
- **Mes6 (fibrogenic, contractile VSMC)**: `+CNN2`, `+MYL9`, `+TAGLN`, `+ACTA2` with **fibrogenic growth factors**; contractile phenotype[r4]
- **Spatial**: both Mes3 and Mes6 are **periportal** (Visium-validated signatures)[r4]
- **Cross-species anchor**: the FACS-sorted mouse liver correlation (healthy, acute and chronic CCl4) maps **Mes3/Mes6 → VSMC**, and explicitly **not** to activated HSC — correcting the long-standing conflation of human `ACTA2+` liver clusters with stellate cells[r4]
- **Assay caveat**: most mesenchymal DE genes reached significance **only in snRNA-seq**; read the Mes3/Mes6 signatures as nuclei-derived profiles[r4]

## Distinguishing

- vs [[pericyte]]: strong `+MYH11/+CNN1/+TAGLN` contractile program and lower `RGS5/ABCC9`[r1,r2].
- vs myofibroblastic [[fibroblast]] (myCAF): retains `+MYH11/+CNN1` and lacks high `FAP/COL1A1/PDGFRA/LUM` ECM matrix profile[r1].
- **vs [[myofibroblast_hepatic_mes4_acta2_timp1]] (hepatic myofibroblast, Mes4)**: in liver mesenchyme **`ACTA2` and `TAGLN` are shared** between VSMC (Mes3/Mes6) and the activated fibroblast (Mes4); the usable split is the **contractile module (`MYL9`, `CNN2`; `MYH11`, `CNN1`)** in VSMC versus the **matrix module (`COL1A1`, `SPARC`, `TIMP1`)** in Mes4[r1,r4].
- **vs [[hepatic_fibroblast_mes2_aox1_tgfb1]] (liver fibroblast, Mes2)**: Mes2 is `AOX1+ PDE3D+ PDE4D+` and **`ACTA2-`**, so `ACTA2` cleanly separates the VSMC clusters from this non-activated fibroblast[r4].
- **vs [[hepatic_stellate_cell]] (HSC, Mes1/Mes5)**: HSCs are `RBP1+ LRAT+ PDE3B+`; the liver VSMC clusters are `RBP1- LRAT-`. Note the HSC page's own warning that `ACTA2` is **not** a fibrotic/activation readout in non-diseased liver — the same caution applies here[r3,r4].
- **`ACTA2+` in human liver mesenchyme is three-way ambiguous**: Mes3 (VSMC), Mes4 (myofibroblast) and Mes6 (fibrogenic VSMC) are all `ACTA2+`; never annotate a liver `ACTA2+` stromal cluster without the contractile-vs-matrix secondary panel[r4].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X.-Z., Thoeni, C., ... & MacParland, S. A. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- Canonical Cell Ontology anchor: `CL:0000192`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: smooth_muscle_cell`.
- **Human liver mesenchymal taxonomy (nuclei-resolved)**[r4]: HSC **Mes1/Mes5** (`RBP1+ LRAT+ PDE3B+`, ~70%), fibroblast **Mes2** (`AOX1+`, 24%, [[hepatic_fibroblast_mes2_aox1_tgfb1]]), activated fibroblast/myofibroblast **Mes4** (`ACTA2+ TIMP1+ COL1A1+`, [[myofibroblast_hepatic_mes4_acta2_timp1]]), VSMC **Mes3**/**Mes6** (this page), plus the excluded probable doublet **Mes7**. The three-way `ACTA2+` overlap is the central annotation hazard of this compartment[r4].
- **Modality note**: the mesenchymal compartment is 2.5% of nuclei but only 1.0% of cells, so nuclei-based profiling is what resolved Mes3/Mes6 at all — see [[andrews2022_human_liver_paired_sc_sn_rna_atlas]] and [[snrna_vs_scrna_cell_recovery_modality_stratification]][r4].
- **Assay/integration**: paired 10x 3′ scRNA-seq (29,432 cells) + snRNA-seq (43,863 nuclei), 4 neurologically normal donors, caudate lobe; per-dataset scaling followed by **Harmony** because native scRNA/snRNA co-clustering fails — see [[harmony_batch_integration_paired_sc_sn]][r4]. Mesenchymal DE genes mostly reached significance **only in snRNA-seq**[r4].
- **No disease arm**: both Mes3 and Mes6 come from **neurologically normal donor** liver; a fibrotic/cirrhotic expansion (cf. the cirrhosis scar mesenchymal cell [[sames_scar_associated_mesenchymal_pdgfra]]) is not established by this dataset[r4].
