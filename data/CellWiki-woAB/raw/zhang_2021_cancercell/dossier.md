# Dossier — Zhang et al., *Cancer Cell* 2021: Immune Cell Subsets Associated with Response to PD-L1 Blockade in Triple-Negative Breast Cancer

## 1. Study Design & Cohort Context

Zhang et al. profiled **22 patients with advanced/metastatic triple-negative breast cancer (TNBC)** in the first-line setting, randomized to **paclitaxel monotherapy** (n≈11) or **paclitaxel + atezolizumab (anti-PD-L1)** (n≈11). Longitudinal, site-matched **78 tumor biopsies + matched blood** were collected at three timepoints: **baseline (pre), 4 weeks on-treatment (post), and disease progression**. Multi-omic profiling comprised: **10x 5' scRNA-seq paired with scTCR-seq**, **scATAC-seq** (30,758 immune cells / 19,615 T cells across 5 samples including paired pre/post), whole-exome sequencing, and validation multiplex IF. After QC, **489,490 high-quality immune cells** were retained, spanning myeloid, ILC, T and B compartments; clusters carry `b_` (blood) / `t_` (tumor) prefixes to encode compartment of origin.

**Key indices:** **Pi (predictive index)** = correlation of baseline cell-proportion with tumor size change (Pi>0 predicts favorable response); **Ti (therapeutic index)** = correlation of cell-proportion *dynamics* (on-treatment change) with tumor size change (Ti>0 = population dynamics mediate favorable response).

**Caveats:** granulocytes/neutrophils are not captured (technical bias); cDC1 were undetected in blood; responders overall had higher TILs/PD-L1, yet not all PD-L1-high tumors responded; single 4-week on-treatment timepoint; response classified at 8 weeks; steroid premedication confounds.

## 2. T Cell Compartment — CXCL13⁺ Exhausted-Effector Axis

### 2.1 CD8-CXCL13 (tumor-reactive exhausted-effector CD8⁺ T cell)
- **Identity:** CD8A⁺ T cells with CXCL13^hi, PDCD1, TIGIT, CTLA4, LAG3, HAVCR2, TOX/TOX2, GZMK (100% GZMK⁺; 60% LAG3/PDCD1/TIGIT/CTLA4/TOX co-expressing), ICOS. **Not detected in blood.**
- **Lineage:** RNA velocity and TCR clonotype sharing identify **CD8⁺ Tem** as the tumor precursor/neighbor; blood CD8⁺ Tem shares higher TCR clonotype overlap with tumor CD8-CXCL13 in responders (elevated migration index → systemic response to PD-L1 blockade). Distinct from conventional Tem by retaining high CTLA4/PDCD1/LAYN/LAG3 — an *exhausted-effector state*, not Tem.
- **On-treatment transcriptome (Pre→Post, combination responders):** Up — IFNG, GZMK, GZMA, CD44; TFs TBX21/BHLHE40/BCL6 (low→medium), TOX/TOX2/PRDM1/HOPX/ID3/NR4A2/3/HIF1A (medium→high); co-stimulation CD28/ICOS/TNFRSF9; HLA-I/II and integrins (ITGB1/ITGA4/ITGA1/ITGAL/ITGAE/ITGB7/ITGAV); chemokines CCL3/CCL5/CCL18/CCL20 and receptors CXCR4/CCR2/CXCR6/CCR5/CCR1. Down — exhaustion genes HAVCR2, LAYN, TIGIT, LAG3 (high→medium); TNFRSF18/IGFLR1/TNFRSF4 high→low. **TCF7, ID2, NR4A1 remain low** (these mark the distinct Tem-post-high program). Scores: exhaustion ↓ (0.70→0.55, p<2.2e-16); effector-memory ↑ (1.00→1.35, p<2.2e-16). Pathways enriched: T-cell-mediated cytotoxicity, antigen processing/presentation, IFNγ signaling.
- **Epigenetics (scATAC-seq):** accessible peaks at PDCD1/LAG3/CTLA4 in pretreatment cells; chromatin most similar to CD8⁺ Tem (shared OCRs at IFNG/GZMK/PDCD1), with **unique OCRs at CXCL13, CTLA4, LAYN**. Post-treatment OCR gains at CD44, CXCR4, KLRG1, XCL2, CST7, ICOS, CD28; losses at CREM, MYO7A. TFBM: **CREM/RBPJ** enriched pre-treatment; **TBX21/EOMES/PRDM1** enriched post-treatment (also TBX18, ZNF384, ETV1, MEF2C, RUNX3, GABPA, SPI1, GATA2/6 post; EGR1/2/3, TCF4, KLF6/9, CTCF, EBF1, TFAP2C/B pre).
- **Niche circuit:** predicted TLS-like aggregate partners — LTi (ILC3-IL7R), Bfoc, cDC1, CD4-CXCL13 and pro-inflammatory Mφ-MMP9; proposed circuit: B cells → CD4-CXCL13 priming → cDC1 → CD8-CXCL13 priming. CXCR5 on B cells; CXCL13-CXCR5 receptor-ligand link.

