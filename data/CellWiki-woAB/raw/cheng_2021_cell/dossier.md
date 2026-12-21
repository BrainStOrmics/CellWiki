# CellWiki Dossier — Cheng et al. 2021 (Cell): Pan-Cancer Single-Cell Atlas of Tumor-Infiltrating Myeloid Cells

## 1. Study Scope & Design

Cheng et al. (2021, *Cell*) assembled a **pan-cancer single-cell compendium of tumor-infiltrating myeloid cells (TIMs)** spanning **15 human cancer types**, **138,161 myeloid cells** from **380 samples / 210 patients** (338 samples / 194 patients after QC). Newly generated data cover **82 treatment-naive patients across 10 cancer types** (153 samples), integrated with 128 patients / 227 public samples. All patients were pre-chemo/pre-radiation. Cohort sizes: PAAD 40, STAD 24, CRC 19, KIDNEY 16, MEL 16, LUNG 15, HCC 11, NPC 10, THCA 10, UCEC 9, BRCA 8, ESCA 7, MYE 4, LYM 3, OV-FTC 2.

**Assays & methods:** FACS-sorted CD45+ 7AAD− cells → **10x Genomics 5′ V3 scRNA-seq** (HiSeq X Ten, 150-bp PE); public 3′/5′ and non-10x platforms (MARS-Seq, inDrop) merged via **two-round Scanorama** integration, **bbknn** patient-level batch correction, Leiden clustering (res 0.6–1.0). QC: ≥2,000 UMI, ≥500 genes, <10% mito; removed >40,000 UMI / >5,000 genes; **CD3E+/CST3+ heterotypic doublets removed (Scrublet)**. Analytical stack: ROGUE (population purity/heterogeneity), Ro/e (tissue enrichment/avoidance), Monocle2 + CytoTRACE + PAGA (trajectory/ontogeny), SingleR (origin deconvolution), SCENIC regulons (TF activity), NicheNet (ligand–target inference), CellphoneDB (interactions), GSVA, Lasso/elastic-net logistic regression (cluster similarity, mutation↔composition associations).

**Composition headline:** the **monocyte/macrophage compartment dominates (>50% of TIMs in most tumors)**; cDC ~10–20%; pDCs <10%; mast cells generally tumor-enriched (exception: UCEC, where they accumulate in adjacent normal uterus).

## 2. Mast Cells — TNF⁺ vs VEGFA⁺ Functional Axis

Mast cells are **KIT^hi / TPSAB1^hi** (IHC/IF-verified) and segregate into **TNF⁺ (anti-tumor)** and **VEGFA⁺ (pro-"angiogenic"/tumor-promoting)** states:

- **Pan-cancer skew:** VEGFA⁺ >> TNF⁺ in nearly all cancers (log2 TNF/VEGFA ratios: LUNG −3.2, CRC −2.8, STAD −2.5, ESCA −1.8, UCEC −0.3, PAAD −0.3, KIDNEY −0.1).
- **NPC is uniquely reversed (+1.3; published ratio 2.4)** — TNF⁺-dominant, anti-tumor; THCA IF confirms both subsets in situ.
- **Tumor vs non-cancer DEGs (UCEC):** tumor-enriched *APOE* (top hit), *ABCG1*, *CLNK*, *APOC1*, *CD52*, *RGS1*, *CARD16*, *HSPA6*; non-cancer-enriched *TNF*, *HES1*, *NAMPT*, *DUSP14*, *YBX3* — inferring tumor-imposed TNF silencing.
- **TAM→mast instruction (NicheNet):** TNF⁺ mast cells (NPC) driven by **SPP1 and IL1B from TAMs**; **CellphoneDB IL1B–ADRB2** mast–macrophage interaction; proportion IL1B⁺ macrophages vs TNF⁺ mast cells **R=0.51, p=8e-4** (NPC carries the highest IL1B⁺ macrophage fraction, 92%).
- **Prognosis is context-opposite:** high mast signature = **worse OS in UCEC** (~0.72 vs 0.90), **better OS in NPC** (N=85, P=0.0018; ~0.85 vs 0.55).
- **LUNG TKI context:** TNF⁺ mast cells rise in **residual disease (RD)** vs treatment-naive/progressive, consistent with anti-tumor activity.

## 3. LAMP3⁺ Mature cDC (mregDC-like) — Universal Tumor State, Dual Origin

