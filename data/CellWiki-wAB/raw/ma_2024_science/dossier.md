# CellWiki v3 Dossier — Ma et al. (2024) *Science*: A Blueprint for Tumor-Infiltrating B Cells Across Human Cancers

## 1. Study Scope & Cohort Architecture

Ma et al. profile **474,718 single B-cell transcriptomes** (69.24% newly generated) across **477 samples / 269 donors / 20 cancer types**, including COAD, LIHC, THCA, GBC, STAD, LC, THYM, PAAD, CESC, HNSC, RCC, BLCA, GIST, OV, BRCA, CHOL, PRAD, SKCM, LGG. B-cell-rich indications were pre-selected by TCGA deconvolution (6 algorithms, n = 8,863 samples, 31 types). Tissues span **tumor, lymph-node metastases (LN_Mets), adjacent normal, and peripheral blood**. Paired **scBCR-seq** covers 166,733 cells (150,949 clonotypes, 61 donors, 15 cancers; 12.76% clonal, 21,268 expanded clonotypes). A paired **scRNA-seq + scATAC-seq** arm profiles **53,428 tumor-infiltrating B cells (TIBs)** from 9 patients / 5 cancer types (median 11,853 fragments; 67.87% Tn5 insertions in peaks), with multiplex IHC (mIHC) on tissue microarrays, 81 spatial-transcriptomics datasets (9 cancers), mass-spectrometry metabolomics, ¹³C-glutamine tracing, Seahorse OCR, and in vitro differentiation/co-culture. A validated caveat: "stressed B cells" partly reflect 37 °C collagenase digestion and were confirmed against 4 °C mechanical dissociation + mIHC.

## 2. Fifteen B-Cell Subsets (B_01–B_15) and Tissue Preference

| Subset | State | Defining markers | Notes / tissue |
|---|---|---|---|
| **B_01 Naïve** | Naïve | TCL1A, FCER2 (CD23), IGHD; ETS1 activity | blood-enriched; TLS **center** |
| **B_02 IFIT3⁺ naïve** | IFN-stimulated naïve | IFIT3, IFI44L, ISG15 | LN_Mets-enriched; mucosal-healing |
| **B_03 Stressed (HSP⁺)** | Stressed | HSP genes, HIF1A, NFE2L2, RELB, NFKB1/2 | validated TIB state; tumor-preferring; TLS center |
| **B_09 AtM** | Activated memory / atypical, exhausted-like | DUSP4, ITGAX, FCRL5, ZEB2, FGR, PRDM1, IRF4, XBP1, **PDCD1, CD274, CTLA4, ENTPD1, LAG3, HAVCR2, TOX, TOX2, ZBED2, BATF, RBPJ, VDR**; TBX21/T-bet; CD32A/B; CD80/86 | **CD27-lo, CD38-lo, IRF8-lo, SDC1-lo**; retained IGHD/IGHM; blood highest; EF-dominant cancers (LIHC, PAAD, CESC, HNSC); center of **immature TLS** |
| **B_10 Pre-GC** | Transitional | PSME2, NME1, ENO1 | intermediate naïve↔GC/PB; LN_Mets & tumor |
| **ACB (3 subclusters)** | Activated B | CD69, CD83; EGR1⁺ subset | EGR1⁺ tumor-preferring; ACB→29% of EF-derived ASCs |
| **Bm (ITGB1⁺/CRIP2⁺ memory)** | Memory | CRIP2, ITGB1, IGHA1/2, IGHG2; CD24/CD38/SELL | **CD27-hi, CD38-hi, IRF8-hi, SDC1-hi**; mature TLS; favorable prognosis |
| **GC LZ (LMO2⁺)** | Germinal center | LMO2; POU2F1, MEF2B, BCL6 | LN_Mets; GC-dominant cancers |
| **GC DZ (CXCR4⁺)** | Germinal center | CXCR4 | LN_Mets |
| **Cycling GC** | Proliferating | MKI67 | LN_Mets |
| **MT1X⁺ B** | — | MT1X | LN_Mets |
| **TXNDC5⁺ PB** | Plasmablast | TXNDC5 | median 0.13% of TIBs; tumor |
| **MZB1⁺ PC** | Plasma cell | MZB1 | median 12.52% of TIBs (1.85% CHOL → 70.18% COAD); **adjacent normal** |

