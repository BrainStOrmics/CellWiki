# CellWiki v3 Dossier — Chen et al. (2024), *Cancer Cell*
## Spatiotemporal single-cell analysis of immunotherapy response in colorectal cancer

### 1. Study & Cohort Frame

| Attribute | Value |
|---|---|
| Cohort | N=22 humans; 20 CRC + 2 duodenal carcinoma (1 metastatic P02, second-line) |
| Therapy | Neoadjuvant anti-PD-1 blockade |
| Response strata | CR n=12, PR n=7, SD n=3 |
| Genomic strata | MSI vs MSS; 2 exceptional MSS-CR (P01 POLE-mutant; P09 low TMB 4.75/Mb) |
| Tissues | Tumor, adjacent normal, peripheral blood (169 matched samples) |
| Timepoints | Baseline (Pre), On-treatment, Post; 3 pt × 4 tp, 8 pt × 3 tp |
| Assays | Paired 10x 3' scRNA-seq + scTCR-seq (975,275 cells; 91 fine clusters), mIF (CD3/CD8/CD20, CD3/CD8/CXCL13), flow cytometry (HLA-DR), mouse MC38-OVA, external NSCLC + HNSCC re-analysis |
| Quantitative constructs | Pi (predictive index), Ti (therapeutic index), STARTRAC-expa, NMF1–5 programs, exhaustion score (HAVCR2/ENTPD1/LAYN/LAG3), Texp score, cytotoxicity score, MHC-II signature (GO "MHC class II protein complex") |

**Biological thesis:** Response to PD-1 blockade in CRC is organized around the dynamic balance of a **tumor-reactive (Ttr)-like CD8+ T cell compartment** (precursor exhausted Texp ↔ terminally exhausted Tex) and five coordinated TME **cellular programs** (NMF1–5), with a complementary **peripheral CD8+ MHC-II signature** at baseline predictive of CR vs PR.

---

### 2. T Cell Compartment (c01–c32) — Fine Subsets

Named clusters with marker-defined identity:

- **c23_CD8_Tex_LAYN** — terminally exhausted CD8 (PDCD1, LAYN, ENTPD1/CD39, HAVCR2, TIGIT, LAG3, CXCL13; lo CCR7/TCF7/LEF1/IL7R). Tumor-enriched.
- **c13_CD4_Treg_TNFRSF9** — 4-1BB+ activated Treg; tumor-enriched; part of NMF4.
- **c12_CD4_Treg_KLRB1** — resting/normal-tissue Treg.
- **c08_CD4_Tfh_IL6ST** — TLS-associated T follicular helper; NMF2 core.
- **c07_CD4_Th17_CTSH** — Th17.
- **c09_CD4_Th1_HAVCR2** — Th1 IFN-γ.
- **c16_CD8_Tn_SELL** — naive CD8; NMF2.
- **c05_CD4_Tcm_GPR183** — central memory CD4; normal-enriched, positive Ti.
- **c21_CD8_Trm_XCL1** (a.k.a. c21_CD8_Tem_XCL1) — tissue-resident; normal-enriched; NMF5.
- **c18_CD8_Tcm_ANXA1** — central memory CD8; NMF5.
- **c27_CD8_MAIT_SLC4A10** — mucosal-associated invariant T.
- **c28_CD8_IEL_CD160** — intraepithelial lymphocyte-like CD8.
- **c20_CD8_Tem_GZMK** — effector memory, GZMK+.
- **c22_CD8_Tm_HSPB1B** — heat-shock-high memory.
- **c29_T_LMN** — lamin-associated T.
- **c06_CD4_Tm_HSPA1A**, **c03_CD4_Tn_NR4A2**, **c14_CD4_MT**, **c64_CD4_MKI67** (proliferating), **c08_CD4_Th_ILEST** (IL-17/IL-21-like effector), plus CD8 Tem/Trm/Tex/Temra/MAIT/γδT/DNT/DPT classes.

---

### 3. The Ttr-like CD8+ "Tumor-Reactive-Like" Compartment (core cell state)

**Definition:** Tumor/tissue CD8+ T cells with Tex(c23)-like exhaustion phenotype + CXCL13; CellTypist-projected as MANA-specific/neoantigen-specific (Caushi et al. reference). **395 TCR clones; 8,116 cells**; tracked across tumor/blood/normal.