**LAMP3^hi CCR7^hi FSCN1^hi**, low cDC1/cDC2 identity, **CD274 (PD-L1) universally upregulated in tumor-derived LAMP3⁺ cDCs across all 15 cancers** (regulatory inputs variable: AXL, TLR3, CD40; CMTM6⁺ highlighted in THCA). Signature overlaps the "**mregDC**" program (maturation + migratory + regulatory high, TLR signaling low).

- **Abundance** varies widely: highest NPC (~70% median), ESCA 28, STAD 35, CRC 15, PAAD 8, lowest MYE 2; enriched in tumor vs non-cancer (paired Wilcoxon) in most cancers, **except THCA** (enriched in adjacent non-cancer).
- **Dual origin:** Monocle2/CytoTRACE/SingleR support both **cDC1- and cDC2-derived** LAMP3⁺ cDCs; cDC1-derived predominate except **PAAD and NPC** (cDC2-derived enriched).
- **Origin-specific markers:** cDC1-derived → *IL12B* (TH1 induction), *BTLA* (Treg/tolerance), *WDFY4*, *ANXA6*, *DUSP4*, *TFPI2*; TFs HSF1, PPARG, KLF5, ZEB1. cDC2-derived → *CD1E*, *CCL17* (CCR4⁺ Treg recruitment), *IFITM3*, *FCER1G*, *CTSB*, *C1QB*; TFs CEBPB, ETS2, MITF, RARA.
- **Maturation ligands:** shared IL-21; cDC1-biased IL-4 and IL12B; cDC2-biased IL-15 + IFNL/IFNA/IFNB families.
- **Spatial niche:** CRC IHC shows **DC-LAMP⁺ cDC juxtaposed to CD4⁺ Th, CD8⁺ Tc, and FOXP3⁺ Tregs** — a tri-partite T-cell interaction hub.

## 4. cDC2 Heterogeneity — Six Subsets (ROGUE-highest DC lineage)

| Cluster | Identity | Key markers | TFs (SCENIC) | Tissue |
|---|---|---|---|---|
| C01_cDC2_CXCR4hi | Steady-state-like | HLA-DQB1, FCER1A, CXCR4 | KLF3, ZNF467, HES4 | Evenly distributed |
| C02_cDC2_CD1A | Langerin⁺ DC-like | CD1A, CD207; CD163/CD14 low | SPI1, RUNX3, RFX5 | Non-blood |
| C03_cDC2_IL1B | Pro-inflammatory (tumor) | IL1B, TNF, CCL3, CCL4 | PRDM1, BCL6, NFAT5, EGR2/4 | Tumor-enriched |
| C04_cDC2_FCN1 | Blood pro-inflammatory | FCN1, CD163, CD14 | FOXO1, SP1, CEBPA | **Blood-enriched (Ro/e 4.58)** |
| C05_cDC2_ISG15 | IFN-inducible | ISG15, IFI6, IFIT1, CXCL10, TNFSF10, CASP1/4 | IRF9, IRF7, STAT1 | Tumor |
| C06_cDC2_CXCL9 | Tumor-dominant LAMP3 precursor | CXCL9, IDO1 | STAT5A, STAT1 | **Tumor-enriched (Ro/e 1.27; blood 0)** |

- **C03_cDC2_IL1B** resembles splenic "pro-inflammatory" cDC2B (Brown 2019) and is distinct from blood CD163⁺CD14⁺ cDC2 (Dutertre 2019); **C05_ISG15** shares the IFN program with ISG15⁺ TAMs (M1-biased, type I+II IFN synergy).
- **C06_CXCL9 → LAMP3⁺ cDC transition:** **CXCL9 down / IDO1 up** — a shift toward greater immunosuppression; CXCL9-detectable cells contribute 59.5% to cDC2-derived LAMP3⁺ cDC vs 32.7% cDC1-CLEC9A in the origin pie.
- **cDC1/cDC2 canonical markers:** cDC1 = CLEC9A^hi XCR1^hi BATF3^hi; cDC2 = CD1C^hi CD1E^hi FCER1A^hi; pDC = LILRA4^hi.
- **AXL** is preferentially expressed by cDC2 and C1QC⁺ TAMs; inflammatory-response-pathway mutations correlate with LAMP3⁺ cDC fraction.

## 5. Macrophage / TAM Heterogeneity — Angiogenesis vs Phagocytosis Dichotomy

No universal macrophage identity clusters across cancers (cancer-restricted subtypes by heatmap 1F).

