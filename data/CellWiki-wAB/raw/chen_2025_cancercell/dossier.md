# Dossier: Cheng et al. 2025 (Cancer Cell) — Cellular Subtypes Driving Neural Invasion in Pancreatic Ductal Adenocarcinoma

## 1. Study Design & Data Atlas

A multi-modal atlas of 25 treatment-naive PDAC patients stratified by perineural invasion (NI) score (8 low-NI, 17 high-NI; adjudicated by two pathologists, independent of tumor size/TNM stage). 62 samples total:

- **scRNA-seq + scTCR-seq**: 13 fresh tumors, 8 adjacent normal pancreas, 12 peripheral blood
- **snRNA-seq**: 8 FFPE tumors
- **ST (10x Visium)**: 16 FFPE + 5 frozen tumor sections (81,714 spots / 21 sections; median 8,705 UMIs, 4,220 genes/spot)
- 199,184 single-cell + 32,005 single-nucleus transcriptomes; 6,503 TCR clonotypes across 105,339 T cells

Analytic pipeline: Harmony (FFPE vs frozen batch integration), RCTD deconvolution of Visium, COMMOT/CellChat cell-cell communication, MISTy spatial vicinity modeling, miloR neighborhood abundance, STARTRAC TCR dynamics, RNA velocity + PAGA lineage inference.

**Critical caveat stated by authors**: neuron somata reside in extrapancreatic ganglia, and axons are RNA-poor → **neurons are not transcriptomically detected** in this dataset; neural structure was assessed by mIHC/IF only (TH+ sympathetic, CGRP+ sensory, rare ChAT+ parasympathetic).

Compartment structure: **44 immune, 14 stromal, 9 ductal** subsets; **12 spatial niches** (N01_TLS, N02_Endocrine, N03_Peri-vascular, N04_Plasma-enriched, N05_CAF-enriched, N06_TAM-enriched, N07–N10 Malignant_ductal_1–4, N11_Non-malignant-pancreas, N12_Nerve).

---

## 2. Malignant Ductal States & Intrinsic NI Potential

| Cluster | State | Key markers | Morphology | NI association |
|---|---|---|---|---|
| **D09_Ductal-CEACAM6** | Basal-like | CEACAM6, CTSA, CTSB | Sheets, non-glandular, large pleomorphic/anaplastic | Highest EMT score; WNT-high; integrin-mediated ameboidal migration; strongly enriched at **1-spot juxta-neural position** around invaded nerves |
| **D04_Ductal-GABRP** | Intermediate | GABRP, KCNN4 (mIHC co-expression) | Ill-defined glands, anaplastic, nuclear atypia | **Highest curated NI-related gene score** of all malignant subsets; no GAD65+ GABAergic neurons detected → GABA-independent, KCNN4-synergistic mechanism proposed |
| **D08_Ductal-CEACAM5** | Classical | CEACAM5, high EGFR (PROGENy) | Tubular/elongated glands | Low juxta-neural enrichment |
| **D02_Ductal-APOA2** | Neuroendocrine-like | APOA2, APOA1, ALB | Abundant eosinophilic cytoplasm, round regular nuclei | **Low EMT score, low neural-input program; exclusively enriched in low-NI**; lipoprotein/cholesterol/steroid metabolism; N10 niche |
| **D07_Ductal-MKI67** | Proliferative | MKI67, MAPK/PI3K-high | — | Cell-cycle program |
| D01-CFTR / D03-TRPM5 / D05-PRSS1 / D06-MYO1A | Non-malignant / low-activity | CFTR; TRPM5; PRSS1; MYO1A | — | Reference comparators; D01 low CNV |

Malignant subtype diversity (Shannon index) is **lower in high-NI** tumors — high-NI disease converges on a restricted basal-like/GABRP program.

---

## 3. Neural-Invasion-Associated Stromal Compartment

### 3.1 Schwann Cell Subsets (sn/scRNA-seq; lineage: SOX10, PLP1)

