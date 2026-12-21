# Madissoon et al. 2023 — Spatially Resolved Human Lung Atlas & the Gland-Associated Immune Niche (GAIN)

## 1. Study Scope & Design
A spatially resolved multi-omic reference of **healthy human lung/airway tissue** spanning **5 proximodistal locations** (trachea, bronchi, upper parenchyma, lower parenchyma) from 7–10 donors. Modalities: **10x 3′ scRNA-seq** (129,340 cells), **snRNA-seq** (63,768 nuclei; 193,108 total annotated), **paired VDJ-seq** (TCR/BCR), and **20 Visium ST sections** (fresh + FFPE). Resource: **lungcellatlas.org** + CellTypist models.

- **80 cell types/states**, **11 newly annotated** in human lung.
- **Composition analysis**: Poisson linear mixed models; **fGWAS** of 19,414 genes × 76 cell types (BH FDR < 0.1).
- **Spatial deconvolution**: cell2location + NMF on ST loadings; **CellChat** for ligand-receptor inference; **Velocyto** for RNA-velocity trajectories.
- **Validation**: smFISH, multiplex IHC, bulk RNA-seq/HPA, mouse comparators.
- **Caveats**: dissociation protocols enrich certain populations but account for **<1% variance** in gene expression; pooled snRNA-seq used to avoid location-specific ambient RNA; snRNA-seq preferentially captures **chondrocytes, PC-fibro, ASM, myoepithelial cells**. Donor-to-donor variability is higher in T/NK than myeloid compartments.

---

## 2. Epithelial Compartment (Airway / Gland)

- **SMG duct cells — newly transcriptionally defined in human**: `ALDH1A3`, `MIA`, `RARRES1`; trachea-enriched; smFISH-validated; RNA-velocity trajectory toward surface epithelium.
- **SMG mucous cells**: `MUC5B`-dominant.
- **SMG serous cells**: `LPO`; distinguish **APRIL-high** (`LPO+ RARRES1− APRIL^high`) from `RARRES1+` duct.
- **Myoepithelial cells** (snRNA-seq-enriched): ∩ basal (`TP63`, `KRT14`) + muscle (`ACTA2`, `TAGLN`, `CNN1`), **DES-negative**; adhesion `FHOD3`, `LAMA1`; `NTRK2`, `PLD5`; localize around gland acini.
- **Basal / suprabasal cells**: spatially segregated from the apical surface epithelium (cell2location NMF).
- **Ciliated cells**: lumen-facing; **tracheal ciliated** = 80 DEGs incl. `FBXL7`, `TSHZ2`, `RAET1E`; **distal ciliated** display reduced `ACE2` (ACE2 concentrated in AT2).
- **Club cells**: relatively depleted in trachea vs distal airways (fits proximodistal mucous gradient).
- **AT1 / AT2**: parenchymal; **AT1 colocalizes** with capillaries, alveolar macrophages, and fibroblasts (coordinates the gas-exchange niche).

---

## 3. Fibroblast Compartment — 11 clusters, 7 new

### 3.1 Newly described fibroblast subtypes
| Cluster | Core markers | Location / notes |
|---|---|---|
| **IR-fibro** (immune-recruiting) | `CCL19`, `CCL21` | Rare; overlaps **fibroblastic reticular cell (FRC) / fDC** signature; Peyer's patch germinal-center fibroblast signature; localizes to rare bronchus lymphoid infiltrates; detectable in HLCA |
| **PB-fibro** (peribronchial) | `COL15A1`, `ENTPD1` | Around airway epithelium; **fGWAS-linked to FEV1/FVC (logOR 0.53, FDR 0.014)**; enriched in **IPF** (Adams et al. + HLCA); COPD-upregulated |
| **PC-fibro** (perichondrial) | `COL12A1`; `LRG4/6` bone-development genes | Around airway cartilage; trajectory **adventitial fibroblast → chondrocyte**; `FLNB`, `FGFR2` (skeletal-abnormality genes); snRNA-seq-enriched |

Known subtypes present: **myofibroblasts, mesothelial, adventitial, alveolar fibroblasts**.

### 3.2 Chondrocytes — newly annotated in human lung
`ACAN`, `CHAD`, `COL9A3`, `HAPLN1`, `CYTL1`; airway cartilage; predominantly captured from **trachea snRNA-seq**; **absent from integrated HLCA**.

---

## 4. Peripheral Nerve Bundles — 4 New Clusters