- **Resident-like (non-cancer/Ro-e-enriched):** **LYVE1⁺** (interstitial TRM-like) and **NLRP3⁺** (inflammatory TRM-like) macrophages; PAGA places LYVE1⁺ RTMs closer to **C1QC⁺ TAMs** and only weakly connected to CD14⁺ monocytes; LYVE1⁺ RTM transcriptome resembles HCC **FOLR2⁺ TAMs** and fetal-liver macrophages (Sharma 2020) — a candidate **onco-fetal FOLR2⁺ TAM** origin.
- **Tumor-enriched TAMs:** **SPP1⁺** (angiogenesis-high / phagocytosis-low; 8 tumor types: BRCA, PAAD, LUNG, CRC, UCEC, NPC, OV-FTC, THCA; SPP1 mutually exclusive with C1QC in CRC/BRCA, co-expressed in a UCEC subset), **C1QC⁺** (high phagocytosis, surprisingly low M2), **ISG15⁺** (canonical M1-high), **FN1⁺** (KIDNEY; CD52^hi by IHC).
- **Compensatory pro-angiogenic TAMs** where SPP1⁺ is absent: **VCAN⁺** (BRCA, SKCM), **INHBA⁺** (STAD, ESCA), **FN1⁺** (KIDNEY), plus NLRP3, GPNMB, IL1B, PPARG, CX3CR1 clusters.
- **Prognosis & ICI (TCGA Cox; MEL Sade-Feldman reanalysis via SciBet):** high **SPP1** → worse OS across cancers; **FN1** (KIDNEY) and **VCAN** (SKCM) likewise adverse; **VCAN⁺ TAMs are lower in ICI responders**, C1QC⁺ unchanged → angiogenesis-associated TAMs modulate immunotherapy response.
- **Healthy-tissue comparison (HCL, Han 2020, Scanorama):** angiogenesis genes far lower in matched healthy tissues → **TME-induced program**.
- **M1/M2 caveat:** M1 and M2 signatures are **co-expressed within the same macrophage subsets** across nearly all cancers — in vivo complexity exceeds the in vitro polarization frame.

## 6. TIM Composition Determinants (Somatic Mutation, Expression, Pathway)

- **Lasso regression (mutations → myeloid fractions):** Mono/Macro coefficients negative for BRAF (−4.39), KRAS (−12.35), PIK3CA (−10.67); **LAMP3⁺ cDC positive for ARID1A (1.70), BRAF (1.38), TP53 (1.31)**; negative for KMT2C (−1.52), MUC4 (−1.98), PTEN (−1.15).
- **MUC4 mutation** → lower LAMP3⁺ cDC fraction (Wilcoxon p=0.0039; median 2.1% no vs 0.1% yes), consistent with MUC4-modulated apoptosis.
- **Pathway-level:** apoptosis/inflammatory-response mutations associate with LAMP3⁺ cDC fraction (p=0.021); pDC linked to Hedgehog (coeff 6.72) and myogenesis (3.51); LAMP3⁺ cDC linked to inflammatory response (+3.22) and negatively to apoptosis (−1.17).
- **PYCR1 (THCA):** tumor-cell-derived (undetectable in CD45⁺ cells), upregulated tumor vs non-cancer (median 9 vs 5, p=0.036) and **correlated with SPP1⁺ TAM proportion (Spearman R=0.8, p=0.014)** — a candidate metabolic→angiogenic-TAM axis.

## 7. Methods Caveats Relevant to Interpretation