### 2.2 CD4-CXCL13 (Th1/Tfh-mixed CXCL13⁺ CD4⁺ T cell)
CXCL13^hi with TIGIT, ICOS, CTLA4, TOX2, BHLHE40, CXCR5, PDCD1 — mixed **Th1 + Tfh** character plus exhaustion features. Clonally expanded. Structurally correlates with cDC1 (r=0.82, PCC≈0.95) and mDC (r=0.67) in TCGA BRCA; CD40LG-CD40, PDCD1-CD274, TNFSF4-TNFRSF4, CD28-CD80, CXCR3-CXCL9/10/11 signaling axes. Its major mouse counterpart in KB is `cd4_t_th1_cxcl13`.

### 2.3 Other T cell clusters
Tn (with **Tn-LEF1** enriched in lymph node and favorable Pi for *both* regimens), Tact, Tprf (proliferative; mixed CD4/CD8), Treg (CTLA4/TIGIT/ICOS-hi), Tcm, Teff, Tem (GZMK⁺), Trm, MAIT (liver-metastasis-enriched). Tumor CD8-CXCL13, CD4-CXCL13 and Treg all showed **clonal expansion with TCR tracing revealing both pre-existing and newly infiltrated clones**.

### 2.4 Treatment-dependent T-cell dynamics
- **Paclitaxel alone (responders):** ↓ CD8-CXCL13, ↓ CD4-CXCL13, ↓ Tregs; ↑ CD8 Tem/Teff, CD4 Tcm.
- **Paclitaxel + atezolizumab (responders):** ↑ CD8-CXCL13 and ↑ CD4-CXCL13 (higher than chemo-only post-treatment), positive Ti. **Baseline high CXCL13⁺ T cells predict favorable response to combination therapy.**

## 3. B Cell Compartment — Follicular/Germinal-Center-like Bfoc

Major populations: **CD19⁺ B cells** and **plasma B (pB)**. CD19⁺ subsets: **Bn** (naive, TCL1A), **Bmem** (CD27), **Bfoc** (follicular/germinal-center-like: MEF2B, BCL6, RGS13, NEIL1; CXCR5-hi), proliferating Bmem and proliferating Bfoc; no strong tissue enrichment.

- **Bfoc** (≈ germinal-center-like B cell) is the **most significant B-cell subtype for favorable survival in TCGA BRCA** (HR ~0.65–0.8, p=0.043 multivariate Cox DFI). Bn/Bmem/Bfoc enriched in combination-responsive tumors only.
- Baseline Bfoc higher in responders in both arms; Bfoc ↑ after anti-PD-L1+chemo but ↓ after paclitaxel alone in responders.
- B cells in responders express antigen processing/presentation, IFN-γ response, T-cell activation; nonresponders express B-cell activation, immunoglobulin production, humoral response.
- **Colocalization of CD19⁺ B cells with CD8-/CD4-CXCL13 in responsive tumors** — TLS-like lymphocyte aggregation; CXCR5 highly expressed on B cells.

## 4. Innate Lymphoid Compartment — LTi-like ILC3-IL7R

**ILC3-IL7R (LTi-like)**: CCR7, IL7R, GPR183, LTB, IL23R. **Correlates and co-expands with Bfoc after combination therapy** (not chemo), and predicts favorable response to *both* regimens. Other ILC clusters: ILC1-CD160, ILC1-ZNF683, ILC1-FGFBP2/IL32, ILC2-CNOT2, ILC3-AREG. This is the myeloid-independent lymphoid-organizer axis, paralleling `cd4_t_cell` Tfh and Bfoc in a TLS-like niche.

## 5. Dendritic Cell Compartment

Detected: **cDC1**, **pDC**, **mDC (LAMP3⁺ mature DC: CCR7, LAMP3, CCL19, IDO1, PD-L1)**, and three cDC2 subsets — **cDC2-CD207 (LC-like)**, **proinflammatory cDC2-CLEC10A**, **anti-inflammatory cDC2-FCGR2B**.