Six subtypes (a graded differentiation axis, not discrete):

| Subtype | Identity | Markers |
|---|---|---|
| **Ttr01** | **Texp (precursor exhausted)** | GZMK+ NR4A2+; minimal exhaustion; highest established Texp score |
| **Ttr02** | **Text (terminal exhausted)** | LAYN-hi, ENTPD1/TIGIT/LAG3 collective hi |
| **Ttr03** | Intermediate exhausted | LAYN-higher |
| **Ttr04** | Proliferating | MKI67/PCLAF/RRM2 |
| **Ttr05** | IFN-stimulated-gene-hi | ISG-high |
| **Ttr06** | Circulating / blood-enriched | circulates; poorly exhausted |

**Key response-linked shift:** CR — baseline Text + proliferating Tex are **depleted and replaced by Texp** post-treatment (reinvigorated precursor pool; "reinforcement"). PR — **both Texp and Text accumulate** (incomplete block of terminal exhaustion, persistent residual antigen). SD — Ttr-like deficiency throughout. Validated at single-clone resolution and in NSCLC (GZMK+NR4A2+ Texp proportion tracks same axis).

**Clonal categories (tumor Ttr-like):** newly emerged / expanded / shrunk / diminished. **PR dominated by expansion of newly emerged clones; CR dominated by diminished clones.**

**Protein validation (mIF, CXCL13+CD3+CD8+ % of CD3+):** CR Pre ~0.62 → On ~0.15 → Post ~0.12 (P=2.8e-05); PR Pre ~0.20 → On 0.33 → Post 0.37.

---

### 4. Blood-Associated Ttr-like Cells (niche-specific cell state)

**Definition:** tissue/tumor Ttr-like cells whose TCR matches a blood-detected clone — an operational definition of *peripherally recruited* tumor-reactive-like cells (underestimates abundance due to TCR capture limits).

- **Phenotype:** antigen-experienced yet **less exhausted**; intermediate-to-hi PDCD1 but **HI GZMK, GZMH, CCL4, CCL4L2, IFNG, MHC-II (HLA-DRA, HLA-DRB1/DQB1/DQA1, CD74)**; **LO ENTPD1, LAYN, LAG3** vs blood-unassociated Ttr-like.
- **Gradient:** exhaustion signature Circulating < Blood-associated < Blood-unassociated.
- **Response association:** CR > PR at baseline (P=0.046, one-sided t test), sustained post-treatment.
- **Clonal origin timing:** post-treatment blood-associated clones arise from baseline (pre-existing recruitables) *and* newly emerged → both pre-existing and de novo peripheral recruitment.
- **Infiltration dynamics:** IFNG markedly upregulated in Ttr-like upon blood→tumor entry; mouse MC38-OVA confirms peripheral PD-1+CD8+ enriched for TCF1+.

---

### 5. Peripheral CD8+ T Cell Signature & Predictive Biomarker

- **Clone diversity higher in responders** (median ~580 vs 360 clonotypes, P=0.0058); expanded + newly-emerged circulating CD8+ clone counts correlate with tumor regression (r=0.58, P=0.0069).
- **Circulating Ttr-like vs non-Ttr-like volcano:** Ttr-like HI NKG7, CCL5, GZMA, GZMH, GZMB, GNLY, PRF1, LGALS1, HLA-DRB5, LAG3, CEBPD, CD74, CD38, PCLAF, MKI67, RRM2; non-Ttr-like HI CCR7, TCF7, LEF1, IL7R, KLRB1.
- **GSEA baseline circulating Ttr-like:** up — ECM/collagen (NES 2.7–2.8), **MHC class II antigen processing/presentation** (NES 2.2–2.6); down — translation regulator activity.
- **Predictive signature (Lasso-reduced):** **HLA-DRA, HLA-DQA1, HLA-DQB1, CD74** — baseline CRC **AUC 0.798** (CR vs PR); HNSCC external **AUC 0.743**. CR score median 0.19 vs PR 0.02 (P=0.022).
- **Dynamics:** CR score Pre 0.20 → Post 0.08; PR Pre 0.03 → Post 0.12 (P=0.04). Flow cytometry (CD3+CD8+ HLA-DR): CR MFI 120→145 (P=0.014); PR 92→190 (P=0.0012).
- **c50_Mono_FCGR3A** (blood non-classical monocyte) higher at baseline → favorable regression (echoes prior monocyte-efficacy literature).

