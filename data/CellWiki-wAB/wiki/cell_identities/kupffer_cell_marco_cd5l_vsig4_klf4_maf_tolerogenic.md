---
id: kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic
type: cell_identity
granularity: cell_type
title: Non-Inflammatory Immunoregulatory Kupffer Cell — MARCO+ CD5L+ VSIG4+ KLF4+ MAF+ HMOX1+; Periportal (Zone 1) Enriched (MacParland cluster 10)
aliases: [MacParland cluster 10, cluster 10 macrophage, MARCO+ Kupffer cell, immunoregulatory Kupffer cell, tolerogenic Kupffer cell, non-inflammatory intrahepatic macrophage, CD68+ MARCO+ macrophage]
cl_id: CL:0000863
parent: kupffer_cell_cd163_vsig4
confused_with: [intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12, macrophage, hepatic_stellate_cell, lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]
core_signature:
  rna:
    pos: [MARCO, CD5L, VSIG4, KLF4, MAF, HMOX1, CCDC88A, LILRB5]
    lo: [S100A8, S100A9, S100A12, PLBD1]
    neg: [PECAM1, ALB]
  protein:
    pos: [MARCO, CD68, CD163]
    neg: [CD31]
---

# Non-Inflammatory Immunoregulatory Kupffer Cell (MARCO+ CD5L+ VSIG4+)

> Long-lived, sessile, liver-resident macrophage of the human sinusoid with a **tolerogenic** program: `MARCO+ CD5L+ VSIG4+ KLF4+ MAF+ HMOX1+`[r1]. `MARCO` is **unique to this subset** within the dataset's intrahepatic macrophage compartment; the mouse analogue of the same niche marker is `MRC1 (CD206)`[r1]. Functionally it is the low-responder of the two human intrahepatic macrophage populations — **less TNF-α after LPS + IFN-γ** than the inflammatory population[r1] (see [[intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12]]).

## Contexts

### Homo sapiens · Liver (NDD grafts, total liver homogenate)
- **RNA** (`10x 3' v2 scRNA`, 5 neurologically-deceased donors, 8,444 cells, 20 clusters): +MARCO[r1], +CD5L[r1], +VSIG4[r1], +KLF4[r1], +MAF[r1], +HMOX1[r1]
- **Extended marker set**: +CPVL[r1], +CD163[r1], +CCDC88A[r1], +C5AR1[r1], +LIPA[r1], +LILRB5[r1], +CTSB[r1], +MS4A7[r1], +VMO1[r1], +RAB31[r1], +SLC31A2[r1], +TTYH3[r1], +VCAM1[r1], +AIF1L[r1], +TMIGD3[r1], -PECAM1[r1], -ALB[r1]
- **Spatial (IHC, lobule zones 1–3)**: MARCO+ cell fraction quantified across **Zones 1–3**, ≥7 replicates, one-way ANOVA; **periportal (Zone 1) concentration** by immunohistochemistry[r1]. This is one of only **two** in-situ validations in the whole study (the other being CD32B for the central-venous LSEC, [[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]])[r1]
- **Functional assay (ex vivo stimulation)**: after **LPS 1 µg/ml + IFN-γ 25 ng/ml**, secretes **less TNF-α** than the PLBD1-high inflammatory macrophage of the same donors, although it carries pro-inflammatory receptors (`+C5AR1`, `+LIPA`, `+CTSB`)[r1] — i.e. receptor-equipped but functionally restrained
- **Tolerogenic machinery**: `VSIG4` = **co-inhibitory ligand** maintaining intrahepatic tolerance; `HMOX1` = anti-inflammatory haem oxygenase; transcriptional restraint via `KLF4`/`MAF`[r1]
- **Residency/sessility**: long-lived, sessile liver-resident macrophage program (`CD5L`, `VSIG4`, `MARCO`, `MAF`); the `MRC1 (CD206)` mouse analogue is the mouse-liver resident marker rather than a human one[r1]
- **Abundance caveat**: cluster sizes here are **not** in-situ frequencies (total liver homogenate, no enrichment, dissociation-sensitive lineages under-captured)[r1]

## Distinguishing