| Cluster | Markers / Notes |
|---|---|
| **mSchwann** (myelinating) | `NFASC`, `NCMAP`, `MBP`, `PRX`; myelination gene sets; predicted regulator **EVX1** |
| **nmSchwann** (non-myelinating) | `NGFR`, `SCN7A`, `CHD2`, `L1CAM`, `NCAM1`; adhesion gene sets |
| **Endoneurial NAF** | `SOX9`, `OSR2` |
| **Perineurial NAF** | `SLC2A1`, `ITGA6`; wraps the bundle exterior |

**Spatial validation (smFISH / Visium / bulk / HPA):** endoneurial NAF + Schwann cells **inside** the nerve bundle; perineurial NAF at the **outer sheath**.

---

## 5. Vascular Compartment — Systemic vs Pulmonary Division

- **Endothelial**: `E-Art-syst` (tracheal, systemic arterial), `E-Art-pulm` (parenchymal, pulmonary arterial), `E-Ven-syst` (venous, `ACKR1+` leukocyte-binding).
- **Smooth muscle**: **ASM** (non-vascular airway, snRNA-seq-enriched), `SM-pulm`, `SM-Art-syst`.
- **Pericytes**: `Peri-pulm`, `Peri-syst`, and new **IR-Ven-Peri** (immune-recruiting venous perivascular cell): `ABCC9+`, `ICAM1+`, **CSPG4-negative**, expresses `CCL19`/`CCL21`; colocalizes with `ACKR1+` venous endothelium — analogous to **lymph-node post-capillary venule perivascular cells**.

---

## 6. Myeloid Compartment

- **Macrophages**: intravascular (`LYVE1+`, `MAF+`), airway `CX3CR1+`, `CHIT1+`, interstitial.
- **New clusters**:
  - **Macro-intermediate** — `CD14` + macrophage markers (monocyte→macrophage bridge).
  - **Macro-alv-dividing** — local alveolar macrophage proliferation.
  - **Macro-alv-MT** — metallothionein/stress program (`MT1G`, `MT1X`, `MT1F`).
  - **Macro-CCL45** (rare. new) — `CXCL8`, `CCL4`, `CCL20` (CXCL8/CCL20 distinguish from interstitial macrophages).

---

## 7. T / NK / B Lineages

- **CD4**: naive/CM, EM/Effector, **Treg**, CD4-TRM.
- **CD8**: γδT, **CD8-TRM** (spatially localized to airway epithelium), CD8-EM/EMRA, CD8-TRM/EM; **MAIT** (`TRAJ33`, `TRAV1-2`).
- **NK**: **NK-CD11d** (first reported in healthy human lung), NK-CD16hi, NK-CD56bright.
- **TCR repertoire**: low clonal expansion in naive/Treg; clones shared **across lung locations within a donor, but not between donors**.
- **B lineage**: naive B, memory B, IgA plasma cells, IgG plasma cells, plasmablasts. **IgA** is the dominant isotype in airway (third in parenchyma); IgA plasma cells express `CCR10`, `BCMA`/`TNFRSF17`. Multiplex IHC also detects `IgD+` naive B and `CD3+CD4+` helper T cells in SMG.

---

## 8. Central Finding — Gland-Associated Immune Niche (GAIN)

**IgA plasma cells specifically colocalize with airway submucosal glands (SMG), preferentially serous glands.** Cell2location NMF factor 3 = serous-coupled, factor 6 = other SMG. IgG instead maps to immune-infiltrate foci.

**Validated by**: Visium ST (fresh + FFPE), HPA `MZB1+` plasma-cell enrichment, multiplex IHC (IgA2⁺ / IgG⁻ in SMG).

### 8.1 Mechanistic axis (SMG duct/serous epithelium → plasma cell)
| Signal | Receptor / Target | Notes |
|---|---|---|
| **PIGR** (polymeric Ig transcytosis) | IgA → lumen | High across SMG epithelium; supports local IgA export (dysregulated in asthma, pulmonary fibrosis) |
| **CCL28** → `CCR10` | IgA plasma cell | Recruitment; gradient highest in trachea duct/serous cells (Spearman P<0.05); smFISH + IHC |
| **CCL20** | naive/memory B + CD4 T (CellChat) | Additional recruitment arm |
| **APRIL / TNFSF13** → `TACI`/`BCMA` | B cells | Survival + class switching; highest in serous cells; smFISH-confirmed |
| **IL-6** → `IL6R`/`IL6ST` | plasma cells + CD4 naive/CM | Long-lived plasma cell & IgA secretion program |
| **HLA-DRA / HLA-DRB1, CD40** | CD4⁺ CD45RO⁺ memory T | MHC-II protein-high in SMG vs surface epithelium; close-contact antigen presentation |

