# Pan-Cancer Endothelial Cell Remodeling — Dossier (Li et al., 2024, *National Science Review*)

## Study Overview & Scope
Li et al. assemble a **pan-cancer vascular endothelial cell (EC) compendium**: **149,854 ECs** across **19 solid tumor types**, **575 patients**, **723 tumor/normal-tissue (T/NT) samples**, integrated from public scRNA-seq without prior cell sorting (so EC frequencies are unbiased). Median EC abundance in the tumor microenvironment (TME) is **~2.8%** (highest LIHC ~6.6%; lowest NPC ~0.5%) — scarcity is a central analytic caveat, forcing two-round unsupervised clustering (major compartments → within-compartment subsets) to resolve fine TEC (tumor endothelial cell) heterogeneity. Resource portal: `http://pan-endo.cancer-pku.cn/`.

**Core thesis:** ECs are not a passive vessel lining but a **remodeled, cancer-conserved lineage** whose compositional shifts stratify patients along orthogonal therapeutic axes. Two poles dominate the biology:
- **E02-tip-CXCR4** — the angiogenic, pro-tumoral pole (malignant-cell-adjacent; predicts poor OS; associated with **AAT benefit**).
- **E06-veins-SELE** — the proinflammatory, T-cell-associated pole (predicts favorable OS; strongly linked to **ICB benefit**).

**Compartment-level remodeling (T vs NT):** ↓ arteries, capillaries, lymphatics, hypoxia-state ECs; ↑ tip cells and ↑ veins. All tip subsets plus E12-cap-FABP4, E16-art-COL1A1, E09/E10 veins are tumor-enriched; E06/E07/E08 veins, E15-art-CLU, E11-cap-TMEM100, E13-cap-RGCC are NT-enriched.

## Three Functional Axes (AUCell)
1. **Angiogenesis** — highest in tip cells (E02-tip-CXCR4 top score 0.098, conserved across cancers).
2. **Collagen formation** — positively coupled to angiogenesis (R=0.49, p<2.2e-16, all ECs; R=0.6, p=0.007, across cancer types) despite minimal gene-set overlap → **coupled state transitions**, motivating collagen-targeting as a complementary anti-angiogenic strategy.
3. **Leukocyte–endothelial adhesion** — highest in veins (E06-SELE top adhesion score 0.43).

**Spatial polarity (MERFISH):** CXCR4⁺ tip cells are dispersed in tumor core, co-localized with epithelial/malignant cells (Wilcoxon p<2.2e-16); ICAM1⁺ veins co-localize with T cells (p<2.2e-16); paired residual tests favor these two distinct niches (p=0.019 / 0.012). **Vessels of different states occupy orthogonal territories.**