**AtM vs non-tumor atypical B cells** (autoimmune/HBV comparators): tumor AtM is enriched for stress (FOSB, HSPA1A), IFN-induced (IFITM1, IFI30), activation (CD83, NR4A1, CD69), inflammatory-response and hypoxia pathways; non-tumor AtM retains naïve genes (TXNIP, IGHD), metabolic genes (MT-ATP6, NDUFB1) and angiogenesis/metabolism programs.

## 3. Plasma-Cell (ASC) Subclusters PC01–PC10

PC01 NME2 (LN_Mets & blood; pre-GC signature PSME2/ENO1) · PC02 RGS13 (LN_Mets) · PC03 DUSP5 (GC-derived ASC-enriched) · PC04 HSPA1A/B (tumor; GC-derived) · PC05 NEAT1 (tumor) · PC06 SLC3A2 (tumor & adjacent) · **PC07 CD83** (HLA-DR, FOXP1, IGHM; **EF-derived ASC-enriched**, early PC) · PC08 IFI6 (tumor) · PC09 RGS13 (adjacent normal) · PC10 SPINK2 (adjacent normal; GC-derived). ASC compartment shows the **highest gene-expression heterogeneity** (ROGUE) of all 15 subsets; ASC diversity is highest in tumor (Shannon P<0.01), and tumor ASCs carry higher clonotype diversity and more expanded clones at lower clonal frequency.

## 4. Two Divergent Differentiation Pathways: GC-Derived vs Extrafollicular (EF)-Derived ASCs

**BCR lineages**: GC-derived ASCs share BCR with Bm (66%), cycling GC (13%), GC LZ (12%), GC DZ (7%). EF-derived ASCs share with **AtM (47%)**, **ACB (29%)**, IFIT3⁺ (8%), HSP⁺ (6%), pre-GC (5%), MT1X⁺ (3%). Median EF-derived ASC frequency in tumor = **1.52%** (IQR 0.35–4.37%) vs GC-derived **0.45%** (0.13–2.29%).

| Feature | EF-derived ASCs | GC-derived ASCs |
|---|---|---|
| Clonality | oligoclonal (top-5 clonotypes 11.51% vs 3.20%) | polyclonal |
| SHM | **lower** (IGHA 4.65% vs 6.05%, P=2.5e-12; IGHM 0% vs 4.61%, P<2.2e-16) | higher, positive selection in CDR of IGHA2/IGHG2 |
| Isotype | IGF-induced IgG CSR, IGHG4↑, unswitched IGHM in adjacent/blood | IGHA1/IGHA2 expansion + CSR |
| IGHV | IGHV3-15, 3-23, 3-33, 3-49, 4-34, 4-59 (polyreactive) | IGHV1-8, IGHV1-24 |
| Phenotype | **IRF8-hi, CD83, HLA-DR-hi, FOXP1**; early-differentiation (CytoTRACE, scTour, Monocle3) | mature PC, high Ig output; glycolysis/OXPHOS/FA metabolism |
| Enriched PC clusters | PC07 CD83 | PC03 DUSP5, PC04 HSPA1A, PC10 SPINK2 |
| mIHC validation | IRF8⁺ ASC 13.67% vs 6.58% (P=0.0315); HLA-DR⁺ 50% vs 34.09% (P=0.0066); **IRF4⁺ 55.09% vs 50% (P=0.0416)**; **RUNX2⁺ 26.11% vs 56.89% (P<0.0001)** | |

