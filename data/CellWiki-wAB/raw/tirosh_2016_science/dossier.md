# Dossier: Tirosh et al. 2016 — Dissecting the Multicellular Ecosystem of Metastatic Melanoma by Single-Cell RNA-seq

## 1. Study Design & Cohort
Tirosh et al. (Science 2016; doi:10.1126/science.aad0501) profiled **4,645 single cells from 19 melanoma tumors** using 10x droplet scRNA-seq after FACS separation into **CD45+ (immune)** and **CD45− (malignant/stromal)** fractions. Tumor sites comprise 10 lymphoid metastases (9 lymph node, 1 spleen), 8 distant metastases (5 subcutaneous/intramuscular, 3 gastrointestinal), and 1 primary acral melanoma. Known genotypes (n=17): 4 *BRAF*-mutant, 5 *NRAS*-mutant, 8 *BRAF/NRAS*-wild-type. Sequencing depth was ~150,000 mapped reads/cell (median 4,659 genes in malignant cells; 3,438 in immune cells). Tissue dissociation was kept to ~45 min to limit stress artifacts. **PC1 was technical (gene-detection rate)**; malignant versus immune classification used inferred copy-number variation plus density-based t-SNE clustering. A critical structural finding: **non-malignant cells cluster by cell type across tumors/sites, whereas malignant cells cluster per tumor**, demonstrating that inter-patient heterogeneity resides in the malignant compartment while the TME is transcriptionally stereotyped.

## 2. Non-Malignant TME Composition and TCGA Deconvolution
Cell-type signatures derived from **T cells, B cells, macrophages, endothelial cells, CAFs, and NK cells** were used to deconvolve **471 TCGA melanoma bulk tumors**; inferred tumor purity correlated with ABSOLUTE DNA purity (R≈0.8). Ten TCGA microenvironment clusters were identified, mostly independent of metastatic site (exceptions: clusters 8 and 9).

## 3. Malignant Cell States
**Cycling vs non-cycling states:** G1/S and G2/M signatures (cell-line-derived) gave a **mean cycling fraction of 13.5% ± 13 SD**, spanning low-cycling tumors (1–3%, e.g., Mel79) to high-cycling tumors (20–30%, e.g., Mel78), concordant with Ki67 IHC. **Cyclin D3** was induced in cycling cells only of high-cycling tumors; **KDM5B (JARID1B)** — an H3K4 demethylase marking slow-cycling, drug-resistant stem-like melanoma — was the strongest non-cycling marker, mutually exclusive with Ki67 by immunofluorescence, and present in small clusters echoing mouse GBM precedent.

**MITF-high vs AXL-high programs:** The **MITF-high** program expresses pigment-lineage targets *TYR*, *PMEL*, *MLANA*; the **AXL-high (MITF-low)** program expresses *AXL* and *NGFR* (p75NTR) and is strongly anti-correlated with the MITF program (P<10⁻²⁴). Every tumor — including treatment-naïve Mel79/80/81 — contains **both states at single-cell resolution** even when bulk-classified as one, and the states are mutually exclusive by immunofluorescence, forming a continuum. In **6/6 paired vemurafenib or dabrafenib+trametinib relapsed biopsies**, tumors shifted toward the AXL-high program (binomial P<0.05; 4/6 individual pairs significant), with **PDGFRB** co-upregulated and a **MET**-high subset as a distinct resistant state. In 18 CCLE cell lines, the AXL+ fraction ranged <1%–99%, correlated with *AXL* mRNA and *inversely* with RAF-inhibitor sensitivity; drug treatment increased AXL+ fraction in 6/10 lines, associated with rapid pERK decrease.

## 4. Spatial Heterogeneity Within a Tumor
In treatment-naïve **Mel79**, 468 malignant cells from 4 resection regions revealed a **Region-1 program of 229 genes (FDR<0.05)** that was *also* seen in Region-1 T cells, indicating a multi-cell spatial effect. Represented genes include immediate-early/inflammatory/stress and MAPK-independent resistance modules: **ATF3, FOS, FOSB, JUN, JUNB** (CREB/cAMP-regulated), **MCL1, EGR1/2/3, NDRG, HSPA1B, NFKBIZ**. IHC confirmed higher NF-κB and JunB in Region 1.

