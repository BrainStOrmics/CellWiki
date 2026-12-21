# CellWiki v3 Dossier — Ren et al. (2021), *Cell*

**Reference:** Ren, X., et al. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. *Cell*. DOI: 10.1016/j.cell.2021.01.053

---

## 1. Study Design & Dataset Architecture

- **Consortium:** Single Cell Consortium for COVID-19 in China (SC4); 39 institutes/hospitals.
- **Scale:** 284 samples from 196 individuals (171 COVID-19 patients + 25 healthy controls); **1,462,702 high-quality cells**; 64 cell clusters; mean 4,835 UMIs / 1,587 genes per cell.
- **Patient stratification:** Control; Mild/Moderate (Progression vs Convalescence); Severe/Critical (Progression vs Convalescence); death cases for plasma cytokine validation.
- **Sample types:** 249 PBMC (with/without B or T sorting), 12 BALF, 22 sputum, 1 PFMC; 7 patients with matched BALF + PBMC.
- **Platforms:** 10x Genomics 5′ (GEX + TCR/BCR) and 3′ for a subset; kallisto/bustools for GEX, CellRanger for V(D)J. Accession **HRA001149**.
- **Statistics:** ANOVA adjusted for technical covariates (fresh vs frozen; days post-onset); two-sided unpaired Wilcoxon; one-sided Wilcoxon for sex differences; Mann-Whitney for subtype-versus-rest hyper-inflammatory calling; RO/E (observed/expected ratio) for tissue/group preference; CSOmap 2D pseudo-space for ligand–receptor interaction potential; STARTRAC for TCR/BCR state transition; RNA velocity for B-cell trajectory.

## 2. SARS-CoV-2 Viral RNA Detection

- **3,085 viral-RNA+ cells total**; detected **only in BALF (6/12 samples) and sputum (2/22)**, never in PBMC or PFMC.
- Viral-RNA+ cells span **ciliated, secretory, and squamous epithelium**, plus **neutrophils, macrophages, plasma B cells, T cells, NK cells** — immune cells harbored more viral RNA sequences than epithelial cells.
- **AT2 cells rare in BALF; no detectable SARS-CoV-2 RNA** — failed to confirm AT2 as the infection site in this dataset.
- **ACE2 / TMPRSS2** expressed in a subset of epithelial cells only; **not expressed in immune cells**.
- **BSG (CD147)** and **TFRC** correlate with viral RNA load across cell types (macrophage BSG R=0.522, p=2.51×10⁻²⁵; secretory ACE2 R=0.803, p=1.24×10⁻¹⁴; ciliated BSG R=0.659).
- **3′-enriched detection gradient** along the SARS-CoV-2 genome on both 10x 5′ and 3′ libraries → evidence of subgenomic transcription and presence of both + and − strands.
- **IHC validation:** SARS-CoV-2 spike protein detected in **CD3+ T cells** in lung tissue of a severe patient.
- **ISGs** (IFIT1/3/5, IFITM1/3, ISG15, IFI44, IFI6, IFI16, IFI35) elevated in virus+ immune and epithelial cells vs virus− counterparts; **positive viral-load–ISG correlation** across most cell types.
- **Platform caveat:** detection rates differ 10x 5′ vs 3′ (N > ORF8/M/ORF3a > ORF1ab/S); maximum ~6% for N — negative calls do **not** exclude infection.

## 3. Peripheral Blood (PBMC) Cell-Type Remodeling