## Major EC Subsets & Markers
| Subset | Identity | Key markers | Notes |
|---|---|---|---|
| **E02-tip-CXCR4** | Tip (angiogenic pole) | CXCR4, ACKR3, KDR, ESM1, COL4A1 | Highest angiogenesis; tumor-enriched (residual +28); rises early→late stage (LIHC, SKCM, KIRP); Cytosig: TGFB1, GDF11, BMP4, Activin A, WNT3A, CXCL12, VEGFA; lacks IL/IFN inflammatory signaling |
| **E01-tip-KDR** | Tip | KDR-hi | High angiogenesis; tumor-enriched |
| **E03-tip-DNAJB1** | Tip (stress) | DNAJB1 | Resembles E14-arteries-DNAJB1 |
| **E04-tip-ATP5E** | Tip (metabolic) | ATP5E | Top collagen formation (0.07) |
| **E05-tip-STMN1** | Tip (cycling) | STMN1 | Only tip subset with low angiogenesis (0.085) |
| **E11-capillaries-TMEM100** | Capillary (lung-scavenging-like) | TMEM100, HPGD | Complement genes, MHC-I hi; depleted in tumor (−12) |
| **E12-capillaries-FABP4** | Capillary | FABP4 | Tumor-enriched; BRCA |
| **E13-capillaries-RGCC** | Capillary | RGCC | Strongly depleted (−17) |
| **E14-arteries-DNAJB1** | Artery (stress) | DNAJB1 | Activated state |
| **E15-arteries-CLU** | Artery | CLU-hi, collage-low | Lowest angiogenesis; NT-enriched |
| **E16-arteries-COL1A1** | Artery (collagen) | COL1A1 | Tumor-enriched |
| **E06-veins-SELE** | Vein (proinflammatory pole) | SELE, ICAM1, VCAM1, CCL2; MHC-II (HLA-DMA/DMB/DOA/DPA1/DPB1/DQA1/DRA/DRB1/DRB5) | Top adhesion; NT-enriched (residual −23); highest T-cell correlation (TCGA R≈0.45–0.62) |
| **E07-veins-CLU** | Vein | CLU-hi, MHC-II hi | NT-enriched; abundant PRAD |
| **E08-veins-FABP4** | Vein | FABP4-hi, MHC-II hi | NT-enriched; BRCA |
| **E09-veins-COL4A1** | Vein (collagen) | COL4A1/COL4A2 | Tumor-enriched; unique OV abundance |
| **E10-veins-IGFBP5** | Vein | EPHB4-hi, collagen-hi | Tumor-enriched; venous morphogenesis |
| **E17-hypoxia-MT1X** | Hypoxia/stress | MT1X, MT1E, MT2A; UNC5B, ROBO3 | Lowest angiogenesis (~0.058); PRAD, RCC |
| **E18-lymphatics-PROX1** | Lymphatic EC | PROX1, LYVE1, CCL21; FLT4/NRP2/TIE1-hi; NT5E, CCL2 | Enriched HNSC & cSCC; depleted in tumor |

**Organ/cancer-specific identity is retained in tumors but diminished vs NT:** glioma BBB transporters (SLC2A1, BSG, SLC7A1, SLC7A5, SLC19A3, SLC1A1, SLC38A3; TFs FOXQ1/FOXF2/ZIC1-3); BRCA FABP4; CHOL/LIHC OIT3, GATA4; LUAD TMEM100, FOXF1; CRC/STAD/PAAD NKX2-3; TGCT NR2F1/NR2F2; THCA RXRA, FOXC2, NR2F2; PRAD ELF3; cSCC RFX8.

## Tumor Endothelial Signature (TEC-up)
22-gene pan-cancer TEC signature upregulated across **all 4 blood vascular compartments**, with a **7-gene cancer-conserved core**: **COL18A1, LAMA4, LAMB1, MARCKSL1, MMP2, NID1, RAB13** (AUC 0.81 discriminating TEC vs NEC). COL4A1 has the highest mean rank across cancers; also COL4A2, IGFBP7, SPARC, HTRA1, COL15A1, LAMC1, PLXND1, VWA1. Enriched for laminin interactions & blood-vessel development; **heightened collagen formation is conserved in tumor**.

## Clinical & Therapeutic Associations (the core translational payload)
| Endpoint | **E02-tip-CXCR4** (angiogenic) | **E06-veins-SELE** (proinflammatory) |
|---|---|---|
| Survival | **Poor OS**, pooled HR **1.45 (1.18–1.77)**; KM worse in STAD (p=0.00039), KIRP (p=0.00011), LIHC (p=0.0093) | **Favorable OS**; higher E06:E02 ratio pooled HR **0.75 (0.59–0.96)**; KM better (p=0.017, 0.0017, 0.00013) |
| AAT ORR (11 cancers) | **Positive, R=0.72, p=0.012** → E02-dominated tumors benefit from anti-angiogenic therapy | **Negative, R=−0.63, p=0.037** → proinflammatory ECs collaterally inhibited by AAT; E06-rich tumors may fare worse |
| ICB ORR | **Negative trend, R=−0.54, p=0.055** | **Positive, R=0.72, p=0.0051** → ICB benefit |
| Stage dynamics | ↑ early→late (most cancers); PAAD exception (also late) | ↓ early→late; depleted NT→T; further declines with progression |
| Spatial niche | Malignant/epithelial-adjacent (tumor core) | T-cell-adjacent (ICAM1⁺ veins) |