## 5. CAF–Malignant and CAF–T Cell Coupling
Inferred **CAF abundance in TCGA bulk tumors** correlated with the **AXL-high/MITF-low** malignant program and inversely with MITF-high. A **melanoma-derived AXL program** and a **CAF-derived AXL program** are distinct gene sets, yet both correlate with inferred CAF abundance — a co-association, not proof of a shared regulator. CAF genes correlating with T-cell infiltration (shared with macrophages) include **CXCL12, CCL19, PDCD1LG2 (PD-L2)**. CAF-exclusive, T-cell-infiltration-correlated genes are complement factors — **C1S, C1R, C3, C4A, CFB, SERPING1** — expressed in freshly isolated CAFs, lost in culture, and not expressed by macrophages. Dual IF for C3 versus CD8 on 2 TMAs (308 cores, 90 samples; R=0.86) and cross-cancer correlation analysis (R>0.4 in 65% of 26 TCGA cancer types vs 14% of 36 GTEx normal tissues) validate the association, but **causality remains unproven**.

## 6. Tumor-Infiltrating T Cells: Activated vs Exhausted States
Across **2,068 T cells from 15 melanomas**, three surface-marker subsets were resolved: **CD4+, Tregs (CD25+ FOXP3+), CD8+**. PCA of naïve vs cytotoxic gene sets separated activation states. Co-inhibitory receptors **PDCD1 (PD-1), TIGIT, HAVCR2 (TIM-3), LAG3, CTLA4** were co-expressed in individual cells (PD-1/TIM-3 confirmed by IF) but tracked with cytotoxicity/activation — an **"activation-dependent exhaustion program"** implying that checkpoint expression alone is insufficient to call exhaustion. An **activation-independent exhaustion program** was isolated by deconvolving Mel75 CD8+ T cells (314 cells): one PCA module contains all five co-inhibitory receptors without cytotoxicity genes. Exhaustion state was defined as the ratio of exhaustion to cytotoxicity score relative to a LOWESS fit (Mel75 plus 4 CD8-rich tumors, 68–214 cells each). The **core exhaustion signature = 28 genes**, including **TIGIT, TNFRSF9 (4-1BB), CD27**. Tumor-variable exhaustion genes (272/300 significant in ≥1 tumor, P<0.001 permutation) include **CTLA4** — strong in Mel75, weak in 3 tumors, and *decoupled* in **Mel58** (a patient who responded then resisted ipilimumab). **NFATC1** preferentially marks activation-independent exhaustion in Mel75 and is a candidate driver of inter-patient exhaustion variability.

## 7. TCR Clonality
TCR V/J usage inferred from RNA-seq identified ~half of Mel75 CD8+ T cells distributed among **7 enriched TCR combinations** (FDR=0.005), representing likely expanded clones. Expanded clones (>6 cells) were **enriched for exhausted cells** (P<10⁻⁵), while low-exhaustion and non-expanded cytotoxic cells remained in small TCR clusters (1–4 cells).

---

## Novel Entity Synthesis

The following entities are absent from the existing KB catalog and are gene-evidence-grounded in Tirosh 2016:

