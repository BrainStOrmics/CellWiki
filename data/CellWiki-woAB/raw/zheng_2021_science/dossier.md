# Pan-Cancer T Cell Landscape — Zheng et al. 2021 (Science) — Dossier

## 1. Study Scope & Design

Zheng et al. assemble a **pan-cancer single-cell T cell atlas of 397,810 T cells from 316 donors across 21 cancer types**, combining 46.4% newly generated profiles with curated published datasets. Three anatomical compartments are sampled — **tumor, adjacent normal tissue, and peripheral blood** — enabling comparison of tissue preference. Paired TCR information is available for **168,901 cells / 92,533 clonotypes / 87 donors / 15 cancer types** (10x V(D)J plus Smart-seq2 TCR assembly); **53.9% of TCR-reconstructed cells are clonal**, yielding **14,631 expanded clonotypes**.

Integration follows a **"minicluster" + Harmony** strategy, producing **17 CD8+ and 24 CD4+ metaclusters**, each of which is shared by ≥80% of cancer types — i.e., a common pan-cancer T cell vocabulary with cancer-type-specific proportional shifts. Treatment-naïve composition analysis uses CD8+ cells from blood (n=46), normal (n=82), and tumor (n=197) patients, and CD4+ cells from blood (n=15), normal (n=51), and tumor (n=163) patients.

Analytic toolkit: STARTRAC (expansion, migration, pTrans indices), Monocle3 and RNA velocity for trajectories, diffusion maps, SCENIC regulon specificity scoring, NicheNet ligand–target inference, and reanalysis of scATAC-seq from basal cell carcinoma for TF-motif accessibility.

## 2. CD8+ T Cell Metaclusters

**Taxonomy (17 metaclusters):** GZMK+ early Tem, GZMK+ Tem, Temra, IL7R+ Tm, Tn, ZNF683+CXCR6− Tm, ZNF683+CXCR6+ Trm, KIR+TXK+ NK-like, KIR+EOMES+ NK-like, NME1+ T, Tc17, ISG+ CD8+ T, and **four Tex populations** — terminal Tex, GZMK+ Tex, OXPHOS− Tex, TCF7+ Tex.

**Pan-cancer frequencies (Shannon diversity 0.67):** IL7R+ Tm 0.17, Temra 0.17, GZMK+ early Tem 0.16, ZNF683+CXCR6+ Trm 0.15, Tc17 0.08, uncharacterized 0.08, Tn 0.06, ZNF683+CXCR6− Tm 0.06, KIR+TXK+ NK-like 0.06, GZMK+ Tem 0.05, ISG+ CD8+ T 0.05, terminal Tex 0.04, KIR+EOMES+ NK-like 0.04, GZMK+ Tex 0.02, OXPHOS− Tex 0.02, TCF7+ Tex 0.02, NME1+ T 0.02. Diversity is **tumor > normal > blood** (P<0.01, two-sided Wilcoxon).

**Tissue preference.** Tumor-enriched (OR>1.5): all four CD8+ Tex groups, ISG+ CD8+ T, and (CD4-side) TNFRSF9+ Treg and TFH/TH1. Blood-preferring: naïve and Temra cells of both lineages. Tumor-preferring ISG+ states include ISG+ Th, ISG+ CD8+ T, and ISG+ Treg.

**Tc17 / MAIT.** c16/Tc17 cells show ~50% semi-invariant MAIT TCRα chains; both MAIT and non-MAIT Tc17 express type-17 genes. The MAIT-TCRα+ Tex subset carries exhaustion plus partial Tc17 signature, consistent with Tc17 derivation.

**Terminal Tex.** TOX, TIGIT, CTLA4, TNFRSF9 (pan-Tex), plus ENTPD1 marking terminal differentiation, alongside retained IFNG/GZMB effector potential and MYO1E/MYO7A.

**TCF7+ Tex (rare).** TCF7-high, HAVCR2/LAG3-low, with CD200, GNG4, IGFBP4, IGFL2 and lymph-node-trafficking genes CCR7/SELL — a stem-like committed Tex state.