---

### 6. B Cell / Plasma Cell & TLS Niche

- **B-lineage clusters:** c40_NaiveB_IGHD, c42_MemB_GPR183, **c44_GCB_MKI67** (germinal center B, NMF2), c46_PlasmaB_IGHA1 (IgA plasma; normal-enriched, positive Ti, NMF5), c47_PlasmaB_IGHG1 (IgG plasma; NMF3/4), c48_PlasmaB_MKI67.
- **TLS mIF architecture:** dense CD20+ B cell follicle, perifollicular CD8+ T cells, sparse intrafollicular CD4+.
- **TLS area (mm²):** CR P=0.018 (Pre→Post); PR P=0.057. **TLS/tumor area ratio:** PR P=0.035. **TLS count:** CR P=0.016, PR P=0.039.
- **TLS-like program = NMF2** (Tfh + GCB + naive CD8 + naive B; moderate cDC/Treg): increases post-treatment in responders (CR vs SD P=0.018; PR vs SD P=0.05).

---

### 7. Myeloid Compartment (c49–c65)

- **DC:** c55_pDC_GZMB, c59_cDC_IL1B, **c60_cDC_LAMP3** (LAMP3+ DC = recruiter of Tex and Tregs; PD-L1-hi ligand; NMF4 tumor-enriched; post-treatment PR-enriched), c57_cDC_CLEC9A (cDC1, NMF1).
- **Macrophage:** c61_Mph_FCGR3A, c63_Mph_CCL18, **c64_Mph_SPP1** (tumor-enriched; NMF4), c65_Mph_APOE (NMF1), c45_Mph_SPP1 (in B-lineage region of legend).
- **Monocyte:** c62_Mon_S100A8; c50_Mono_FCGR3A (blood).
- **Neutrophil:** c63_Neu_CCL20 (NMF4).
- **Mast:** c52_Mast_TPSAB1.
- **Myeloid compartment dynamics:** uniquely elevated in SD tumors (major-compartment analysis).

---

### 8. Stromal & Endothelial Compartment (c66–c83)

- **Endothelial:** c67_Endo_ACKR1 (venular), c68_Endo_FABP5 (capillary), c70_Endo_COL4A1 (tumor; strong negative Ti), c71_Endo_MKI67 (proliferating; NMF4), c66_Endo_LYVE1 (lymphatic; NMF3).
- **Fibroblast:** c75_Fibro_CCL19 (TLS-associated), c74_Fibro_ADAMDEC1, c74_Fibro_C7 (NMF1), c78_Fibro_DES, c83_Fibro_MKI67, c70_Fibro_FAP, c72_Fibro_SOX6, c77_Fibro_ACTA2 (myofibroblastic).
- **Pericyte:** c81_Pericyte_RGS5 — **high AUC discriminator (CR vs PR)** among TME cell types, third behind Tex and pDC.
- **SMC:** c82_SMC_MYH11. **Glia:** c63_Glia_PLP1.

---

### 9. Epithelial Compartment (c75–c91)