**Orthogonal validation:** E06-high favorable prognosis confirmed by deep-learning–based BEC/EC composition deconvolution; TCGA signature correlations with T-cell/CD8 signatures (R≈0.45–0.62); scRNA-seq ICB datasets show higher E06 frequency in responders (NR 0.9 vs R 1.0, p=0.099; NR 1.15 vs R 1.45, p=0.12); bulk RNA-seq AAT non-responders higher E06 signature (0.62 vs 1.1, p=0.052; 0.56 vs 0.88, p=0.016).

**Proposed cellular biomarker:** the **E02:E06 balance/ratio** to select **AAT vs ICB**. Notably, **compartment-level (tip vs vein) signatures showed NO significant clinical associations** — subset resolution is required. E06 is positioned as a **crossroad between AAT and ICB**, and a candidate target to overcome vasculature-associated T-cell exclusion. HEV clusters were **not resolved** (no lymph-node samples). Targeting tip cells alone is insufficient since tip cells are <10% of TECs in some tumors.

## Methods & Caveats
Two-round unsupervised clustering; AUCell functional scoring; Cytosig cytokine activity inference; public MERFISH spatial validation (colon, liver, melanoma, uterine; 1000×1000 ROIs); TCGA bulk deconvolution/PEARSON correlation; Cox regression (age/gender/stage-adjusted, BH-corrected); log-rank KM; Two-sided Wilcoxon for NR vs R; Pearson correlation of subset abundance with trial ORR. **Caveats:** residual integration bias (imbalanced sample sizes, platform variability in rare-cell capture); unclear whether all fine subsets have distinct biology; clinical heterogeneity prevented stage-modulation testing; borderline p-values (E02–ICB 0.055; E06 scRNA NR/R 0.099/0.12); cancer-type heterogeneity in E06 prognosis (favorable in READ/THCA/KIRP/MESO, unfavorable in LUSC/KIRC/ESCA/HNSC); hypoxia state may reflect organ factors; spatial validation limited to public MERFISH.

## KB Placement Summary
- **New `cell_identity` pages** under existing `endothelial_cell` (CL:0000115) for the two clinical poles (**E02-tip-CXCR4**, **E06-veins-SELE**) plus the conserved **pan-cancer TEC angiogenic/collagen signature** as a `feature`. Note that `endothelial_ackr1_hev_like`, `endothelial_esm1_tumor_angiogenic`, `endothelial_cxcl12_perivascular`, and `endothelial_lyve1_lymphatic` already exist and partially overlap: E06-SELE is distinct from ACKR1 HEV (lymph-node-free atlas, adhesion+proinflammatory vein), and E02-tip-CXCR4 is distinct from ESM1⁺ angiogenic EC (CXCR4/ACKR3/KDR tip-state). New pages cover non-existent states: hypoxia, capillary scavenger, and arterial collagen states.
- **New `context`**: the pan-cancer TEC atlas itself (with T/NT composition, portal resource).
- **New `feature`**: the pan-cancer TEC signature; the E02:E06 therapeutic-selection ratio; the angiogenesis–collagen coupling.