**ISG+ CD8+ T.** Not an independent lineage; a **mixture of Tem/Trm and other states in an interferon-responsive activation state**, positioned between non-exhausted and exhausted cells.

**Expansion / migration.** Temra (CD8 and CD4) have the highest expansion index (~0.02–0.28) but <2% tumor proliferation; **NME1+ T is the hyper-proliferative outlier (~0.48)** with moderate expansion; terminal Tex intermediate; TNFRSF9+ Treg and OXPHOS− Tex show moderate proliferation with low expansion. Temra also carry the **highest STARTRAC migration index** between blood and tumor/normal in most cancers, and cancer patients have more blood CD8+ Temra than healthy donors.

**Tumor-reactivity markers (pTRTs).** Potentially tumor-reactive T cells — clonotypes shared with expanded TILs and showing high TCR signaling/proliferation — are most frequent among **CD8+ terminal Tex and CD4+ TNFRSF9+ Treg**, with GZMK+ Tex and ISG+ states also represented; their ancestry traces to ZNF683+ Trm / GZMK+ Tex clonotypes. Temra dominate blood pTRTs (systemic tumor-specific response) with low proliferation.

## 3. CD8+ Exhaustion Trajectories

**Two principal roads to terminal Tex:**
- **P1:** Tn → IL7R+ Tm → GZMK+ early Tem → GZMK+ Tem → **GZMK+ Tex** → terminal Tex.
- **P2:** Tn → IL7R+ Tm → **ZNF683+CXCR6+ Trm** → terminal Tex.

Both paths co-occur within individual tumors, but show **cancer-type preference in usage** (11/12 strongly TCR-sharing cancer types show terminal Tex pTrans with P1/P2 members). **GZMK+ Tex is the dominant bridge** (pTrans 0.32 to terminal Tex vs 0.15 for ZNF683+CXCR6+ Trm, 0.09 GZMK+ early Tem, 0.08 OXPHOS− Tex, 0.055 TCF7+ Tex).

**ISG+ as a pre-exhaustion step.** ISG+ CD8+ T lies between nonexhausted and exhausted states (pTrans ~0.10 with terminal Tex), and clonotypes are shared across ZNF683+CXCR6+ Trm / GZMK+ Tex, ISG+ T, and terminal Tex.

**Branch point.** A subset of GZMK+ early Tem expresses CXCR5 or TCF7 at the Temra/Tex branch point (uncommitted); **TCF7+ Tex shows higher TOX/PDCD1/TIGIT/CTLA4** than those early progenitors and transitions strongly with NME1+ T cells (possible TCF7-independent route).

**Non-canonical transitions.** Terminal Tex ↔ KIR+TXK+ NK-like in pancreatic cancer; terminal Tex ↔ Tc17 in breast cancer; in ovarian cancer, CD8+ Treg-like FOXP3+ or KIR2DL3/TXK+ terminal Tex subsets share TCRs with CXCL13+ Tex (velocity KIR2DL3+ → CXCL13+).

**Cancer-type-preferential Tex genes.** IL26/IL17A/RORC are highest in esophageal/SCC/STAD; IL26+ terminal Tex fraction: ESCA 0.10, SCC 0.08, BCC 0.08, STAD 0.05, PACA 0.04, LC/OV/CRC/NPC 0.02, CHOL/UCEC 0.01, HCC/MM/RC/THCA/BRCA/BCL 0.00. Terminal Tex expansion is highest in ESCA (median 26.64% of CD8+) and barely detectable in MM (0.15%); ANOVA P=0.00072, PVE 13.1%.

## 4. Regulatory Programs of Exhaustion

**Universal Tex TFs (effect size):** RBPJ 0.82, TOX 0.78, ZBED2 0.75, TOX2 0.65, VDR 0.60, BATF 0.52, IKZF4 0.48, PRDM1 0.48, STAT3 0.42, IFI16 0.35. **TOX is significant in every cancer type.**