| Compartment | Direction in severe progression | Key markers / notes |
|---|---|---|
| Megakaryocytes (`Mega`) | ↑ (median ~2%, max ~15%) | PPBP, PF4, PF4V1, PDGFA, TGFB1, TNFSF4; PPBP **decreased** vs controls → **loss of function after activation**; IL1B+ |
| `Mono_c1-CD14-CCL3` | ↑↑ | CCL3^hi, TNF^hi, IL1RN^hi, IL1B, CXCL8, CXCL2, CCL4, HBEGF, IL18 — **dominant cytokine-storm candidate** |
| `Mono_c2-CD14-HLA-DPB1` | ↑ (older convalescent) | HLA-DPB1 |
| `Mono_c3-CD14-VCAN` | ↑ (progression + convalescent) | VCAN |
| `B_c05-MZB1-XBP1` | ↑↑ (can reach 15% of PBMC) | XBP1, POU2AF1, PRDM1, IRF4; IGHA1 40%, IGHG1 28%, IGHA2 14%, IGHG2 12%, IGHM 5% |
| `B_c06-MKI67` | ↑ | MKI67-high plasmablast; clonotypes shared with plasma cells |
| `B_c03-CD27-AIM2` | ↑ | CD27, CD80, AIM2 — second major source of plasma cells |
| `DC_c4-LILRA4` (pDC) | ↓ (progression + convalescence) | DCs overall decreased |
| `Neu_c3-CST7` | ↑ | CST7; associated with age + severity + stage |
| `T_CD8_c01-LEF1` | ↓ (naive) | strongest age association among T cells (Spearman R=−0.52, p=8.678×10⁻¹²) |
| γδ T `T_gdT_c14-TRDV2` | ↓ severe | TRDV2 |
| MAIT `T_CD8_c09-SLC4A10` | ↓ severe; *increased in progression-severe* per composition table | SLC4A10; TCR diversity vs age R=−0.54 |
| `T_CD8_c08-IL2RB` | ↓ | TYROBP, KLRF1, CD247, IL2RB |
| `T_CD8_c05-ZNF683` | ↓; TCR diversity decline with age (R=−0.31) | Hobit-like tissue-associated |
| `T_CD8_c02-GPR183` | ↓; TCR diversity reduced in severe | sex-associated |
| `T_CD4_c02-AQP3` | ↓; TCR diversity reduced in severe | AQP3 |
| `T_CD4_c08-GZMK-FOS^high` | ↑ in progression-severe list / ↓ per proportion table; sex-associated (F 3.8 vs M 3.5, p=0.0465) | GZMK, FOS, CD40LG, LTB |
| Proliferative CD4 `T_CD4_c13-MKI67-CCL5^low` | ↑, peak severe progression | MKI67^hi, SELL^hi, CCL5^low |
| `T_CD4_c14-MKI67-CCL5^high` | proliferative | SELL^low, CCL5^high |
| `T_CD4_c04-ANXA2` | ↓ (source of proliferative CD4); sex-associated (F 0.47 vs M 0.28, p=0.019) | ANXA2 |
| Proliferative CD8 `T_CD8_c10-MKI67-GZMK` | increased in severe (esp. convalescence); listed as decreased in progression-severe | STMN1, HMGB2, MKI67, GZMK |
| `T_CD8_c11-MKI67-FOS`, `T_CD8_c12-MKI67-TYROBP` | ↑ | proliferative CD8 states |
| Overall | **B cells ↑; T cells and DCs ↓ (lymphopenia); NK no significant change** | |

- **Age associations:** aged patients enriched in severe groups; TCR diversity negatively associated with age (e.g., `T_CD8_c01-LEF1` R=−0.50, p=8.2×10⁻¹¹; `T_CD8_c09-SLC4A10` R=−0.54, p=1.26×10⁻¹²); TCR diversity generally higher in females and younger individuals and lower in severe vs moderate during progression.
- **Covariate caveats:** frozen controls have higher baseline cluster frequencies than fresh (~8.2 vs ~5.8); sampling-day correlations are mostly non-significant after adjustment (only `B_c05-MZB1-XBP1` nominal R=−0.28, p=0.0011, not surviving ANOVA).

## 4. BCR / TCR Repertoire Findings