- **Baseline cDC1 and pDC predict favorable response to paclitaxel monotherapy (Pi) but NOT combination therapy.**
- RNA velocity: cDC1 and proinflammatory cDC2 transit to **mDC**.
- Post-combination: ↑ cDC1 and pDC; **mDC ↓ in responders** (paclitaxel-driven reduction partially subdued by atezolizumab); post-treatment cDC1/mDC/pDC higher in combination responders vs chemo. Ti analysis: cDC1 and pDC favorable **only** for combination therapy.
- cDC1 and mDC strongly correlated with CD4-CXCL13 in TCGA BRCA through CD40LG-CD40.

## 6. Macrophage Compartment — Proinflammatory vs Suppressive TAM Axis

- **Combination nonresponders:** ↑ baseline macrophages expressing **SPP1, TREM2, FN1, C3** (anti-inflammatory TAMs); blood myeloid (mostly monocytes) enriched for CD163/VCAN/THBS1.
- **Responders:** macrophages expressing **CXCL9, MMP9, PLA2G2D**; blood myeloid enriched for CD74 and HLA class II (correlates with peripheral MHC-II signature, `circulating_cd8_mhc2_predictive_signature`).
- Macrophages co-express canonical M1 and M2 signatures in vivo (consistent with KB caveat `m1_m2_coexpression_caveat`).
- **Mφ-MMP9 (proinflammatory):** PLA2G2D, IL2RG, CXCL9; correlates with CD8-CXCL13 (R≈0.9); favorable baseline Pi for combination; enriched in responders.
- **Mφ-CCL2 (proinflammatory):** CXCL9, CXCL10, CXCL11; correlates with CD4-CXCL13 (R=0.78); favorable Pi for combination.
- NicheNet: CXCL9/CXCL10 in these proinflammatory TAMs linked to IFNG and TNF → phenotype sculpted by active antitumor response.
- **Suppressive subsets** — Mφ-MKI67, Mφ-SLC40A1, Mφ-MGP (SPP1/TREM2-hi; correlate with Tregs; unfavorable Pi for combination); Mφ-CX3CR1, Mφ-TUBA1B, Mφ-FOLR2 negatively correlated with CXCL13⁺ T cells.
- **Dynamics:** paclitaxel selectively ↓ proinflammatory Mφ (CCL2, MMP9) and ↑ suppressive TAMs in responders; atezolizumab had little macrophage effect → **paclitaxel may skew the TME immunosuppressive, potentially undermining atezolizumab benefit** (context: IMpassion130 vs IMpassion131 discrepancy).

## 7. Biomarker Performance

- T-cell markers: **CXCL13 AUC 0.80**; VCAM1, PDCD1 0.65; NMB, FKBP5, TOX2 0.55.
- Myeloid markers: **MMP9 AUC 0.60**; CXCL9, UBD 0.55; CXCL11, PLA2G2D 0.50.
- Multiplex IF: CD8A⁺PD-1⁺ (p=4.8e-06) and CD68⁺MMP9⁺ (p=9e-04) increased in responders.

## 8. Core Conclusions