```json entity-manifest
[
  {
    "type": "context",
    "id": "pan_cancer_tec_atlas_li2024",
    "action": "create",
    "title": "Pan-Cancer Tumor Endothelial Cell (TEC) Atlas (Li 2024; 19 Cancers, 149,854 ECs, 723 T/NT Samples)",
    "cl_id": null,
    "parent": null,
    "notes": "Unbiased pan-cancer EC compendium (no prior cell sorting); two-round clustering; AUCell functional axes (angiogenesis/collagen/adhesion); Cytosig; MERFISH spatial; TCGA deconvolution; portal http://pan-endo.cancer-pku.cn/. Registry for all E01-E18 TEC subset identities and E02/E06 clinical axes."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_tip_cxcr4_angiogenic",
    "action": "create",
    "title": "CXCR4+ Tip Cell (E02-tip-CXCR4; Angiogenic Pole)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Highest angiogenesis potential (AUCell 0.098, conserved); CXCR4/ACKR3/KDR/ESM1/COL4A1; tumor-enriched (residual +28); malignant-adjacent spatial niche; rises early->late stage; poor OS pan-cancer HR 1.45 (1.18-1.77); AAT-ORR positive R=0.72; ICB-ORR negative trend R=-0.54. Distinct from existing endothelial_esm1_tumor_angiogenic (ESM1hi angiogenic EC) whose anchor is ESM1, not CXCR4/ACKR3 tip-state."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_vein_sele_proinflammatory",
    "action": "create",
    "title": "SELE+ Proinflammatory Venous EC (E06-veins-SELE)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Proinflammatory venous pole; SELE/ICAM1/VCAM1/CCL2; MHC-II high; top leukocyte-adhesion score (0.43); NT-enriched (residual -23); T-cell-adjacent spatial niche; strongest T-cell correlation (TCGA R 0.45-0.62); favorable OS pooled HR 0.75 for E06:E02 ratio; ICB-ORR positive R=0.72; AAT-ORR negative R=-0.63. Distinct from endothelial_ackr1_hev_like (ACKR1+ HEV-like, lymph-node context absent here; E06 is tumor vein state, not HEV)."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_hypoxia_mt1x_stress",
    "action": "create",
    "title": "Hypoxia/Oxidative-Stress EC (E17-hypoxia-MT1X)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "MT1X/MT1E/MT2A metallothionein-high; UNC5B/ROBO3; lowest angiogenesis (~0.058); enriched PRAD and RCC; depleted tumor vs NT; hypoxia state may reflect cancer/organ-associated factors (caveat)."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_capillary_tmem100_scavenging",
    "action": "create",
    "title": "TMEM100+ Scavenging Capillary EC (E11-capillaries-TMEM100)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "TMEM100/HPGD; lung scavenging-capillary-like; complement genes + MHC-I high (MHC-II modest); depleted in tumor (residual -12); NT-enriched. Capillaries show largest NT->T drop and sharpest cross-cancer transcriptome divergence."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_artery_col1a1_activated",
    "action": "create",
    "title": "COL1A1+ Collagen-High Artery EC (E16-arteries-COL1A1)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Collagen-high arterial state (COL1A1); tumor-enriched; opposite collagen polarity to E15-arteries-CLU (collage-low). Arteries broadly depleted NT->T; conserved arterial morphogenesis markers JAG1, EFNB2, HEY1, HES1."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_artery_clu_low_collagen",
    "action": "create",
    "title": "CLU+ Collagen-Low Artery EC (E15-arteries-CLU)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "CLU-high, collagen-low; lowest angiogenesis scores; NT-enriched; opposite collagen polarity to E16-arteries-COL1A1."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_vein_fabp4_mhc2",
    "action": "create",
    "title": "FABP4+ MHC-II-High Venous EC (E08-veins-FABP4)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "FABP4-high; MHC-II high; NT-enriched; enriched in BRCA. Parallels E12-capillaries-FABP4 (tumor-enriched capillary) — FABP4 marks both a vein NT-state and capillary tumor-state."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_vein_igfbp5_ephb4",
    "action": "create",
    "title": "EPHB4+ Venous EC (E10-veins-IGFBP5)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "EPHB4-high (venous morphogenesis); collagen-high; tumor-enriched; IGFBP5 marker."
  },
  {
    "type": "feature",
    "id": "pan_cancer_tec_signature",
    "action": "create",
    "title": "Pan-Cancer Tumor Endothelial Cell (TEC) Signature (22 genes; 7-gene conserved core)",
    "cl_id": null,
    "parent": null,
    "notes": "Tumor-upregulated in all 4 blood vascular compartments; core 7: COL18A1, LAMA4, LAMB1, MARCKSL1, MMP2, NID1, RAB13 (AUC 0.81 TEC vs NEC); COL4A1 highest mean rank; also COL4A2, IGFBP7, SPARC, HTRA1, COL15A1, LAMC1, PLXND1, VWA1; enriched laminin interactions/blood vessel development; heightened collagen formation conserved in tumor."
  },
  {
    "type": "feature",
    "id": "e02_e06_ratio_therapeutic_selection_axis",
    "action": "create",
    "title": "E02-tip-CXCR4 : E06-veins-SELE Ratio as AAT vs ICB Selection Biomarker",
    "cl_id": null,
    "parent": null,
    "notes": "Proposed cellular biomarker balance: high E02/E06 -> AAT benefit (AAT-ORR R=0.72, E02; E06 AAT negative R=-0.63); low E02/high E06 -> ICB benefit (R=0.72, p=0.0051). E06:E02 ratio favorable OS pooled HR 0.75 (0.59-0.96). Compartment-level tip/vein signatures show NO clinical association — subset resolution required; E06 positioned as AAT-ICB crossroad; HEV unresolved (no lymph node samples)."
  },
  {
    "type": "feature",
    "id": "angiogenesis_collagen_formation_coupling",
    "action": "create",
    "title": "Angiogenesis–Collagen Formation Coupling (Coupled EC State Transitions)",
    "cl_id": null,
    "parent": null,
    "notes": "AUCell angiogenesis positively correlated with collagen formation across all ECs (R=0.49, p<2.2e-16) and across cancer types (R=0.6, p=0.007) despite minimal gene-set overlap; tip cells = highest angiogenesis + high collagen; veins = highest adhesion. Motivates collagen-targeting as alternative anti-angiogenic strategy."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_lyve1_lymphatic",
    "action": "update",
    "title": "LYVE1+ Lymphatic Endothelial Cell (Endo-LYVE1 / E18-lymphatics-PROX1)",
    "cl_id": "CL:0002138",
    "parent": "endothelial_cell",
    "notes": "Existing page reused. Update with pan-cancer TEC atlas alias E18-lymphatics-PROX1; markers PROX1/LYVE1/CCL21, FLT4/NRP2/TIE1-hi, NT5E/CCL2, low angiogenesis; enriched in lymph-rich organs HNSC & cSCC; depleted tumor vs NT."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_esm1_tumor_angiogenic",
    "action": "update",
    "title": "ESM1+ Tumor-Specific Angiogenic Endothelial Cell",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Existing page reused. Note cross-atlas relation to newly created E02-tip-CXCR4 (ESM1 is a shared tip marker); keep distinct because E02 anchor is CXCR4/ACKR3/KDR tip-state with the strongest clinical AAT/ICB associations."
  },
  {
    "type": "feature",
    "id": "organ_specific_ec_program_retention",
    "action": "create",
    "title": "Organ-Specific EC Identity Programs (Retained, Diminished in Tumor)",
    "cl_id": null,
    "parent": null,
    "notes": "Organ identity retained but diminished vs NT: glioma BBB transporters (SLC2A1/SLC7A1/SLC7A5/SLC19A3/SLC1A1/SLC38A3; FOXQ1/FOXF2/ZIC1-3); BRCA FABP4; CHOL/LIHC OIT3/GATA4; LUAD TMEM100/FOXF1; CRC/STAD/PAAD NKX2-3; TGCT NR2F1/2; THCA RXRA/FOXC2/NR2F2; PRAD ELF3; cSCC RFX8. Captures convergence-with-retention model of tumor vascular reprogramming."
  }
]
```