- **Very limited BCR clonotype sharing** across patients (4 clonotypes in 2 patients); only 1 non-clonal BCR matched a 1,505-antibody SARS-CoV-2 compendium → **weak selective pressure** on BCR somatic evolution.
- **Biased VDJ usage** vs healthy controls; random forest classifier AUC up to **0.85**; top-20 discriminatory VDJ combinations include **14 verified neutralizing antibodies**; published neutralizing Abs biased to **IGHV3 (esp. IGHV3-53, >40 Abs) and IGHV1**.
- **B-cell trajectory:** `B_c03-CD27-AIM2` → `B_c05-MZB1-XBP1` supported by RNA velocity; STARTRAC state-transition confirms clonal continuity (clones >5 cells).

## 5. Respiratory Tract (BALF / Sputum) — Viral+ Epithelial and Immune Cells

- **Squamous epithelial virus+ vs virus− DEGs:** upregulated NT5E, CLCA4, SULT2B1, TGM1, FOXQ1, KRT6A, APOBEC3A, DSG3, PPARA, SPRR1B, ANXA1 + ISGs; virus− enriched SPRR2A/D, SCGB3A1, SERPINB3, MUC21, MSMB, FTH1. Enriched pathways: **cell junction organization/assembly (top), response to virus, type I IFN, hypoxia, IFN-γ, IL-1 response**.
- **Ciliated epithelial** show far fewer DEGs; only **50 genes shared across all three epithelial types** (squamous-unique 750; secretory-unique 551; ciliated-unique 197).

### CSOmap pseudo-space & niche
- **Virus+ ciliated cells:** lower self-interaction, dispersed to outer pseudo-space (airway-equivalent) → resembles **epithelial denudation**; no significant immune interaction.
- **Virus+ squamous cells:** enhanced self-interaction (self-distance median ~11 vs ~15, p=4.5×10⁻²⁰); interactions with neutrophils and macrophages in severe patients via:
  - **ANXA1–FPR1** (30.69% of virus+ squamous–neutrophil; 14.60% with macrophage)
  - **S100A9–TLR4** (24.45% neutrophil; 44.16% macrophage)
  - **S100A8–TLR4** (6.41% neutrophil; 11.39% macrophage)
  - ANXA1–DYSF (7.43%), IL1RN–IL1R2 (5.17%), ANXA1–FPR2 (7.89%)
- **Virus+ secretory cells** interact with neutrophils/macrophages in **moderate** patients via **SCGB3A1–MARCO** (subdued in severe due to MARCO downregulation).
- Immune cells with highest interaction potential to virus+ squamous are themselves more frequently viral-RNA+ (paired boxplot: virus+ neutrophil median 29 vs 2; virus+ macrophage median 100 vs 2).

## 6. Hyper-Inflammatory Subtypes & Cytokine-Storm Candidates

**Calling rule:** Seurat `AddModuleScore` for **cytokine score** (curated list, Table S6) and **inflammatory score** (MSigDB `HALLMARK_INFLAMMATORY_RESPONSE`); single-tailed Mann-Whitney per subtype vs all others, **p < 0.0001 in BOTH scores**.

### PBMC — 7 dual-positive subtypes
`Mono_c1-CD14-CCL3` (highest in severe progression), `Mega`, `Mono_c2-CD14-HLA-DPB1`, `Mono_c3-CD14-VCAN`, `T_CD4_c08-GZMK-FOS^high`, **`T_CD8_c06-TNF` (IFNG-specific)**, `T_CD8_c09-SLC4A10`.

### PBMC — 8 cytokine-score-only subtypes
`T_CD8_c08-IL2RB`, `T_CD4_c11-GNLY`, `NK_c01-FCGR3A`, `T_CD8_c05-ZNF683`, `T_CD8_c04-COTL1`, `T_CD8_c07-TYROBP`, `T_CD8_c03-GZMK`, `T_gdT_c14-TRDV2` (pan-cytokine module: IGF1, TXLNA, SCYL1, IL16, VEGFB, MIF, CCL5, IL32; XCL1/XCL2 high in NK_c01).

