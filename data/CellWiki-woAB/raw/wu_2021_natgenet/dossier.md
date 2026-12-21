# Dossier: Wu et al. 2021 — Single-Cell and Spatially Resolved Atlas of Human Breast Cancers

## 1. Study Design

- **Cohort**: 26 primary, treatment-naïve breast cancers spanning clinical subtypes (11 ER+, 5 HER2+, 10 TNBC). Three normal breast tissues included as comparators (resident cell types show TME-like remodeling programs).
- **Modalities**: 10x Chromium scRNA-seq across all 26 tumors (130,246 cells, 3'/5' v2); CITE-seq (TotalSeq-A, 157 antibodies) on 4 tumors with anchor transfer to the full cohort; Visium ST (55 µm spots) on 6 tumors plus 2 independent TNBC samples. Deconvolution of Visium via Stereoscope against subtype-matched references; external validation via CIBERSORTx/DWLS on METABRIC; InferCNV-based CNV calling; scSubtype classifier; Monocle pseudotime; Garnett annotation; SCTransform/NMF.
- **Cell-type recovery caveats**: Dissociation/encapsulation under-samples adipocytes, mast cells and granulocytes (granulocytes were not recovered). Limited tumor counts per clinical group; pseudotime directionality partly under-validated (n=3).

## 2. High-Level Lineage Taxonomy

Fourteen major tentative cell types: neoplastic and normal epithelial, CAF, PVL, endothelial, lymphatic endothelial, T cells/ILC, myeloid, B cells/plasmablasts, and lymphocyte subsets. Epithelial cells separate by tumor on UMAP; normal breast epithelial cells form patient- and subtype-shared clusters. Neoplastic cells carry subtype-specific CNVs (chr1q gain in luminal; chr5q loss in basal-like). Taxonomy depth: 29 states at mid resolution, 49 at high resolution.

## 3. Neoplastic Cell States

**scSubtype classifier** (PAM50-compatible but with only 4 shared genes — ACTR3B, KRT14, ERBB2, GRB7): Basal_SC (89 genes), HER2E_SC (102), LumA_SC (46), LumB_SC (65). Cell call = highest signature mean; tumor call = majority. Concordance: 100% training (n=10), 66% test; 12/16 agreement with bulk RNA-seq.

- **Basal_SC**: CK5+/KRT14+ (IHC-validated basal pockets even inside ER+ tumors), high proliferation, low DScore.
- **LumA_SC**: high DScore, low proliferation. **LumB_SC** and **HER2E_SC** bridge these poles.
- Case CID4471 (10% neoplastic, lobular) resolved as LumA/LumB mix — the classifier is robust in low-purity tumors.

**Gene modules (7 GMs, 200 genes each)**:
- **GM1** (estrogen response, hypoxia, TNFα, p53, apoptosis): predominantly LumA_SC.
- **GM3** (EMT — VIM, ACTA2; interferon — IFITM1/2/3, IRF1; antigen presentation — B2M, HLA-A/B): TNBC-enriched.
- **GM4** (proliferation: MKI67, PCNA, CDK1, E2F_TARGETS): TNBC-enriched.
- **GM5** (estrogen response): mostly LumB_SC.
- **GM4 and GM3 are mutually exclusive** with negative spatial correlation — proliferative and immune-interfacing states segregate across tissue regions.

## 4. Immune Compartment

**T cells / ILC (18 clusters)**:
- CD4: FOXP3/c2 (Treg; CD25 protein+), CXCL13/c3 (Tfh; CXCL13, IL21, PDCD1), CCR7/c0 (naïve/CM), IL7R/c1 (Th1 Teff-mem).
- CD8: LAG3/c8 (**exhausted**; LAG3+, PD-1+, TIGIT+; highest in TNBC), IFNG/c7 (PDCD1-low, IFNG/TNF-high), ZFP36/c4 (chemokine-expressing).
- Shared: IFIT1/c6 (type 1 IFN signature; ISG15/IFIT1/OAS1; TNBC-enriched), MKI67/c11 (proliferating; TNBC-enriched).
- NK: AREG/c9. NKT: FCGR3A/c10 (αβ TCR + KLRC1/KLRB1/NKG7).
- Dysfunction scores are higher in TNBC for LAG3/c8 and IFNG/c7 CD8 subsets; PD-1–LAG3 and CD27–CD70 receptor–ligand pairs are TNBC-enriched.