- **Doublet/ambient risk:** CD3E⁺CST3⁺ hybrid cluster explicitly removed (Scrublet); integration of platforms with divergent depth (10x 3′/5′, MARS-Seq, inDrop with ≥300 counts / <20% mito thresholds) — cross-platform comparisons require depth normalization.
- **Ro/e** >1 = enrichment; **ROGUE** (0–1) = purity/heterogeneity; origin scoring = log10 fraction of signature-gene RNA (cDC1/cDC2 |log2FC|>0.3; LAMP3⁺ vs both >0.5, adj P<0.05).
- **NicheNet** DEG thresholds log2FC>0.2 (0.15 for cDC2-derived), adj P<0.05, top-100 gene sets.
- All inferences are **associative / computational**; key markers (TPSAB1/TNF/VEGFA, DC-LAMP/T cells, CD68/SPP1/CD52) validated by IHC/IF but no functional perturbation.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "pan_cancer_myeloid_atlas_cheng2021",
    "action": "create",
    "title": "Pan-Cancer Tumor-Infiltrating Myeloid Atlas (Cheng 2021, 15 Cancer Types, 138,161 Cells)",
    "cl_id": null,
    "parent": null,
    "notes": "138,161 myeloid cells, 380 samples / 210 patients (82 new treatment-naive patients, 10 cancer types); 15 cancer types; CD45+7AAD- FACS, 10x 5' V3, two-round Scanorama, bbknn, Leiden; ROGUE/Ro-e/PAGA/Monocle2/CytoTRACE/SingleR/SCENIC/NicheNet/CellphoneDB. Parent context for all newly created TIM identities, mast TNF/VEGFA axis, LAMP3+ cDC, cDC2 subsets, TAM subtypes and composition-mutation associations."
  },
  {
    "type": "cell_identity",
    "id": "mast_cell_tnf_vs_vegf_axis",
    "action": "create",
    "title": "Mast Cell Functional Axis: TNF+ (Anti-Tumor) vs VEGFA+ (Pro-Angiogenic) States",
    "cl_id": "CL:0000097",
    "parent": "mast_cell",
    "notes": "KIT^hi TPSAB1^hi; mutually related TNF+ vs VEGFA+ substates (IHC/IF-confirmed THCA). VEGFA+ >> TNF+ in most cancers (LUNG -3.2, CRC -2.8, STAD -2.5); NPC uniquely reversed (+1.3, published 2.4) => anti-tumor TNF+ dominant. TNF+ mast cells predicted driven by TAM-derived SPP1/IL1B (NicheNet); IL1B-ADRB2 (CellphoneDB); proportion IL1B+ macrophage vs TNF+ mast cell R=0.51, p=8e-4. Prognosis: high mast signature worse OS in UCEC, better OS in NPC (P=0.0018). LUNG: TNF+ mast cells increase in residual disease after TKI."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_il1b_proinflammatory",
    "action": "create",
    "title": "Pro-Inflammatory Tumor-Enriched cDC2 (C03_cDC2_IL1B, IL1B+/TNF+/CCL3+/CCL4+)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "CD1C/CD1E/FCER1A-lineage cDC2 subset; CD163^hi/CD14^hi, CD5^lo; IL1B, TNF, CCL3, CCL4 (CD8+ T cell recruitment); TFs PRDM1, BCL6, NFAT5, EGR2, EGR4, JAZF1. Tumor-enriched (Ro/e). Resembles splenic pro-inflammatory cDC2B (Brown 2019), distinct from blood CD163+CD14+ cDC2 (Dutertre 2019). Proportions vary significantly across cancers (Kruskal-Wallis)."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_fcn1_blood",
    "action": "create",
    "title": "Blood-Enriched Pro-Inflammatory FCN1+ cDC2 (C04_cDC2_FCN1)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "FCN1^hi, CD163^hi/CD14^hi, CD5^lo; TFs FOXO1, SP1, CEBPA, KLF13, ZBTB7A. Strongly blood-enriched (Ro/e 4.58 vs tumor). Candidate peripherally recruited cDC2 state."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_isg15_interferon",
    "action": "create",
    "title": "Interferon-Inducible ISG15+ cDC2 (C05_cDC2_ISG15, CXCL10+/TNFSF10+/CASP1+)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "ISG15^hi, IFI6, IFIT1, IFITM1 (IFN-induced); TNFSF10, CASP1, CASP4 (apoptosis/pyroptosis); CXCL10. TFs IRF9, IRF7, TBL1XR1, STAT1. Shares IFN program with ISG15+ TAMs; M1 bias induced synergistically by type I + II IFNs."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_cxcl9_lamp3_precursor",
    "action": "create",
    "title": "Tumor-Dominant CXCL9+ cDC2 (C06_cDC2_CXCL9) — Predecessor of LAMP3+ cDC",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "CXCL9^hi, IDO1^+; TFs STAT5A, SMARCB1, STAT1, CXCR4. Tumor-enriched (Ro/e 1.27 tumor vs 0 blood). Transition to LAMP3+ cDC: CXCL9 down, IDO1 up => increased immunosuppression. CXCL9-detectable cells: 59.5% of cDC2-derived vs 32.7% cDC1-CLEC9A-derived LAMP3+ cDCs."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_cd1a_langerin_like",
    "action": "create",
    "title": "CD1A+ CD207+ Langerin-Like cDC2 Subset (C02_cDC2_CD1A)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "CD1A^+, CD207(langerin)^+; CD163/CD14 low; non-blood-enriched; TFs SPI1, RUNX3, RFX5, NR2C1 (C/EBP regulons down). Langerhans-like identity within the tumor cDC2 compartment."
  },
  {
    "type": "cell_identity",
    "id": "cdc2_cxcr4_steady_state",
    "action": "create",
    "title": "Steady-State HLA-DQB1^hi CXCR4+ cDC2 (C01_cDC2_CXCR4hi)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "HLA-DQB1^hi, FCER1A, CXCR4; TFs KLF3, ZNF467, HES4. Evenly distributed across tumor and non-cancer tissues — baseline/homeostatic cDC2 reference state."
  },
  {
    "type": "cell_identity",
    "id": "macro_c1qc_phagocytic",
    "action": "create",
    "title": "C1QC+ Tumor-Associated Macrophage (High Phagocytosis, Low M2)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "C1QC^hi TAM widely present across cancers; high phagocytosis score (GSVA in LUNG); unexpectedly lower canonical M2 signature than assumed; SPP1 mutually exclusive in CRC/BRCA. PAGA: closer connectivity to LYVE1+ RTMs than CD14+ monocytes. Unchanged in ICI responders (MEL, Sade-Feldman)."
  },
  {
    "type": "cell_identity",
    "id": "macro_isg15_interferon",
    "action": "create",
    "title": "ISG15+ Interferon-Inducible Tumor-Associated Macrophage",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "ISG15^hi, IFIT1, IFITM1, TNFSF10, CASP1/4, CXCL10; high canonical M1 signatures; widely detected across cancers. Shares IFN-induced program with C05_cDC2_ISG15."
  },
  {
    "type": "cell_identity",
    "id": "macro_vcan_angiogenic",
    "action": "create",
    "title": "VCAN+ Pro-Angiogenic TAM (SPP1-Compensatory; BRCA, SKCM)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Tumor-enriched angiogenesis-high / phagocytosis-low TAM where SPP1+ TAMs are absent (BRCA, MEL/SKCM); high VCAN. High VCAN => survival disadvantage in SKCM (TCGA Cox). Lower in ICI responders (MEL) — angiogenesis-associated TAMs influence response."
  },
  {
    "type": "cell_identity",
    "id": "macro_inhba_angiogenic",
    "action": "create",
    "title": "INHBA+ Pro-Angiogenic TAM (GI Cancers: STAD, ESCA)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Compensatory pro-angiogenic TAM (INHBA) where SPP1+ TAMs absent; cancer-restricted to ESCA, STAD, THCA per heatmap 1F."
  },
  {
    "type": "cell_identity",
    "id": "macro_fn1_angiogenic",
    "action": "create",
    "title": "FN1+ CD52+ Pro-Angiogenic TAM (KIDNEY)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "KIDNEY-specific angiogenesis-high TAM; high CD52 (multi-color IHC: CD68/SPP1/CD52); FACS. High FN1 => worse survival in KIDNEY (TCGA Cox)."
  },
  {
    "type": "feature",
    "id": "tam_angiogenesis_vs_phagocytosis_axis",
    "action": "create",
    "title": "TAM Dichotomy: Angiogenesis-High vs Phagocytosis-High Signature Axis (Table S5)",
    "cl_id": null,
    "parent": null,
    "notes": "Extension of Zhang 2020 CRC duality across 15 cancers: SPP1+ TAMs = angiogenesis-high/phagocytosis-low; C1QC+ TAMs = phagocytosis-high; ISG15+ TAMs = M1-high. Compensatory angiogenesis programs (VCAN/INHBA/FN1 where SPP1+ absent). Angiogenesis genes far lower in matched healthy tissue (HCL, Han 2020) => TME-induced. Bulk TCGA Cox and MEL ICI response support prognostic/clinical relevance."
  },
  {
    "type": "feature",
    "id": "m1_m2_coexpression_caveat",
    "action": "create",
    "title": "In Vivo M1/M2 Signature Co-Expression Caveat (TAM Polarization Limit)",
    "cl_id": null,
    "parent": null,
    "notes": "M1 and M2 canonical gene signatures are co-expressed within the same macrophage subsets across nearly all 15 cancers; in vivo TAM states are not reducible to the in vitro M1/M2 polarization frame. Interpretational caveat applied to macrophage annotations in the pan-cancer atlas."
  }
]
```