### BALF — 5 dual-positive subtypes
`Macro_c2-CCL3L1` (CCL8, CXCL10, CXCL11, IL6 medium, IL1RN^hi, TNFSF10^hi; CCR2/IL1R2 reception); `Mono_c1-CD14-CCL3` (IL1B, CCL20, CXCL2/3, CCL3/4, HBEGF, TNF, IL18; CCR5+); `Mono_c2-CD14-HLA-DPB1`; `Mono_c3-CD14-VCAN`; **neutrophils** (TNFSF13B, CXCL8, FTH1, CXCL16, OSM, VEGFA). **No BALF CD4/CD8 T cells or epithelial cells show elevated scores** — a blood-restricted T-cell cytokine program.

### State enrichment & patient subtyping
- Progression-severe: `Mono_c1`, `T_CD8_c09`, `T_CD8_c06`, `Mono_c3` high; `Mega`, `T_CD4_c08` low. Convalescence-severe: `Mono_c3` high; `Mono_c1`/`Mono_c2` medium.
- Patients stratified by `Mono_c1-CD14-CCL3` and `Mega` enrichment (>0.5 scaled ratio): **neither 42.1%, Mono 34.2%, both 15.8%, Mega 7.9%**; "both"/"Mono" groups have significantly higher cytokine and inflammatory scores.
- Age correlations: `Mono_c1` proportion and CXCL8 expression vs age in progression (p<0.0005; p<0.008); `Mono_c2`/`Mono_c3` vs age in convalescence (p<2×10⁻⁵; p<0.0002); **PPBP in Mega not age-correlated** (loss-of-function is not age-dependent); `IFNG` in `T_CD8_c06` correlates with age in progression (p<0.05). No analogous age-dependent cytokine expression in influenza (Lee 2020, Scanpy `ingest`).

### Plasma protein validation (19 paired patients)
- Elevated in severe: **IL1B, TNF, IL-6, CCL3** (scRNA-seq and plasma concordant).
- Plasma concentrations: TNF 60→90 pg/mL (p=3.67×10⁻⁵ convalescence; p=0.0006 severe; p=0.0009 death); IFNG 20→32→52→55 pg/mL (p=6.4×10⁻⁵; 0.017; 0.00057).

## 7. Lung–Blood Cytokine Crosstalk Network

- **Severe-gained PBMC interactions:** Mega IL1B → Mono/Macro IL1R2 (scores 9.2–25.0, highest); CCL5–CCR5; IL16–KCNA3/ADRB2 (Mono → Mega); IL10–IL10RA/RB (Mono_c2/c3); Mono_c1/c2/c3 IL1R2–IL1R2 (5.0–8.0).
- **Severe-gained BALF interactions:** CCL2–CCR2, CCL3L1–CCR5, CCL7–CCR2/CCR5, CCL13–CCR5, CCL4–CCR2 — highest scores Macro_c2 CCL7–Mono_c1 CCR5 (45.0), CCL13–CCR5 (37–42), CCL2–CCR5 (34–35).
- **PBMC internal interaction is far lower than BALF** except Mega → Mono_c1 via IL1B. Cross-compartment hubs: **CCL3, IL1B, CXCL16, IL1R2, CCR5, CCL3L1**.
- **Schematic:** lung neutrophils (TNFSF10/13B, CXCL8, FTH1, CXCL16, OSM, TNFSF14, CCL4L2), monocytes (IL1B, CCL20, CXCL2/3, CCL3/4, TNF; CCR5+), macrophages (S100A8/9, ANXA1, CCL8, CXCL10/11, IL6, IL1RN, TNFSF10; IL1R2+) — **IL1RN moves from lung → blood**; blood monocytes (CXCL8, IL6, IL1B, TNF, IL1RN, CCL3), megakaryocytes (TGFB1, TNFSF4, PF4, FTH1; KCNA3+), T cells (IFNG, TNFSF8, LTB).

## 8. Systemic Inflammation Markers