**Terminal Tex regulon specificity:** NR5A2(+) 0.49, SOX4(+) 0.47, ETV1(+) 0.44, IRF5(+) 0.41, GATA3(+) 0.39, RXRA(+) 0.36, ARID5B(+) 0.34, TRPS1(+) 0.31, FOXP3(+) 0.28, MYB(+) 0.26. In BCC scATAC-seq, TOX promoter/intragenic enhancer accessibility matches NR5A2/ETV1/ARID5B motifs.

**Path-distinct TFs:** BHLHE40 and ZBTB32 in late P1; STAT1 and IKZF3 in late P2; TOX/RBPJ/ETV1 shared. **SOX4** is downstream of TGF-β and likely upregulates ENTPD1 (CD39); the FOXP3 regulon is significant in 47% of cancers, linking CD8+ FOXP3+ states to Treg-exhaustion biology.

## 5. CD4+ T Cell Metaclusters

**25-state vocabulary (CD4 diversity 0.76):** Tn, ADSL+ Tn, IL7R− Tn, CXCR5+ pre-Tfh, IL21+ Tfh, IFNG+ Tfh/Th1, CCR6+ Th17, IL26+ Th17, TNFRSF9+ Treg, TNFRSF9− Treg, S1PR1+ Treg, ISG+ Treg, ISG+ Th, GZMK+ Tem, Temra, CAPG+ Tm, CAPG+CREM− Tm, TIMP1+ Tm, CREM+ Tm, CCL5+ Tm, AREG+ Tm, TNF+ T, NME1+CCR4+ T, NME1+CCR4− T.

**TNFRSF9+ Treg** is the most abundant CD4 population in tumors and significantly lower in blood and normal (P<0.01). **Tfh funnel:** CXCR5+ pre-Tfh → IL21+ Tfh → IFNG+ Tfh/Th1, with rising IFNG/GZMB/PRF1 (FDR<0.01, GAM); RUNX3 peaks at the TFH/TH1 density peak while TP73 appears earlier in pseudotime, and the **TP73 regulon is specific to TFH/Th1**.

**CD4 trajectories:** Tn → Temra, TFH/Th1, or TNFRSF9+ Treg. **Treg trajectory** runs TNFRSF9− (resting) → ISG+ Treg (interferon-responsive intermediate) → TNFRSF9+ (activated), conserved across cancers; ISG+ Treg is highest in PACA, LC, OV, ESCA, BRCA, THCA, HCC, STAD, while TNFRSF9+ Treg exceeds 10% median broadly.

**TNFRSF9+ Treg signature (new):** CAMK1, IGF2R, IL15RA, IFNAR2, TOP1, TGIF2, HIVEP1, plus SELL, BCL3, TNFRSF4, TNFRSF9, ID3, IL21R, VDR. **HIVEP1** is the master TF of 143 target genes acting in the **late activation phase** (FOXP3/BATF early). Top regulons: SOX4(+) 0.63, HIVEP1(+) 0.58, IRF4(+) 0.55, FOXP3(+) 0.51, POU2F2(+) 0.48, BACH1(+) 0.46, HLF(+) 0.43, BATF(+) 0.41, KDM5B(+) 0.38, NFAT5(+) 0.35.

**Treg ↔ conventional T conversion** is cancer-restricted: TNFRSF9+ Treg ↔ CCR6+ Th17 and TFH/Th1 in B cell lymphoma; ↔ TFH in UCEC and PACA; no global Treg induction from conventional Th.

## 6. Tumor-Intrinsic Correlates, Niches & Shared Programs

**TFH/TH1 is the only metacluster strongly correlated with TMB** (FDR<0.001, PVE>26.3%), validated in TCGA bulk; **FAT1 mutation positively associates with TNFRSF9+ Treg frequency** (estimate 14.0, CI 2.2–25.7, adjusted R²=0.26, P=0.02), hypothesized via FAT1–Hippo–YAP1 dysfunction. **IL21+ Tfh** frequency associates with BMI (PVE>20%); liver is enriched for Tc17.

