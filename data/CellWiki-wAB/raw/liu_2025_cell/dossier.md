# CellWiki Dossier — Liu et al. (2025), *Cell*: Single-Cell Immune Atlas of Anti-PD-1-Treated NSCLC

## 1. Study & Experimental Context
- **Design**: 10x Genomics **5′ scRNA-seq + scTCR-seq** on surgically resected tumors from **234 NSCLC patients** treated with neoadjuvant anti-PD-1 + platinum chemotherapy; **1,254,749 CD45+ immune cells**; **51 immune subtypes** resolved (24 T/NK, 10 B/plasma, 17 myeloid).
- **Cohort**: prospective real-world; 334 followed (245 LUSC, 89 LUAD); treatment-naive; EGFR-mutant/ALK-rearranged LUAD excluded; anti-PD-1 = pembrolizumab, nivolumab, sintilimab, camrelizumab, tislelizumab (2–4 cycles; surgery 4–12 wk post-dose).
- **Response metrics**: RVT% from H&E of tumor bed; **MPR ≤10% RVT** (57.2%, 95% CI 51.9–62.5%); **pCR 0% RVT** (39.2%). MPR independent of drug type/duration.
- **Subsets**: 222 pts for NMF (≥500 immune cells), 214 for high-quality TCR, 159 for RFS (median 19.48 mo).
- **Pipeline**: CellRanger 6.1.2 (GRCh38), Scanpy 1.9.1, Harmony (sampleID), Leiden, Scrublet doublets, CellTypist 1.6.3 label transfer, AUCell signatures. FACS live non-erythroid enrichment; FFPE IHC (CD8, PD-L1, CD20, CD68, CCR8, cytokeratin, α-SMA) and 6-color mIF (CD21, DC-LAMP, FOXP3, CCR8) with HALO quantification.
- **Relationship to prior KB**: extends the **Liu 2021 NSCLC anti-PD-1 + chemotherapy temporal tracing cohort** (same group/paradigm, Texp discovery) to a large neoadjuvant surgical resection setting with response endpoint (MPR/pCR) and RFS.

## 2. TIME Subtypes (NMF rank=5)
Five patient archetypes defined by immune-subtype composition of CD45+ cells (rank chosen by cophenetic/co-occurrence analysis, 200×80% downsample):

| Subtype | n | MPR | Notes |
|---|---|---|---|
| **TIME-NK** | 29 | 75.9% | NK/CCR8⁻Treg-low; best RFS |
| **TIME-BE** | 51 | 68.6% | B cell aggregates / mature TLS; best RFS |
| **TIME-Teff** | 86 | 64.0% | LUAD 38.5% vs LUSC 75.0%; best RFS |
| **TIME-Treg** | 31 | **6.5%** | worst RFS; high Tex, CCR8+ Treg, Th1-like CD4 |
| **TIME-Mye** | 25 | 36.0% | reduced RFS |

Overall LUAD MPR lower than LUSC (37.5% vs 62.2% in RFS cohort); no LUAD/LUSC MPR difference within the other four subtypes.

## 3. Cell Types & States

### 3.1 NK / NK-like T (PDCD1⁻ cytotoxic axis, distinct from exhaustion)
- **NK_CD16low_GZMK** — CD56^bright CD16^lo classic NK (FCGR3A^lo).
- **NK_CD16hi_FGFBP2** — FCGR3A^hi, PRF1^hi GZMB^hi, PDCD1⁻.
- **CD8T_NK-like_FGFBP2** — T-cell (CD3D, CD8A, TCR+) + NK (GNLY, KLRD1) hybrid; PRF1^hi GZMB^hi; **PDCD1⁻**; **highest clonal expansion in TIME-NK**; minimal TCR sharing with terminal Tex → **distinct developmental lineage** from T-cell exhaustion. Enriched in MPR with chemotherapy alone (NSCLC n=9; TNBC reanalysis; chemo-only responders). In vitro carboplatin/cisplatin pretreatment ↑ NK92 killing (NCI-H460, NCI-H1299) + ↑ CD107a degranulation → chemo-stressed-cell recognition mechanism.
- Note: NK-like cytotoxic states overlap the existing pan-cancer immune KB where CD8 NK-like/TYROBP cells are non-tumor-reactive, but here FGFBP2/GZMB/PRF1-high PDCD1⁻ NK-like T cells are a distinct cytotoxic lineage.

### 3.2 B cell / TLS compartment (TIME-BE)
- Memory B cell infiltration high; **CD20+ B cell aggregates** most abundant in TIME-BE (per 5×5 mm FFPE region).
- Shared TCR/signatures with **Tfh** and dendritic cells → **mature tertiary lymphoid structures**.
- mIF classification: **CD21⁺ DC-LAMP⁺ = mature TLS**; **CD21⁻ DC-LAMP⁻ = immature TLS**. MPR patients with B cell aggregates had more mature TLS.
- Relates to **tls_program_nmf2** (established TLS program) and germinal center B cell identity.