- **S01_Schwann-ABCA8** — *myelinating* Schwann cells: **ABCA8, EGR2, MBP, MPZ**. Decreases with proximity to malignant ductal niche; fraction positively correlated with distance from tumor (radial gradient ~0.27→0.38).
- **S02_Schwann-TGFBI** — *transforming* Schwann cell state: signature **TGFBI, FN1**; also PLAUR, NAV3, RUNX2, MAF, VIM, P4HA2, PDPN, ITGB1, ITGA6, GPC1, COL8A1/COL12A1, LAMA2, NRP2, LAMC2, TGFB1. Top regulon activity: **RUNX1, TFAP2A, SMAD1** (plus SOX10, HMG20B, ARID5B, HMGA1, MAF, NR2F2, UBP1). Enriched for cadherin binding, focal adhesion, integrin-mediated signaling, neuron projection organization/migration. **Rises steeply toward malignant ductal niches** (radius 1→5 gradient); sits at the **leading edge of neural invasion**. High TGFBI/FN1/CD34/TMEM100/NGFR/APOD. **Prognostic: high S02 signature → worse OS in TCGA-PDAC (N=136, log-rank).**
- **S03_Schwann-SERPINA3** — *repair/Büngner-band-like* Schwann cells: **SERPINA3, GFAP, JUNB, JUND, FOS, CCL2, CDH6, ENG, COL4A4**; low/absent EGR2/MBP/MPZ. Distinct from canonical c-Jun–driven repair route (TGFβ-TF–driven). **Significantly increased in invaded vs non-invaded nerve spots** (median 0.006, IQR 0.002–0.010 vs 0.001, 0.000–0.002; Wilcoxon p<0.0001; n=155 vs n=636 spots). No radial gradient.

Functional evidence: sNF96.2 line transcriptionally **matches S02_Schwann-TGFBI** (ssGSEA). **TGFβ1 (20 ng/mL) on sNF96.2 upregulates TGFBI, FN1 and represses ABCA8; blocked by TGFβRI inhibitor SB505124.** sNF96.2 co-culture increases PANC-1 transwell migration (~11 → ~40 cells). TGFβ1-primed Schwann supernatant raises PANC-1/MIA PaCa-2 migration velocity (Blank 0.27, SCM-NC 0.34, SCM-TGFβ 0.40, +SB505124 0.36 µm/min). *Caveat*: recombinant TGFBI alone gives minimal wound-healing effect → additional secreted mediators contribute.

### 3.2 Endoneurial Fibroblast — F07_Fibro-NRP2

Intraneural fibroblast: **LUM, DCN, COL1A1, PDGFRA, NGFR, NRP2, AUTS2, RGMA, APOD, LAMA2, CD34, TMEM100, SOX9, SOX5, GSK3B, ABCA10, FMO2** — highest NGFR/AUTS2/RGMA/LAMA2 among fibroblast clusters. Spatial hotspot mapping to nerve (APOD+LUM+ confirmed by mIHC). GO: axonogenesis, vasculogenesis, endothelium development, stem cell differentiation, myeloid homeostasis, response to fatty acid/steroid hormone. MISTy: high neighborhood-prediction with S01, medium with S02, low with S03. **Expresses CXCL12 → recruits CXCR4+ CD20+ B cells** (CXCL12–CXCR4 = top ligand-receptor pair from non-invaded nerves; mIHC-confirmed).

Other fibroblast comparators: F01_myCAF-MMP11 (MMP/collagen/adhesion; CD138+FAP^high mIHC), F03_tCAF-MME (MME, VEGFA; hypoxia/angiogenesis), F02_Progenitor-CAF-DPT (DPT, CFD, PI16; low-NI dominant), F04_hspCAF-HSPA1A, F05_dCAF-MKI67, F06_Fibro-MALAT1, F08_pro-mCAF-IGFBP5 (invaded-nerve enriched).

---

## 4. Nerve-Compartment Immune Axis

### 4.1 Macrophage States & the LYVE1→SPP1 Switch

Intra-neural composition (tumor-associated nerves): **Schwann cells, myeloid cells, fibroblasts** dominate.

Macrophage/monocyte fractions in nerve spots (non-invaded → invaded):
- **M08_Macro-LYVE1** (perivascular/tissue-resident; LYVE1, FOLR2, PTLP): ~85% → ~60% (**CD68+ LYVE1+ SPP1−** mIHC)
- **M10_Macro-SPP1** (SPP1, TREM2; synapse pruning, phagocytosis): ~8% → ~30% (**CD68+ SPP1+ LYVE1−** mIHC)
- **M07_Macro-NLRP3**: ~0% → ~3%; **M09_Macro-APOC1**: ~1% → ~6%
- M05_Mono-CD16 ~1% → 0; M06_Mono-CD14 ~4% → ~1%

RNA velocity + PAGA suggest **M08_LYVE1 → M10_SPP1 transition** (speculative; low monocyte infiltration argues against blood origin — the authors flag this trajectory as inferred, not proven).