```json entity-manifest
[
  {
    "type": "context",
    "id": "tirosh2016_metastatic_melanoma_scrna",
    "action": "create",
    "title": "Metastatic Melanoma Multicellular Ecosystem scRNA-seq Cohort (Tirosh 2016; 4,645 cells, 19 tumors, CD45+/CD45− FACS)",
    "cl_id": null,
    "parent": null,
    "notes": "19 tumors (10 lymphoid mets [9 LN, 1 spleen], 8 distant [5 SC/intramuscular, 3 GI], 1 primary acral); 17 genotyped (4 BRAF, 5 NRAS, 8 WT); ~150k mapped reads/cell; malignant vs immune via inferred CNV; PC1 technical (detection). Bulk deconvolution of 471 TCGA melanomas; ABSOLUTE purity R~0.8."
  },
  {
    "type": "cell_identity",
    "id": "melanoma_malignant_mitf_high_pigmentation_state",
    "action": "create",
    "title": "Melanoma Malignant Cell — MITF-high Pigmentation/Differentiation State (TYR+ PMEL+ MLANA+)",
    "cl_id": "CL:0002071",
    "parent": null,
    "notes": "MITF transcriptional program with downstream pigment-lineage targets TYR, PMEL, MLANA. Mutually exclusive with AXL-high state by IF; both coexist in every tumor at single-cell resolution; anti-correlated with AXL program (P<10^-24). Inversely associated with CAF abundance in TCGA deconvolution."
  },
  {
    "type": "cell_identity",
    "id": "melanoma_malignant_axl_high_ngfr_low_mitf",
    "action": "create",
    "title": "Melanoma Malignant Cell — AXL-high / NGFR+ (p75NTR) MITF-low Dedifferentiated State",
    "cl_id": "CL:0002071",
    "parent": null,
    "notes": "AXL, NGFR (p75NTR); negatively correlated with MITF program. Enriched in vemurafenib or dabrafenib+trametinib relapsed biopsies (6/6 pairs, binomial P<0.05; 4/6 individual pairs); PDGFRB co-upregulated; MET-high is a distinct resistant subset. CCLE AXL+ fraction <1%–99% inversely correlating with RAF-inhibitor sensitivity; treatment increases AXL+ fraction in 6/10 lines with rapid pERK loss."
  },
  {
    "type": "cell_identity",
    "id": "melanoma_malignant_kdm5b_slow_cycling",
    "action": "create",
    "title": "Melanoma Malignant Cell — KDM5B (JARID1B)+ Slow-Cycling Drug-Resistant Non-Cycling State",
    "cl_id": "CL:0002071",
    "parent": null,
    "notes": "KDM5B histone H3K4 demethylase, strongest non-cycling marker; mutually exclusive with Ki67 by IF; marks small clusters of slow-cycling, drug-resistant stem-like melanoma. Broad melanocytic cycling context: mean cycling fraction 13.5% ± 13 SD (low 1–3% to high 20–30%); Cyclin D3 induced in cycling cells only of high-cycling tumors."
  },
  {
    "type": "feature",
    "id": "melanoma_nfatc1_driver_activation_independent_exhaustion",
    "action": "create",
    "title": "NFATC1-Associated Activation-Independent Exhaustion Program (Mel75 PCA module; 28-gene core exhaustion signature)",
    "cl_id": null,
    "parent": null,
    "notes": "Isolated from Mel75 CD8+ T cells (314 cells): a PCA module containing all five co-inhibitory receptors (PDCD1, TIGIT, HAVCR2, LAG3, CTLA4) WITHOUT cytotoxicity genes. Core exhaustion signature = 28 genes, incl. TIGIT, TNFRSF9 (4-1BB), CD27. Tumor-variable exhaustion genes (272/300 significant in >=1 tumor, P<0.001 permutation) with CTLA4 decoupled in Mel58 (ipilimumab response then resistance). Contrast: activation-dependent exhaustion program (co-inhibitory receptors + cytotoxicity coincident)."
  },
  {
    "type": "feature",
    "id": "melanoma_region1_immediate_early_mapk_independent_resistance_program",
    "action": "create",
    "title": "Mel79 Region-1 Spatial Heterogeneity Program (229 genes FDR<0.05; ATF3/FOS/FOSB/JUN/JUNB, MCL1, EGR1-3, NDRG, HSPA1B, NFKBIZ)",
    "cl_id": null,
    "parent": null,
    "notes": "468 malignant cells from 4 resection regions of treatment-naive Mel79; program also detected in Region-1 T cells indicating multi-cell spatial effect. IHC-confirmed higher NF-kB and JunB in Region 1. Immediate-early/creb-cAMP-regulated stress + MAPK-independent resistance modules."
  },
  {
    "type": "feature",
    "id": "caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis",
    "action": "create",
    "title": "CAF-Exclusive Complement Program Correlating with T-Cell Infiltration (C1S, C1R, C3, C4A, CFB, SERPING1)",
    "cl_id": null,
    "parent": null,
    "notes": "Complement factors expressed in freshly isolated CAFs (lost in culture), not in macrophages. TMA C3 vs CD8 dual IF (308 cores, 90 samples, R=0.86); R>0.4 in 65% of 26 TCGA cancer types vs 14% of 36 GTEx normal tissues. Correlation only; causality unproven. Shared CAF/macrophage T-cell-infiltration-correlated genes: CXCL12, CCL19, PDCD1LG2."
  },
  {
    "type": "feature",
    "id": "melanoma_caf_axl_mitf_bulk_correlation_axis",
    "action": "create",
    "title": "TCGA CAF Abundance ↔ AXL-high/MITF-low Correlation Axis (Distinct Melanoma-Derived vs CAF-Derived AXL Programs)",
    "cl_id": null,
    "parent": null,
    "notes": "Inferred CAF abundance in 471 TCGA bulk melanomas correlates with AXL-high/MITF-low program and inverse with MITF-high. Two distinct gene sets: melanoma-derived AXL program vs CAF-derived AXL program; both correlate with CAF abundance (co-association, not shared regulator)."
  },
  {
    "type": "feature",
    "id": "melanoma_tcr_clonal_expansion_exhausted_enrichment",
    "action": "create",
    "title": "TCR Clonal Expansion Enrichment of Exhausted CD8+ T Cells (Mel75; 7 enriched TCR combinations FDR=0.005; P<10^-5)",
    "cl_id": null,
    "parent": null,
    "notes": "TCR V/J usage inferred from scRNA-seq reads; ~half of Mel75 CD8+ T cells belong to 7 enriched TCR combinations. Expanded clones (>6 cells) are enriched for exhausted cells while low-exhaustion and non-expanded cytotoxic cells remain in 1-4 cell TCR clusters."
  },
  {
    "type": "feature",
    "id": "activation_dependent_vs_independent_exhaustion_programs",
    "action": "create",
    "title": "Activation-Dependent vs Activation-Independent Exhaustion Program Dichotomy in Tumor-Infiltrating CD8+ T Cells",
    "cl_id": null,
    "parent": null,
    "notes": "2,068 T cells from 15 melanomas: CD4+, Treg (CD25+ FOXP3+), CD8+ resolved. Co-inhibitory receptors PDCD1, TIGIT, HAVCR2, LAG3, CTLA4 co-expressed in individual cells (PD-1/TIM-3 by IF) but track with cytotoxicity/activation (activation-dependent exhaustion program). Exhaustion defined as exhaustion-to-cytotoxicity score ratio vs LOWESS fit; activation-independent program isolated in Mel75 with 28-gene core signature."
  },
  {
    "type": "assay",
    "id": "inferred_cnv_malignant_cell_classification",
    "action": "create",
    "title": "Inferred Copy-Number-Variation-Based Malignant vs Non-Malignant Cell Classification (t-SNE density clustering)",
    "cl_id": null,
    "parent": null,
    "notes": "Tirosh 2016 workflow: inferred CNV plus t-SNE density clustering to distinguish malignant from non-malignant cells; non-malignant cells cluster by cell type across tumors, malignant cells cluster per tumor. PC1 identified as technical (gene-detection rate)."
  },
  {
    "type": "assay",
    "id": "tcr_vj_isoform_usage_from_scrna_reads",
    "action": "create",
    "title": "TCR V/J Isoform-Usage Reconstruction from scRNA-seq Reads (enriched-combination clonal expansion test)",
    "cl_id": null,
    "parent": null,
    "notes": "No paired V(D)J library; TCR clonality inferred from scRNA-seq reads. Detected 7 enriched TCR combinations among ~half of Mel75 CD8+ T cells (FDR=0.005) as likely expanded clones; expanded clones (>6 cells) enriched for exhausted cells (P<10^-5)."
  }
]
```