### 3.3 CD8+ T cells (TIME-Teff vs TIME-Treg)
- **TIME-Teff enriched**: MAITs (CD8T_MAIT_KLRB1: KLRB1, CEBPD, LTB, IL7R, TCF7^hi; GZMK medium), effector memory (CD8T_Tem_GZMK⁺NR4A1⁺), resident memory (CD8T_Trm_ZNF683: ZNF683, CXCR6, ITGAE); early-activation genes IL7R/TCF7/GZMK.
- **TIME-Treg enriched**: **Tex** and **terminal Tex** — both uniquely **CXCL13⁺** with PDCD1, TOX, CTLA4, HAVCR2, TIGIT, LAYN; **terminal Tex uniquely ENTPD1⁺ (LAYN^hi)**; elevated exhaustion/dysfunction signatures.
- **CD8T_ISG15** subtype (ISG15, IFIT2, IFIT3) present (overlaps ISG-high states from prior atlases).

### 3.4 CD4+ T cells
- TIME-Teff: naive/memory/effector-memory CD4; **Tfh_CXCL13** (CXCL13, TCF7, IL6ST, PDCD1 medium).
- TIME-Treg: ↑ Treg subtypes, Tfh, **CD4T_Th1-like_CXCL13** (PDCD1^hi, IFNG^hi, DUSP4^hi) significantly enriched in TIME-Treg.
- Concordant with KB **cd4_tfh_il6st** and **cd4_t_th1_cxcl13** lineages.

### 3.5 Treg subtypes (CCR8 axis — key therapeutic target)
- **CCR8⁻ Treg** — higher in TIME-Teff; medium FOXP3/IL2RA/CTLA4/TNFRSF9.
- **CCR8⁺ Treg** — higher in TIME-Treg; **CCR8, TNFRSF4, TNFRSF18, FOXP3^hi, IL2RA^hi, CTLA4^hi** (highest immunosuppressive potential); CXCR3⁺ Th1-like Treg overlap.
- **Proliferating Treg** — MKI67^hi, STMN1^hi; TNFRSF4/18, CCR8 medium; CXCR3⁺; enriched in TIME-Treg.
- **Validation**: mIF (3 TIME-Teff vs 3 TIME-Treg × 5 regions) → ↑ FOXP3⁺CCR8⁺ cells and ↑ FOXP3⁺CCR8⁺/total FOXP3⁺ ratio in TIME-Treg; IHC (n=29) → higher CCR8⁺ cells/lymphocyte ratio in non-MPR Treg-hi; paired pre-treatment FFPE (n=20) → **highest pre-treatment CCR8⁺ Tregs in Treg-hi non-MPR**.

## 4. T Cell Clonal Expansion & Tex-Relevant Clonotypes
- **Expanded** = ≥3 cells/identical TCRα⁺β⁺ clonotype; 144,162 expanded CD8⁺ T cells from 15,615 clonotypes (214 pts).
- **Tex-relevant** = CD8⁺ cells sharing TCRs with expanded terminal Tex (tumor-antigen-specific proxy): 2,297/15,615 clonotypes (14.7%); 42,399 cells (29.4%) = **Texp**; 8,718 (6.0%) = **expanded terminal Tex**; CellTypist-mapped to MANA-specific (vs viral-specific) T cells.
- **Texp** = Tex-relevant CD8⁺ not classified as expanded terminal Tex; reduced checkpoint genes, ↑GZMK, ↑IL7R — matches KB **cd8_t_precursor_exhausted_texp**.
- **Subtype contrast**: TIME-Teff → higher **Texp proportion** of Tex-relevant cells; TIME-Treg → higher **terminal Tex proportion**.
- **Expanded CCR8⁺ Treg clonotypes** (≥3 cells/clonotype): 1,672 clonotypes in 214 pts; higher number/expansion in TIME-Treg.
- **Treg-hi vs Treg-low non-MPR** (cutoff ≥9 expanded CCR8⁺ Treg clonotypes, upper quartile): 42 vs 51 pts; median 21 vs 2 vs 1 (MPR) expanded CCR8⁺ Treg clonotypes. Treg-hi non-MPR spans all five TIME subtypes (not only TIME-Treg) with highest Tex-relevant clonotype numbers/expansion but **lowest Texp%**; both non-MPR groups converge on reduced Texp%.

