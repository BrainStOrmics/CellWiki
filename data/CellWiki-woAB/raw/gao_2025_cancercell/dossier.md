# Dossier: Remodeling of T and Endothelial Cells During Total Neoadjuvant Therapy in Rectal Cancer (Gao et al., 2025, *Cancer Cell*)

## 1. Study Design & Cohort

A longitudinal, multi-omics interrogation of **locally advanced rectal cancer (LARC)** — specifically **pMMR/MSS** tumors within 10 cm of the anal verge, treatment-naïve at baseline — from SYSUCC (n=26). Three neoadjuvant backbone regimens are contrasted:

| Arm | Definition | Response profile |
|---|---|---|
| **nCT** | FOLFOXIRI ×4–5 cycles | 62% SD / 38% PR; 0% CR |
| **nRT** | Short-course RT (5 × 5 Gy) | — |
| **TNT** | 5 × 5 Gy RT → (11–18 d gap) → 6–8 cycles FOLFOXIRI | 73% PR / 27% CR (64% CR by combined clinical+pathological eval; 3 cCR → "watch and wait") |

Response definition: **pCR** (no viable tumor in primary + sampled nodes) or **cCR** (no residual tumor on DRE/colonoscopy/pelvic MRI, normal CEA, negative chest/abdomen CT).

## 2. Assays & Scale

- **10x 5′ scRNA-seq + scTCR-seq**: 92 samples (44 blood, 48 tumor), paired pre/post; **619,635 cells** (372,929 PBMC; 246,706 tumor); 19 major types, 85 subpopulations; 68.27% of T cells with paired TCR (125,175 clonotypes, size 1–1,278).
- **Sorting**: DAPI⁻ live, CD235a⁻; CD45⁺ for PBMC, CD235a⁻ for tumor.
- **Spatial**: Stereo-seq (bin 50×50 DNB, ~25 µm) + 10x Visium; **mIF** panel (CD8, CD31, DARC/ACKR1, IFNG, CD69); TLS mIF panel (CD20, CD4, CD8, BCL6, DC-LAMP).
- **Informatics**: BBKNN batch correction; Numbat CNV malignant calling; scVelo 'dynamical' velocity.
- **In vitro / in vivo validation**: HUVECs ± IFNγ (100 ng/mL, 48 h) + naive CD8⁺ T (± CytoStim, ± dissociated CRC organoid); SVEC4-10 ± IFNγ (500 ng/mL) / RT / CT / TNT; OT-1 CD8⁺ T + OVA peptide; comparators M1 macrophages / BMDMs.
- **Public data**: TCGA CRC survival, GSE94104 (LARC pre/post TNT), in-house PBMC bulk RNA-seq.

## 3. Compartment-Level Remodeling (Tumor)

- **Malignant cells ↓** post-therapy (most pronounced after TNT).
- **Stroma ↑** after nRT/TNT: ECs, glial cells, SMC ↑ post-TNT; fibroblasts ↑ post-nRT.
- **Monocytes/macrophages ↑** post-nRT and post-TNT in TME; blood monocytes ↑ post-TNT (recruitment); proliferation signals globally ↓ (myeloid cells relatively radioresistant).
- **DCs ↑** in PBL post-treatment (esp. TNT); **B cells ↓** in TNT and nCT.
- **CD8⁺ T**: ↓ post-nRT, stable post-TNT (influx/return with consolidation chemo or delayed radiation inflammation).
- **CD4⁺ T total**: largely unchanged post-nRT.

**Key interpretive constraint**: because proliferation was suppressed across cell types post-treatment, post-TNT increases in T/EC subsets are best attributed to **recruitment/retention**, not local expansion.

## 4. Treg / CD8:Treg Axis

Two dominant Treg clusters: **CD4-Treg-TNFRSF9** (4-1BB⁺, worse prognosis) and **CD4-Treg-KLRB1**. Expanded TCR clonotypes post-nRT; decreased post-nCT and post-TNT. Treg frequency ↑ post-nRT; ↓ in paired pre/post TNT (driven by the TNFRSF9⁺ subset). The **CD8/Treg ratio** — particularly **CD8 / CD4-Treg-TNFRSF9** — falls post-nRT but rises post-TNT (paired n=4), proposed as the immunological basis of TNT benefit.