**Extravasation route**: `IR-Ven-Peri` (CCL19/CCL21⁺) + `ACKR1⁺` venous endothelium mediate immune entry into SMG.

**AICDA** = expressed in a few memory B cells → suggests possible **local class-switch recombination**.

### 8.2 Species caveat
No IgA⁺ plasma cells in SMG of C57BL/6 mouse trachea (two cohorts) → **GAIN may be human-specific**.

---

## 9. Disease & Clinical Associations

- **COVID-19**: IgA plasma-cell proportion **increased** in airway brushes (nasal/tracheal/bronchial; 470 plasma cells, 2 COVID+ vs 3 controls).
- **PB-fibro** → FEV1/FVC genetic association; enriched in **IPF**, COPD-upregulated.
- **Plasma cells** increased in smokers, **cystic fibrosis**, COPD, Kawasaki disease.
- **pIgR-mediated IgA transport** dysregulated in **asthma** and pulmonary fibrosis.

---

## 10. Analytical / Methodological Highlights

- **cell2location** deconvolution of Visium + **NMF** on ST loadings (spatial modularity).
- **fGWAS** across 76 cell types → links cell-type programs to lung-function GWAS.
- **Poisson linear mixed models** for cell composition; **CellChat** for ligand-receptor; **Velocyto** for trajectories.
- Spatially localized **CD8-TRM** to airway epithelium (via ST mapping).
- Dissociation artifacts affect composition more than expression (<1% variance).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "human_lung_spatial_atlas_madissoon2023",
    "action": "create",
    "title": "Spatially Resolved Human Lung Atlas (Madissoon 2023; 193,108 cells/nuclei, 80 types, 20 Visium sections)",
    "cl_id": null,
    "parent": null,
    "notes": "Healthy human lung/airway atlas across 5 proximodistal locations (trachea, bronchi, upper/lower parenchyma); scRNA + snRNA + VDJ + Visium; lungcellatlas.org; 11 newly annotated cell types; defines the GAIN niche."
  },
  {
    "type": "cell_identity",
    "id": "smg_duct_cell_aldh1a3_mia",
    "action": "create",
    "title": "Submucosal Gland Duct Cell (ALDH1A3+ MIA+ RARRES1+; trachea-enriched, newly defined in human)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Newly transcriptionally defined human SMG duct cell; smFISH-validated; Velocyto trajectory toward surface epithelium. CCL28, IL-6, PIGR source for GAIN."
  },
  {
    "type": "cell_identity",
    "id": "smg_serous_cell_apr_lpo",
    "action": "create",
    "title": "Submucosal Gland Serous Cell (LPO+; APRIL/TNFSF13-high -> TACI/BCMA B-cell survival niche)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Highest APRIL/TNFSF13, CCL28 and IL-6 in serous SMG; defines GAIN serous-coupled spatial module (cell2location NMF factor 3)."
  },
  {
    "type": "cell_identity",
    "id": "myoepithelial_cell_human_airway",
    "action": "create",
    "title": "Airway Myoepithelial Cell (TP63+ KRT14+ ACTA2+ TAGLN+ CNN1+ DES−; FHOD3+ LAMA1+ NTRK2+; SNRNA-enriched)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Newly annotated in human lung; hybrid basal+muscle program; wraps SMG acini; snRNA-seq-enriched."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_ir_fibro_ccr19_ccr21",
    "action": "create",
    "title": "Immune-Recruiting Fibroblast (IR-fibro; CCL19+ CCL21+; FRC/fDC-like; Peyer's patch germinal-center fibroblast signature)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "New rare fibroblast; localizes to bronchus immune infiltrates; detectable in HLCA; overlaps fibroblastic reticular cell / fDC program."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_pb_fibro_col15a1_entpd1",
    "action": "create",
    "title": "Peribronchial Fibroblast (PB-fibro; COL15A1+ ENTPD1+; FEV1/FVC fGWAS, IPF-enriched, COPD-upregulated)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "New peribronchial fibroblast; fGWAS-linked (logOR 0.53, FDR 0.014); enriched in IPF (Adams 2020 + HLCA); COPD-upregulated genes; surrounds airway epithelium."
  },
  {
    "type": "cell_identity",
    "id": "fibroblast_pc_fibro_col12a1_perichondrial",
    "action": "create",
    "title": "Perichondrial Fibroblast (PC-fibro; COL12A1+ LRG4/6+ FLNB+ FGFR2+; adventitial→chondrocyte trajectory)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "New perichondrial fibroblast around airway cartilage; snRNA-seq-enriched; predicted to give rise to chondrocytes; skeletal-abnormality genes FKBP/FLNB/FGFR2."
  },
  {
    "type": "cell_identity",
    "id": "chondrocyte_human_airway",
    "action": "create",
    "title": "Airway Chondrocyte (ACAN+ CHAD+ COL9A3+ HAPLN1+ CYTL1+; trachea snRNA-seq, absent from HLCA)",
    "cl_id": null,
    "parent": "epithelial_cell",
    "notes": "Newly annotated in human lung; captured from trachea snRNA-seq; absent from integrated HLCA; cartilage support of proximal airways."
  },
  {
    "type": "cell_identity",
    "id": "peripheral_nerve_bundle_lung",
    "action": "create",
    "title": "Peripheral Nerve Bundle Cluster (mSchwann NFASC/NCMAP, nmSchwann NGFR/SCN7A, Endoneurial NAF SOX9+, Perineurial NAF SLC2A1+/ITGA6+)",
    "cl_id": null,
    "parent": "schwann_cell",
    "notes": "4 new clusters in human lung; spatial: endoneurial NAF + Schwann cells inside bundle, perineurial NAF outside; smFISH/Visium/bulk/HPA-validated."
  },
  {
    "type": "cell_identity",
    "id": "perineurial_fibroblast_slc2a1_itga6_lung",
    "action": "create",
    "title": "Perineurial Nerve-Associated Fibroblast (SLC2A1+ ITGA6+; wraps lung nerve bundles, spatial-validation)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "Distinct from endoneurial NAF (SOX9+ OSR2+); external sheath around peripheral nerve bundle."
  },
  {
    "type": "cell_identity",
    "id": "ir_ven_peri_immune_recruiting",
    "action": "create",
    "title": "Immune-Recruiting Venous Perivascular Cell (IR-Ven-Peri; ABCC9+ ICAM1+ CCL19+ CCL21+ CSPG4−)",
    "cl_id": null,
    "parent": "pericyte",
    "notes": "New venous perivascular population; colocalizes with ACKR1+ venous endothelium; analogous to lymph-node PCV perivascular cells; proposed to mediate extravasation into SMG (GAIN)."
  },
  {
    "type": "cell_identity",
    "id": "macro_intermediate_cd14",
    "action": "create",
    "title": "Intermediate Lung Macrophage (CD14+ macrophage markers; putative monocyte→macrophage bridge)",
    "cl_id": null,
    "parent": "macrophage",
    "notes": "New lung macrophage cluster; mixed monocyte/macrophage program; key node in the lung myeloid continuum."
  },
  {
    "type": "cell_identity",
    "id": "macro_alv_mt_stress",
    "action": "create",
    "title": "Alveolar Macrophage Metallothionein-High Stress State (MT1G+ MT1X+ MT1F+; macro-alv-MT)",
    "cl_id": null,
    "parent": "alveolar_macrophage_cd69_resident",
    "notes": "New alveolar macrophage stress state marked by metallothionein genes; putative oxidative/metal-handling state."
  },
  {
    "type": "cell_identity",
    "id": "macro_ccl45_rare_lung",
    "action": "create",
    "title": "Rare CCL45+ Lung Macrophage (CXCL8+ CCL4+ CCL20+; distinguishes from interstitial macrophage)",
    "cl_id": null,
    "parent": "macrophage",
    "notes": "New rare cluster; CXCL8/CCL20 expression distinguishes it from interstitial macrophages; inflammatory chemokine arm."
  },
  {
    "type": "feature",
    "id": "gland_associated_immune_niche_gain",
    "action": "create",
    "title": "Gland-Associated Immune Niche (GAIN) — SMG Serous/Duct → PIGR/CCL28/CCL20/APRIL/IL-6/MHC-II → IgA Plasma Cell Niche",
    "cl_id": null,
    "parent": null,
    "notes": "Central finding of Madissoon 2023: IgA plasma cells specifically colocalize with airway submucosal glands (preferentially serous), driven by PIGR, CCL28→CCR10, CCL20, APRIL/TNFSF13→TACI/BCMA, IL-6, and HLA-II/CD40 antigen presentation; IgA2+ IgG− in SMG by IHC; AICDA+ memory B suggest local class-switch; may be human-specific (absent in C57BL/6 mouse SMG); IgA plasma cells expanded in COVID-19 airways."
  }
]
```