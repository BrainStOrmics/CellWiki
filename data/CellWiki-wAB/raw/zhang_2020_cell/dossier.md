# Dossier: Zhang et al. (2020) — Single-Cell Analyses Inform Mechanisms of Myeloid-Targeted Therapies in Colon Cancer
*Cell 181, 2020 | DOI: 10.1016/j.cell.2020.03.048 | IF 45.5*

## 1. Study Design & Cohort

Dual-platform scRNA-seq (plate-based Smart-seq2 + 10x 3′ droplet) of **treatment-naive human colorectal cancer** (18 patients; 14 F / 4 M; age 40–89; 1 stage I, 11 stage II, 6 stage III; no distant metastasis) with FACS-sorted CD45⁺ / CD45⁻ cells from **tumor (T)**, **adjacent normal mucosa (N, ≥2 cm)** and **peripheral blood (P)**, integrated with matched **preclinical mouse models** treated with myeloid-targeted immunotherapies (anti-CD40 in MC38; anti-CSF1R in Renca).

- Human Smart-seq2: 15,179 genes / 10,468 cells (+5,126 Smart-seq2 T cells from Zhang 2018); human 10x 3′: 13,538 genes / 43,817 cells.
- Mouse anti-CD40 (10x 5′ + V(D)J): 15,243 genes / 119,698 cells (MC38 tumor + tdLN, day 2 & day 10; anti-PD1 combination).
- Mouse anti-CSF1R (10x 3′): 13,328 genes / 8,578 cells (Renca, day 8).
- Human leukocyte clusters: 13 myeloid + 4 ILC + 18 T + 5 B = 38 (10x) / 36 (Smart-seq2) + 12 non-immune (malignant = patient-specific, CNV-inferred). **Neutrophils under-sampled by both platforms** (sorting gate + low RNA; confirmed by RCA/marker expression).

## 2. Human CRC Myeloid Taxonomy (hM01–hM13)

| Cluster | State | Key TFs | Core markers | P/N/T enrichment (Ro/e) |
|---|---|---|---|---|
| hM01 | Mast (TPSAB1) | GATA2, EPAS1, PBX1 | TPSAB1, CPA3, MS4A2, KIT | +++ / +++ |
| hM02 | pDC | IRF4/7/8, SPIB | LILRA4, IL3RA, GAS6 | + / ++ / ++ |
| hM03 | cDC2 | IRF4, HMGA1 | CD1C, CLEC10A, FCER1A, AXL | +++ / +++ |
| hM04 | cDC1 | BATF3, ID2, ETV3 | XCR1, CLEC9A, CD40, IDO1 | +++ / +++ |
| hM05–07 | Monocytes | CEBPD, TCF7L2 | FCN1, CD14, FCGR3A, CX3CR1 (blood-enriched) | ++ / +/− |
| hM08 | NLRP3⁺ RTM | NFKB2 | NLRP3, AQP9, PTGS2, VEGFA | +/− / +++ / +++ |
| hM09 | PLTP⁺ RTM | KLF2/KLF4, EGR1, HIF1A | PLTP, LYVE1, IL10, STAB1 | − / +++ / +/− |
| hM10 | IL1B⁺ RTM | HES1, REL, BTG2 | IL1B, C1QA/B/C, HLA-DQA1, MRC1 | +/− / +++ / ++ |
| hM11 | Monocyte-like FCN1 | CEBPD, MAFB | FCN1 + TAM-hybrid signature | +++ tumor |
| hM12 | **TAM-C1QC** | MAF, MAFB, ATF3, MEF2A | C1QA/B/C, TREM2, MERTK, CD80, MS4A4A | − / ++ / +++ |
| hM13 | **TAM-SPP1** | CEBPB, ZEB2 | SPP1, MARCO, VEGFA, GPNMB, IL1RN | − / +/− / +++ |