Baseline (Pre)-enriched subpopulations: proliferative **CD4-T-MKI67**, **CD8-T-MKI67**; exhausted **CD8-Tex-CXCL13**; **CD4-Th17-IL17A**. Post-TNT: ↓ exhaustion marker expression in tumor CD8⁺ T cells.

## 5. Cell Modules (CM)

| Module | Composition / biology | Trajectory | Survival association |
|---|---|---|---|
| **CM1** | Exhausted / anti-inflammatory | ↓ post-TNT | — |
| **CM2** | Effector / pro-inflammatory: **CD8-Tem-IFNG** + **cDC1-CLEC9A** | ↓ post-nCT, ↑ post-TNT | Higher CM2 → better CRC survival |
| **CM3** | TLS: **GCB-LRMP** + **CD4-Tfh-CXCL13** | ↑ post-nCT (Visium B/T colocalization; expanded H&E TLS area; mature TLS by mIF), ↓ post-nRT | Positive prognosis |
| **CM6** | Memory-related | ↓ post-nRT and post-TNT, stable post-nCT | Survival-associated |
| **CM7** | Elevated, not survival-associated | Validated in paired TNT samples | None |

## 6. IFNG⁺ CD8⁺ Tem — The Key Effector Subset

**Identity**: `CD8-Tem-IFNG` — high **IFNG**, activation/exhaustion-adjacent **CD69**, **GZMH**, **GZMK**, **HLA-DRA**; TF genes **JUNB/FOS**; active **JUN/JUNB/FOS** regulons correlated with IFNG (AP-1 axis).

**Dynamics**: ↓ post-nRT, ↑ post-TNT; ↑ in CR vs non-CR post-TNT; frequency positively correlated with tumor shrinkage.

**Differentiation**: RNA velocity places CD8-Tem-IFNG downstream of **CD8-Tem-CXCR4** and upstream of exhausted **CD8-Tex-CXCL13** — i.e., an effector apex on the exhaustion trajectory.

**Tissue & systemic readouts**: IFNG expression/pathway activity in TME peaks in TNT-treated CR (mIF: IFNγ⁺CD8⁺ density ↑ post-TNT and in CR; GSE94104 validation). Systemically, IFNG signaling ↑ in PBL immune cells post-TNT (esp. CR vs pre; PBMC bulk RNA-seq confirmed) — **ROC discriminative for CR vs non-CR**, a candidate blood biomarker.

## 7. Recruitment of IFNG⁺ CD8⁺ Tem from Blood

TCR-sharing blood partners: **CD8-Temra-CX3CR1**, **CD8-Tm-GPR183**, **CD8NKlike-TYROBP**. Shared clone number/size tumor↔PBMC ↓ post-nRT (radiation lymphodepletion), ↑ post-TNT; the highest proportion of *new* IFNG⁺CD8⁺Tem-related clones occurs post-TNT. Longitudinal (4 patients, Pre/nRT/TNT): IFNG⁺CD8⁺Tem dips post-nRT then rebounds above baseline post-TNT, mirroring total CD8⁺ T.

## 8. Endothelial Subsets

Three clusters (all PECAM1/CD31⁺): **Endo-ACKR1**, **Endo-CXCL12**, **Endo-LYVE1**.

**ACKR1⁺ ECs**: express adhesion/recruitment genes **ACKR1, SELP, SELE, IL33, MADCAM1** — a post-capillary venule/HEV-like program — but **lack CHST4**, arguing against canonical HEV origin.

**Dynamics**: total ECs trend ↑ post-nRT, further ↑ post-TNT (esp. CR); CD31⁺ density validated by mIF; public datasets show stable ECs in responders vs decline in poor responders. **ACKR1⁺ ECs increase *only* after TNT** (not nCT or nRT).

**Spatial coupling**: ACKR1⁺EC frequency correlates positively with IFNG⁺CD8⁺Tem (CXCL12/LYVE1 subsets do not); Stereo-seq colocalizes ACKR1 with CD8A/GZMH/CD69; mIF shows shortened ACKR1⁺CD31⁺EC–IFNγ⁺CD8⁺ distance post-TNT and more IFNγ⁺CD8⁺ T within the 20 µm interaction window (vs 100–150 µm control). Receptor–ligand analysis: ACKR1⁺ECs show the strongest interaction with IFNG⁺CD8⁺Tem.

