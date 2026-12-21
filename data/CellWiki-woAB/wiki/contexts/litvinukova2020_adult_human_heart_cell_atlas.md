---
id: litvinukova2020_adult_human_heart_cell_atlas
type: context
title: Adult Human Heart Cell Atlas (Litviňuková 2020) — 14 Hearts, 6 Regions, 487,106 Cells/Nuclei
species: Homo sapiens
tissue: Heart
uberon_id: UBERON:0000948
aliases: [Human Heart Cell Atlas, Litviňuková 2020 heart atlas, Teichmann heart atlas, 487,106 cardiac cells, 6-region cardiac atlas]
conditions: [normal, donor heart, non-failing]
---

# Adult Human Heart Cell Atlas (Litviňuková 2020) — 14 Hearts, 6 Regions, 487,106 Cells/Nuclei

> Reference atlas of the **adult human heart**: 14 donor hearts, **6 anatomical regions** (left atrium, right atrium, LV free wall, RV free wall, LV apex, interventricular septum), **487,106 cells and nuclei** at 10x Chromium 3′ resolution — 363,213 whole-tissue nuclei + 45,870 whole-tissue cells + 78,023 CD45⁺-enriched cells — resolving **11 major cell types** and **5 atrial + 5 ventricular cardiomyocyte states**, 10 endothelial, 4 pericyte, 2 SMC, 7 fibroblast, 4 adipocyte, and 21 immune states[r1].

## Spatial Compartments

- **Atrial myocardium (LA / RA)**: [[atrial_cardiomyocyte]] (aCM1–aCM5), `ALDH1A2+` retinoic-acid program, `ROR2+`; right/left asymmetry peaks in [[atrial_cardiomyocyte_acm2_hamp_ra_asymmetric]] (HAMP >50% RA vs 3% LA CM)[r1]
- **Ventricular myocardium (LV / RV free wall, apex, septum)**: [[ventricular_cardiomyocyte]] (vCM1–vCM5), `MYH7+ MYL2+ IRX3/5/6+ HEY2+`; LV-dominant [[ventricular_cardiomyocyte_vcm1_lv_enriched]] vs RV-dominant [[ventricular_cardiomyocyte_vcm2_rv_prelid2_myh6]] [r1]
- **Capillary bed (the dominant vascular compartment)**: [[endothelial_capillary_rgcc_ca4_cardiac]] (57.4% of all cardiac EC) and the immune-interacting [[endothelial_immune_cx3cl1_ccl2_cardiac]] [r1]
- **Arterial wall / venous wall (mural pairing)**: arterial `EC5_art` (SEMA3G/EFNB2/DLL4) ↔ `SMC2_art` (CNN1/ACTA2/TAGLN-hi); venous `EC6_ven` (NR2F2/ACKR1) ↔ `SMC1_basic` (LGR6/RGS5) — see [[cardiac_arteriovenous_notch_jag_interaction_axis]] [r1]
- **Perivascular / pericyte niche**: `PC1_vent`, `PC2_atrial` (ABCC9/KCNJ8), plus the RNA-velocity-based `PC3_str` transition state (authors flag it as controversial)[r1]
- **Epicardium / mesothelium**: mesothelial cells (`MSLN`, `WT1`, `BNC1^hi`, `CDH5−`) colocalize to epicardium by smFISH in left atrium[r1]
- **Interstitial / ECM niche**: 7 fibroblast populations, incl. the TGFβ-responsive ventricular `FB4` (`POSTN`, `TNC`, `FN1`, `COL4A1`, `FAP+`) targeted by the macrophage axis in [[cardiac_macrophage_cd74_mif_fibroblast_axis]] [r1]
- **Conduction-system / neuronal compartment** (3,961 cells, `NRXN1`, `NRXN3`, `KCNMB4`): 6 state groups, incl. Schwann-like `NC6` (`MBP`, `PRX`, `MPZ`)[r1]
- **Adipose tissue (epicardial fat)**: 4 adipocyte subclusters (`GPAM`, `FASN`, `ADIPOQ`, `LEP^lo`)[r1]