- **cDC1 re-clustering** resolves immature vs **activated cDC1 (LAMP3⁺ CCR7⁺ CD40⁺-like)** mirrors of tumor mregDC.
- **TAM dichotomy is NOT an M1/M2 spectrum**: C1QC⁺ TAM = complement activation, antigen presentation, higher HLA-DR, **higher proliferation**, present in healthy & UC mucosa (tissue-resident-like) → protein-validated CD68⁺CD80⁺MAF⁺; predicted CXCL10–CXCR3 T-cell recruitment. SPP1⁺ TAM = angiogenesis, ECM-receptor interaction, tumor vasculature, colorectal-adenoma & liver-metastasis gene sets, low HLA-DR, **tumor-restricted** → CD68⁺MARCO⁺VEGFA⁺; predicted SDC2–MMP2, SPP1–ITGAV, FN1–ITGA5 with CAFs/endothelium.
- **Lineage** (RNA velocity, URD, PAGA): CD14⁺ blood monocytes → FCN1⁺ tumor-infiltrating monocyte-like precursor → C1QC⁺ TAM (via IL1B⁺ RTM route) **or** SPP1⁺ TAM (via NLRP3⁺ RTM route). In vitro, IL-1β + VEGF under hypoxia upregulate MARCO on CD14⁺ monocytes.

## 3. Correlative Cell–Cell Interaction Network (SC + Bulk)

Cluster-abundance correlation with TCGA COAD/READ (tumor-enriched) and GTEx colon (normal-enriched) bulk expression + ligand–receptor attraction-strength permutation. Signatures = 24 tissue-enriched immune clusters + 3 tumor-enriched stromal subsets (**hF01_Myofib-ACTA2, hF02_CAF-FAP, hE01_Endothelium-ACKR1**); self-expressed genes zeroed. **TAMs and cDCs are the highest-connectivity tumor nodes**; SPP1⁺ TAMs ↔ CAFs/myofibroblasts/endothelium, C1QC⁺ TAMs and cDC1/cDC2 ↔ T cells; normal mucosa shows a B–T–DC lymphoid-follicle (Tfh–follicular B) axis. **CD40 is highest on cDC1**; CD40LG on multiple CD4⁺ clusters.

## 4. Human–Mouse Cross-Species Mapping (mM01–mM15)

15 integrated murine myeloid clusters (MC38 + Renca): both cDC1 clusters (mM06 Clec9a⁺Xcr1⁺ classical; **mM07 Ccl22⁺ activated/mregDC-like**) map to hM04; mM04 Itgax⁺ / mM05 Cd209a⁺ cDC2 map to hM03; **mM11–mM14 (incl. mM12_Macro-Maf, mM14_Macro-Mgl2) → human C1QC⁺ TAM; mM15_Macro-Vegfa → human SPP1⁺ TAM** (Spp1, Vegfa, Mmp12, Cd274, Arg1, Hilpda, Hmox1; TFs Cebpb, Bhlhe40, Atf4, Atf3). Cross-species cluster similarity via elastic-net binomial logistic regression (glmnet, alpha 0.99, 10-fold CV, logit averaging).

## 5. Anti-CSF1R Pharmacology (Renca macrophage depletion)

- **Partial depletion only**; F4/80^hi TAMs preferentially lost; resistant population persists.
- **Differential sensitivity:** near-complete loss of **mM12_Macro-Maf and mM14_Macro-Mgl2**; minimal reduction of mM11, mM13, mM15; some clusters *increased* (denominator effect).
- **Mechanism:** sensitive clusters are **proliferative (Mki67^hi)**; human C1QC⁺ TAMs likewise show higher proliferation than SPP1⁺ TAMs.
- **Resistant TAMs:** Vegfa^hi, Cd274 (PD-L1)^hi, Arg1^hi, **spatially perivascular** → pro-angiogenic/immunosuppressive niche.
- **Prognosis (TCGA COAD/READ):** **low C1QC⁺ signature + high SPP1⁺ signature = worse OS** (multivariate Cox) → anti-CSF1R monotherapy may spare the poor-prognosis SPP1⁺ TAM compartment.

## 6. Anti-CD40 Pharmacology (MC38)

