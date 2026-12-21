# Pan-Cancer T Cell Atlas: Cellular Stress Response State (TSTR) Linked to Immunotherapy Resistance — Chu et al., Nature Medicine 2023

## Scope & Dataset Architecture

Chu et al. assembled a pan-cancer T cell single-cell atlas comprising **308,048 high-quality T cells** across **486 samples from 324 individuals**, drawn from **27 scRNA-seq datasets** spanning **16 cancer types** plus **9 non-neoplastic/normal tissues**. The atlas resolves **6 major T cell lineages** (CD4, CD8, Tgd, NKT, MAIT, proliferative) into **32 distinct T cell states**.

External validation layers:
- **TCGA bulk RNA-seq** — 52 cancer types/subtypes (prognostic and genomic correlates)
- **CPI1000+ bulk cohort** — 1,008 patients (562 with paired genomic + expression + ICB response)
- **6 ICB scRNA-seq cohorts** — 247 samples, 133 patients, 4 cancer types
- **CosMx** subcellular spatial imaging — NSCLC, HCC
- **Visium/SRT** — 6 cancer types, 33 sections

## CD8+ T Cell States (14 clusters)

| State | Cluster(s) | Defining markers / notes |
|---|---|---|
| TN (naive) | c3, c13 | high naïve gene signature |
| t-TEFF (transitional effector) | c0 | GZMK, CXCR4, CD44, CD69 |
| TEFF (effector) | c2, c8, c10, c11 | FGFBP2, CX3CR1, FCGR3A, KLRG1; high cytotoxicity + TCR signaling |
| TCM (central memory) | c6 | GZMK, CD44, EOMES, CD28, CCR7, DKK3; low NKG7/PRDM1/ID2/HOPX/FGFBP2 |
| TRM (tissue-resident memory) | c12 | IL7R, PRDM1, TGFBR2, ITGA1 hi; S1PR1/CCR7/SELL lo |
| **TSTR (stress response)** | **c4** | **HSPA1A, HSPA1B (heat-shock); highest NF-κB signaling** |
| TISG (IFN-stimulated) | c5 | ISG / IFN-response signature |
| TSEN (senescent) | c9 | highest senescence signature; low CD27, low cytotoxicity |
| p-TEX (precursor exhausted) | c7 | TCF7, CD27, CD28, EOMES > TEX; lower checkpoint/cytotoxicity |
| TEX (terminally exhausted) | c1 | HAVCR2 (TIM-3), LAG3, TIGIT, PDCD1, CTLA4, LAYN, CXCL13, ENTPD1 (CD39), TNFRSF9; TOX hi, TCF7 lo; antigen-experienced |

## CD4+ T Cell States (12 clusters)

States: TN (c2, c6, c7, c9, c10), TFH (c3), Th17 (c8), TCM (c0), TREG (c1), CTL (c5), TSTR (c4), TISG (c11).

- **TCM:** CD69, GPR183, IL7R, KLF2, TOB1, anti-apoptosis signature
- **TREG:** IL2RA, FOXP3, CTLA4, TNFRSF4
- **TFH:** ICOS, TNFRSF4, BCL6, TOX, CXCL13, PDCD1, CTLA4
- **Th17:** RORA, IL17A/F
- **TREG subclusters (7):** c1 naïve-like; **c2 activated (TNFRSF4/18/9, IL1R1, IL1R2, IL21R) — enriched in tumors**; c3 Th2-like (GATA3); c4 TNFRSF13B hi; c5 stress-response; c6 LRRC32; c0 bridging
- **TFH subclusters (5):** c1 mature (PDCD1, TIGIT, TOX2, CXCR5, CD40LG, ICOS, ASCL2); c0 IL7R/CCR7/SELL/CXCL13; c2 transitional (KLRB1, ICOS, CD69, GPR183, KLF2); c4 IRF4/BATF; c3 late developmental stage

## Unconventional & Proliferative T Cells