### 4.2 TGFβ1 Source Cells & Signaling Directionality

- **TGFB1** is expressed at highest levels by **M07_Macro-NLRP3** (~60% of cells, avg 1.0) and **F01_myCAF-MMP11** (~25% of cells by proportion; 40%, 0.6), with F03_tCAF-MME and M09_Macro-APOC1 contributing; ductal cells near-zero. CellChat identifies strong **TGFβ signaling → S02_Schwann-TGFBI**. HGF barely expressed in these subsets.
- **COMMOT neighborhood signaling**: non-invaded-nerve neighborhoods → CXCL, CCL, IL-16, BAFF, APRIL, IL-2, LIGHT, CD40 (leukocyte recruitment, lymphocyte proliferation/differentiation); invaded-nerve neighborhoods → IL-10, TGFβ, IL-1, GALECTIN, ANNEXIN, IL-4, SEMA3, BMP, WNT, HGF, EGF, SPP1, MIF; higher T-cell exhaustion markers near invaded nerves. Also FGF7–FGFR1, TNXB–SDC1 implicated.
- Co-occurrence network (Spearman >0.6): M07_Macro-NLRP3–T11_CD4_Th17-like-CCR6 positive link; module of NLRP3/APOC1 macrophages + activated T cells; separate module of progenitor/DPT CAF, stellate, endocrine, acinar. M07_Macro-NLRP3 expresses high **IL1B** and is enriched for positive regulation of inflammatory response.

---

## 5. Spatial Niches & Nerve–TLS Architecture

**Peri-neural analysis windows**: two juxta-neural spot layers (~200 µm, "juxta-neural 1–2") vs three distant layers ("peri-neural 3–5"); 523 invaded vs 230 non-invaded nerve spots.

- **Non-invaded nerves** enriched for: B03_GCB-RGS13, T10_CD4_Tfh-like-CXCL13, M04_cDC-LAMP3, F02_Progenitor-CAF-DPT, M08_Macro-LYVE1, plasma cells; **N01_TLS and N04_Plasma-enriched niches increase toward the nerve border** (gradient absent around invaded nerves).
- **Nerve-TLS structures (NTSs)**: **90/141 non-invaded nerve fibers** (across 9 tumor samples) lie **within 100 µm of a TLS**; far fewer for invaded nerves; adjacent-normal nerves show weaker association (tumor-associated phenomenon); ~50% of tumor TLSs have a nerve within 100 µm. This defines the nerve–TLS architectural unit characterizing "immune-hot" non-invaded nerves.
- **Invaded nerves** enriched for: M07_Macro-NLRP3, M11_Neutrophil-CXCL8, M10_Macro-SPP1, M12_Myeloid-proliferating-MKI67, M09_Macro-APOC1, F01_myCAF-MMP11, F03_tCAF-MME, F08_pro-mCAF-IGFBP5; niches **N05_CAF-enriched and N07/N08 malignant ductal** rise toward invaded nerves.

### Low-NI vs High-NI TME (Ro/e associations, not causal)
- **Low-NI**: B06_Plasmablast-MKI67, B03_GCB-RGS13, B05_PlasmaB-IgG, B04_PlasmaB-IgA, **T14_CD8_Temra-CX3CR1** (highest clonal expansion and blood→tumor migration, STARTRAC; localizes to N01/N03/N04 and TLS periphery; CD8+CX3CR1+NKG7+ mIHC), T08_CD4_Temra-CX3CR1, T09_CD4_Proliferating-MKI67, M08_Macro-LYVE1, M03_cDC-CD1C, M05_cDC-CLEC9A; niches N01_TLS, N04_Plasma-enriched, N03_Peri-vascular.
- **High-NI**: T11_CD4_Th17-like-CCR6, T17_CD8_Tm-IL7R, T03_CD4_activated_Tm-CD69, T06_CD4_Treg-FOXP3, **T21_CD8_Tex-CXCL13**, T13_CD8_Tem-GZMK, T18_CD8-ISG (low abundance — unreliable), M07/M09/M11/M13 myeloid, F01/F03/F04/F06 CAFs, E02_Lymphatics-PROX1, E03_Venous-ACKR1, Acinar-PRSS1.

---

## 6. Synthesis Model