**B cells**: two subclusters (naïve, memory), plasmablasts separate; further subclustering driven largely by BCR gene segments.

**Myeloid (13 clusters)**:
- Monocytes: IL1B/c12, S100A9/c8, FCGR3A/c7 (CD16 protein-high).
- DCs: CLEC9A/c3 (cDC1), CD1C/c11 (cDC2), IRF7/c4 (pDC), **LAMP3/c0** (mature/mregDC — a first report for breast cancer; CD274/PDCD1LG2 RNA-high).
- Macrophages: CXCL10/c9 ("M1-like"; PD-L1/PD-L2 RNA+, spatiotemporally correlated with CD8 T cells in invasive cancer/stroma niches), EGR1/c10, SIGLEC1/c5 ("M2-like").
- **LAM1: FABP5/c1** and **LAM2: APOE/c2** — novel lipid-associated macrophage states comprising 30–40% of myeloid cells; TREM2+ with FABP5 or APOE, CCL18+, lipid/fatty-acid metabolism, and CITE-seq-confirmed PD-L1/PD-L2 protein+.
  - LAM1 is reduced in HER2+; its signature associates with worse survival in METABRIC.
  - LAM1 and LAM2 are spatially **mutually exclusive** (modest negative correlation); LAM2 correlates positively with CD4/CD8 T-cell co-localization and PD-L1–PD-1 / PD-L2–PD-1 interaction potential.

## 5. Stromal / Endothelial Compartment

**CAF (PDGFRA+ COL1A1+)** — five states (s1–s5), pseudotime-ordered:
- **s1 (MSC-like iCAF)**: ALDH1A1, KLF4, LEPR, CXCL12, C3 — complement/chemoattraction; spatially dispersed; co-localizes with naïve/memory B cells and CD4/CD8 T cells.
- **s2**: intermediate iCAF-like state.
- **s4, s5 (myCAF-like)**: ACTA2 (αSMA), TAGLN, FAP, COL1A1; ECM-pathway-enriched; enriched in invasive cancer regions; s5 carries the pancreatic myCAF signature; myCAFs correlate with CD8 infiltration.
- **No apCAF signature** — CD74, CLU, CAV1 are broadly stromal, not a discrete apCAF state.
- CAF–lymphocyte ligand–receptor pairs: CXCL12/CXCL14–CXCR4, CXCL10–CXCR3, TGFB1/TGFB3–TGFBR2, LTB–LTBR, TNFSF14–LTBR, LTB–CD40, VTCN1(B7H4)–BTLA.

**PVL (perivascular-like)**: MCAM/CD146+, ACTA2+, PDGFRB+; CITE-seq CD90(THY1)+, CD49a+, CD49d+.
- s1: PDGFRB, ALDH1A1, CD44, CSPG4, RGS5, ICAM1, VCAM1, ITGB1.
- s2: RGS5, CD248, THY1 — branching/normal-muscle-like.
- s3: contractile MYH11+/ACTA2+ smooth muscle state, historically mis-assigned as CAF by αSMA IHC.

**Endothelial**: PECAM1+/CD31+ CD34+; s1 stalk/venular (ACKR1, SELE, SELP, ICAM1, VCAM1, HLA-DRA), s2 tip-like (DLL4, RGS5, ESM1), s3 angiogenic (DLL4, CXCL12, VEGFC). Stalk–tip states are interconvertible. **Lymphatic EC** is LYVE1+.

Resident-like stromal/vascular states (CAF s1/s4/s5, PVL, EC states) are conserved across clinical subtypes and found in normal breast tissue.

## 6. Ecotypes (METABRIC Deconvolution)