Colonocyte, Goblet, EEC (enteroendocrine), Tuft, and general Epithelial. Malignant cells *not separated* from epithelial compartment (authors' limitation). Coloncyte/mucosal lineages anchor the **tissue-reconstruction program (NMF5)**.

---

### 10. Coordinated TME Programs (NMF1–5)

| Program | Biological meaning | Top-loading clusters | Dynamics (response) |
|---|---|---|---|
| **NMF4** | **Tumor-enriched / immunosuppressive** | c23_CD8_Tex_LAYN, c70/c71 Endo, c07_Th17, c13_Treg_TNFRSF9, c60_cDC_LAMP3, c47_IgG plasma, c64_SPP1 Mph, c63_Neu_CCL20 | **↓ in CR, ↑ in PR** (CR vs PR P=0.036; PR vs SD P=0.025; ANOVA P=0.013) |
| **NMF2** | **TLS-like** | c08_Tfh, c44_GCB, c16_CD8_Tn, c40_NaiveB, moderate DCs/Tregs/Fibro | **↑ in responders** (CR vs SD P=0.018; PR vs SD P=0.05) |
| **NMF5** | **Tissue-reconstruction (normal-restoring)** | c21_Trm_XCL1, c18_Tcm_ANXA1, Fibro/Endo subsets, **c46_PlasmaB_IGHA1** (IgA) | **↑ in CR, ↓ in PR** (ANOVA P=0.0425; CR pairwise P=0.0375) |
| **NMF1** | Mixed fibro/myeloid | c74_Fibro_C7, c48_PlasmaB_MKI67, c57_cDC_CLEC9A, c65_Mph_APOE | — |
| **NMF3** | Lymphoid/stromal mixed | c29_T_LMN, c27_MAIT, c47_IgG plasma, c09_Th1, c07_Th17, c71_Endo_MKI67, c13_Treg, c81_Pericyte, c34_ILC_NR4A2, c12_Treg_KLRB1, c64_ILC_KLRC1, c66_LYVE1 Endo | — |

**CellChat:** ECM-receptor interactions enriched in NMF5 (tissue reconstruction); direct cell–cell contacts stronger in NMF2 and NMF4. **Caveat (authors):** NMF modules are correlative co-variation; intra-program crosstalk and external drivers unresolved.

---

### 11. Response-Associated Baselines & Cell-Type–Response Metrics (Pi/Ti)

- **Negative Ti (decrease ↔ good response):** c23_CD8_Tex_LAYN, c13_CD4_Treg_TNFRSF9, c70_Endo_COL4A1, c64_SPP1 Mph (trend).
- **Positive Ti (normal-restoration ↔ good response):** c05_CD4_Tcm_GPR183, c46_PlasmaB_IGHA1. Overall negative correlation tumor-enrichment ↔ Ti (r=−0.64 as reported, P=8.6e-08).
- **Baseline major compartments:** responders > SD in intratumoral T cell proportion; MSS-CR (P01, P09) also high → T-cell infiltration complements MSI/MSS status for prediction.
- **Compartment dynamics:** T cell proportion ↓ in CR, ↑ in PR; B cells opposite (↑ CR, ↓ PR); myeloid uniquely ↑ in SD.

---

### 12. Model Summary (Figure 7)

- MSI vs MSS with the same response status share highly similar cellular composition and transcriptional phenotypes.
- **Tumor-enriched program (NMF4) vs tissue-reconstruction program (NMF5)** show near-opposing dynamics: CR = tumor-enriched ↓ + tissue-reconstruction ↑ (normal milieu restoration); PR = tumor-enriched persists.
- **Ttr-like compartment = Texp + Text.** CR = "hot" baseline immunity, then Text depleted and Texp reinforced → lasting tumor-reactive-like reservoir. PR = limited baseline infiltration; Texp + Text progressively accumulate but acquire exhaustion → suboptimal peripheral engagement. SD = Ttr-like deficiency.
- **Clonal revival** = pre-existing + newly-emerged periphery-derived Ttr-like clones feeding the tumor.
- MHC-II signature elevation in response-associated CD8+ populations is conserved in lung, breast, HNSCC (non-blood tissues mostly; genes not identical).

---

### 13. Key Caveats (explicit)

- Small cohort, small SD group (n=3) → primary resistance under-explored; one second-line metastatic patient (P02).
- No lymph node samples → two-phase priming model untested.
- scTCR-seq capture limits clone-origin timing; few circulating cells sharing tumor TCR per patient.
- **No direct experimental proof of bona fide tumor-reactive T cells** — many findings descriptive; larger/protein-level validation needed.
- Malignant vs non-malignant epithelial cells not separated.
- CR vs PR classification post hoc; NSCLC validation lacked CR/PR labels (only high/low baseline Tex strata).
- Pi/Ti, NMF loadings, CellChat are correlational.

---

```json entity-manifest
[
  {"type": "cell_identity", "id": "cd8_t_exhausted_layn", "action": "create", "title": "Terminally Exhausted CD8+ T Cell (LAYN+/CXCL13+)", "cl_id": "CL:0002054", "parent": "cd8_t_cell", "notes": "c23_CD8_Tex_LAYN; PDCD1/LAYN/ENTPD1/HAVCR2/TIGIT/LAG3/CXCL13 hi, CCR7/TCF7/LEF1/IL7R lo. Tumor-enriched, negative Ti, top AUC discriminator of CR vs PR; decreases post-treatment in CR, increases in PR."},
  {"type": "cell_identity", "id": "cd8_t_precursor_exhausted_texp", "action": "create", "title": "Precursor Exhausted CD8+ T Cell (Texp, GZMK+/NR4A2+)", "cl_id": "CL:0002056", "parent": "cd8_t_cell", "notes": "Ttr01; GZMK+ NR4A2+; minimal exhaustion, highest Texp score. CR: reinforced post-treatment as Text is depleted; PR: accumulates alongside Text. NSCLC validation of GZMK+NR4A2+ Texp proportion."},
  {"type": "cell_identity", "id": "cd8_t_ttr_like_tumor_reactive", "action": "create", "title": "Tumor-Reactive-Like (Ttr-like) CD8+ T Cell Compartment", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "Tex-like exhaustion phenotype + CXCL13; 395 TCR clones, 8,116 cells; 6 subtypes (Ttr01 Texp, Ttr02 Text, Ttr03 intermediate, Ttr04 proliferating, Ttr05 ISG-hi, Ttr06 blood-enriched circulating). CellTypist: MANA/neoantigen-specific. Clonal categories: newly emerged/expanded/shrunk/diminished."},
  {"type": "cell_identity", "id": "cd8_t_ttr_like_blood_associated", "action": "create", "title": "Blood-Associated Ttr-like CD8+ T Cell (Peripherally Recruited)", "cl_id": "CL:0000625", "parent": "cd8_t_ttr_like_tumor_reactive", "notes": "Tissue Ttr-like with TCR matching a blood clone; intermediate PDCD1, HI GZMK/GZMH/CCL4/IFNG/MHC-II (HLA-DRA/HLA-DRB1/DQB1/DQA1/CD74), LO ENTPD1/LAYN/LAG3. CR > PR at baseline (P=0.046); IFNG upregulated on blood->tumor entry; definition underestimates abundance."},
  {"type": "cell_identity", "id": "cd4_treg_tnfrsf9", "action": "create", "title": "Activated 4-1BB+ Regulatory T Cell (TNFRSF9+ Treg)", "cl_id": "CL:0000815", "parent": "cd4_treg", "notes": "c13_CD4_Treg_TNFRSF9; tumor-enriched, NMF4 tumor-enriched program, negative Ti (decrease linked to good response). Contrast c12_CD4_Treg_KLRB1 (resting/normal-tissue Treg)."},
  {"type": "cell_identity", "id": "cd4_tfh_il6st", "action": "create", "title": "T Follicular Helper T Cell (Tfh, IL6ST+)", "cl_id": "CL:0002038", "parent": "cd4_t_cell", "notes": "c08_CD4_Tfh_IL6ST; core NMF2 TLS-like program component; TLS mIF shows CD20+ B follicle with perifollicular CD8 and sparse intrafollicular CD4."},
  {"type": "cell_identity", "id": "germinal_center_b_cell", "action": "create", "title": "Germinal Center B Cell (MKI67+ GCB)", "cl_id": "CL:0000844", "parent": "b_cell", "notes": "c44_GCB_MKI67; NMF2 TLS-like program; paired with c08_CD4_Tfh_IL6ST, c16_CD8_Tn_SELL, c40_NaiveB_IGHD; TLS area/count increase post-treatment in responders."},
  {"type": "cell_identity", "id": "iga_plasma_cell", "action": "create", "title": "IgA Plasma Cell (IGHA1+ Plasmablast/ASC)", "cl_id": "CL:0000786", "parent": "plasma_cell", "notes": "c46_PlasmaB_IGHA1; normal-enriched, positive Ti, NMF5 tissue-reconstruction program (increases in CR, decreases in PR). Contrast c47_PlasmaB_IGHG1 (IgG, NMF3/4 tumor-enriched)."},
  {"type": "cell_identity", "id": "lamp3_dendritic_cell", "action": "create", "title": "LAMP3+ Mature Dendritic Cell (mregDC)", "cl_id": "CL:0001002", "parent": "dendritic_cell", "notes": "c60_cDC_LAMP3; recruiter of Tex and Tregs; high PD-L1 ligand; part of NMF4 tumor-enriched program; post-treatment PR-enriched; immunosuppressive niche."},
  {"type": "cell_identity", "id": "spp1_macrophage", "action": "create", "title": "SPP1+ Tumor-Associated Macrophage", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "c64_Mph_SPP1 (also c45_Mph_SPP1); tumor-enriched, NMF4 tumor-enriched program, negative Ti trend. Contrast c65_Mph_APOE (NMF1), c63_Mph_CCL18."},
  {"type": "context", "id": "crc_neoadjuvant_pd1_blockade", "action": "create", "title": "Colorectal Cancer Neoadjuvant Anti-PD-1 Cohort (Chen 2024)", "cl_id": null, "parent": null, "notes": "N=22 (20 CRC + 2 duodenal); CR 12 / PR 7 / SD 3; MSI vs MSS incl. 2 MSS-CR (POLE-mutant P01, low-TMB P09); 169 matched tumor/normal/blood samples; Pre/On/Post longitudinal; paired 10x 3' scRNA+scTCR (975,275 cells, 91 clusters); mIF, flow HLA-DR, mouse MC38-OVA; external NSCLC + HNSCC."},
  {"type": "feature", "id": "tme_program_tumor_enriched_nmf4", "action": "create", "title": "TME Cellular Program: Tumor-Enriched Program (NMF4)", "cl_id": null, "parent": null, "notes": "High loadings c23_CD8_Tex_LAYN, c70/c71 Endo, c07_Th17, c13_Treg_TNFRSF9, c60_cDC_LAMP3, c47_IgG plasma, c64_SPP1 Mph, c63_Neu_CCL20; decreases in CR, increases in PR (CR vs PR P=0.036, ANOVA P=0.013). Opposes NMF5."},
  {"type": "feature", "id": "tme_program_tissue_reconstruction_nmf5", "action": "create", "title": "TME Cellular Program: Tissue-Reconstruction Program (NMF5)", "cl_id": null, "parent": null, "notes": "Normal-enriched types: c21_CD8_Trm_XCL1, c18_CD8_Tcm_ANXA1, fibro/endo subsets, c46_PlasmaB_IGHA1; ECM-receptor CellChat enrichment; increases in CR, decreases in PR (ANOVA P=0.0425)."},
  {"type": "feature", "id": "circulating_cd8_mhc2_predictive_signature", "action": "create", "title": "Baseline Circulating CD8+ MHC-II Predictive Signature (HLA-DRA/HLA-DQA1/HLA-DQB1/CD74)", "cl_id": null, "parent": null, "notes": "Lasso-reduced 4-gene MHC class II signature; CRC CR vs PR AUC 0.798, HNSCC external AUC 0.743; CR median 0.19 vs PR 0.02 (P=0.022); PR elevates post-treatment (Pre 0.03 -> Post 0.12, P=0.04); validated by flow HLA-DR in CD3+CD8+ (CR MFI 120->145, PR 92->190)."},
  {"type": "feature", "id": "tls_program_nmf2", "action": "create", "title": "TME Cellular Program: TLS-like Program (NMF2)", "cl_id": null, "parent": null, "notes": "c08_CD4_Tfh_IL6ST, c44_GCB_MKI67, c16_CD8_Tn_SELL, c40_NaiveB_IGHD; stronger direct cell-cell contacts (CellChat); increases post-treatment in responders (CR vs SD P=0.018; PR vs SD P=0.05); mIF TLS area CR P=0.018, TLS count CR P=0.016/PR P=0.039."},
  {"type": "assay", "id": "scrna_10x_3p", "action": "update", "title": "10x Genomics 3' scRNA-seq", "cl_id": null, "parent": null, "notes": "Chen 2024: paired 3' scRNA-seq + scTCR-seq across 169 samples, 975,275 high-quality cells, 91 fine clusters; longitudinal Pre/On/Post design; external NSCLC/HNSCC re-analysis."}
]
```