**Cancer-type pathway preference**: GC-dominant — COAD, THCA (via GC DZ/LZ/cycling), GBC, STAD, LC, THYM (via Bm). EF-dominant — LIHC, PAAD, CESC, HNSC (via AtM); RCC, BLCA (via pre-GC/ACB); GIST (via IFIT3⁺). Mixed/equal — OV, BRCA.

**In vitro** (LIHC-sorted naïve/Bm/AtM; R848 + IL-2 + IL-10 + IL-21, 11 d): differentiation efficiency **Bm > AtM > naïve** (AtM vs naïve P=0.035; AtM vs Bm P=0.0027).

## 5. Epigenomic Regulation (sorted CD19⁺ scATAC-seq, 53,428 TIBs)

Eight analogous populations recovered (naïve, 2 ACB, Bm, AtM, GC DZ, GC LZ, PC). Shared accessibility: naïve/ACB/Bm → **BCL11A, ELF2, SPIB, STAT6**; GC DZ/LZ → **CTCFL, EBF1, HMGA1, POU2F1**. Subset-defining TFs: naïve → **ETS1**; AtM → **TBX21, FOSL2, BATF**; GC → POU2F1, MEF2B, BCL6; PC → IRF2–8, PRDM1, ZNF652. Lineage TF cascade: PAX5 → BCL11A → POU2F2 → EBF1 → REL → TBX21 → PRDM1 → IRF4 → RORA → RUNX2 → XBP1. Pathway-stratified motif differences: EF-dominant Bm/AtM → **AP-1 (FOS, JUN)**; GC-dominant Bm/AtM → **NF-κB (REL, RELA, RELB)**; EF-dominant PCs → IRF1/3/4/5/8 + STAT2; GC-dominant PCs → RUNX1–3. Pipeline: cellranger-atac v1.2.0 → ArchR v1.0.2 (doublet scoring, Harmony v0.1.0 batch correction, MACS2 reproducible peak set, `addGeneIntegrationMatrix`, co-accessibility/Peak2Gene, cisbp motif deviations).

## 6. GC-Independent AtM Development

AtM and GC B cells are **not interchangeable**: comparable IGHV usage and CDR3 aa length but distinct SHM profiles; phylogenetic trees segregate by origin; Monocle3 splits naïve cells into **path 1 (AtM)** — progressive exhaustion score (PDCD1, ENTPD1, HAVCR2) with a low-affinity signature — and **path 2 (cycling GC)** with high-affinity signature + CD24/CD38/SELL upregulation. The naïve→AtM axis passes through **IFIT3⁺ B cells** (shared BCR in HNSC, OV, GIST, BRCA, CESC). Along path 1, **CSR machinery genes (APEX1, APEX2, XRCC5, XRCC6, POLD2, AICDA)** are progressively upregulated: CSR without GC. Functional output: AtM and AtM-derived ASCs produce **autoantibodies**; Bm-derived ASCs produce **tumor-associated-antigen-reactive** IgG/IgA/IgM. AtM are immunoregulatory — more IL-10/TGFβ, higher PD-L1, suppress CD4⁺/CD8⁺ T-cell proliferation, reduce IFNγ/TNFα/granzyme B, and promote Treg and exhausted T-cell differentiation.

## 7. TLS Spatial Architecture and the Tph Niche

TLS staging: immature (stage I–II lymphoid aggregates) vs mature (stage III–IV GC-like with CD21-long/CD23/CD35⁺ fDCs). **AtM B cells are significantly enriched in immature TLS at the TLS center** and relocate to the **marginal periphery** upon maturation; naïve B cells remain central; **Bm predominate in mature TLS**; ASC density does not differ across stages. TLS interface bands are segmented into 20 × 20 µm shells (PerkinElmer Vectra 3, Inform v2.6.0, HALO, spatstat v2.3-4). AtM correlate with **PD1^Hi CD4⁺ Tph cells (PD1^Hi CXCL13⁺ CXCR5⁻)** via the **IL-21–IL-21R** axis (CellChat + mIHC: Tph density higher within 20 µm of AtM; LIHC TMA, n=180); in vitro, Tph induce AtM from healthy blood B cells more efficiently than Th or Treg (1:5 co-culture, 7 d; attenuated by anti-IL-21R). AtM also correlate with PD1^Hi exhausted T cells and Tfh/Th1 signals (IFNγ, IL-21, CD40L).