## 5. Survival / Prognostic Associations (RFS)
- **Univariate Cox**: pathological response rate (continuous) associated with RFS; **# expanded CCR8⁺ Treg clonotypes** (not Tex-relevant clonotypes) associated with increased recurrence risk (≥9 → higher risk).
- **Strongest predictor**: **Texp% of Tex-relevant cells** — **HR 0.49 per 10% increase (95% CI 0.36–0.67)**.
- **Treg composition**: proportion of CCR8⁺ Tregs in all Tregs = recurrence risk factor.
- **Time-dependent ROC**: Texp% **AUC 0.701** vs PRR **0.686** (all pts); non-MPR: Texp% AUC 0.736 vs PRR 0.590. Multivariate Cox: **Texp% and PRR independent**.
- Non-MPR with Texp% ≥ median (80.5%) had recurrence risk comparable to MPR patients → Texp% refines **pathologic MPR incomplete response**.
- **External**: Texp signature associated with OS in unresectable NSCLC (OAK dataset data); Texp% higher in non-recurrent patients in oral cavity SCC neoadjuvant immunotherapy dataset (TMI cohort).

## 6. Biological Model & Mechanistic Synthesis
- **Two independent T-cell fates**: (i) antigen-specific CXCL13⁺ exhaustion continuum (Texp → terminal Tex, ENTPD1⁺ LAYN^hi), and (ii) PDCD1⁻ FGFBP2⁺/GZMB⁺ cytotoxic NK-like arm (TCR-independent, chemo-stressed-cell reactive) — the latter dominates TIME-NK/TIME-BE responses.
- **Immunosuppression anchored by CCR8⁺ Tregs** (TNFRSF4/18^hi, FOXP3/IL2RA/CTLA4^hi), especially clonally expanded; anti-CCR8 + anti-PD-1 combination rationale; CCR8⁺ Tregs correlate with reduced MPR in real-world population.
- **Texp maintenance** (IL7R, TCF7, GZMK, reduced checkpoints) is the key determinant of durable response; clonal Tex "revival/expansion" without proportional Texp expansion fails.
- **Mature TLS** (CD21⁺ DC-LAMP⁺) with B cell aggregates + Tfh + DCs associated with response (TIME-BE).