**Shared TF/gene module:** 18 TFs shared among terminal Tex, TFH/Th1, and TNFRSF9+ Treg — CREM, CTNNB1, ETV7, EZH2, HIVEP1, HNRNPK, IFI16, KDM5B, PRDM1, PTTG1, RBPJ, SUB1, TOX, TOX2, TRPS1, VDR, ZBED2, ZNF282 (325 shared genes overall).

**NicheNet ligands:** type I IFN genes top for ISG+ metaclusters; **TGFB1** top candidate inducing the shared Tex/TFH-Th1 program; **IFNB1** top shared between Treg/Tex/TFH-Th1; **IL23A and IL15** inferred inducers of RORC/type-17 programs in Th17 and Tc17. Correlated modules: (i) three ISG+ metaclusters; (ii) four Tex + TFH/Th1 + TNFRSF9+ Treg; CD8 Tc17 pairs with CD4 Th17. Negative correlation: terminal Tex vs ZNF683+ Trm and GZMK+ Tem. **Cancer type dominates composition (PVE ~13%)**; age, gender, and clinical stage show no tight association.

## 7. Pan-Cancer Immune Typing (C1–C8) & Clinical Relevance

Tumors cluster into **eight T cell composition types** collapsing to two axes:
- **Tex^hi Trm^lo (C1–C2):** C1 = high terminal Tex + highest TNFRSF9+ Treg (nearly half of ESCA and NPC tumors); C2 = high terminal Tex, lower TNFRSF9+ Treg (>half of melanomas).
- **Tex^lo Trm^hi (C3–C8):** C3–C8 are Trm-high (CD8+ ZNF683+CXCR6+ Trm), subdivided into C7 naïve, C8 naïve-enriched, C6 Temra-enriched, C4 Tc17/Th17-enriched (BCC, HCC), C5 low-TNFRSF9+ Treg; THCA and UCEC enrich C3.

**Composition heatmap reference:** CD4.c20 (TNFRSF9+ Treg) ~0.35 and CD4.c01 (Tn) ~0.25 in C1–C2; CD4.c17 (IFNG+ Tfh/Th1) and CD8.c10 (ZNF683+CXCR6+ Trm) ~0.25 in C3–C8; ISG+ clusters, Tex states, Temra, Tc17, and Tm states sit near ~0.05 median.

**Survival (Cox, age/gender/stage-adjusted; Fig. 5B):** pan-cancer **HR = 0.66 (95% CI 0.49–0.88), p = 0.0048**, FDR<0.05 for Tex^lo Trm^hi. Cancer-specific favorable HRs: KIRP 0.18, KIRC 0.25, ACC 0.3, LIHC 0.3, SKCM 0.45, MESO 0.6, LUAD 0.65; unfavorable: STAD 1.5, LUSC 1.3, CRC 1.2.

**Melanoma anti–PD-1 response (external dataset, Wilcoxon; Fig. 5C):** two significant contrasts — responders higher in one state (R median 0.007 vs NR 0.000, p=0.0092) and non-responders higher in another (NR median 0.125 vs R 0.075, p=0.037). Responders show **lower terminal Tex and higher naïve T**, are enriched for Tex^lo Trm^hi (Fisher P=0.025), and have higher pretreatment Tc17.

**Caveats.** T cell states/infiltration reflect multifaceted tumor-intrinsic and metabolic factors; the authors position the C1–C8 scheme as a first pass requiring further single-cell tuning for personalized immunotherapy. Cancer-type composition differences are dominant and TME-specific.

## 8. Entity Mapping Notes