## 8. Metabolic–Epigenetic Control of AtM (Glutamine → α-KG → TBX21/BATF)

AtM upregulate glutamine/glutamate and sphingolipid metabolism (**GLS, GLA, PTGES3**); Bm upregulate arachidonic-acid metabolism. Tumor glutamine is higher in EF-dominant cancers (LIHC, CESC, RCC) than GC-dominant (STAD, LC); higher in LIHC tumor vs adjacent (n=109); lower in COAD/STAD. In vitro, R848 + IFNγ or glutamine increases AtM and decreases Bm; the GLS inhibitor CB839 attenuates this. Glutamine reduces mitochondrial respiration and glycolysis (OCR/ATP). ¹³C-glutamine tracing: glutamine → glutamate (M5) → α-KG (M5) → succinate (M4) → fumarate (M4) → pyruvate (M3) → lactate (M3). **Dimethyl-α-KG rescues AtM differentiation under GLS inhibition and induces AtM alone.** Epigenetically, glutamine increases H3K27me3 and scATAC shows robust activation of **AtM identity peaks** with enriched **TBX21 and BATF** motifs; **T-bet overexpression + glutamine** further increases AtM. Signaling: PI3K–AKT–mTORC1 and xenobiotic metabolism activated (PIK3IP1, AKT1; higher phospho-mTORC1/phospho-S6/phospho-AKT in tumor AtM; rapamycin blocks glutamine-induced AtM). R848-only B cells instead run OXPHOS + fatty-acid metabolism with high CSR genes.

## 9. Clinical & Prognostic Associations

Bm fraction of CD20⁺ B cells associates with **favorable overall survival**, AtM with **worse survival** (COAD n=98; STAD; LC; LIHC n=358 by mIHC). In anti-PD1 cohorts, the **AtM signature predicts treatment resistance**, the **Bm signature improved response and longer survival** (SKCM n=26; LC n=21 PFS). EF-pathway tumors link to immunosuppressive microenvironments and worse outcomes. Therapeutic implication: target AtM / preserve protective GC function, and potentially switch EF→GC via B-cell glutamine metabolism.