- **NKT c0:** CD8+ FCGR3A+, cytotoxicity/activation genes, chemokines — decreased in primary tumors
- **NKT c4:** EOMES+, XCL1/2, CXCR6, TIGIT, LAG3, inhibitory KIRs — tissue-resident-like
- **MAIT c2:** TRAV1-2, SLC4A10, GZMK, KLRB1 hi
- **MAIT-like c1:** TRAV1-2 low, SLC4A10 absent
- **Tgd c3:** Tgd-specific markers; distinct branch in hierarchical clustering
- **Proliferative (8 clusters):** CD8+ c0 (activated), c4 (C1QB, MT1G/E/X), c5 (TEX-like, highest cytotoxicity/checkpoints), c7 (PRF1, NKG7, GZMK, LAG3, TIM-3, TGFB1); CD4+ c1 (activated), c6 (proliferative TREG); DNT c2 (lowest cytotoxicity), c3 (GZMK hi). c0 and c6 higher in tumors.

## Trajectory & State Co-Occurrence

Monocle3 CD8 paths from TN → t-TEFF → three fates: (1) terminal TEFF, (2) p-TEX → TEX, (3) **TSTR** (divergent path). Ro/e co-occurrence: CD4/CD8 TSTR and CD4/CD8 TISG strongly co-occur; **TEX + TREG + TFH co-occur** and negatively correlate with TN/TEFF/CD4 CTL in primary tumors; TEX mutually exclusive with TN/TEFF in metastases.

## Spatial Localization of TSTR

- **RNAscope** (LN metastasis, melanoma): HSPA1B in peritumoral lymphocytes and melanoma cells
- **CosMx** (NSCLC, HCC): CD3D+ HSPA1A/HSPA1B+ T cells at subcellular resolution, **mainly within lymphocyte aggregates (LAs)** near tumor bed / myeloid-enriched stroma
- **Visium/SRT** (melanoma, LUAD, BCC, CSCC, ccRCC, GAC; 33 sections): TSTR mapped primarily in **LAs or likely tertiary lymphoid structures**, within tumor beds/edges, predominantly near/within **hypoxic cancer-cell domains** (HSPA1A/B–hypoxia-TF correlation in a subset of cancer types)

## Disease & Tissue Associations

- TEX fractions elevated in primary tumors and enriched in metastases (U vs M p=2.8e-4; P vs M p=8.4e-4)
- TREG and TFH enriched in tumors vs uninvolved normal (TREG: U vs P FDR 4.1e-13, U vs M 4.0e-16; TFH: U vs P 0.023, U vs M 9.0e-8)
- **CD4/CD8 TSTR associated with aggressive phenotypes:** TNBC, rectal adenocarcinoma, HCC, HNSC, NSCLC in smokers
- TEX and TISG enriched in metastases of HNSC, NSCLC, melanoma
- **TCGA:** CD8 TEX signature positively correlates with TMB in LUAD and MSI-high UCEC; subtype-specific (KRAS-mutant LUAD, EBV+ STAD, 9p21-loss bladder); CD4 TCM linked to improved OS in sarcoma; virus-related cancers show favorable OS associations; LGG reduced OS; melanoma improved OS
- **CPI1000+:** clonal TMB positively correlates with CD8 TEX, CD4/CD8 TSTR, CD8 TISG; UV signature ↔ TN/TEFF/TISG/TEX; APOBEC ↔ negative with TEX; PD-L1 ↔ TEX, TISG, TREG (urothelial)

## ICB / Immunotherapy Resistance Findings

- **No single-state differences at baseline R vs NR**; the **combination of high CD4/CD8 TSTR + low CD4 TFH** associates with poor ICB response in RCC and melanoma (not urothelial cancer, where TGF-β fibroblast mechanism dominates)
- **BCC:** CD4/CD8 TSTR enriched in NR pre- and especially post-ICB; HSPA1A/B up in NR vs R and post vs pre (FDR < 2.2e-16)
- **NSCLC:** CD8 TSTR enriched in LN metastases vs primary pre-ICB; CD4/CD8 TSTR greater in NR during treatment; HSPA1A/B up in LN-Met and NR
- **RCC:** CD8/CD4 TSTR enriched in ICB-exposed tumors; CD4 TSTR enriched in NR
- **Breast cancer:** CD4/CD8 TSTR fractions increased 2–3× in on-treatment tumors with limited/no clonal expansion (p=0.015, p=0.026)
- **TNBC:** HSPA1A/B up in NR with paclitaxel alone, not paclitaxel+anti-PD-L1
- **MANA-specific (neoantigen) CD8 T cells:** CD8 TSTR enriched in non-MPR tumors; HSPA1A/B significantly higher in non-MPR vs MPR (FDR < 2.2e-16) — not seen in viral-specific CD8

## Methods & Caveats

