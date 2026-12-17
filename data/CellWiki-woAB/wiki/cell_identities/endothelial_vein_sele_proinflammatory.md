---
id: endothelial_vein_sele_proinflammatory
type: cell_identity
granularity: cell_state
title: SELE+ Proinflammatory Venous EC (E06-veins-SELE)
aliases: [E06-veins-SELE, E06_veins_SELE, vein-SELE, SELE+ vein EC, proinflammatory venous EC, ICAM1+ tumor vein EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_ackr1_hev_like, endothelial_vein_igfbp5_ephb4, endothelial_vein_fabp4_mhc2, endothelial_tip_cxcr4_angiogenic]
core_signature:
  rna:
    pos: [SELE, ICAM1, VCAM1, CCL2, HLA-DRA, HLA-DRB1, PECAM1, CDH5]
    neg: [CXCR4, ACKR3, PROX1, LYVE1, CHST4, PTPRC]
  protein:
    pos: [CD31, CD144]
    neg: [CD45]
---

# SELE+ Proinflammatory Venous EC (E06-veins-SELE)

> The **proinflammatory, T-cell-adjacent pole** of the pan-cancer tumor endothelial cell (TEC) taxonomy: a venous EC state `+SELE/+ICAM1/+VCAM1/+CCL2` with **high MHC-II** and the **highest leukocyte–endothelial adhesion AUCell score of all EC subsets (0.43)**. It is **NT-enriched**, correlates most strongly with T-cell abundance, predicts **favorable overall survival**, and is the TEC subset associated with **ICB benefit**[r1].

## Contexts

### Homo sapiens · Pan-cancer solid tumors (pan-cancer TEC atlas)
- **RNA** (`scRNA-seq`, 10x, unsorted public compendium; 149,854 ECs / 723 T-NT samples / 19 cancers / 575 patients): +SELE[r1], +ICAM1[r1], +VCAM1[r1], +CCL2[r1], +PECAM1[r1], +CDH5[r1], -CXCR4[r1], -ACKR3[r1], -PTPRC(CD45)[r1], -EPCAM[r1], -PROX1[r1], -LYVE1[r1]
- **Protein** (`MERFISH` mRNA readout of `ICAM1` + pan-endothelial gating): +CD31[r1], +CD144[r1], -CD45[r1]
- **MHC-II program**: MHC-II genes high — `HLA-DMA, HLA-DMB, HLA-DOA, HLA-DPA1, HLA-DPB1, HLA-DQA1, HLA-DRA, HLA-DRB1, HLA-DRB5`[r1]
- **Cluster identity**: `E06-veins-SELE` — one of the tumor-enriched / NT-enriched venous subsets (`E06-SELE`, `E07-CLU`, `E08-FABP4`, `E09-COL4A1`, `E10-IGFBP5`) of the pan-cancer taxonomy[r1]
- **Functional axis (`AUCell` leukocyte–endothelial adhesion)**: **0.43**, the maximum across all EC subsets — the adhesion pole, mirroring the angiogenesis pole of [[endothelial_tip_cxcr4_angiogenic]][r1]
- **T/NT composition (`residual`)**: **−23**, i.e. strongly **normal-tissue–enriched** and depleted NT→T; unlike the veins E09/E10 it does not expand in tumor[r1]
- **Stage dynamics**: frequency **declines early→late stage**, on top of the NT→T loss — a further decline with progression[r1]
- **T-cell coupling (`TCGA` bulk deconvolution)**: the **strongest correlation with T-cell / CD8 T-cell signatures of any EC subset (R ≈ 0.45–0.62)** — cross-modal, independent-cohort confirmation of the T-cell-adjacent identity[r1]
- **Orthogonal validation**: deep-learning–based BEC/EC composition deconvolution in TCGA independently recovers the favorable-prognosis association of E06-high tumors[r1]

### Homo sapiens · Perivascular T-cell niche (MERFISH spatial validation: colon, liver, melanoma, uterus)
- **Spatial** (`MERFISH`, 1000×1000 µm ROIs): `ICAM1`⁺ veins **co-localize with T cells** — **Wilcoxon p < 2.2 × 10⁻¹⁶**; the paired residual test supports this niche (p = 0.012)[r1]
- **Territorial orthogonality**: the T-cell-adjacent venous niche is distinct from the malignant-adjacent tip niche (p = 0.019); **vessels of different states occupy orthogonal territories**[r1]

### Homo sapiens · Pan-cancer bulk cohorts (TCGA survival / trial-response correlation)
- **Survival** (`Cox`, age/gender/stage-adjusted, BH-corrected): high E06 abundance → **favorable overall survival**; a higher **E06:E02 ratio** gives pooled **HR 0.75 (95% CI 0.59–0.96)**; better KM curves at p = 0.017, 0.0017, 0.00013 in the reported cancers[r1]
- **Cancer-type heterogeneity (caveat)**: favorable in **READ / THCA / KIRP / MESO**, but **unfavorable in LUSC / KIRC / ESCA / HNSC** — the pan-cancer favorable direction is not universal[r1]
- **ICB response** (Pearson correlation of subset abundance with ORR): **positive, R = 0.72, p = 0.0051**[r1]
- **AAT response**: **negative, R = −0.63, p = 0.037** — proinflammatory ECs are inferred to be collaterally inhibited by anti-angiogenic therapy, so E06-rich tumors may fare worse under AAT[r1]
- **scRNA-seq ICB cohorts**: higher E06 frequency in responders, but under-powered — NR 0.9 vs R 1.0 (p = 0.099) and NR 1.15 vs R 1.45 (p = 0.12)[r1]
- **Bulk RNA-seq AAT cohorts**: AAT **non-responders** carry the higher E06 signature — 0.62 vs 1.1 (p = 0.052) and 0.56 vs 0.88 (p = 0.016)[r1]
- **Ratio readout**: the E02:E06 balance is the proposed treatment-selection biomarker — see [[e02_e06_ratio_therapeutic_selection_axis]][r1]