---

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "atypical_memory_b_cell_tumor_atm",
    "action": "create",
    "title": "Tumor-Inflicted Atypical Memory B Cell (AtM B cell; DUSP4+ ITGAX+ FCRL5+ PDCD1+ — GC-Independent Exhausted-Like TIB)",
    "cl_id": "CL:0000788",
    "parent": "age_associated_b_cell_itgax_tbx21",
    "notes": "Genes: DUSP4, ITGAX (CD11c), FCRL5, FCRL2/3/4, ZEB2, FGR, PRDM1, IRF4, XBP1, TBX21/T-bet, BATF, RBPJ, VDR, PDCD1/CD274/CTLA4/ENTPD1/LAG3/HAVCR2, TOX/TOX2, ZBED2; CD27-lo CD38-lo IRF8-lo SDC1-lo, retains IGHD/IGHM. GC-independent lineage from naive via IFIT3+ B; low SHM/CSR, oligoclonal; autoantibody-producing; IL-10/TGFb-hi, PD-L1+, suppresses CD4/CD8 proliferation. Enriched in immature TLS center, EF-dominant cancers (LIHC, PAAD, CESC, HNSC), blood highest. Correlates with worse survival and anti-PD1 resistance. Related but distinct from existing age_associated_b_cell_itgax_tbx21 and taab_b_abc_fcrl4 (TAAB)."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_memory_itgb1_crip2_tumor",
    "action": "create",
    "title": "Tumor-Infiltrating Memory B Cell (Bm; CRIP2+ ITGB1+ CD27+ CD38+ IRF8+ SDC1+ — Mature-TLS, Favorable-Prognosis)",
    "cl_id": "CL:0000787",
    "parent": "b_cell",
    "notes": "Bm subset in pan-cancer TIB atlas (Ma 2024): CRIP2, ITGB1, IGHA1/IGHA2, IGHG2, CD24/CD38/SELL; CD27-hi CD38-hi IRF8-hi SDC1-hi vs AtM. Predominates in mature GC-like TLS (fDC+), GC-dominant cancers (COAD, THCA, GBC, STAD, LC, THYM). Mediates GC-derived ASC pathway (66% BCR sharing), produces tumor-antigen-reactive IgG/IgA/IgM. Associated with favorable OS and anti-PD1 response (SKCM, LC). mIHC in COAD/STAD/LC/LIHC. Distinct from b_memory_classical_txnip (TXNIP+ classical)."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_naive_tcl1a_fcer2_tib",
    "action": "create",
    "title": "Naive B Cell (TCL1A+ FCER2/CD23+ IGHD+ ETS1-Activity; TLS-Center Resident)",
    "cl_id": "CL:0000788",
    "parent": "b_cell",
    "notes": "B_01 naive B subset of pan-cancer TIB atlas (Ma 2024): TCL1A, FCER2 (CD23), IGHD; ETS1 TF accessibility (naive-specific); shared BCL11A/ELF2/SPIB/STAT6 with ACB and Bm. Blood-enriched, stays at TLS center regardless of maturity stage. Branch point for Monocle3 path 1 (AtM) vs path 2 (cycling GC)."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_stressed_hsp_hif_hnfkb_tib",
    "action": "create",
    "title": "Stressed Tumor-Infiltrating B Cell (HSP-Hi, HIF1A+ NFE2L2+ NFKB1/2+ — Validated TIB State, Tumor-Preferring)",
    "cl_id": "NULL",
    "parent": "b_cell",
    "notes": "B_03 subset of Ma 2024 pan-cancer TIB atlas. HSP genes, HIF1A, NFE2L2, RELB, NFKB1/NFKB2; tumor-preferring OR>1; TLS center. Analogous to pan-cancer stressed T cells. Partly induced by 37C collagenase digestion, validated against 4C mechanical dissociation + mIHC."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_ifit3_interferon_naive_tib",
    "action": "create",
    "title": "IFN-Stimulated Naive B Cell (IFIT3+ IFI44L+ ISG15+ — LN-Metastasis-Enriched, Naive-to-AtM Transition)",
    "cl_id": "CL:0000788",
    "parent": "b_cell_naive_tcl1a_fcer2_tib",
    "notes": "B_02 subset of Ma 2024 pan-cancer TIB atlas. IFIT3, IFI44L, ISG15; mucosal-healing/injury-associated; LN_Mets-enriched. Shares BCR with AtM in HNSC, OV, GIST, BRCA, CESC — sits on naive-to-AtM branch."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_pre_gc_psme2_nme1_transitional",
    "action": "create",
    "title": "Pre-GC Transitional B Cell (PSME2+ NME1+ ENO1+ — Naive/GC/PB Intermediate)",
    "cl_id": "CL:0000818",
    "parent": "b_cell",
    "notes": "B_10 subset of Ma 2024 pan-cancer TIB atlas. PSME2, NME1, ENO1; transcriptionally intermediate between naive, GC, and plasmablast; LN_Mets and tumor enriched; EF-pathway contributor (5% BCR sharing with EF-derived ASCs in RCC/BLCA EF-dominant cancers)."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_activated_acb_cd69_cd83_egr1_tib",
    "action": "create",
    "title": "Activated B Cell (ACB; CD69+ CD83+ — EGR1+ Subset Tumor-Preferring; Contributes 29% of EF-Derived ASCs)",
    "cl_id": "CL:0000788",
    "parent": "b_cell",
    "notes": "Three ACB subclusters (incl. EGR1+ and CD83+) in Ma 2024 pan-cancer TIB atlas. CD69, CD83; EGR1+ ACB tumor-preferring. Accounts for 29% of EF-derived ASC lineage (BCR sharing). Mimics T-bet/BATF chromatin state and AP-1 (FOS/JUN) motif activity in EF-dominant cancers."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_gc_lz_lmo2_pou2f1_mef2b",
    "action": "create",
    "title": "Germinal Center Light Zone B Cell (LMO2+ POU2F1+ MEF2B+ BCL6+ — LN-Metastasis-Predominant)",
    "cl_id": "CL:0000844",
    "parent": "germinal_center_b_cell",
    "notes": "GC LZ subset of Ma 2024 TIB atlas. LMO2, POU2F1, MEF2B, BCL6; CTCFL/EBF1/HMGA1/POU2F1 shared GC TF accessibility. LN_Mets-predominant, GC-dominant cancers (COAD, THCA). Contributes 12% of GC-derived ASC BCR lineages. Distinct from generic germinal_center_b_cell_germinal_center (MKI67+) and b_cell_bfoc."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_gc_dz_cxcr4_cycling_tib",
    "action": "create",
    "title": "Germinal Center Dark Zone & Cycling GC B Cell (CXCR4+ DZ / MKI67+ Cycling — LN-Metastasis-Predominant)",
    "cl_id": "CL:0000844",
    "parent": "germinal_center_b_cell",
    "notes": "GC DZ (CXCR4+) and cycling GC (MKI67+) subsets of Ma 2024 TIB atlas; LN_Mets-enriched. CTCFL, EBF1, HMGA1, POU2F1 shared GC TF accessibility. Cycling GC contributes 13% of GC-derived ASC BCR lineages; GC DZ contributes 7%."
  },
  {
    "type": "cell_identity",
    "id": "b_cell_mt1x_metallothionein_lnmet",
    "action": "create",
    "title": "MT1X+ Metallothionein-High B Cell (LN-Metastasis-Enriched, Minor TIB Subset)",
    "cl_id": "CL:0000788",
    "parent": "b_cell",
    "notes": "Minor B subset of Ma 2024 pan-cancer TIB atlas defined by MT1X; LN_Mets-enriched; contributes 3% of EF-derived ASC BCR sharing."
  },
  {
    "type": "cell_identity",
    "id": "b_plasmablast_txndc5_tumor",
    "action": "create",
    "title": "TXNDC5+ Plasmablast (Tumor-Enriched; Median 0.13% of TIBs — Separated from PC Subclusters)",
    "cl_id": "CL:0000980",
    "parent": "plasma_cell",
    "notes": "TXNDC5+ plasmablast (PB) subset of Ma 2024 TIB atlas; median 0.13% of TIBs; tumor-enriched. Excluded from PC01-PC10 subclustering (MZB1+ PC make up median 12.52% of TIBs, 1.85% CHOL to 70.18% COAD). Related: b_plasmablast_mki67, b_plasmablast_early_mhc2_ms4a1_ltb."
  },
  {
    "type": "cell_identity",
    "id": "b_plasma_cell_cd83_irf8_ef_early_pc",
    "action": "create",
    "title": "EF-Derived Early Plasma Cell PC07 (CD83+ HLA-DR+ FOXP1+ IRF8+ IGHM+ — Extrafollicular Pathway ASC)",
    "cl_id": "CL:0000786",
    "parent": "plasma_cell",
    "notes": "PC07 CD83 plasma-cell cluster of Ma 2024 TIB atlas (PC01-PC10); LN_Mets & blood; the canonical EF-derived ASC cluster (early immune-response PC phenotype). HLA-DR+ FOXP1+ IGHM+, IRF8-hi. Validated by mIHC: IRF8+ ASC 13.67% vs 6.58% (P=0.0315), HLA-DR+ 50% vs 34.09% (P=0.0066), IRF4+ 55.09% vs 50% (P=0.0416) EF vs GC. Early differentiation state (CytoTRACE, scTour, Monocle3)."
  },
  {
    "type": "cell_identity",
    "id": "b_plasma_cell_gc_derived_dusp5_hspa1a_spink2",
    "action": "create",
    "title": "GC-Derived Mature Plasma Cell Clusters (PC03 DUSP5 / PC04 HSPA1A / PC10 SPINK2 — High-SHM, High-Affinity)",
    "cl_id": "CL:0000786",
    "parent": "plasma_cell",
    "notes": "PC03 DUSP5 (LN_Mets & tumor), PC04 HSPA1A/HSPA1B (tumor), PC10 SPINK2 (adjacent normal) enrich for GC-derived ASCs in Ma 2024 TIB atlas. Higher SHM, positive selection in IGHA2/IGHG2 CDR, high Ig gene expression, glycolysis/OXPHOS/FA metabolism, late differentiation; RUNX2+ by mIHC (56.89% vs 26.11% EF, P<0.0001)."
  },
  {
    "type": "cell_identity",
    "id": "b_plasma_cell_tumor_neat1_slc3a2_ifi6",
    "action": "create",
    "title": "Tumor-Associated Plasma Cell Clusters PC05 NEAT1 / PC06 SLC3A2 / PC08 IFI6",
    "cl_id": "CL:0000786",
    "parent": "plasma_cell",
    "notes": "Tumor-enriched plasma-cell subclusters of Ma 2024 TIB atlas: PC05 NEAT1 (tumor), PC06 SLC3A2 (tumor & adjacent normal), PC08 IFI6 (tumor, IFN-inducible). Plus PC01 NME2 (LN_Mets & blood), PC02/PC09 RGS13 (LN_Mets / adjacent normal). ASC compartment shows highest expression heterogeneity (ROGUE) of all 15 B subsets."
  },
  {
    "type": "feature",
    "id": "extrafollicular_vs_gc_asc_dichotomy_true",
    "action": "create",
    "title": "Extrafollicular (EF) vs Germinal-Center (GC) ASC Differentiation Dichotomy — BCR Lineage, SHM, IGHV, Isotype and Cancer-Type Stratification",
    "aliases": ["EF-derived ASC pathway", "GC-derived ASC pathway", "extrafollicular ASC", "AtM-derived ASC", "GC-independent ASC"],
    "notes": "Ma 2024 TIB atlas: EF-derived ASCs share BCR with AtM (47%), ACB (29%), IFIT3+ (8%), HSP+ (6%), pre-GC (5%), MT1X+ (3%); GC-derived with Bm (66%), cycling GC (13%), GC LZ (12%), GC DZ (7%). Median tumor frequency EF 1.52% vs GC 0.45%. EF: oligoclonal (top5=11.51%), lower SHM (IGHA 4.65% vs 6.05% P=2.5e-12; IGHM 0% vs 4.61% P<2.2e-16), IGHG4+, IGHV3-15/3-23/3-33/3-49/4-34/4-59, autoantibody-biased. GC: higher SHM, IGHA1/2 CSR+expansion, IGHV1-8/1-24, tumor-antigen-reactive. Tumor types: GC-dominant (COAD, THCA, GBC, STAD, LC, THYM); EF-dominant (LIHC, PAAD, CESC, HNSC, RCC, BLCA, GIST); mixed (OV, BRCA)."
  },
  {
    "type": "feature",
    "id": "tph_il21_atm_b_cell_niche_axis",
    "action": "create",
    "title": "PD1-hi CXCL13+ Tph (CD4) - IL-21 - IL-21R - AtM B Cell Niche Axis (TLS, <20 um proximity)",
    "aliases": ["Tph-AtM axis", "IL-21-IL-21R AtM induction", "PD1hi Tph niche", "Tph IL-21 AtM differentiation"],
    "notes": "Ma 2024: AtM B cells correlate spatially with PD1-hi CD4 Tph cells (PD1hi CXCL13+ CXCR5-) via IL-21-IL-21R (CellChat); Tph density higher within 20um of AtM (LIHC TMA, n=180). In vitro Tph induce AtM from healthy blood B cells more efficiently than Th or Treg (1:5 co-culture, 7d; attenuated by anti-IL-21R). Contradicts prior mouse Tfh AtM reports. mIHC: PerkinElmer Vectra 3, HALO, spatstat; 20x20um TLS interface shells."
  },
  {
    "type": "feature",
    "id": "glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis",
    "action": "create",
    "title": "Glutamine-aKG Metabolic-Epigenetic Control of AtM B Cell — GLS, H3K27me3, TBX21/BATF Element Activation",
    "aliases": ["glutamine-AtM axis", "GLS-AtM differentiation", "a-KG TBX21 BATF AtM", "glutamine catabolism AtM"],
    "notes": "Ma 2024: AtM upregulate GLS, GLA, PTGES3; tumor glutamine higher in EF-dominant (LIHC, CESC, RCC) than GC-dominant (STAD, LC); 13C-glutamine tracing (glutamine->glutamate M5->a-KG M5->succinate M4->fumarate M4->pyruvate M3->lactate M3). R848+IFNgamma or glutamine increases AtM, reduced by GLS inhibitor CB839, rescued by dimethyl-a-KG alone; glutamine reduces OCR/ATP; increases H3K27me3; robust activation of AtM identity peaks enriched for TBX21 and BATF motifs; T-bet overexpression + glutamine further increases AtM. PI3K-AKT-mTORC1 activated (PIK3IP1, AKT1, phospho-mTORC1/S6/AKT up); rapamycin reduces glutamine-induced AtM. R848-only B cells instead run OXPHOS/FA metabolism with CSR genes."
  },
  {
    "type": "feature",
    "id": "atmb_regulatory_signature_anti_pd1_resistance",
    "action": "create",
    "title": "AtM/Bm Balance as Prognostic & Immunotherapy Response Axis (AtM = Resistance, Bm = Favorable)",
    "aliases": ["AtM-Bm prognostic ratio", "Bm survival signature", "AtM anti-PD1 resistance signature"],
    "notes": "Ma 2024 mIHC: Bm within CD20+ B cells associates with favorable OS; AtM with worse OS (COAD n=98, STAD, LC, LIHC n=358). Anti-PD1 cohorts: AtM signature predicts resistance; Bm signature improved response/longer survival (SKCM n=26; LC n=21 PFS). EF-pathway tumors link to immunosuppressive microenvironment and worse outcomes. Related existing features: circulating_cd8_mhc2_predictive_signature, tstr_state_immunotherapy_resistance_signature."
  },
  {
    "type": "context",
    "id": "pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024",
    "action": "create",
    "title": "Pan-Cancer Tumor-Infiltrating B Cell Atlas (Ma 2024; 474,718 B cells, 269 donors, 20 cancer types, paired scBCR-seq + scATAC-seq + mIHC)",
    "aliases": ["Ma 2024 TIB atlas", "Pan-cancer TIB atlas", "pancancer.cn/B", "A blueprint for tumor-infiltrating B cells across human cancers"],
    "notes": "Ma et al. Science 2024 (10.1126/science.adj4857). 474,718 single B-cell transcriptomes (69.24% new), 477 samples, 269 donors, 20 cancers (COAD, LIHC, THCA, GBC, STAD, LC, THYM, PAAD, CESC, HNSC, RCC, BLCA, GIST, OV, BRCA, CHOL, PRAD, SKCM, LGG); pairs scBCR-seq (166,733 cells, 150,949 clonotypes, 12.76% clonal, 21,268 expanded) and scATAC-seq on 53,428 TIBs (9 patients, 5 cancers); mIHC tissue microarrays; 81 spatial datasets (9 cancers); MS metabolomics, 13C-glutamine tracing, Seahorse OCR; 15 B subsets (B_01-B_15) + PC01-PC10; CD19+ sorted; portal http://pancancer.cn/B/. Caveat: stressed B cells partly digestion-induced."
  }
]
```