Nine METABRIC ecotypes (E1–E9) were re-defined from the Wu cellular-state proportions:
- E1, E5, E6, E8, E9: predominantly luminal. **E2** is LumA/normal-like-dominant, enriched in mesenchymal/endothelial states (Endo-CXCL12+, Endo-ACKR1+, CAF s1 MSC/iCAF), depleted for cycling cells — best prognosis. **E3**: Basal_SC, Cycling, Luminal_Progenitor enriched, Basal PAM50, int-cluster 10, poor 5-year survival. **E4**: immune-rich (exhausted CD8 LAG3/c8, Th1 IL7R/c1, central-memory CCR7/c0 CD4) — includes HER2E/basal-like tumors but out-performs E7. **E7**: HER2E_SC enrichment, ERBB2-amplified, int-cluster 5, poor prognosis.
- Ecotypes are not simple surrogates for PAM50 or genomic int-clusters — they are driven by stromal/immune composition.

## 7. Marker Summary Table

| Lineage | Core markers | Note |
|---|---|---|
| Neoplastic basal | CK5, KRT14, MKI67 high | Basal_SC, IHC-validated |
| Neoplastic luminal | ESIG/ER program, low proliferation | LumA_SC vs LumB_SC |
| CAF | PDGFRA, COL1A1; FAP, αSMA for myCAF | 5 states (s1–s5) |
| PVL | MCAM/CD146, PDGFRB, ACTA2, CD90 | 3 states (s1–s3) |
| EC | PECAM1, CD34; ACKR1, DLL4, ESM1 | 3 states |
| LAM | TREM2, FABP5 (LAM1), APOE (LAM2), CCL18 | PD-L1/PD-L2 protein+ |
| Mac CXCL10 | CXCL10 | PD-L1/PD-L2 RNA+; T-cell colocalized |
| DC LAMP3 | LAMP3 | mature/mregDC-like |

## 8. Key Assays and Analytic Framework