Non-invaded PDAC nerves reside in an immune-competent **nerve–TLS ("NTS") niche**: endoneurial F07_Fibro-NRP2 produce CXCL12 → CXCR4+ B-cell recruitment; M08_Macro-LYVE1 maintains tissue-resident homeostasis; resident Tfh-like CD4 and GCB cells mature locally; CXCL/CCL/IL-16/BAFF/APRIL/LIGHT/IL-2 signals support lymphocyte proliferation. **Neural invasion reflects a coordinated state switch**: basal-like D09_CEACAM6 and intermediate D04_GABRP malignant cells (CTSA/CTSB ECM-degrading proteases, EMT/WNT/KCNN4 programs) encroach at juxta-neural positions; M07_Macro-NLRP3 and F01_myCAF-MMP11 supply **TGFβ1**, which converts myelinating S01_Schwann-ABCA8 toward the **S02_Schwann-TGFBI** "transforming" state (FN1, ECM remodeling, growth factors; worse OS); a second, TGFβ-TF–driven **S03_Schwann-SERPINA3** repair-like state expands in invaded nerves; M08_Macro-LYVE1 shifts toward **M10_Macro-SPP1**; the TLS border atrophies; IL-10/TGFβ/SPP1/MIF signaling and T-cell exhaustion dominate. **Low-NI tumors** instead retain TLS/plasma-enriched, CX3CR1+ Temra–rich niches and high malignant subtype heterogeneity (including low-EMT D02_Ductal-APOA2), defining an "immune-permissive" counter-state.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "pdac_neural_invasion_cohort",
    "action": "create",
    "title": "PDAC Neural Invasion Cohort (Chen 2025; high-NI vs low-NI)",
    "cl_id": null,
    "parent": null,
    "notes": "Chen et al. Cancer Cell 2025: 25 treatment-naive PDAC patients stratified by perineural invasion score (8 low-NI, 17 high-NI) across 62 samples; scRNA/scTCR-seq, snRNA-seq, Visium. Grounds all NI-associated states."
  },
  {
    "type": "cell_identity",
    "id": "ductal_ceacam6_basal_like",
    "action": "create",
    "title": "Basal-Like Malignant Ductal Cell (CEACAM6+, D09_Ductal-CEACAM6)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Chen 2025 D09: highest EMT/WNT, CTSA/CTSB ECM proteases, ameboidal migration; strongly enriched at 1-spot juxta-neural position around invaded nerves."
  },
  {
    "type": "cell_identity",
    "id": "ductal_gabrp_ni_intermediate",
    "action": "create",
    "title": "Intermediate Neural-Invasive Malignant Ductal Cell (GABRP+ KCNN4+)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "D04_Ductal-GABRP; highest curated NI-related gene score; GABRP co-expressed with KCNN4 by mIHC; no GABAergic neurons detected → GABA-independent KCNN4-synergistic mechanism."
  },
  {
    "type": "cell_identity",
    "id": "ductal_apoa2_neuroendocrine_like",
    "action": "create",
    "title": "Neuroendocrine-Like Ductal Cell (APOA2+ APOA1+ ALB+, Low EMT)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "D02_Ductal-APOA2; eosinophilic round-nuclei morphology; lipoprotein/cholesterol/steroid metabolism; low EMT and neural-input program; exclusively enriched in low-NI tumors and N10 niche."
  },
  {
    "type": "cell_identity",
    "id": "schwann_abca8_myelinating",
    "action": "create",
    "title": "Myelinating Schwann Cell (ABCA8+ EGR2+ MPZ+ MBP+)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "S01_Schwann-ABCA8; decreases with proximity to malignant ductal niche; radial gradient positively correlates with tumor distance."
  },
  {
    "type": "cell_identity",
    "id": "schwann_tgfbi_transforming",
    "action": "create",
    "title": "Transforming Schwann Cell (TGFBI+ FN1+; TGFβ-Induced)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "S02_Schwann-TGFBI; leading edge of neural invasion; TGFβ1-SMAD/TFAP2A/RUNX1 regulons; TGFBI/FN1 induced and ABCA8 repressed by TGFβ1 (SB505124-blockable); sNF96.2 line matches; high signature → worse TCGA-PDAC OS; secreted factors boost PDAC migration."
  },
  {
    "type": "cell_identity",
    "id": "schwann_serpina3_repair_like",
    "action": "create",
    "title": "Repair-Like Schwann Cell (SERPINA3+ GFAP+ AP-1-high, Büngner-like)",
    "cl_id": "CL:0002573",
    "parent": "schwann_cell",
    "notes": "S03_Schwann-SERPINA3; JUNB/JUND/FOS/CCL2; low EGR2/MBP/MPZ; significantly increased in invaded vs non-invaded nerve spots (p<0.0001); distinct TGFβ-TF–driven route vs canonical c-Jun repair."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_nrp2_endoneurial",
    "action": "create",
    "title": "Endoneurial / Perineural Fibroblast (NRP2+ NGFR+ APOD+ LUM+ CD34+)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "F07_Fibro-NRP2; intraneural LUM/DCN/APOD-hi fibroblast adjacent to Schwann cells (MISTy); secretes CXCL12 recruiting CXCR4+ B cells; axonogenesis/vasculogenesis/fatty-acid response programs; APOD+LUM+ confirmed in nerves by mIHC."
  },
  {
    "type": "cell_identity",
    "id": "m08_macro_lyve1_resident",
    "action": "create",
    "title": "LYVE1+ FOLR2+ Tissue-Resident Nerve Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "M08_Macro-LYVE1; ~85% of macrophage compartment in non-invaded nerve spots, ~60% in invaded; CD68+ LYVE1+ SPP1− by mIHC; low-NI-enriched; predicted source state of LYVE1→SPP1 transition."
  },
  {
    "type": "cell_identity",
    "id": "m07_macro_nlrp3_il1b",
    "action": "create",
    "title": "NLRP3+ IL1B-High Perineural Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "M07_Macro-NLRP3; high IL1B, inflammatory-response program; highest TGFB1 level among macrophages (~60% of cells); enriched around invaded nerves; co-occurs with Th17-like CCR6+ CD4 T cells; low-NI ~0% → invaded ~3% in nerve spots."
  },
  {
    "type": "cell_identity",
    "id": "m09_macro_apoc1",
    "action": "create",
    "title": "APOC1+ Perineural Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "M09_Macro-APOC1; minor TGFB1 contributor; enriched around invaded nerves (~1% → ~6% of nerve-associated myeloid compartment); high-NI-enriched."
  },
  {
    "type": "cell_identity",
    "id": "mycaf_mmp11_tgfb_source",
    "action": "create",
    "title": "MMP11+ Myofibroblastic CAF (TGFβ1-High, CD138+ FAP^hi)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "F01_myCAF-MMP11; major TGFB1 source by proportion (~25%, 40% of cells expressing); MMP/collagen/adhesion-migration genes; CD138+FAP^high by mIHC; enriched around invaded nerves with N05_CAF-enriched niche."
  },
  {
    "type": "cell_identity",
    "id": "t14_cd8_temra_cx3cr1",
    "action": "create",
    "title": "CX3CR1+ CD8+ Temra Cell (TLS-Associated, Clonally Expanded)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "T14_CD8_Temra-CX3CR1; highest clonal expansion and blood→tumor migration (STARTRAC) in low-NI; localizes to N01_TLS/N03/N04 and TLS periphery (CD8+CX3CR1+NKG7+ mIHC); reduced expansion/migration in high-NI."
  },
  {
    "type": "cell_identity",
    "id": "cd4_th17_like_ccr6",
    "action": "create",
    "title": "Th17-Like CD4+ T Cell (CCR6+, T11_CD4)",
    "cl_id": "CL:0000899",
    "parent": "cd4_t_cell",
    "notes": "T11_CD4_Th17-like-CCR6; high-NI-enriched; co-occurs with M07_Macro-NLRP3 (Spearman >0.6) in activated-T/macrophage co-occurrence module."
  },
  {
    "type": "feature",
    "id": "nerve_tls_structure_nts",
    "action": "create",
    "title": "Nerve-TLS Structure (NTS; TLS within 100 µm of Nerve)",
    "cl_id": null,
    "parent": null,
    "notes": "90/141 non-invaded nerves in 9 tumor samples lie within 100 µm of a TLS; ~50% of tumor TLSs have a nearby nerve; rare around invaded nerves; absent/weaker for adjacent-normal nerves — defines the immune-permissive juxta-neural niche."
  },
  {
    "type": "assay",
    "id": "rctd_deconvolution",
    "action": "create",
    "title": "RCTD Spatial Deconvolution / MISTy & COMMOT Spatial Modeling",
    "cl_id": null,
    "parent": null,
    "notes": "Spatial-analysis toolchain integrated with Visium in Chen 2025: RCTD deconvolution, COMMOT/CellChat communication, MISTy spatial vicinity, miloR neighborhood abundance, STARTRAC TCR dynamics; used for nerve-spot and radial-gradient niche analyses."
  }
]
```