## 9. Endothelial Antigen Presentation & the IFNγ–EC Feedforward Loop

Post-TNT ECs enrich adhesion plus **antigen presentation/T cell activation** pathways; ↑ APC-activation signature and MHC-I/MHC-II genes (esp. CR); ACKR1⁺ECs carry the strongest APC signature. MHC-I gene set (HLA-A/B/C, HLA-E/F/G); MHC-II set (HLA-DPA1/DPB1/DQA1/DQB1/DRA/DRB1/DRB5/DQB2/DQA2/DMA/DMB/DOA/DOB); IFNG signaling = REACTOME_INTERFERON_GAMMA_SIGNALING. EC MHC-I/II signatures positively correlate with CD8⁺ T IFNG expression; EC IFN-signaling signature and **IFNGR1** ↑ post-TNT and correlate with each other.

**IL33** — a positive regulator of IFNγ — ↑ in ECs post-TNT and in CR, and correlates with CD8⁺ T IFNG.

**In vitro (HUVEC)**: B2M constitutively high; MHC-I maintained across doses; **HLA-DR** undetectable untreated, induced dose-dependently (saturating ~500 ng/mL); **CD74** peaks at 72 h, declines by 96 h. IFNγ-primed HUVECs + CytoStim activate naive CD8⁺ T (↑ IFNG, CD69, GZMB, HLA-DR) — weaker than macrophages; no activation without IFNγ/antigen; tumor organoids minimally alter CD69/GZMB/HLA-DR/PD-1.

**In vivo (SVEC4-10)**: IFNγ → rapid B2M ↑, MHC-II induction ≥100 ng/mL, modest **CD80** ↑; +OVA peptide → ↑ IFNG, CD69, GZMB, perforin, CTLA-4, PD-1 in OT-1 CD8⁺ T (slightly less than BMDMs) → **antigen-specific APC function**. RT/CT/TNT alone confer only modest CD69/perforin ↑ (limited IFNG/GZMB; modest ↑ PD-1, CTLA-4 unchanged) → chemoradiotherapy alone does not create full APC capacity; **IFNγ is required**.

**Model**: IFNγ from activated CD8⁺ T → EC IFNGR1 signaling → enhanced MHC-I/II antigen presentation + IL33 positive feedback + ACKR1-dependent recruitment of CD8⁺ T — a sustained **feedforward loop**; EC costimulation may augment T-cell **c-FOS**, reinforcing IFNG.

## 10. Markers, States & Lineage Definitions Used

Lineage markers: PTPRC (CD45), CD3D/CD3G, CD4, CD8A, NKG7, CD14, LYZ, MS4A1, MZB1, CPA3, PECAM1, DCN, EPCAM. Proliferation signature: PCLAF, TYMS, ZWINT, MCM2, UHRF1, TK1, MKI67. Malignant-cell calling: Numbat CNV within EPCAM⁺ epithelial cells. Treg subsets: TNFRSF9⁺ (4-1BB⁺) and KLRB1⁺. TLS: GCB-LRMP, CD4-Tfh-CXCL13; spatially MS4A1⁺ B + CD3D/CD3G/CD8A⁺ T.

## 11. Limitations

Small sample size (especially CR/non-CR post-TNT); scRNA-seq lacks spatial resolution (partly mitigated by mIF); CD8–EC interaction evidence is largely associative with limited experimental depth; snapshot sampling (mitigated by Pre/nRT/TNT timepoints); longitudinal timing hard to control; post-TNT inflammatory changes may reflect combined therapy or delayed radiation effects.

---

## Entity Manifest