scRNA-seq (10x v2 3'/5'); CITE-seq (TotalSeq-A, 157 antibodies on 4 tumors + anchor transfer); Visium ST (Stereoscope deconvolution, subtype-matched reference); CIBERSORTx/DWLS external validation; InferCNV; scSubtype classifier; Monocle pseudotime; Garnett annotation; SCTransform/NMF for ST. Spatial mapping shows myCAFs invasive-region-enriched, iCAFs dispersed, LAM1/LAM2 at invasive regions (LAM2 also high-stroma/adipose/lymphocyte areas), and GM4/GM3 mutually exclusive.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "wu2021_human_breast_cancer_sc_spatial_atlas",
    "action": "create",
    "title": "Human Breast Cancer Single-Cell + Spatially Resolved Atlas (Wu 2021; 26 tumors, 130,246 cells, CITE-seq, Visium, METABRIC ecotypes)",
    "cl_id": null,
    "parent": null,
    "notes": "Cohort: 26 treatment-naïve primary breast cancers (11 ER+, 5 HER2+, 10 TNBC) + 3 normal breast; 10x scRNA-seq all tumors, CITE-seq (157 antibodies) on 4 tumors with anchor transfer, Visium ST on 6 tumors; Stereoscope/CIBERSORTx/DWLS deconvolution to METABRIC; InferCNV, scSubtype, Monocle, Garnett. Caveats: adipocytes/mast cells/granulocytes underrepresented (no granulocytes recovered)."
  },
  {
    "type": "feature",
    "id": "scsubtype_neoplastic_classifier_basal_her2e_luma_lumb",
    "action": "create",
    "title": "scSubtype — Single-Cell Neoplastic Subtype Classifier (Basal_SC 89g / HER2E_SC 102g / LumA_SC 46g / LumB_SC 65g; PAM50-compatible, 4 shared genes)",
    "cl_id": null,
    "parent": null,
    "notes": "Call = highest mean signature score per cell; tumor subtype = majority cell call. 100% concordance in training (n=10), 66% in test; 12/16 agreement with bulk RNA-seq. Only 4 overlap with PAM50 (ACTR3B, KRT14, ERBB2, GRB7). Resolves low-purity lobular tumors (CID4471, 10% neoplastic → LumA/LumB mix)."
  },
  {
    "type": "feature",
    "id": "neoplastic_expression_modules_gm1_gm3_gm4_gm5",
    "action": "create",
    "title": "Seven Neoplastic Gene Modules (200 genes each; GM1 estrogen/hypoxia/TNFα/p53/apoptosis; GM3 EMT+IFN+antigen-presentation; GM4 proliferation; GM5 estrogen)",
    "cl_id": null,
    "parent": null,
    "notes": "GM1 predominantly LumA_SC; GM3 (VIM, ACTA2, IFITM1/2/3, IRF1, B2M, HLA-A/B) TNBC-enriched; GM4 (MKI67, PCNA, CDK1, E2F targets) TNBC-enriched; GM5 mostly LumB_SC. GM3 and GM4 are mutually exclusive with negative spatial correlation."
  },
  {
    "type": "cell_identity",
    "id": "macro_cxcl10_breast_tam_pdl1_tcell_colocalized",
    "action": "update",
    "title": "CXCL10+ M1-Like Tumor-Associated Macrophage (breast; PD-L1/PD-L2 RNA+, spatially correlated with CD8 T cells in invasive cancer/stroma/TIL niches)",
    "cl_id": "CL:0000235",
    "parent": "macro_cxcl10_tumor_restricted",
    "notes": "Wu 2021 myeloid cluster Mac: CXCL10/c9; CD274/PDCD1LG2 RNA-high; positive Visium spatial correlation with CD8 T cells; 'M1-like' TAM program."
  },
  {
    "type": "cell_identity",
    "id": "lam1_fabp5_lipid_associated_macrophage",
    "action": "create",
    "title": "Lipid-Associated Macrophage LAM1 (FABP5+ TREM2+ APOE+ CCL18+; 30–40% of breast myeloid cells; lipid/fatty-acid metabolism; PD-L1/PD-L2 protein+)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Novel breast-cancer LAM state (c1); lower in HER2+ tumors; LAM1 signature associates with worse survival in METABRIC; spatially mutually exclusive with LAM2 (modest negative correlation)."
  },
  {
    "type": "cell_identity",
    "id": "lam2_apoe_lipid_associated_macrophage",
    "action": "create",
    "title": "Lipid-Associated Macrophage LAM2 (APOE+ TREM2+ FABP5+ CCL18+; 30–40% of breast myeloid cells; PD-L1/PD-L2 protein+; co-localized with CD4/CD8 T cells)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Novel breast-cancer LAM state (c2); spatially mutually exclusive with LAM1; positively correlates with CD4+/CD8+ T-cell co-localization and PD-L1–PD-1 / PD-L2–PD-1 interaction potential; localized to invasive regions, high-stroma/adipose/lymphocyte zones."
  },
  {
    "type": "cell_identity",
    "id": "caf_msc_like_icaf_s1_aldh1a1_cxcl12",
    "action": "create",
    "title": "MSC-Like Inflammatory CAF (s1) — ALDH1A1+ KLF4+ LEPR+ CXCL12+ C3+ PDGFRA+ COL1A1+; complement/chemoattraction; dispersed",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Wu 2021 CAF state s1; co-localizes with naïve/memory B cells and CD4/CD8 T cells; ligand–receptor pairs CXCL12/CXCL14–CXCR4, CXCL10–CXCR3, TGFB1/TGFB3–TGFBR2, LTB–LTBR, TNFSF14–LTBR, LTB–CD40, VTCN1–BTLA."
  },
  {
    "type": "cell_identity",
    "id": "caf_mycaf_s4_s5_acta2_tagln_fap",
    "action": "create",
    "title": "Myofibroblastic CAF (s4/s5) — ACTA2 (αSMA)+ TAGLN+ FAP+ COL1A1+; ECM pathways; invasive-region-enriched; s5 carries pancreatic myCAF signature",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Wu 2021 CAF states s4/s5; correlate with CD8 T-cell infiltration; enriched in invasive cancer regions by Visium; myCAF-like program; no distinct apCAF signature (CD74, CLU, CAV1 are broad stroma)."
  },
  {
    "type": "cell_identity",
    "id": "pvl_perivascular_like_mcam_cd146_pdgfrb",
    "action": "create",
    "title": "Perivascular-Like (PVL) Cell (MCAM/CD146+ ACTA2+ PDGFRB+; s1 PDGFRB/ALDH1A1, s2 RGS5/CD248/THY1, s3 contractile MYH11+ smooth-muscle state; CD90+ CD49a+ CD49d+ by CITE-seq)",
    "cl_id": "CL:0000669",
    "parent": "pericyte",
    "notes": "Wu 2021 PVL lineage with 3 states; s3 (MYH11+ ACTA2+) is contractile smooth-muscle-like and historically misclassified as CAF by αSMA IHC; cycling PVL (MKI67+) also present."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_ackr1_dll4_stalk_tip_s1_s2_s3",
    "action": "create",
    "title": "Tumor Endothelial States (s1 stalk/venular ACKR1+ SELE+ SELP+ ICAM1/VCAM1+ HLA-DRA+; s2 tip-like DLL4+ RGS5+ ESM1+; s3 angiogenic DLL4+ CXCL12+ VEGFC+)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Wu 2021 breast EC states (PECAM1/CD31+ CD34+); stalk–tip transitions dynamic/interconvertible; states conserved across clinical subtypes and present in normal breast; separate LYVE1+ lymphatic EC population."
  },
  {
    "type": "cell_identity",
    "id": "dc_lamp3_mregdc_breast_pdl1_pdl2",
    "action": "update",
    "title": "LAMP3+ Mature Dendritic Cell (mregDC; breast cancer c0; LAMP3-high, CD274/PDCD1LG2 RNA-high, PD-L1/PD-L2 protein+)",
    "cl_id": "CL:0001002",
    "parent": "lamp3_dendritic_cell",
    "notes": "Wu 2021 myeloid cluster DC: LAMP3/c0; first report in breast cancer scRNA-seq; mregDC-like with high PD-L1/PD-L2 expression; CITE-seq-validated."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_exhausted_lag3_pd1_tigit_breast",
    "action": "create",
    "title": "Exhausted CD8+ T Cell LAG3/c8 — LAG3+ PDCD1 (PD-1)+ TIGIT+; highest in TNBC; top dysfunction score; LAG3–PD-1 and CD27–CD70 receptor–ligand enriched",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Wu 2021 T-cell cluster CD8: LAG3/c8; TNBC-enriched; higher dysfunction score than IFNG/c7; contrasted with PDCD1-low IFNG/c7 effector-memory-like subset."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_cxcl13_tfh_il21_breast",
    "action": "update",
    "title": "CXCL13+ Tfh CD4+ T Cell (CXCL13+ IL21+ PDCD1+; breast cancer c3)",
    "cl_id": "CL:0002038",
    "parent": "cd4_t_cell",
    "notes": "Wu 2021 T-cell cluster CD4: CXCL13/c3, distinct from FOXP3/c2 Treg and CCR7/c0 naïve/CM and IL7R/c1 Th1 effector-memory."
  },
  {
    "type": "feature",
    "id": "metabric_ecotype_cellular_composition_classes_e1_e9",
    "action": "create",
    "title": "METABRIC Ecotypes E1–E9 — Cellular-State Composition Classes (E2 best prognosis; E3 poor basal/cycling; E4 immune-rich better than E7 HER2E) — not simple PAM50 surrogates",
    "cl_id": null,
    "parent": null,
    "notes": "Derived from Wu ecotypes mapped to METABRIC. E2: LumA/normal-like with mesenchymal (Endo-CXCL12+, Endo-ACKR1+, CAF s1) and low cycling — best prognosis. E3: Basal_SC/Cycling/Luminal_Progenitor enriched, int-cluster 10, poor 5-year survival. E4: immune-rich (exhausted CD8 LAG3/c8, Th1 IL7R/c1, central-memory CCR7/c0 CD4), out-performs E7. E7: HER2E_SC-enriched, ERBB2-amplified, int-cluster 5, poor prognosis."
  }
]
```