## Distinguishing

- **vs [[endothelial_ackr1_hev_like]]**: the LARC `Endo-ACKR1` subset also carries `SELE/SELP`, but is `+ACKR1/+IL33/+MADCAM1`, `-CHST4`, expands **only post-TNT**, and is defined in a treatment-arm setting. E06 is a pan-cancer **tumor vein state**, not an HEV: no lymph-node samples were profiled in this atlas, so **HEV clusters were not resolved** and an HEV annotation cannot be made from this study[r1].
- **vs [[endothelial_vein_fabp4_mhc2]]**: both are MHC-II-high NT-enriched veins, but E08 is `+FABP4` and BRCA-rich, whereas the adhesion module (`SELE/ICAM1/VCAM1/CCL2`) and the top adhesion score are E06's[r1].
- **vs [[endothelial_vein_igfbp5_ephb4]]**: E10 is `+EPHB4/+IGFBP5`, collagen-high, and **tumor-enriched** — the opposite NT/T polarity to E06[r1].
- **vs [[endothelial_tip_cxcr4_angiogenic]]**: the direct opposite pole — angiogenesis-high / adhesion-low, malignant-adjacent, tumor-enriched, **adverse** OS, AAT-benefiting; E06 is adhesion-high / angiogenesis-low, T-cell-adjacent, NT-enriched, **favorable** OS, ICB-benefiting[r1].
- **vs [[endothelial_cxcl12_perivascular]]**: `Endo-CXCL12` lacks the `ACKR1/SELP/SELE/MADCAM1` adhesion module and does **not** correlate with the IFNγ⁺ CD8⁺ Tem effector axis — E06 is the adhesion-competent vein pole[r1].
- **vs the other SELE-expressing venules in normal tissue**: the E06 program (adhesion + MHC-II) is a tumor/microenvironment *state*, not a fixed anatomical venue; its NT enrichment means the state also exists in normal tissue, at higher proportion[r1].

## Annotation Pitfalls

- **"Proinflammatory vein" is a program label, not an HEV call**: with no lymph-node samples in the compendium, `CHST4`/`CCL21`/follicular address cannot be assessed — do not promote E06 to an HEV or TLS-associated venue annotation[r1].
- **MHC-II on ECs is not an antigen-presentation proof**: the MHC-II gene module is high here (and high also in `E07`/`E08` veins), but no functional T-cell-priming assay was performed in this study[r1].
- **`SELE` (E-selectin) is an activation-induced, low-abundance transcript**: it drops out readily in 10x scRNA-seq and is not an endothelial lineage marker; gate on the collective `+SELE/+ICAM1/+VCAM1/+CCL2` module on a `+PECAM1/+CDH5` backbone with `-PTPRC`[r1].
- **`CCL2` is shared with macrophages, fibroblasts and malignant cells** — the EC call needs `+PECAM1` and `-PTPRC/-COL1A1`[r1].
- **Correlation with T cells is not recruitment proof**: TCGA correlation (R 0.45–0.62) plus MERFISH co-localization are associative; the only interventional-style evidence in the dossier is the scRNA/bulk response comparisons, which are under-powered (p = 0.099 / 0.12)[r1].
- **Prognostic direction is cancer-dependent**: favorable in READ/THCA/KIRP/MESO but unfavorable in LUSC/KIRC/ESCA/HNSC — a pan-cancer HR must not be applied to a single histology without re-checking[r1].
- **AAT collateral-inhibition is inference**: the negative AAT-ORR correlation (R = −0.63) supports "E06-rich tumors may do worse under AAT", but no mechanism was tested[r1].
- **Compartment-level collapse destroys the signal**: vein-level signatures showed **no** significant clinical association — subset resolution is required[r1].
- **E06 is not the whole T-cell story**: it is proposed as a **crossroad between AAT and ICB** and a candidate target to overcome vasculature-associated T-cell exclusion, but that is a hypothesis from compositional data[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); proinflammatory pole of the pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Clinical role**: favorable-prognosis pole; the denominator of the proposed E02:E06 AAT-vs-ICB selection axis ([[e02_e06_ratio_therapeutic_selection_axis]]).
- **Spatial pole**: T-cell-adjacent perivascular niche (`ICAM1`⁺ veins) — the mirror image of the malignant-adjacent tip niche.
- **Cross-atlas relations**: shares the `SELE/SELP` adhesion token with [[endothelial_ackr1_hev_like]] (treatment-induced LARC post-capillary venule) and the T-cell-coupling theme with that page's IFNG⁺CD8⁺ Tem axis, but the two are distinct states in distinct contexts.
- **Open question**: whether E06 can be therapeutically induced (e.g. by normalizing AAT) to convert an immune-excluded vasculature into an adhesion-competent one — untested here.