- **S100A8/S100A9** markedly upregulated in almost all BALF and PBMC clusters in severe progression — including T, B, NK and DC — attributed mainly to **megakaryocytes and monocytes**.
- **ANXA1 / FPR1** upregulated in multiple PBMC types in severe (except MAIT and γδ T cells) but **downregulated in most BALF immune clusters** in severe vs moderate.
- **TLR4** unchanged in PBMC, downregulated in certain BALF monocyte/macrophage subsets in severe.

## 9. Key Caveats

- Viral RNA detection is low-rate (≤6% for N) and platform-dependent; negative calls do not exclude infection.
- AT2 cells too rare in BALF to assess infection status.
- Fresh vs frozen PBMC processing alters baseline cluster proportions; within-batch comparisons required (Fig S3D–G).
- Sampling-day confounders largely non-significant after covariate adjustment.
- Pearson regressions excluded dropout/zero-expression points, which may bias correlation estimates upward.
- STARTRAC presented only for clones >5 cells (diversity caveat).

---

```json entity-manifest
[
  {"type": "context", "id": "covid19_sc4_single_cell_atlas_ren2021", "action": "create", "title": "SC4 COVID-19 Single-Cell Atlas (Ren 2021; 1.46M cells, 284 samples, PBMC/BALF/sputum)", "cl_id": null, "parent": null, "notes": "Single Cell Consortium for COVID-19 in China; 196 individuals (171 COVID-19 + 25 controls); 249 PBMC, 12 BALF, 22 sputum, 1 PFMC; 10x 5' GEX+TCR/BCR and 3'; 64 clusters; accession HRA001149. Host context for all viral-RNA, hyper-inflammatory, and lung-blood crosstalk entities."},
  {"type": "cell_identity", "id": "mono_cd14_il1b_cytokine_storm", "action": "create", "title": "CD14+ CCL3hi IL1B+ Hyper-Inflammatory Monocyte (Mono_c1-CD14-CCL3; cytokine-storm hub)", "cl_id": "CL:0000576", "parent": "monocyte", "notes": "Mono_c1-CD14-CCL3. CCL3^hi, TNF^hi, IL1RN^hi, IL1B, CXCL8, CXCL2, CCL4, HBEGF, IL18; CCR5+ in BALF. Dual cytokine+inflammatory score (p<0.0001). Highest in severe progression; proportion and CXCL8 correlate with age (p<0.0005 / p<0.008); dominant cytokine-storm candidate; IL1B donor to IL1R2+ macrophages."},
  {"type": "cell_identity", "id": "mono_cd14_hladpb1", "action": "create", "title": "HLA-DPB1+ CD14+ Monocyte (Mono_c2-CD14-HLA-DPB1, older-convalescent-enriched)", "cl_id": "CL:0000576", "parent": "monocyte", "notes": "Mono_c2-CD14-HLA-DPB1. HLA-DPB1-high; broadly distributed; hyper-inflammatory dual-positive; higher proportion in older convalescent patients (age association p<2e-5 in convalescence); IL10/IL16 ligand donor to Mega (KCNA3/ADRB2)."},
  {"type": "cell_identity", "id": "mono_cd14_vcan", "action": "create", "title": "VCAN+ CD14+ Monocyte (Mono_c3-CD14-VCAN, convalescent-enriched)", "cl_id": "CL:0000576", "parent": "monocyte", "notes": "Mono_c3-CD14-VCAN. VCAN-high; enriched in progression-severe and convalescence-severe; age correlation in convalescence (p<0.0002); high IL1R2 ligand interaction scores with BALF Macro_c2 IL1R2 (>45)."},
  {"type": "cell_identity", "id": "megakaryocyte", "action": "create", "title": "Megakaryocyte (PBMC Mega; PPBP/PF4/TGFB1/TNFSF4; IL1B+ cytokine-storm source)", "cl_id": "CL:0000556", "parent": "myeloid_cell", "notes": "Mega cluster. PPBP, PF4, PF4V1, PDGFA, TGFB1, TNFSF4, FTH1; PPBP DECREASED vs healthy (loss of function after activation), not age-dependent (p>0.7). IL1B+ donor to IL1R2+ mono/macrophage; elevated in severe progression (median ~2%, max ~15%). S100A8/A9 contributor to systemic inflammation. Mega+ or Mono_c1+ subgroups have higher inflammatory scores."},
  {"type": "cell_identity", "id": "b_plasma_mzb1_xbp1", "action": "create", "title": "MZB1+ XBP1+ Plasma B Cell (B_c05-MZB1-XBP1; severity-associated)", "cl_id": "CL:0000786", "parent": "plasma_cell", "notes": "B_c05-MZB1-XBP1. XBP1, POU2AF1, PRDM1, IRF4 high; IGHA1 40%, IGHG1 28%, IGHA2 14%, IGHG2 12%, IGHM 5%. Can reach 15% of PBMC in severe patients (others <3%); robust to fresh/frozen and sampling day; RNA-velocity-supported transition from B_c03-CD27-AIM2; viral-RNA+ in BALF (BSG-viral load R=0.279; IFIT1 R=0.45)."},
  {"type": "cell_identity", "id": "b_plasmablast_mki67", "action": "create", "title": "MKI67+ Plasmablast (B_c06-MKI67; elevated in severe PBMC)", "cl_id": "CL:0000980", "parent": "plasma_cell", "notes": "B_c06-MKI67. MKI67-high proliferative plasmablast; elevated in severe PBMC; shares most BCR clonotypes with plasma cells."},
  {"type": "cell_identity", "id": "b_memory_cd27_aim2", "action": "create", "title": "CD27+ AIM2+ Memory B Cell (B_c03-CD27-AIM2; plasma-cell precursor)", "cl_id": "CL:0000787", "parent": "b_cell", "notes": "B_c03-CD27-AIM2. CD27, CD80, AIM2, GRIP2, COCH high; increased in PBMC; second major source of plasma cells; RNA-velocity trajectory toward B_c05-MZB1-XBP1; large clonotype sharing with plasma/plasmablasts."},
  {"type": "cell_identity", "id": "pdc_lilra4", "action": "create", "title": "LILRA4+ Plasmacytoid Dendritic Cell (DC_c4-LILRA4; depleted in severe COVID-19)", "cl_id": "CL:0000784", "parent": "dendritic_cell", "notes": "DC_c4-LILRA4. LILRA4+ pDC; DECREASED in severe COVID-19 (progression and convalescence), irrespective of processing or sampling day; part of overall DC depletion."},
  {"type": "cell_identity", "id": "neutrophil_cst7", "action": "create", "title": "CST7+ Neutrophil (Neu_c3-CST7; age- and severity-associated)", "cl_id": "CL:0000775", "parent": "neutrophil", "notes": "Neu_c3-CST7. Largest PBMC neutrophil cluster; CST7+, SARS-CoV-2 RNA+ in BALF (BSG-viral load R=0.2); hyper-inflammatory in lung (TNFSF13B, CXCL8, FTH1, CXCL16, OSM, VEGFA); associated with age, severity, and stage after covariate correction; receives ANXA1-FPR1 and S100A9-TLR4 signals from virus+ squamous cells."},
  {"type": "cell_identity", "id": "t_cd8_tnf_ifng", "action": "create", "title": "TNF+ IFNG+ CD8+ T Cell (T_CD8_c06-TNF; cytokine-score-specific IFNG producer)", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "T_CD8_c06-TNF. TNF^hi, CCL4^hi, IFNG^hi (the ONLY PBMC subtype with specific IFNG enrichment); dual cytokine+inflammatory score; elevated in severe progression; IFNG expression correlates with age in progression (p<0.05); plasma IFNG elevated (20->52-55 pg/mL in severe/death); paralled IFNG elevation in influenza."},
  {"type": "cell_identity", "id": "t_cd8_mait_slc4a10", "action": "create", "title": "SLC4A10+ MAIT-Like CD8+ T Cell (T_CD8_c09-SLC4A10; depleted in severe, TCR-diverse)", "cl_id": "CL:0000911", "parent": "cd8_t_cell", "notes": "T_CD8_c09-SLC4A10. SLC4A10+ (MAIT-like/TCRVa7.2-related), CD40LG, LTB; decreased in COVID-19 especially severe; TCR diversity strongly age-associated (R=-0.54, p=1.26e-12); listed as hyper-inflammatory dual-positive; progression-severe enrichment in composition analysis."},
  {"type": "cell_identity", "id": "t_cd8_naive_lef1", "action": "create", "title": "LEF1+ Naive CD8+ T Cell (T_CD8_c01-LEF1; strongest age association among T cells)", "cl_id": "CL:0000900", "parent": "cd8_t_cell", "notes": "T_CD8_c01-LEF1. LEF1+ naive/central-memory CD8; percentage negatively correlated with age (Spearman R=-0.52, p=8.678e-12; TCR diversity R=-0.50, p=8.2e-11); decreased in COVID-19."},
  {"type": "cell_identity", "id": "t_cd8_proliferative_mki67_gzmk", "action": "create", "title": "MKI67+ GZMK+ Proliferative CD8+ T Cell (T_CD8_c10-MKI67-GZMK; convalescence-enriched)", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "T_CD8_c10-MKI67-GZMK. STMN1, HMGB2, MKI67, GZMK high; proliferative effector-memory-like CD8; increased in severe (especially convalescence); listed among decreased clusters in progression-severe."},
  {"type": "cell_identity", "id": "t_cd4_anxa2", "action": "create", "title": "ANXA2+ CD4+ T Cell (T_CD4_c04-ANXA2; sex-associated, proliferative-CD4 source)", "cl_id": "CL:0000624", "parent": "cd4_t_cell", "notes": "T_CD4_c04-ANXA2. ANXA2+ CD4; major source of proliferative CD4+ T cells; decreased especially in severe progression; sex-associated frequency (one-sided Wilcoxon; F median 0.47 vs M 0.28, p=0.019)."},
  {"type": "feature", "id": "covid_viral_rna_cell_detection", "action": "create", "title": "SARS-CoV-2 Viral-RNA+ Cell Detection (3'-enriched gradient; BSG/TFRC correlate; BALF/sputum-restricted)", "cl_id": null, "parent": null, "notes": "3,085 viral-RNA+ cells; detected only in BALF (6/12) and sputum (2/22), never PBMC/PFMC; immune cells harbor more viral RNA than epithelial; AT2 not detected; ACE2/TMPRSS2 epithelial-only; BSG and TFRC positively correlate with viral load; 3'-biased detection on both 10x 5' and 3' indicates subgenomic transcription; IHC spike+ CD3+ T cells in lung; platform-dependent detection rates (N > ORF8/M > ORF1ab/S)."},
  {"type": "feature", "id": "covid_cytokine_storm_scores", "action": "create", "title": "Hyper-Inflammatory Dual-Score Calling (Cytokine Score + HALLMARK_INFLAMMATORY_RESPONSE; p<0.0001 both)", "cl_id": null, "parent": null, "notes": "Per-cell Seurat AddModuleScore; cytokine list (Table S6) + MSigDB HALLMARK_INFLAMMATORY_RESPONSE; single-tailed Mann-Whitney each subtype vs all others, p<0.0001 in BOTH scores. Yields 7 PBMC + 5 BALF dual-positive subtypes and 8 cytokine-only PBMC subtypes; PBMC hyper-inflammatory subtypes = Mono_c1, Mega, Mono_c2, Mono_c3, T_CD4_c08, T_CD8_c06, T_CD8_c09. BALF T cells and epithelium score ~0. Patients with Mono_c1 and/or Mega enrichment show higher inflammatory scores (neither 42.1%, Mono 34.2%, both 15.8%, Mega 7.9%)."}
]
```