## Cell Roster

### normal — 11 major cell types (whole atlas)[r1]
- **Cardiomyocyte lineage**: [[cardiomyocyte]] → [[atrial_cardiomyocyte]] (aCM1–aCM5), [[ventricular_cardiomyocyte]] (vCM1–vCM5)
- **Endothelial**: [[endothelial_cell]] (10 states; anchored by [[endothelial_capillary_rgcc_ca4_cardiac]] and [[endothelial_immune_cx3cl1_ccl2_cardiac]])
- **Mural**: [[pericyte]] (`ABCC9+ KCNJ8+`; PC1_vent / PC2_atrial / PC3_str / PC4_CM-like), [[smooth_muscle_cell]] (`MYH11+`; SMC1_basic / SMC2_art)
- **Stromal**: [[fibroblast]] (`DCN+ GSN+ PDGFRA+`; FB1–FB5 + aFB/vFB subclustering)
- **Immune (21 states = 13 myeloid + 8 lymphoid)**: `LYVE1+` resident-like macrophages (MP1–3, all `TIMD4−`), monocyte-derived `MP_mod`, antigen-presenting `MP_AgP` (`TREM2+`), `DOCK4+` MP1/2, monocytes, DCs, CD4 T_em / T_cytotoxic, CD8 T_em / T_cytotoxic, NK, NKT, B, plasma
- **Other**: adipocytes (ADIP1–4), mesothelial cells, neuronal/conduction cells (NC1–NC6)

### normal — regional composition (nuclei-based, % of all nuclei)[r1]
- **Atria**: 30.1% CM · 24.3% fibroblast · 17.1% mural (pericyte + SMC) · 12.2% EC · 10.4% immune
- **Ventricles**: 49.2% vCM · 21.2% mural · 15.5% fibroblast · 7.8% EC · 5.3% immune
- **Covariation**: ventricular CM and fibroblast fractions are **negatively correlated**; pericyte and SMC fractions correlate **positively**. Females have a higher ventricular CM fraction (56 ± 9% vs 47 ± 11% male, P = 0.03) and a stronger CM–FB trade-off (r = −0.8 vs −0.4) → [[cardiac_vcm_fb_abundance_anticorrelation_sex_difference]]

### normal — library-level recovery (the design constraint behind every frequency on this page)[r1]
| Library | N | What it is for |
|---|---|---|
| Whole-tissue nuclei (snRNA-seq) | 363,213 | Unbiased survey; the **only** route to cardiomyocytes |
| Whole-tissue cells (scRNA-seq) | 45,870 | Endothelial / immune enrichment; **no CMs** |
| CD45⁺-enriched cells | 78,023 | Deep immune compartment (21 states) |
- Read this table before quoting any proportion from this atlas — modality-stratified recovery bias is the central design constraint, documented on [[cd45_enrichment_cardiac_scrnaseq_workflow]] [r1]

### normal — cross-tissue specificity (heart vs skeletal muscle vs kidney)[r1]
- **Conserved**: lymphoid profiles are the most concordant across heart, skeletal muscle and kidney
- **Not conserved**: myeloid profiles. Cardiac-restricted (absent from both comparators): monocyte-derived MP, `LYVE1+` MP1, `DOCK4+` MP1–2, `MP_AgP`; `LYVE1+` MP2–3 additionally diverge from both comparators
- **Classifier**: logistic-regression cross-tissue classification accuracy **68.6%**, with cardiomyocytes the most divergent compartment

## Annotation Pitfalls