Dense coverage exists in the KB for several of this paper's states via *other* pan-cancer cohorts: `cd8_t_exhausted_layn`/`cd8_t_cxcl13_exhausted_effector` and `cd4_t_cxcl13_th1_tfh_mixed` partially overlap the terminal Tex and TFH/Th1 concepts; `cd4_t_ccr8_treg`/`cd4_treg_tnfrsf9` overlap TNFRSF9+ Treg; `cd8_t_precursor_exhausted_texp`, `cd8_t_texp2_gzmk_nr4a2_pos`, `cd8_t_isg15`, `cd8_t_temra_cx3cr1`, `cd8_t_tm_gpr183` overlap GZMK+ Tex, ISG+ CD8, Temra, and Tm states. However, Zheng 2021 contributes **distinct, reusable entities**: the *four-state Tex axis resolved across a pan-cancer lineage* (terminal / GZMK+ / OXPHOS− / TCF7+), the **two-path exhaustion trajectory**, the **ISG+ pre-exhaustion bridge**, the **C1–C8 immune-typing scheme** with its survival and ICB associations, the **shared 18-TF Tex/TFH-Th1/Treg module** and niche-ligand inference (TGFB1/IFNB1/IL23A/IL15), and the **TMB–TFH/TH1 / FAT1–Treg genetic correlates**. These are the CREATE targets below; equivalent existing pages (e.g., `tcr_clonotype_tracing_shared_clonotypes`, `scrna_tcr_10x_5p_paired`, `cd4_treg_tnfrsf9`, `cd8_t_isg15`, `cd8_t_temra_cx3cr1`, `cd8_t_tm_gpr183`, `cd8_t_trm_znf683`) are flagged `update` with exact IDs.