- Seurat v4 rPCA integration (HVGs, cell-cycle genes removed); SNN clustering; cycling vs non-cycling cells clustered separately; ROGUE cluster purity; Monocle3 trajectory; TCellMap automatic alignment/annotation; SCRP web portal
- Dissociation-induced heat-shock artifact explicitly addressed via RNAscope, CosMx, and Visium in situ confirmation
- Limitations: limited paired scTCR-seq; no paired primary–metastatic data; Visium lacks single-cell resolution (may miss diffuse infiltrates); **bulk deconvolution unreliable for TSTR** because heat-shock genes are expressed by cancer and other lineages

```json entity-manifest
[
  {"type": "context", "id": "pan_cancer_t_cell_atlas_chu2023", "action": "create", "title": "Pan-Cancer T Cell Atlas — TSTR/Immunotherapy Resistance Cohort (Chu 2023; 308,048 T cells, 486 samples, 324 individuals, 27 datasets, 16 cancer types + 9 normal tissues)", "cl_id": null, "parent": null},
  {"type": "cell_identity", "id": "cd8_t_tstr_hspa1a_stress_response", "action": "create", "title": "CD8+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high, highest NF-κB signaling; divergent Monocle3 branch from TN→t-TEFF; enriched in lymphocyte aggregates/hypoxic domains and in ICB non-responders)", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "New T-cell stress state; 14-cluster CD8 partition; distinct from TISG, TSEN, TEX. Spatial: CosMx/Visium in LAs and tumor-edge hypoxic niches; RNAscope-validated HSPA1B."},
  {"type": "cell_identity", "id": "cd4_t_tstr_hspa1a_stress_response", "action": "create", "title": "CD4+ T Cell Stress-Response State (TSTR; c4; HSPA1A/HSPA1B-high; co-occurs with CD8 TSTR; high TSTR + low TFH predicts poor ICB response in RCC/melanoma)", "cl_id": "CL:0000624", "parent": "cd4_t_cell", "notes": "CD4 counterpart of CD8 TSTR; part of the TSTR-high/TFH-low resistance signature."},
  {"type": "cell_identity", "id": "cd8_t_isg_interferon_stimulated_state", "action": "create", "title": "CD8+ IFN-Stimulated (TISG) T Cell State (cluster c5; ISG/IFN-response signature; co-occurs with TSTR; enriched in HNSC/NSCLC/melanoma metastases)", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "Existing KB has cd8_t_isg15 (Zheng pan-cancer lexicon); reconcile at curation — Chu c5 is a parallel pan-cancer TISG cluster."},
  {"type": "cell_identity", "id": "cd8_t_senescent_tsen_state", "action": "create", "title": "CD8+ Senescent (TSEN) T Cell State (cluster c9; highest T-cell senescence signature, low CD27, low cytotoxicity)", "cl_id": "CL:0000625", "parent": "cd8_t_cell", "notes": "No equivalent CD8 senescence state currently in KB."},
  {"type": "cell_identity", "id": "cd8_t_tcm_gzmk_ccr7_dkk3", "action": "create", "title": "CD8+ Central Memory T Cell, GZMK+ CCR7+ DKK3+ (TCM; cluster c6; low NKG7/PRDM1/ID2/HOPX/FGFBP2; anti-apoptosis signature)", "cl_id": "CL:0000904", "parent": "cd8_t_cell", "notes": "CD4 TCM has CD69/GPR183/IL7R/KLF2/TOB1 program; CD4 TCM linked to improved OS in sarcoma in TCGA."},
  {"type": "cell_identity", "id": "cd8_t_trm_il7r_prdm1_itga1", "action": "create", "title": "CD8+ Tissue-Resident Memory T Cell, IL7R+ PRDM1+ TGFBR2+ ITGA1-hi (TRM; cluster c12; S1PR1/CCR7/SELL lo)", "cl_id": "CL:0000905", "parent": "cd8_t_cell", "notes": "Complement to KB cd8_t_trm_znf683 / cd8_t_trm_crtam; Chu c12 emphasizes IL7R/PRDM1/TGFBR2/ITGA1 axis."},
  {"type": "cell_identity", "id": "cd4_t_treg_activated_tnfrsf4_18_9_tumor", "action": "create", "title": "Activated CD4+ Treg (c2) — TNFRSF4/TNFRSF18/TNFRSF9 + IL1R1/IL1R2/IL21R; Tumor-Enriched", "cl_id": "CL:0000815", "parent": "cd4_treg", "notes": "One of 7 Chu Treg subclusters; aligns with existing cd4_t_treg_tnfrsf9 / cd4_t_treg_tnfrsf9_activated_hivep1 — assess for update vs new."},
  {"type": "cell_identity", "id": "nkt_cell_cd8_fcgr3a_cytotoxic", "action": "create", "title": "Cytotoxic CD8+ NKT Cell (NKT c0; FCGR3A+, cytotoxicity/activation genes, chemokines; decreased in primary tumors)", "cl_id": "CL:0000814", "parent": "t_cell", "notes": "Distinct from MAIT and CD8 T cell states."},
  {"type": "cell_identity", "id": "nkt_cell_eomes_xcl1_tissue_resident", "action": "create", "title": "Tissue-Resident-Like NKT Cell (NKT c4; EOMES+, XCL1/XCL2, CXCR6, TIGIT, LAG3, inhibitory KIRs)", "cl_id": "CL:0000814", "parent": "t_cell", "notes": "XCL1/2-high overlaps with cDC1-recruiting signatures (cf. KB nk_crem_xcl1_cdc1_recruiter)."},
  {"type": "cell_identity", "id": "mait_cell_trav1_2_slc4a10_gzmk", "action": "create", "title": "MAIT Cell (Chu c2; TRAV1-2+ SLC4A10+ GZMK+ KLRB1-hi) with MAIT-like c1 (TRAV1-2-low, SLC4A10-absent)", "cl_id": "CL:0000911", "parent": "t_cell", "notes": "Align with KB mait_traj33_trama_antigen_axis / cd8_t_mait_klrb1 / t_cd8_mait_slc4a10 — assess for update vs new."},
  {"type": "feature", "id": "tstr_state_immunotherapy_resistance_signature", "action": "create", "title": "TSTR (Stress-Response T Cell) Signature as Pan-Cancer Immunotherapy-Resistance Axis — HSPA1A/HSPA1B-high; high CD4/CD8 TSTR + low CD4 TFH predicts poor ICB response (RCC, melanoma; BCC, NSCLC, RCC, breast, TNBC MANA+ CD8 confirmations)", "cl_id": null, "parent": null, "notes": "Caveat: bulk deconvolution unreliable because heat-shock genes are expressed by cancer cells and other lineages; no single-state baseline R-vs-NR separation — ratio combination required."},
  {"type": "feature", "id": "tex_treg_tfh_tumor_cooccurrence_module", "action": "create", "title": "TEX + TREG + TFH Co-Occurrence Module (Ro/e-based; positively correlated states, negatively correlated with TN/TEFF/CD4 CTL in primary tumors; TEX mutually exclusive with TN/TEFF in metastases)", "cl_id": null, "parent": null, "notes": "TREG and TFH enriched in tumors vs uninvolved normal; TEX enriched in metastases."},
  {"type": "feature", "id": "cd8_t_tex_tmb_msi_correlation", "action": "create", "title": "CD8 TEX Signature – TMB/MSI Correlation (TCGA LUAD TMB, MSI-high UCEC; KRAS-mutant LUAD, EBV+ STAD, 9p21-loss bladder subtype-specific; CPI1000+ clonal-TMB correlates with CD8 TEX, CD4/CD8 TSTR, CD8 TISG)", "cl_id": null, "parent": null},
  {"type": "assay", "id": "seurat_v4_rpca_pancancer_t_cell_integration", "action": "create", "title": "Seurat v4 Reciprocal-PCA Integration of 27 Pan-Cancer T Cell scRNA-seq Datasets (HVG selection with cell-cycle genes removed; SNN clustering; cycling vs non-cycling cells clustered separately; ROGUE cluster purity; Monocle3 trajectory; TCellMap automatic annotation; SCRP portal)", "cl_id": null, "parent": null},
  {"type": "feature", "id": "dissociation_heat_shock_artifact_in_situ_control", "action": "create", "title": "Dissociation-Induced Heat-Shock Artifact & In-Situ Control Strategy (TSTR HSPA1A/B confirmed by RNAscope, CosMx, Visium rather than dismissed as whole-artifact; heat-shock also confounds bulk deconvolution of TSTR)", "cl_id": null, "parent": null, "notes": "Relates to KB dissociation_stress_signature; this is the positive-control/validation handling specific to TSTR."}
]
```