- Reduced tumor burden, improved survival, **synergy with anti-PD1**; dosing limited in Renca (100 µg, toxicity) — model-restricted.
- **Selective expansion (~day 2) and activation of Ccl22⁺ cDC1 (mM07)**: ↑CD80/CD86 (flow), ↑IL-12 protein; other DC subsets unchanged/decreased; modest TAM effects (transient Mafb⁺ drop D2, Maf⁺ drop D10).
- **CD8⁺ T cells:** ↑ memory/effector **Ccl5⁺ Tem**; ↓ exhausted **Lag3⁺ Tex / Mki67⁺ Tex**, rapid Ctla4/Tigit downregulation, later Pdcd1/Lag3 (D10); flow-confirmed. STARTRAC + TCR: Ccl5⁺ Tem highest migration index, TCR sharing between tumor and tdLN; ↑ transition **Ccl5⁺ Tem → Cxcr6⁺ Trm**.
- **CD4⁺ T cells:** Treg transiently ↑ D2 then ↓ D10; **Bhlhe40⁺ Th1-like cells selectively and clonally expanded at D2 and D10**, inducing **Cd40lg** (flow). Bhlhe40⁺ cells produce more IFNγ, are Ki67⁺, proliferate further under anti-CD40; in vitro mature DC + suboptimal antigen induces **Bhlhe40 but not Tbx21**.
- **Human correlates:** IL-12/IL-27 pathway ligands enriched in activated cDC1 and Th1-like cells; **BHLHE40⁺IFNG⁺ Th1-like enriched in MSI (not MSS) CRC**; activated-DC and cDC1 signatures correlate with better TCGA COAD/READ OS; Th1-like signature positively correlates with cDC1. Caveat: MSI-enrichment defined by multiplex IHC/indirect IL-12R/IL-27R evidence, not direct perturbation; TCR data mouse-only.

## 7. Methods (analysis)

DEG: ANOVA + TukeyHSD (FDR P<0.05; pair |log2FC|>1 & P<0.01); bulk signatures add AUC>0.65. Tissue enrichment: **Ro/e** (+++ >2; ++ 1–2; + 0.5–1; +/− 0–0.5; − =0). M1/M2 signature comparison by two-sided Wilcoxon. Migration quantified by STARTRAC-migr. In vitro MARCO assay, anti-CD40 OTII DC CD86 (p<0.001) and ova-peptide T-cell Bhlhe40/Tbx21 RT-PCR.

---