- **vs [[intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12]] (cluster 4, the direct counterpart)**: the two human intrahepatic CD68+ populations are separated by **`MARCO+/CD5L+/VSIG4+` vs `PLBD1-hi/MARCO-negative`**, and functionally by **TNF-α output after the same LPS + IFN-γ stimulus** (higher in cluster 4)[r1]. Cluster 4 additionally carries `S100A8/A9/A12`, `VCAN`, `CXCL8`, `LYZ`, `CSTA`, `CD74`, `FCN1`, `MNDA`, `TYROBP`, `IL18`, and broad `HLA-DR/DQ/DP`[r1]
- **⚠ `CD163` is a POOR residency discriminator in human liver**: `CD163` is relatively **LOWER** in this bona fide resident population than in the recently-recruited inflammatory macrophage population[r1]. Do **not** use `CD163-hi` as the Kupffer/residency gate; the residency program is carried by `CD5L`, `VSIG4`, `MARCO` and `MAF`[r1] — see the parent page [[kupffer_cell_cd163_vsig4]] and the contradiction log entry
- **vs [[macrophage]] (generic)**: `+VSIG4`, `+CD5L`, `+MARCO`, `+MAF` and the liver-resident / sinusoidal assignment; monocyte-derived inflammatory macrophages lack VSIG4/CD5L and carry `S100A8/A9/FCN1/VCAN`[r1]
- **vs [[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]] / any LSEC**: the sinusoidal endothelium shares pathway-level programs with Kupffer cells (scavenger/uptake biology), so use `+CD68/+VSIG4/+MARCO` vs `+PECAM1/+CLEC4G/+LYVE1/+FCGR2B` and a `CD45`/`CD31` protein channel — never a single shared scavenger gene[r1]
- **vs [[hepatic_stellate_cell]]**: stellate cells are `-PTPRC` with collagen/`ACTA2`; this population is haematopoietic (`+C5AR1`, `+CTSB`, `+LILRB5`)[r1]
- **Zonation is a positional statement, not a subtype claim**: the periportal bias of MARCO+ cells is an **IHC-quantified lobule-position** readout[r1]; it sits inside the **Zone-1 myeloid niche** alongside periportal LSEC and cholangiocyte chemokine output (CCL14/CCL23, CXCL1/CXCL6)[r1]

## Annotation Pitfalls

- **`MARCO` alone is not a Kupffer gate across species**: `MARCO` is human-cluster-unique here but the mouse analogue carrying the same niche position is `MRC1 (CD206)`; do not back-project `MARCO` onto mouse liver as the resident-macrophage marker, and do not back-project `MRC1` onto this human cluster as its primary gate[r1]
- **`CD163` polarity trap (the main error mode)**: because `CD163` is *lower* in the resident population than in the inflammatory one, a `CD163-hi` gate selects the **inflammatory** cluster in this dataset, not the resident one[r1]. Logged in `contradictions.md`
- **Donor state**: neurologically-deceased-donor grafts are mildly inflamed (brain death) — the "non-inflammatory" label is a **relative** statement versus cluster 4, not an absolute quiescence claim[r1]
- **Split of the CD68+ compartment is a two-population model**: 10x 3′ v2 without sorting cannot exclude intermediate states between the MARCO+ and PLBD1-high poles; the paper's functional discriminator is the TNF-α assay, not the clustering[r1]
- **IHC vs transcript polarity**: the IHC readout is protein-level `MARCO`, and periportal enrichment was quantified on sections (Zones 1–3, ≥7 replicates, one-way ANOVA); no equivalent in-situ quantification exists for the inflammatory population's lobular position[r1]
- **No doublet filtering** was applied in this dataset (deferred for binucleated hepatocytes and trafficking plasmablasts; see [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]]). Sinusoidal macrophage–endothelial proximity makes macrophage/EC doublets a residual hazard, though the `MARCO`+ IHC validation argues against a purely technical origin[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9, 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Dataset**: 5 neurologically-deceased-donor livers (caudate lobe, segment 1), in-situ HTK flush, unsorted total liver homogenate, 10x Genomics 3′ v2; 8,444 cells / 20 clusters; QC ≥1,500 UMI with a hepatocyte-tolerant ≤50% mitochondrial cutoff. Context page: [[macparland2018_human_liver_scrna_atlas]] (pending)
- **Parent**: [[kupffer_cell_cd163_vsig4]] — the CD163+ VSIG4+ Kupffer cell identity; this page is the human **immunoregulatory / tolerogenic** state resolved by MacParland 2018
- **Direct functional counterpart**: [[intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12]] — the PLBD1-high, MARCO-negative, CD163-low, TNF-α-high population
- **Validation asymmetry**: `MARCO` (this population, periportal bias) and `CD32B` (central-venous LSEC) were the only two IHC validations in the study; the spatial distribution of the resident immune populations **other than** MARCO+ macrophages (B, plasma, T, NK) and of the inflammatory macrophage cluster was **not** IHC-confirmed[r1]
- **Cross-paper context**: the two-macrophage split prefigures the LSEC–KC `DLL–NOTCH` crosstalk and the human KC `CCR1`/CCL23–CCL14 localization axis later assembled in hepatic-myeloid spatial proteogenomics atlases[r1]