```json entity-manifest
[
  {
    "type": "context",
    "id": "pan_cancer_t_cell_atlas_zheng2021",
    "action": "create",
    "title": "Pan-Cancer Tumor-Infiltrating T Cell Atlas (Zheng 2021; 397,810 T cells, 316 donors, 21 cancer types; tumor/normal/blood; 17 CD8 + 24 CD4 metaclusters)",
    "cl_id": null,
    "parent": null,
    "notes": "Integrates 46.4% newly sequenced with published scRNA-seq; minicluster + Harmony; paired TCR for 168,901 cells / 92,533 clonotypes / 87 donors / 15 cancers (53.9% clonal, 14,631 expanded); STARTRAC, Monocle3, RNA velocity, diffusion maps, SCENIC, NicheNet; BCC scATAC reanalysis. Treatment-naive composition: CD8 blood n=46/normal n=82/tumor n=197; CD4 blood n=15/normal n=51/tumor n=163."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_terminal_tex_entpd1_tox",
    "action": "create",
    "title": "Terminal Exhausted CD8+ T Cell (TOX+ TIGIT+ CTLA4+ TNFRSF9+ ENTPD1+, effector IFNG/GZMB retained)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 CD8.c12 terminal Tex; ~0.04 pan-cancer CD8 frequency; highest in ESCA (median 26.64% of CD8), barely detectable in MM (0.15%), ANOVA P=0.00072, PVE 13.1%; IFNG/GZMB effector potential retained; MYO1E/MYO7A; cancer-preferential IL26/IL17A/RORC; FOXP3 or KIR2DL3/TXK variants in ovarian cancer sharing TCRs with CXCL13+ Tex; most tumor-enriched Tex endpoint."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_gzmk_tex_transitional",
    "action": "create",
    "title": "GZMK+ Transitional Exhausted CD8+ T Cell (GZMK+ Tex, dominant bridge to terminal Tex)",
    "cl_id": "CL:0002056",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 CD8.c11; ~0.02 pan-cancer frequency; strongest pTrans to terminal Tex (0.32) vs 0.15 ZNF683+CXCR6+ Trm, 0.09 GZMK+ early Tem, 0.08 OXPHOS- Tex, 0.055 TCF7+ Tex; connects P1 (GZMK) and terminal Tex; tumor-enriched; ancestry of pTRT clonotypes."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_oxphos_low_tex",
    "action": "create",
    "title": "OXPHOS-Low Exhausted CD8+ T Cell (OXPHOS- Tex, metabolic-dysfunction Tex state)",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 CD8.c13; ~0.02 pan-cancer frequency; tumor-preferring; moderate proliferation with low expansion; low transition to terminal Tex (0.08); distinct metabolic axis of exhaustion."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_tcf7_stem_like_tex",
    "action": "create",
    "title": "TCF7+ Stem-Like Exhausted CD8+ T Cell (TCF7-high, HAVCR2/LAG3-low, CCR7/SELL+ lymph-node homing)",
    "cl_id": "CL:0002056",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 rare TCF7+ Tex (~0.02); high TCF7, lower HAVCR2/LAG3; CD200, GNG4, IGFBP4, IGFL2, CCR7, SELL; higher TOX/PDCD1/TIGIT/CTLA4 than CXCR5+/TCF7+ GZMK+ early Tem (committed stem-like); strong transition with NME1+ T; pTrans 0.055 to terminal Tex."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_tc17_mait_tcr",
    "action": "create",
    "title": "Tc17 CD8+ T Cell (IL17A+ RORC+; ~half semivariant MAIT TCR-alpha, pan-cancer 0.08)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 CD8.c16; ~half MAIT TCR-alpha, both MAIT and non-MAIT Tc17 express type-17 genes; MAIT-TCR-alpha+ Tex shows exhaustion + partial Tc17 signature (Tc17-derived); liver enriched for Tc17; Tc17/Th17 module enriched in C4 type (BCC, HCC); CD8 Tc17 co-modular with CD4 Th17; pretreatment Tc17 higher in melanoma ICB responders."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_nme1_hyperproliferative",
    "action": "create",
    "title": "NME1+ Hyper-Proliferative T Cell (extreme proliferation index ~0.48, moderate expansion)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Zheng 2021 NME1+ T (~0.02 CD8 and CD4); unusually high proliferation index (~0.48) despite moderate expansion; strong transition with TCF7+ Tex; possible TCF7-independent exhaustion route; CD4 counterparts NME1+CCR4+ T and NME1+CCR4- T."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_treg_tnfrsf9_activated_hivep1",
    "action": "create",
    "title": "Activated TNFRSF9+ Regulatory T Cell (Zheng pan-cancer; HIVEP1 late-phase TF, CAMK1+ IGF2R+ IL15RA+, most abundant tumor CD4 state)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Zheng 2021 CD4.c20; most abundant CD4 population in tumors, significantly lower in blood/normal (P<0.01); signature CAMK1, IGF2R, IL15RA, IFNAR2, TOP1, TGIF2, HIVEP1 plus SELL, BCL3, TNFRSF4, TNFRSF9, ID3, IL21R, VDR; HIVEP1 master TF of 143 targets in late activation (FOXP3/BATF early); top regulons SOX4(+) 0.63, HIVEP1(+) 0.58, IRF4(+) 0.55; FAT1 mutation positively associated (est 14.0, CI 2.2-25.7, adj R2=0.26, P=0.02); pTRT-enriched; C1/C2-defining."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_tfh_ifng_th1",
    "action": "create",
    "title": "IFNG+ Tfh/Th1 CD4+ T Cell (CD4.c17; CXCR5+ pre-Tfh -> IL21+ Tfh -> IFNG+ Tfh/Th1; RUNX3/TP73 regulons)",
    "cl_id": "CL:0000545",
    "parent": "cd4_t_cell",
    "notes": "Zheng 2021 CD4.c17; transition raises IFNG/GZMB/PRF1 (FDR<0.01 GAM); RUNX3 rises at density peak, TP73 earlier in pseudotime, TP73 regulon specific; only metacluster strongly correlated with TMB (FDR<0.001, PVE>26.3%, TCGA-validated); IL21+ Tfh associated with BMI (PVE>20%); tumor-enriched; pTRT state; shares 18-TF/325-gene module with terminal Tex and TNFRSF9+ Treg."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_trm_znf683_cxcr6",
    "action": "update",
    "title": "Tissue-Resident Memory CD8+ T Cell (Trm, ZNF683+/CXCR6+/ITGAE+)",
    "cl_id": "CL:0000905",
    "parent": "cd8_t_cell",
    "notes": "Reuse existing ID. Zheng 2021 resolves ZNF683+CXCR6+ Trm (CD8.c10, pan-cancer 0.15) as P2 exhaustion origin vs ZNF683+CXCR6- Tm (0.06); negatively correlated with terminal Tex; Trm-high types C3-C8 have better survival (pan-cancer HR 0.66); enriched in ICB responders (Fisher P=0.025)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_isg15",
    "action": "update",
    "title": "ISG15+ Interferon-Stimulated CD8+ T Cell (CD8T_ISG15)",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_cell",
    "notes": "Reuse existing ID. Zheng 2021 CD8.c15: not an independent lineage but a mixture of Tem/Trm and other states in an IFN-responsive activation state; ~0.05 pan-cancer; sits between non-exhausted and exhausted (pTrans ~0.10 with terminal Tex); clonotypes shared with ZNF683+CXCR6+ Trm/GZMK+ Tex and terminal Tex; tumor-enriched; part of three-ISG-metacluster correlated module; type I IFN ligand axis top NicheNet signal."
  },
  {
    "type": "feature",
    "id": "cd8_exhaustion_two_path_trajectory",
    "action": "create",
    "title": "CD8+ Exhaustion Two-Path Trajectory (P1 GZMK route vs P2 ZNF683+ Trm route to terminal Tex; ISG+ as pre-exhaustion bridge)",
    "cl_id": null,
    "parent": null,
    "notes": "P1: Tn -> IL7R+ Tm -> GZMK+ early Tem -> GZMK+ Tem -> GZMK+ Tex -> terminal Tex. P2: Tn -> IL7R+ Tm -> ZNF683+CXCR6+ Trm -> terminal Tex. Both co-occur within individual tumors but with cancer-type preference in path usage; 11/12 strongly TCR-sharing cancer types show terminal Tex pTrans with P1/P2 members; ISG+ state lies between (pTrans ~0.10); non-canonical transitions: terminal Tex <-> KIR+TXK+ NK-like (pancreatic), terminal Tex <-> Tc17 (breast), KIR2DL3+ -> CXCL13+ (ovarian). Path-distinct TFs: BHLHE40/ZBTB32 late P1; STAT1/IKZF3 late P2; shared TOX/RBPJ/ETV1."
  },
  {
    "type": "feature",
    "id": "exhaustion_shared_module_tf_igf_niche",
    "action": "create",
    "title": "Exhaustion-Brutal Shared 18-TF Module (TOX/RBPJ/PRDM1/VDR) & Niche Ligands TGFB1 / IFNB1 / IL23A / IL15",
    "cl_id": null,
    "parent": null,
    "notes": "18 TFs shared among terminal Tex, TFH/Th1, and TNFRSF9+ Treg: CREM, CTNNB1, ETV7, EZH2, HIVEP1, HNRNPK, IFI16, KDM5B, PRDM1, PTTG1, RBPJ, SUB1, TOX, TOX2, TRPS1, VDR, ZBED2, ZNF282 (325 shared genes). Top universal Tex TFs: RBPJ 0.82, TOX 0.78, ZBED2 0.75, TOX2 0.65, VDR 0.60, BATF 0.52, IKZF4 0.48, PRDM1 0.48, STAT3 0.42, IFI16 0.35; TOX significant in all cancers. Terminal Tex regulons: NR5A2 0.49, SOX4 0.47, ETV1 0.44, IRF5 0.41, GATA3 0.39, RXRA 0.36, ARID5B 0.34, TRPS1 0.31, FOXP3 0.28, MYB 0.26. SOX4 downstream of TGF-beta, likely drives ENTPD1; FOXP3 regulon significant in 47% of cancers. NicheNet: type I IFN top for ISG+ metaclusters; TGFB1 shared Tex/TFH-Th1 inducer; IFNB1 shared Treg/Tex/TFH-Th1; IL23A/IL15 induce RORC/type-17 in Th17 and Tc17. Correlated modules: three ISG+ metaclusters; four Tex + TFH/Th1 + TNFRSF9+ Treg."
  },
  {
    "type": "feature",
    "id": "t_cell_immunotype_c1_c8_tex_trm_axis",
    "action": "create",
    "title": "Pan-Cancer T Cell Immune Typing (C1-C8; Tex^hi Trm^lo vs Tex^lo Trm^hi) — Survival HR 0.66 & ICB Response Axis",
    "cl_id": null,
    "parent": null,
    "notes": "Eight composition types collapsing to two axes. C1 high terminal Tex + highest TNFRSF9+ Treg (nearly half of ESCA and NPC tumors); C2 high terminal Tex, lower TNFRSF9+ Treg (>half of melanomas); C3-C8 Trm-high with C7 naive, C8 naive-enriched, C6 Temra-enriched, C4 Tc17/Th17-enriched (BCC, HCC), C5 low TNFRSF9+ Treg (THCA/UCEC enriched C3). Survival (Cox age/gender/stage-adjusted): pan-cancer HR=0.66 (0.49-0.88) p=0.0048 FDR<0.05 for Tex^lo Trm^hi; favorable KIRP 0.18, KIRC 0.25, ACC 0.3, LIHC 0.3, SKCM 0.45, MESO 0.6, LUAD 0.65; unfavorable STAD 1.5, LUSC 1.3, CRC 1.2. Melanoma anti-PD-1: responders lower terminal Tex, higher naive T, enriched Tex^lo Trm^hi (Fisher P=0.025); two significant state contrasts p=0.0092 and p=0.037. Cancer type dominates composition PVE~13%; age/gender/stage not tightly associated."
  },
  {
    "type": "feature",
    "id": "tmb_bmi_fat1_tcell_composition_correlates",
    "action": "create",
    "title": "Tumor-Intrinsic & Systemic Correlates of T Cell Composition (TMB~TFH/Th1, BMI~IL21+ Tfh, FAT1~TNFRSF9+ Treg)",
    "cl_id": null,
    "parent": null,
    "notes": "TFH/Th1 frequency is the only metacluster strongly correlated with TMB (FDR<0.001, PVE>26.3%), validated in TCGA bulk. IL21+ Tfh frequency associates with BMI (PVE>20%). FAT1 mutation positively associates with TNFRSF9+ Treg frequency (estimate 14.0, CI 2.2-25.7, adjusted R2=0.26, P=0.02), hypothesized mediation via FAT1-Hippo-YAP1 pathway dysfunction. For FAT1 mutation see 'FAT1' (disease)."
  },
  {
    "type": "feature",
    "id": "potentially_tumor_reactive_t_cell_pTRT_definition",
    "action": "create",
    "title": "Potentially Tumor-Reactive T Cell (pTRT) Definition & Compartmentalization (TCR-sharing with expanded TILs; Tex/Treg-dominant in tumor, Temra-dominant in blood)",
    "cl_id": null,
    "parent": null,
    "notes": "Defined as clonotype-sharing cells with expanded TILs showing high TCR signaling or proliferation. Most frequent pTRT states: CD8+ terminal Tex and CD4+ TNFRSF9+ Treg, plus GZMK+ Tex and ISG+ states; ancestry from ZNF683+ Trm/GZMK+ Tex clonotypes. Temra may harbor tumor-specific TCRs and dominate blood pTRTs (systemic response) with low proliferation; cancer patients have more blood CD8+ Temra than healthy donors; Temra highest STARTRAC migration index. FAT1 mutation axis noted in immunotype feature."
  },
  {
    "type": "assay",
    "id": "harmony_minicluster_batch_integration",
    "action": "create",
    "title": "Minicluster + Harmony Batch Integration & STARTRAC/Monocle3/NicheNet Pan-Cancer T Cell Pipeline",
    "cl_id": null,
    "parent": null,
    "notes": "Overclustering into 'miniclusters' followed by Harmony batch correction yields 17 CD8+ and 24 CD4+ metaclusters shared by >=80% of cancer types. Downstream: STARTRAC (expansion, migration, pTrans indices), Monocle3, RNA velocity, diffusion maps, SCENIC regulon specificity, NicheNet ligand inference, BCC scATAC reanalysis. Treatment-naive composition comparisons via two-sided Wilcoxon; cancer-type effects PVE~13%."
  }
]
```