## 7. Caveats / Limitations
- No routine pre-treatment sequencing biopsies (only 20 paired pre-treatment FFPE for CCR8 IHC); post-treatment only for sequencing.
- Real-world sampling bias: from Feb 2023 only LUAD sequenced; LUSC mainly response-rate documentation.
- Excluded: large cell, mucinous, adeno-squamous, EGFR/ALK LUAD, non-surgical patients; KRAS mutation lower than TCGA.
- Functional validation needed for FGFBP2⁺ NK/NK-like T and CCR8⁺ Tregs; sample QC failures (transport/COVID) and Scrublet doublet removal may bias.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "nsclc_neoadjuvant_anti_pd1_atlas_liu2025",
    "action": "create",
    "title": "NSCLC Neoadjuvant Anti-PD-1 + Chemotherapy Single-Cell Immune Atlas (Liu 2025; 234 patients, 1.25M CD45+ cells, 51 subtypes)",
    "cl_id": null,
    "parent": null,
    "notes": "Real-world prospective neoadjuvant anti-PD-1 chemo cohort; 10x 5' scRNA + scTCR; MPR/pCR (RVT%) and RFS endpoints; NMF rank=5 TIME subtypes; extends Liu 2021 temporal tracing cohort."
  },
  {
    "type": "feature",
    "id": "time_subtype_classification_nmf5",
    "action": "create",
    "title": "TIME Subtype Classification (TIME-NK, TIME-BE, TIME-Teff, TIME-Treg, TIME-Mye) — NMF rank=5 on immune-subtype proportions",
    "cl_id": null,
    "parent": null,
    "notes": "Patient-level NMF clustering (222 pts, ≥500 immune cells); MPR 75.9/68.6/64.0/6.5/36.0%; TIME-NK/TIME-Teff best RFS; TIME-Treg worst; rank chosen by cophenetic/co-occurrence."
  },
  {
    "type": "cell_identity",
    "id": "nk_fgfbp2_cd16hi_cytotoxic",
    "action": "create",
    "title": "FGFBP2+ CD16hi Cytotoxic NK Cell (NK_CD16hi_FGFBP2; PRF1hi GZMBhi PDCD1-)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "FCGR3A^hi; PRF1^hi GZMB^hi; PDCD1^-; TIME-NK archetype; pairs with NK_CD16low_GZMK (CD56bright CD16lo)."
  },
  {
    "type": "cell_identity",
    "id": "nk_cd16low_gzmk",
    "action": "create",
    "title": "CD56bright CD16lo GZMK+ Classical NK Cell (NK_CD16low_GZMK)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "CD56^bright CD16^lo / FCGR3A^lo; GZMK+ classical NK; TIME-NK-enriched."
  },
  {
    "type": "cell_identity",
    "id": "cd8_nk_like_fgfbp2_cytotoxic",
    "action": "create",
    "title": "FGFBP2+ Cytotoxic NK-like CD8+ T Cell (CD8T_NK-like_FGFBP2; CD3+/GNLY+/KLRD1+, PDCD1-)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "TCR+ hybrid T/NK; PRF1^hi GZMB^hi; PDCD1^-; highest clonal expansion in TIME-NK; minimal TCR sharing with terminal Tex -> distinct from exhaustion lineage; enriched in chemo-only MPR (NSCLC n=9, TNBC); carboplatin/cisplatin pretreatment ↑ NK92 killing (CD107a)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_mait_klrb1",
    "action": "create",
    "title": "MAIT Cell (CD8T_MAIT_KLRB1; KLRB1, CEBPD, LTB, IL7R, TCF7hi)",
    "cl_id": "CL:0000911",
    "parent": "t_cell",
    "notes": "KLRB1, CEBPD, LTB, IL7R, TCF7^hi, GZMK medium; enriched in TIME-Teff / MPR."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_trm_znf683",
    "action": "create",
    "title": "Tissue-Resident Memory CD8+ T Cell (CD8T_Trm_ZNF683; ZNF683, CXCR6, ITGAE)",
    "cl_id": "CL:0000905",
    "parent": "cd8_t_cell",
    "notes": "ZNF683, CXCR6, ITGAE; TIME-Teff-enriched; lung Trm program."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_ccr8_treg",
    "action": "create",
    "title": "CCR8+ Activated Treg (CCR8+ Treg; TNFRSF4/18hi, FOXP3/IL2RA/CTLA4hi)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Highest immunosuppressive potential; CXCR3+ Th1-like subset; expanded clonotypes (1,672 in 214 pts); pre-treatment IHC highest in Treg-hi non-MPR; anti-CCR8 + anti-PD-1 rationale."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_treg_proliferating",
    "action": "create",
    "title": "Proliferating Treg (MKI67hi STMN1hi CCR8-medium)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "MKI67/STMN1 high; TNFRSF4/18, CCR8 medium; CXCR3+; enriched in TIME-Treg."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_isg15",
    "action": "create",
    "title": "ISG15+ Interferon-Stimulated CD8+ T Cell (CD8T_ISG15)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "ISG15, IFIT2, IFIT3 high; Gzmk-variable; IFN-responsive state present in TIME."
  },
  {
    "type": "feature",
    "id": "texp_fraction_prognostic_axis",
    "action": "create",
    "title": "Texp% of Tex-Relevant CD8+ T Cells as Recurrence Predictor (HR 0.49 per 10%; AUC 0.701; non-MPR AUC 0.736)",
    "cl_id": null,
    "parent": null,
    "notes": "Computed from Tex-relevant cells sharing TCRs with expanded terminal Tex; reduced checkpoint genes, ↑GZMK/IL7R; best predictor of RFS; independent of PRR; external validation in OAK (OS) and oral cavity SCC neoadjuvant cohort."
  },
  {
    "type": "feature",
    "id": "ccr8_treg_clonal_expansion_risk",
    "action": "create",
    "title": "CCR8+ Treg Clonal Expansion Risk Factor (# expanded CCR8+ Treg clonotypes ≥9; proportion of CCR8+ Tregs in Tregs)",
    "cl_id": null,
    "parent": null,
    "notes": "Univariate Cox: increased recurrence risk; Treg-hi vs Treg-low non-MPR (42 vs 51 pts); Treg-hi spans all TIME subtypes; Treg-hi lowest Texp%; highest number/expansion in TIME-Treg."
  },
  {
    "type": "feature",
    "id": "mature_tls_cd21_dclamp_axis",
    "action": "create",
    "title": "Mature TLS (CD21+ DC-LAMP+) vs Immature TLS (CD21- DC-LAMP-) by mIF — Linked to TIME-BE and MPR",
    "cl_id": null,
    "parent": null,
    "notes": "B cell aggregates + Tfh + DC components; CD20+ aggregates most abundant in TIME-BE; MPR pts with B cell aggregates had more mature TLS; complements tls_program_nmf2."
  },
  {
    "type": "assay",
    "id": "scrna_tcr_10x_5p_paired",
    "action": "create",
    "title": "Paired 10x 5' scRNA-seq + Human TCR Library (CellRanger 6.1.2; NovoSeq 6000)",
    "cl_id": null,
    "parent": null,
    "notes": "5' GEX + V(D)J; Clonal expansion definition ≥3 cells/identical TCRα+β clonotype; used for Tex-relevant clonotype tracing and CCR8+ Treg expansion."
  }
]
```