```json entity-manifest
[
  {
    "type": "context",
    "id": "larc_total_neoadjuvant_therapy_gao2025",
    "action": "create",
    "title": "Locally Advanced Rectal Cancer Total Neoadjuvant Therapy Cohort (Gao 2025; nCT/nRT/TNT, paired pre/post)",
    "cl_id": null,
    "parent": null,
    "notes": "26 pMMR/MSS LARC patients, SYSUCC, tumors <10 cm from anal verge, treatment-naive. Arms: nCT (FOLFOXIRI x4-5), nRT (5x5 Gy), TNT (5x5 Gy RT + 6-8 cycles FOLFOXIRI). 92 samples (44 blood, 48 tumor), 619,635 cells; 10x 5' scRNA + scTCR; Stereo-seq, Visium, mIF; TCGA CRC + GSE94104 + PBMC bulk validation."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_tem_ifng",
    "action": "create",
    "title": "IFNG+ Effector Memory CD8+ T Cell (CD8-Tem-IFNG)",
    "cl_id": "CL:0000908",
    "parent": "cd8_t_cell",
    "notes": "16. Core effector subset in LARC. IFNG-hi, CD69, GZMH, GZMK, HLA-DRA; JUNB/FOS TFs with JUN/JUNB/FOS regulons correlated with IFNG (AP-1 axis). Down post-nRT, up post-TNT; higher in CR vs non-CR; correlates with tumor shrinkage. Velocity: arises from CD8-Tem-CXCR4, differentiates toward CD8-Tex-CXCL13. Recruited from blood partners CD8-Temra-CX3CR1, CD8-Tm-GPR183, CD8NKlike-TYROBP. Key member of CM2 (effector/pro-inflammatory, with cDC1-CLEC9A)."
  },
  {
    "type": "cell_identity",
    "id": "cd4_treg_klrb1",
    "action": "create",
    "title": "KLRB1+ Regulatory T Cell (CD4-Treg-KLRB1)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "16. One of two dominant Treg clusters in LARC tumors alongside CD4-Treg-TNFRSF9; expanded TCR clonotypes post-nRT, decreased post-nCT and post-TNT."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_tem_cxcr4",
    "action": "create",
    "title": "CXCR4+ Tem CD4+ T Cell / CD8-Tem-CXCR4 Effector Memory Precursor",
    "cl_id": "CL:0000624",
    "parent": "cd8_t_cell",
    "notes": "16. RNA velocity indicates CD8-Tem-IFNG derives from CD8-Tem-CXCR4, establishing this as the upstream effector-memory state on the CD8 trajectory."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_temra_cx3cr1",
    "action": "create",
    "title": "CX3CR1+ Terminally Differentiated Effector Memory CD8+ T Cell (CD8-Temra-CX3CR1)",
    "cl_id": "CL:0000908",
    "parent": "cd8_t_cell",
    "notes": "16. Blood-resident TCR-sharing partner of tumor CD8-Tem-IFNG; shared clone number/size tumor<->PBMC drops post-nRT and rises post-TNT."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_tm_gpr183",
    "action": "create",
    "title": "GPR183+ Memory CD8+ T Cell (CD8-Tm-GPR183)",
    "cl_id": "CL:0000905",
    "parent": "cd8_t_cell",
    "notes": "16. Blood TCR-sharing partner of tumor CD8-Tem-IFNG; part of the recruitment pool whose tumor-shared clones expand post-TNT."
  },
  {
    "type": "cell_identity",
    "id": "cd8_nk_like_tyrobp",
    "action": "create",
    "title": "CD8+ NK-like T Cell (TYROBP+, CD8NKlike-TYROBP)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "16. Blood TCR-sharing partner of tumor CD8-Tem-IFNG; cytolytic NK-like effector memory subset contributing new clones post-TNT."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_ackr1_hev_like",
    "action": "create",
    "title": "ACKR1+ Post-Capillary Venule Endothelial Cell (HEV-like; SELP/SELE/IL33/MADCAM1+)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "16. One of three tumor EC subsets (with Endo-CXCL12, Endo-LYVE1). ACKR1/SELP/SELE/IL33/MADCAM1+ but CHST4-negative, distinguishing it from canonical HEV. Increases only after TNT (not nCT/nRT); strongest APC-activation signature and strongest receptor-ligand interaction with IFNG+CD8+Tem; colocalizes spatially and shortens EC-IFNgamma+CD8 distance to <20 um post-TNT. IL33+ correlates with CD8 IFNG."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_cxcl12_perivascular",
    "action": "create",
    "title": "CXCL12+ Endothelial Cell (Endo-CXCL12)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "16. Tumor EC subset (CD31/PECAM1+); does NOT correlate with IFNG+CD8+Tem frequency. Presumptive pro-motogenic/anergic EC state distinct from ACKR1+ recruitment endothelium."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_lyve1_lymphatic",
    "action": "create",
    "title": "LYVE1+ Lymphatic Endothelial Cell (Endo-LYVE1)",
    "cl_id": "CL:0002138",
    "parent": "endothelial_cell",
    "notes": "16. Tumor EC subset (CD31/PECAM1+, LYVE1+); does NOT correlate with IFNG+CD8+Tem frequency, contrasting with ACKR1+ ECs."
  },
  {
    "type": "feature",
    "id": "ifng_endothelial_feedforward_antigen_presentation",
    "action": "create",
    "title": "IFNgamma-IFNGR1 Endothelial Feedforward Loop (MHC-I/II Antigen Presentation, IL33, ACKR1 Recruitment)",
    "cl_id": null,
    "parent": null,
    "notes": "16. Proposed mechanism of TNT benefit. CD8+ T-derived IFNgamma -> EC IFNGR1 -> MHC-I (HLA-A/B/C/E/F/G) + MHC-II (HLA-DP/DQ/DR, DMA/DMB, DOA/DOB) induction, IL33 positive feedback, ACKR1-dependent CD8+ T recruitment, endothelial costimulation augmenting T-cell c-FOS. Validated in HUVECs (HLA-DR dose-dependent saturating ~500 ng/mL; CD74 peak 72 h) and SVEC4-10 + OVA/OT-1 (IFNG, CD69, GZMB, perforin, CTLA-4, PD-1); RT/CT/TNT alone insufficient without IFNgamma."
  },
  {
    "type": "feature",
    "id": "cd8_treg_ratio_tnt_response_axis",
    "action": "create",
    "title": "CD8+/Treg Ratio (CD8/CD4-Treg-TNFRSF9) as TNT Response Axis",
    "cl_id": null,
    "parent": null,
    "notes": "16. CD8/CD4-Treg-TNFRSF9 ratio decreases post-nRT but increases post-TNT (paired n=4), proposed basis of TNT benefit over nRT/nCT. Treg frequency rises post-nRT and falls in paired TNT samples (driven by TNFRSF9+ 4-1BB+ Treg)."
  },
  {
    "type": "feature",
    "id": "peripheral_blood_ifng_signature_baseline",
    "action": "create",
    "title": "Peripheral Blood IFNG Signaling Signature (PBL/PBMC, CR vs non-CR Biomarker)",
    "cl_id": null,
    "parent": null,
    "notes": "16. Systemic IFNG signaling rises in PBL immune cells post-TNT, especially CR vs pre; confirmed by PBMC bulk RNA-seq; ROC shows the PBL IFNG signature discriminates CR from non-CR. Candidate blood-based biomarker for TNT response."
  },
  {
    "type": "feature",
    "id": "tme_program_effector_module_cm2",
    "action": "create",
    "title": "TME Cellular Program: Effector/Pro-Inflammatory Module (CM2: CD8-Tem-IFNG + cDC1-CLEC9A)",
    "cl_id": null,
    "parent": null,
    "notes": "16. Down post-nCT, up post-TNT; high CM2 associated with better CRC survival. Contrast with CM1 exhaustion (down post-TNT), CM3 TLS (up post-nCT, positively prognostic), CM6 memory (survival-associated, down post-nRT/TNT), CM7 (not survival-associated)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_exhausted_layn",
    "action": "update",
    "title": "Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Reuse of existing page: Gao 2025 names the cognate LARC subset CD8-Tex-CXCL13, the downstream terminal state of CD8-Tem-IFNG (scVelo); exhaustion marker expression decreases post-TNT; baseline-enriched pre-treatment; part of CM1."
  },
  {
    "type": "cell_identity",
    "id": "cd4_treg_tnfrsf9",
    "action": "update",
    "title": "Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Reuse of existing page: dominant expanded Treg cluster in LARC post-nRT; decreases post-nCT and post-TNT; denominator of the CD8/Treg ratio that improves with TNT; 4-1BB+ Treg associated with worse prognosis."
  }
]
```