```json entity-manifest
[
  {"type": "context", "id": "crc_myeloid_targeted_therapy_zhang2020", "action": "create", "title": "Human CRC Dual-Platform Myeloid scRNA-seq + Anti-CD40 / Anti-CSF1R Mouse Pharmacology Cohort (Zhang 2020; 18 patients, 10,468 Smart-seq2 + 43,817 10x human cells, MC38 anti-CD40 119,698 cells, Renca anti-CSF1R 8,578 cells)", "cl_id": null, "parent": null, "notes": "NEW context. Treatment-naive CRC T/N/P FACS-sorted CD45+/CD45- Smart-seq2 + 10x; mouse MC38 anti-CD40 (10x 5' + VDJ, D2/D10) and Renca anti-CSF1R (10x 3'). Neutrophils under-sampled."},
  {"type": "cell_identity", "id": "crc_tam_c1qc_complement_phagocytic", "action": "create", "title": "C1QC+ Tumor-Associated Macrophage (hM12; C1QA/B/C+ TREM2+ MERTK+ CD80+ MS4A4A+; MAF/MAFB/ATF3; complement activation + antigen presentation; HLA-DR-high; higher proliferation; present in healthy/UC mucosa; CD68+CD80+MAF+ IHC-validated)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "NEW. Tissue-resident-like TAM branch reached via IL1B+ RTM-like route; predicted CXCL10-CXCR3 T-cell recruitment; low signature = better OS in TCGA COAD/READ."},
  {"type": "cell_identity", "id": "crc_tam_spp1_marco_angiogenic", "action": "create", "title": "SPP1+ MARCO+ VEGFA+ Tumor-Associated Macrophage (hM13; CEBPB/ZEB2; GPNMB+ IL1RN+ CXCL2+; angiogenesis + ECM receptor interaction + tumor-vasculature; HLA-DR-low; tumor-restricted; CD68+MARCO+VEGFA+ IHC-validated)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "NEW. Equivalent to existing spp1_macrophage lineage but this is the CRC-specific hM13 entity; predicted SDC2-MMP2 / SPP1-ITGAV / FN1-ITGA5 to CAF & endothelium; high signature = worse OS; anti-CSF1R-resistant homologous cluster mM15_Macro-Vegfa."},
  {"type": "cell_identity", "id": "crc_activated_cdc1_lamp3_ccr7_ccl22", "action": "create", "title": "Activated / Mature cDC1 state (human hM04 sub-cluster LAMP3+ CCR7+ CD40+; mouse mM07_Ccl22 Ccl5+ Il15+ Ccr7+ Cd40+; Relb/Etv3/Batf3/Nfkb2; selectively expanded & activated by anti-CD40 with CD80/CD86 and IL-12 induction)", "cl_id": "CL:0000990", "parent": "dendritic_cell", "notes": "NEW. Maps to existing lamp3_dendritic_cell/migDC concept but is the cDC1-lineage activated state; anti-CD40 pharmacodynamic target."},
  {"type": "cell_identity", "id": "crc_rtm_nlrp3_il1b", "action": "create", "title": "NLRP3+ IL1B-high Resident Tissue Macrophage (hM08; NLRP3+ AQP9+ METRNL+ PTGS2+ VEGFA+; NFKB2 TF; CD68+CD163+MRC1+ HLA-DR-low; tumor/normal enriched; small fraction persists in tumor)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "NEW. Candidate precursor route to SPP1+ TAM; homologous to existing macro_nlrp3_il1b but this is the human CRC colonic RTM entity."},
  {"type": "cell_identity", "id": "crc_rtm_pltp_lyve1_il10", "action": "create", "title": "PLTP+ LYVE1+ IL10+ Perivascular Resident Tissue Macrophage (hM09; STAB1+ SEPP1+ MARCO+ CXCL3+; KLF2/KLF4/EGR1/HIF1A; MHC-II-lo anti-inflammatory; normal-mucosa-enriched)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "NEW. Resembles Lyve1-hi MHCII-lo perivascular monocyte-derived RTM; gut anti-inflammatory/anti-fibrotic niche candidate."},
  {"type": "cell_identity", "id": "crc_monolike_fcn1_tam_precursor", "action": "create", "title": "Tumor-Infiltrating Monocyte-Like FCN1+ Precursor (hM11; FCN1+ HLA-DQA1/DQB1+ CXCR4+ FCGR2A/3A+ HSPA1A/B+; hybrid CD14-monocyte/TAM signature; CEBPD/MAFB; tumor-enriched)", "cl_id": "CL:0000576", "parent": "monocyte", "notes": "NEW. Proposed blood-monocyte -> TAM intermediate connecting CD14+ monocytes to C1QC+ and SPP1+ TAM branches (PAGA/URD)."},
  {"type": "cell_identity", "id": "crc_rtm_il1b_c1q_hladr", "action": "create", "title": "IL1B+ C1Q+ HLA-DR+ Resident Tissue Macrophage (hM10; IL1B+ C1QA/B/C+ CCL3L3+ HLA-DQA1/2+ DQB1+ GPR183+ CD83+ MRC1+; HES1/REL/BTG2; APOE/APOC1 lower than C1QC+ TAM)", "cl_id": "CL:0000235", "parent": "macrophage", "notes": "NEW. Partial functional resemblance to C1QC+ TAM; proposed IL1B+ RTM-like route to C1QC+ TAM."},
  {"type": "cell_identity", "id": "crc_bhlhe40_th1_like_cd4_tcell", "action": "create", "title": "BHLHE40+ Th1-like CD4+ T Cell (IFNG-high, Ki67+, CD40LG-induced; selectively and clonally expanded by anti-CD40 at day 2 and day 10; enriched in MSI CRC)", "cl_id": "CL:0000545", "parent": "cd4_t_cell", "notes": "NEW. Mouse clonal expansion + human MSI enrichment (IHC/indirect IL-12R/IL-27R); Bhlhe40 induced by mature DC + suboptimal antigen in vitro."},
  {"type": "cell_identity", "id": "crc_ccl5_tem_effector_cd8_t_cell", "action": "create", "title": "Ccl5+ Effector-Memory CD8+ T Cell (mouse mT; highest STARTRAC migration index; TCR shared between tumor and tdLN; increased by anti-CD40; source of Cxcr6+ Trm transition)", "cl_id": "CL:0000908", "parent": "cd8_t_cell", "notes": "NEW. Anti-CD40-expanded effector population; exhausted Lag3+ Tex and Mki67+ Tex counterparts contract with Ctla4/Tigit then Pdcd1/Lag3 downregulation."},
  {"type": "feature", "id": "crc_tam_c1qc_vs_spp1_prognostic_axis", "action": "create", "title": "C1QC+ TAM vs SPP1+ TAM Signature Axis — Low-C1QC / High-SPP1 Associated with Worse Overall Survival in TCGA COAD/READ (multivariate Cox)", "cl_id": null, "parent": null, "notes": "NEW feature. Complement/antigen-presentation macrophage signature (favorable) vs angiogenic SPP1+ signature (adverse)."},
  {"type": "feature", "id": "crc_tam_dichotomy_not_m1_m2_spectrum", "action": "create", "title": "CRC TAM Dichotomy (C1QC+ vs SPP1+) Is a Discrete Two-Fate Split, Not an M1/M2 Polarization Spectrum", "cl_id": null, "parent": null, "notes": "NEW feature. Both TAM states express proinflammatory IL1B and C1Q-family genes; annotation by complement/angiogenesis gene programs rather than polarization axis. Related to existing m1_m2_coexpression_caveat."},
  {"type": "feature", "id": "anti_csf1r_differential_tam_subset_sensitivity", "action": "create", "title": "Anti-CSF1R Differential Macrophage-Subset Sensitivity — Proliferative (Mki67hi) Maf+/Mgl2+ TAM Clusters Depleted; Quiescent Vegfa+ PD-L1+ Arg1+ Perivascular TAMs Spared (Partial Depletion)", "cl_id": null, "parent": null, "notes": "NEW feature. Resistant TAMs high Vegfa/Cd274/Arg1, perivascular by IF; human C1QC+ TAMs proliferation-high vs SPP1+ TAMs — proposed monotherapy resistance mechanism."},
  {"type": "feature", "id": "anti_cd40_ccl22_cdc1_expansion_il12_axis", "action": "create", "title": "Anti-CD40 → Selective Ccl22+ (mM07) cDC1 Activation Axis — CD80/CD86 Up, IL-12 Protein Induced, Downstream Ccl5+ Tem Expansion, Tex Contraction, Bhlhe40+ Th1 Expansion, Synergy with Anti-PD1", "cl_id": null, "parent": null, "notes": "NEW feature. Pharmacodynamic mechanism of CD40 agonist in MC38; CD40 highest on cDC1; CD40LG on multiple CD4 clusters; human MSI-H cDC1 enrichment."},
  {"type": "feature", "id": "crc_myeloid_monocyte_to_tam_trajectory_dual_rtm_route", "action": "create", "title": "CD14+ Blood Monocyte → FCN1+ Tumor-Infiltrating Precursor → C1QC+ TAM (via IL1B+ RTM route) or SPP1+ TAM (via NLRP3+ RTM route) — RNA Velocity / URD / PAGA Dual-Branch Trajectory", "cl_id": null, "parent": null, "notes": "NEW feature. In vitro hypoxia + IL-1β/VEGF upregulates MARCO on CD14+ monocytes; computational inference only — no in vivo lineage tracing."},
  {"type": "assay", "id": "elastic_net_cross_dataset_cluster_similarity_logit_averaging", "action": "create", "title": "Elastic-Net Binomial Logistic Regression Cross-Dataset Cluster Similarity Model (glmnet alpha=0.99, 10-fold CV, one model per training cluster, offset log(f/(1-f)), logit averaging across comparisons)", "cl_id": null, "parent": null, "notes": "NEW assay. Used for human-mouse myeloid cluster mapping and blending human 10x vs mouse anti-CD40/anti-CSF1R comparisons."}
]
```