1. Baseline **high CXCL13⁺ T cells + proinflammatory CXCL9⁺ macrophages** predict response to anti-PD-L1 + paclitaxel.
2. Concerted expansion in combination responders: **LTi (ILC3-IL7R), Bfoc, CD8-/CD4-CXCL13 T cells, cDC1** — a TLS-like lymphoid circuit.
3. Paclitaxel monotherapy reduces these responsive populations and skews toward suppressive TAMs (mechanistic hypothesis for the IMpassion131 vs 130 discordance).
4. TCGA BRCA has fewer CD8⁺CXCL13⁺ T cells than melanoma/lung — consistent with lower ICB response rates in breast cancer.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "tnbc_pd_l1_paclitaxel_zhang2021",
    "action": "create",
    "title": "Advanced TNBC Anti-PD-L1 (Atezolizumab) + Paclitaxel Longitudinal Single-Cell Cohort (Zhang 2021)",
    "cl_id": null,
    "parent": null,
    "notes": "22 advanced TNBC patients randomized to paclitaxel +/- atezolizumab; 78 tumor biopsies + blood at baseline/4wk/progression; 10x 5' scRNA+TCR, scATAC (30,758 cells), WES; 489,490 immune cells; Pi (predictive) and Ti (therapeutic) indices; granulocytes excluded."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_cxcl13_exhausted_effector",
    "action": "create",
    "title": "CXCL13+ Exhausted-Effector CD8+ T Cell (tumor-reactive; resolves to effector-memory on anti-PD-L1)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Tumor-infiltrating (absent in blood); CXCL13hi PDCD1 TIGIT CTLA4 LAG3 HAVCR2 TOX GZMK ICOS; distinct from Tem by retained CTLA4/LAYN/LAG3; unique ATAC OCRs at CXCL13/CTLA4/LAYN; CD8A+PD-1+ IF stain p=4.8e-06 in responders; CXCL13 signature AUC 0.80; HLA-I/II high."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_cxcl13_th1_tfh_mixed",
    "action": "create",
    "title": "CXCL13+ CD4+ T Cell (mixed Th1/Tfh, TOX2+ BHLHE40+ CXCR5+)",
    "cl_id": "CL:0000545",
    "parent": "cd4_t_cell",
    "notes": "CXCL13hi TIGIT ICOS CTLA4 TOX2 BHLHE40 CXCR5 PDCD1; clonally expanded; r=0.82 with cDC1 and r=0.67 with mDC in TCGA BRCA via CD40LG-CD40; CXCR3-CXCL9/10/11 axis; co-expands with Bfoc and LTi after combination therapy."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_bfoc_germinal_center_like",
    "action": "create",
    "title": "Follicular / Germinal-Center-Like B Cell (Bfoc; MEF2B+ BCL6+ RGS13+ NEIL1+ CXCR5-hi)",
    "cl_id": "CL:0000844",
    "parent": "b_cell",
    "notes": "Most significant favorable-prognosis B-cell subtype in TCGA BRCA (HR 0.65-0.8, multivariate Cox DFI); baseline-high in responders; upregulated after atezolizumab+paclitaxel but down after paclitaxel alone; colocalizes with CXCL13+ T cells in TLS-like aggregates; highest CXCR5; CD40LG-CD40, IL21-IL21R, IL6ST-EBI3, CXCL13-CXCR5 links; co-expands with ILC3-IL7R LTi."
  },
  {
    "type": "cell_identity",
    "id": "ilc3_il7r_lti_like",
    "action": "create",
    "title": "ILC3-IL7R LTi-like Innate Lymphoid Cell (CCR7+ IL7R+ GPR183+ LTB+ IL23R+)",
    "cl_id": "CL:0001069",
    "parent": "immune_cell",
    "notes": "TLS/lymphoid-tissue-organizer ILC3; correlates and co-expands with Bfoc after combination therapy (not chemo); predicts favorable response to both regimens; other ILC clusters: ILC1-CD160, ILC1-ZNF683, ILC1-FGFBP2/IL32, ILC2-CNOT2, ILC3-AREG."
  },
  {
    "type": "cell_identity",
    "id": "macro_cxcl9_mmp9_proinflammatory",
    "action": "create",
    "title": "Proinflammatory Mφ-MMP9 / Mφ-CCL2 TAM (CXCL9+ CXCL10+ PLA2G2D+ MMP9+)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Correlates with CD8-CXCL13 (R~0.9) and CD4-CXCL13 (R=0.78); favorable baseline Pi for combination; NicheNet links CXCL9/CXCL10 to IFNG/TNF; paclitaxel selectively depletes these in responders; MMP9 signature AUC 0.60; CD68+MMP9+ IF p=9e-04."
  },
  {
    "type": "cell_identity",
    "id": "macro_spp1_trem2_suppressive_tnbc",
    "action": "create",
    "title": "SPP1+ TREM2+ FN1+ C3+ Suppressive TAM (combination non-responder enriched)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Elevated at baseline in combination nonresponders; correlates with Tregs; unfavorable Pi; Mφ-MKI67, Mφ-SLC40A1, Mφ-MGP and Mφ-CX3CR1/TUBA1B/FOLR2 also suppressive; paclitaxel increases suppressive TAMs in responders."
  },
  {
    "type": "cell_identity",
    "id": "cdc1_cross_presenting_tnbc",
    "action": "create",
    "title": "cDC1 (Conventional Type 1 Dendritic Cell; CLEC9A+ XCR1+)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Detected in tumor only (absent in blood); baseline abundance predicts paclitaxel monotherapy response (Pi) but NOT combination; transits to mDC by RNA velocity; post-combination expansion; correlates with CD4-CXCL13 in TCGA BRCA (r=0.82); CD40LG-CD40 link."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_clec10a_proinflammatory_tnbc",
    "action": "create",
    "title": "Proinflammatory cDC2-CLEC10A (versus anti-inflammatory cDC2-FCGR2B and cDC2-CD207 [LC])",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Three cDC2 subsets in TNBC: cDC2-CD207 (LC-like), cDC2-CLEC10A (proinflammatory), cDC2-FCGR2B (anti-inflammatory); proinflammatory cDC2 transits to mDC (RNA velocity); cDC2 increased in blood after combination therapy in responders."
  },
  {
    "type": "cell_identity",
    "id": "pdc_tnbc_cxcl13_niche",
    "action": "create",
    "title": "Plasmacytoid Dendritic Cell (pDC) in TNBC Anti-PD-L1 Response",
    "cl_id": "CL:0000784",
    "parent": "dendritic_cell",
    "notes": "Baseline pDC predicts paclitaxel monotherapy response (Pi) but not combination; expands post-combination in responders; post-treatment cDC1/mDC/pDC higher in combination responders vs chemo; Ti favorable for combination only."
  },
  {
    "type": "feature",
    "id": "pi_ti_response_index_axis",
    "action": "create",
    "title": "Predictive (Pi) and Therapeutic (Ti) Index Correlation Framework (Baseline vs Dynamic Response)",
    "cl_id": null,
    "parent": null,
    "notes": "Pi = correlation of baseline cell proportion with tumor size change (positive = predicts favorable response). Ti = correlation of on-treatment cell-proportion dynamics with tumor size change (positive = mediates favorable response). Baseline CXCL13+ T cells high Pi; cDC1/pDC favorable Pi for chemo only; proinflammatory Mφ-MMP9/CCL2 high Pi for combination."
  },
  {
    "type": "feature",
    "id": "cxcl13_t_bcell_tam_tls_circuit",
    "action": "create",
    "title": "CXCL13+ T cell / Bfoc / LTi-like ILC3 / Proinflammatory TAM TLS-like Circuit Predicting Anti-PD-L1 Response",
    "cl_id": null,
    "parent": null,
    "notes": "Concerted expansion of LTi (ILC3-IL7R), Bfoc, CD8-/CD4-CXCL13, cDC1 in combination responders; TLS-like aggregates; proposed circuit B cells -> CD4-CXCL13 priming -> cDC1 -> CD8-CXCL13; CXCR5 reporter; B cells express antigen presentation + IFN-gamma response."
  },
  {
    "type": "feature",
    "id": "paclitaxel_immunosuppressive_tam_shift",
    "action": "create",
    "title": "Paclitaxel-Driven Immunosuppressive TAM Shift (Proinflammatory Depletion, Suppressive Enrichment)",
    "cl_id": null,
    "parent": null,
    "notes": "In responders, paclitaxel monotherapy reduces proinflammatory Mφ-CCL2/MMP9 and increases suppressive SPP1/TREM2 TAMs; atezolizumab has little effect on macrophages; proposed mechanism for IMpassion130 vs 131 discordance."
  },
  {
    "type": "assay",
    "id": "paired_scrna_scatac_sc_tcr_tnbc",
    "action": "create",
    "title": "Paired 10x 5' scRNA-seq + scATAC-seq + scTCR-seq (Immune Multi-Omic Profiling)",
    "cl_id": null,
    "parent": null,
    "notes": "30,758 immune cells / 19,615 T cells scATAC across 5 samples including paired pre/post; scRNA+TCR (TCR-seq matched); 489,490 high-quality immune cells; scATAC OCR analysis: CD8-CXCL13 unique peaks at CXCL13/CTLA4/LAYN, TFBM CREM/RBPJ pre vs TBX21/EOMES/PRDM1 post."
  },
  {
    "type": "feature",
    "id": "epigenetic_effector_resolution_tcr_tracing",
    "action": "create",
    "title": "Epigenetic Exhaustion-to-Effector Resolution & Clonal Expansion + Clonal Revival (TCR Tracing)",
    "cl_id": null,
    "parent": null,
    "notes": "CD8-CXCL13 post-treatment exhaustion score down (0.70->0.55, p<2.2e-16) and effector-memory score up (1.00->1.35, p<2.2e-16); exhaustion TFs down, effector TFs (TBX21/EOMES/PRDM1) up; TCR tracing shows expansion of both pre-existing and newly infiltrated clones (clonal revival); CD8-CXCL13, CD4-CXCL13 and Treg clonally expanded."
  }
]
```