- **Never quote an abundance without naming the library.** Cardiomyocytes are structurally excluded from droplet scRNA-seq (cell diameter ≥ 40 µm), while endothelial cells and leukocytes are under-recovered in nuclear libraries[r1]. Every proportion on this page is nuclei-based unless stated.
- **Percentages are per-region nuclei, not per-heart cells.** The 14 hearts contribute unevenly to the 6 regions; a state's % of its chamber is the readable quantity (e.g. vCM1 63.9% LV vs 36.7% RV)[r1].
- **Resident-macrophage marker transfer fails.** All `LYVE1+` macrophages here are **`TIMD4−`** — an explicit divergence from the murine resident-macrophage signature the authors cite, so mouse `Timd4`-anchored gating must not be transferred to human heart[r1]. (Parallel to the liver `TIMD4` axis — [[kupffer_cell_monocyte_derived_timd4_neg]].)
- **Mixed-signature clusters are expected, not lineages.** `NC3` (overlapping EC signature), `EC9_FB-like`, `EC10_CM-like`, `PC4_CM-like`, `NC2` (FB genes) and `NC4` (CM genes) carry hybrid transcripts; the authors flag these explicitly, and they must be handled as doublet/contamination candidates rather than as cell types[r1].
- **Unverified spatial claims.** The venous `DLL1`–`NOTCH3` pairing and the `EC6_ven` ↔ `SMC2_art` pairing have **no in vivo** spatial confirmation (Visium confirmed only `JAG1`/`NOTCH2` co-occurrence on the arterial side)[r1] → [[cardiac_arteriovenous_notch_jag_interaction_axis]]
- **`PC3_str` pericyte→EC transition is controversial.** RNA velocity supports it; the authors themselves flag the interpretation as contested, so it must not be treated as an established transition[r1].
- **Surgical sampling bias.** Valves, papillary muscle and the full conduction system are incompletely sampled; the 3,961 neuronal/conduction cells and the rare (~1%) vCM5 conduction-like state are therefore transcriptional resemblance, not an anatomical map[r1].
- **Narrow donor demographics.** Donor age/sex/ancestry ranges are narrow (donor hearts, non-failing) — frequencies here are a **healthy** baseline and carry no disease contrast[r1].
- **`ACE2` is a low-abundance transcript** in 3′ droplet data and requires cluster-level plus smFISH confirmation; its cell-type ranking (pericytes > fibroblasts > cardiomyocytes) is the atlas's SARS-CoV-2 result and is treated separately → [[cardiac_sars_cov2_ace2_pericyte_fibroblast_tmprss2_independent_route]]

## References

- [r1] Litviňuková, M., Talavera-López, C., Maatz, H., Reichart, D., Worth, C. L., Lindberg, E. L., ... & Teichmann, S. A. (2020). Cells of the adult human heart. Nature, 588(7838), 466-472. 10.1038/s41586-020-2797-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **Platform**: 10x Chromium 3′ ([[cd45_enrichment_cardiac_scrnaseq_workflow]]); integration/dimension reduction via a deep generative variational autoencoder; CellPhoneDB for ligand–receptor; RNA velocity (velocyto/scVelo); Visium for spatial co-occurrence; MAGMA for GWAS cell-type enrichment[r1]
- **Validation stack**: multiplex smFISH (FFPE RNAscope v2, FF RNAscope v1) for 40+ markers across three donors; `PRELID2`, `CNN1`, `FHL1`, `FAP`, `PTX3`, `LINC001133`, `PPP2R2B`, `BNC1`-epicardium localization all confirmed this way[r1]
- **Disease-relevance outputs**: (i) SARS-CoV-2 entry route in the myocardium ([[cardiac_sars_cov2_ace2_pericyte_fibroblast_tmprss2_independent_route]]); (ii) MAGMA GWAS enrichment — atrial fibrillation → vCM3 (`CAV1`, `CAV2`, `PRRX1`); PR interval → vCM3 + aCM5 (`SCN5A`, `CAV1`, `ARHGAP24`, `MEIS1`, `TBX5`, `TTN`); QRS duration → NC2 (`PRKCA`, `CEP85L`, `SLC35F1`, `SIPA1L1`, `KLF12`, `FADS2`); CAD & hypertension → broad SMC/FB/EC[r1]
- **Comparator datasets**: skeletal muscle and kidney snRNA-seq used both for the cross-tissue classifier and for myeloid specificity[r1]
- **Sibling context**: the modality-stratification principle here is the cardiac instance of the same cell-vs-nucleus recovery axis cataloged for liver tissue.
- **Not yet populated on this context**: valves, papillary muscle, epicardial adipose as a separate niche, and fetal heart.