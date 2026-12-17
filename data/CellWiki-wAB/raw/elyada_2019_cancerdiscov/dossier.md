# Elyada et al. 2019 — Cross-Species Single-Cell Analysis of Pancreatic Ductal Adenocarcinoma Reveals Antigen-Presenting Cancer-Associated Fibroblasts

## Overview / Context

Elyada et al. (Cancer Discovery 2019) applied 10x Chromium v2 droplet scRNA-seq (~50,000 reads/cell; CellRanger v1.3, hg19/mm10; DBSCAN over BH t-SNE) to **6 untreated human primary PDAC tumors + 2 adjacent-normal pancreata** and **4 KPC mouse tumors** (Kras^G12D; Trp53^R172H; Pdx1-Cre), building a cross-species pancreatic tumor microenvironment (TME) atlas. The central discovery is the **antigen-presenting CAF (apCAF)**: an MHC class II–expressing fibroblast subtype that presents antigen to CD4+ T cells without canonical costimulation.

### Cell-Yield Landscape and Sampling Biases
- **Human**: 21,200 viable cells, 15 clusters, **~89% immune**; fibroblasts only **1.75%** (cluster 7, mostly tumor-derived). A dedicated fibroblast-enriched sort yielded 962 fibroblasts → 2 subclusters (iCAF, myCAF).
- **Mouse KPC**: 11,260 viable cells, 12 clusters, **~87% myeloid** (macrophages + neutrophils); fibroblasts ~2%; **substantially fewer B/T lymphocytes** than human (consistent with immunosuppressive "T-cell exclusion"). A fibroblast-enriched fraction (8,443 cells, 10 clusters) gave 4,012 fibroblasts → 3 subclusters (iCAF, apCAF, myCAF). An EMT-like cluster (cluster 12) came from a single mouse.
- Noted caveats: low fibroblast yield from dissociated tissue; immune bias in viable-cell fractions; modest human CAF numbers (n=962); human apCAFs are **not a discrete cluster** (admixed within iCAFs, inferred from co-expression + master regulators).

## CAF Taxonomy — Three PDAC CAF States

Pan-CAF identity (shared by all CAF subtypes, both species): **COL1A1, COL1A2, FAP, VIM, PDPN, DCN** (mouse Col1a1/Col1a2/Dcn/Pdpn). PDPN is an IHC-validated pan-CAF surface marker in PanIN and PDAC (KPC + orthotopic organoid models). CAF sorts = CD45−/CD31−/EpCAM−/E-Cadherin− → PDPN+ → within PDPN+: **Ly6C+ = iCAFs; MHCII+ = apCAFs; MHCII/Ly6C double-negative = myCAFs**. Kras^G12D/Trp53^R172H genotyping is negative in all CAF subtypes (positive in EpCAM+ malignant cells) → **mesenchymal, not EMT-derived**, despite apCAF expression of Msln, Clu, Krt19.

### myCAFs (myofibroblastic CAFs) — peritumoral, adjacent-to-cancer-cell niche
- **Pos/hi**: ACTA2 (αSMA), TAGLN, MYL9, TPM1, TPM2, MMP11, POSTN, HOPX; mouse additionally Igfbp3, Thy1, Col12a1, Thbs2.
- **Neg/lo**: low IL6/IL8/CXCL1/CXCL2/CCL2/CXCL12; low MHCII.
- **Master regulators (ARACNe 200 bootstraps + VIPER/msVIPER; silhouette >0.3 mouse, >0.36 human)**: TGFB1, SMAD2, TGFBR2/3 (opposing), TWIST1, ZEB1, SNAI1, SOX4, WNT2, WNT5A; mouse Heyl, Smad2, Snai1, Twist2, Pdgfrβ, myosins; FAP active.
- **Pathways**: smooth-muscle contraction, focal adhesion, ECM organization, collagen formation (human); EMT, myogenesis, ECM-receptor interaction (mouse). Induced by **TGFβ/SMAD2/3**.

### iCAFs (inflammatory CAFs) — desmoplastic areas distant from cancer cells
- **Pos/hi**: IL6, IL8, CXCL1, CXCL2, CCL2, CXCL12, PDGFRA, CFD, LMNA, DPT, HAS1, HAS2, AGTR1; mouse Clec3b, Il6, Cxcl1, Ly6c1, Has1, Col14a1.
- **Network signature genes**: IL6, PDGFRA, CFD, PLA2G2A, HAS1, CXCL2, CCL2, CLU, EMP1, LMNA.
- **Master regulators**: IL1R1, STAT3, NF-κB, IL6, CCL2, EBF2, XBP1, CD74, FCGRT, HIF1α, NFE2L2 (Nrf2), SOD2, AGTR1, CD34 active; mouse IL6, Ly6C1.
- **Pathways**: IFNγ response, TNF/NF-κB, IL2/STAT5, IL6/JAK/STAT3, complement; mouse JAK/STAT, cytokine-receptor, coagulation. Induced by **IL-1/JAK-STAT3**.
- **Therapeutic note**: AGTR1 (losartan target) + hyaluronan synthases HAS1/HAS2 → solid stress; iCAFs are the proposed cellular target of losartan.

### apCAFs (antigen-presenting CAFs) — NEW subtype (discrete in mouse; admixed with iCAFs in human)
- **Pos/hi**: MHC class II — mouse H2-Aa, H2-Ab1, Cd74; human HLA-DRA, HLA-DPA1, HLA-DQA1, CD74; **SLPI** (both species), Saa3 (mouse); mouse also Msln, Clu, Krt19 (shared with ductal cancer genes).
- **Neg/lo: canonical costimulation absent** — CD80, CD86, CD40 all low across CAFs (no differential apCAF enrichment vs other CAFs; all low vs CD45+ cells).
- **Master regulators**: H2-Ab1, Cd74, Bcam (CD239), F11r (CD321), Irf5, Stat1 (IFNγ→MHCII), Nfe2l2/Nfe2l3 (antioxidant).
- **Unique pathways up**: antigen presentation/processing, fatty acid metabolism, MYC targets, MTORC1.
- **Frequencies**: mouse PDPN+ CAFs = ~10.3% apCAFs, 44.4% iCAFs, 45.3% myCAFs (20 KPC tumors). Human: **20.9% of CAFs** co-express HLA-DRA + CD74.
- **Validation**: RNA ISH H2-Ab1+Col1a1 (mouse), CD74+COL1A1 (human); IHC CD74+PDPN (mouse), PDGFRβ+HLA-DR/DP/DQ (human); Imaging Mass Cytometry Collagen I+CD74+HLA-DR+, CD45−/epithelial−.

## CAF Lineage Plasticity & Niche Relationships
- **apCAFs → myCAFs in 2D culture**: rapid loss of MHC-II and apCAF markers (Cd74, H2-Ab1, Slpi, Saa3) with gain of myCAF markers; Pdpn unchanged → apCAF state is environment-dependent (MHCII-EGFP reporter used to preserve MHCII prior to culture).
- **iCAF ↔ myCAF interconversion** (prior work): iCAF maintained in Matrigel + organoid-conditioned medium converts to myofibroblast in 2D monolayer.
- **Opposing microenvironmental inducers**: IL-1/JAK-STAT3 → iCAF; TGFβ/SMAD2/3 → myCAF. Human iCAFs show active TGFBR2/TGFBR3 (possible negative feedback).

## apCAF Functional Assay — Antigen-Specific CD4+ T-Cell Activation Without Costimulation
Orthotopic MHCII-EGFP KPC organoid tumors → FACS-sorted GFP+ CAFs vs GFP+ professional APCs, pulsed with **OVA323-339**, co-cultured 17 h with **OTII CD4+ T cells**. Result: **apCAFs induce CD25 and CD69 (TCR ligation) antigen-specifically**; myCAFs and iCAFs do NOT; professional APCs do. Given the absence of CD80/CD86/CD40, apCAFs are hypothesized to act as a **decoy receptor** driving T-cell anergy / Treg differentiation.

## Malignant Ductal Compartment (Human; 4 subclusters)
- Classical signature: **TFF1, TFF2, LYZ, VSIG2, CEACAM6** (subclusters 1, 4); basal-like not detected.
- Subcluster 2 (normal-only): **APOA1, FABP1, ADIRF** (lipid metabolism, neuroendocrine-like).
- Subcluster 3: **SPP1, CLU, MMP7, CTGF, COL18A1, CTRB2, CFTR** (neural-invasive intermediate).
- Tumor subclusters enriched for KRAS, p53, hypoxia, and IFNγ/TNFα/IL2-STAT5/complement programs.

## Immune Compartment Compartmentalization (Human) / Cross-Species
- **Myeloid**: tumor-exclusive "alternatively activated" macrophages **SPP1, LY6E, MARCO** (immunosuppressive); neutrophil markers S100A8/S100A9/G0S2 within monocyte-macrophage subclusters; **CD1A/CD207 Langerhans-like DCs**; **cDC1** = CLEC9A, BATF3, IRF8 with high IDO1.
- **Lymphoid**: tumor-exclusive **Tregs** (CTLA4, TIGIT); tumor-exclusive CD4+ T cells; CD8+ T cells broadly low GZMB/PRF1/IFNG with a tumor-exclusive exhausted subset = IFNG-hi + **LAG3, EOMES**; NK cells (NKG7+) retain activation (GZMB/PRF1/IFNG); NKT = NK subset with CD3D, CD8A.
- **Cross-species**: human and mouse iCAF and myCAF signatures concordant; mouse apCAFs define a distinct cluster, whereas human apCAF traits appear as an admixture within iCAFs (CD74/XBP1 master regulators active).

## Assays and Models
- **Discovery assay**: 10x Chromium v2 droplet scRNA-seq, ~50,000 reads/cell; CellRanger v1.3 (hg19/mm10); DBSCAN clustering on BH t-SNE.
- **Regulatory inference**: ARACNe (200 bootstrap) network → VIPER/msVIPER master-regulator analysis; silhouette thresholds >0.36 (human) and >0.3 (mouse).
- **Models**: KPC (Kras^LSL-G12D; Trp53^LSL-R172H; Pdx1-Cre); MHCII-EGFP (H2-Ab1^tm1Hpl); OTII (B6.Cg-Tg(TcraTcrb)425Cbn/J); orthotopic KPC organoid transplantation.
- **Validation**: RNA ISH, IHC, Imaging Mass Cytometry.
- **Data**: mouse GEO GSE129455; human in dbGaP.

---

## Key Concepts / Features to Formalize

1. **Three-state PDAC CAF taxonomy** (myCAF / iCAF / apCAF) with distinctly different niche localization, master regulators, and surface sorting markers.
2. **apCAF antigen presentation without costimulation** — MHC-II + CD74, absent CD80/CD86/CD40 → TCR ligation (CD25/CD69) but hypothesized anergy/Treg induction; distinct from classical professional APCs.
3. **IL-1/JAK-STAT3 → iCAF vs TGFβ/SMAD2/3 → myCAF** — opposing microenvironmental inducers of CAF state.
4. **apCAF → myCAF 2D-culture plasticity** — environment-dependent state, lost MHC-II program.
5. **Losartan-targetable iCAF axis** (AGTR1 + HAS1/HAS2 hyaluronan → solid stress).
6. **Mesenchymal (not EMT-derived) CAF origin** — Kras/p53 genotyping negative in CAFs.
7. **Cross-species PDAC TME architecture** — immune-dominated, low fibroblast yield; mouse KPC more myeloid-biased with T-cell exclusion.
8. **Exhausted tumor-exclusive CD8+ subset** — LAG3/EOMES/IFNG-hi.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "elyada2019_pdac_cross_species_scrna_atlas",
    "action": "create",
    "title": "PDAC Cross-Species Single-Cell Atlas — Human Primary PDAC + KPC Mouse Tumors (Elyada 2019; 21,200 human cells, 11,260 mouse cells, 10x Chromium v2)",
    "cl_id": null,
    "parent": null,
    "notes": "6 untreated human PDAC + 2 adjacent-normal; 4 KPC tumors; ~89% immune human, ~87% myeloid mouse; low fibroblast yield (1.75% human, ~2% mouse); ARACNe/VIPER master regulator inference; orthotopic KPC organoid + MHCII-EGFP reporter models."
  },
  {
    "type": "cell_identity",
    "id": "pdac_caf_mycaf_acta2_tagln_mmp11",
    "action": "create",
    "title": "PDAC Myofibroblastic CAF (myCAF) — ACTA2/αSMA+ TAGLN+ MYL9+ MMP11+ POSTN+ HOPX+; peritumoral, TGFβ/SMAD2-3-driven; low IL6/MHC-II",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Mouse additionally Igfbp3, Thy1, Col12a1, Thbs2, Pdgfrβ; myosin program. Master regulators TGFB1, SMAD2, TWIST1, ZEB1, SNAI1, SOX4, WNT2, WNT5A. ~45.3% of mouse PDPN+ CAFs. Within-pan-CAF markers: COL1A1/FAP/VIM/PDPN/DCN. PDPN+ MHCII/Ly6C double-negative sorting."
  },
  {
    "type": "cell_identity",
    "id": "pdac_caf_icaf_il6_cxcl12_has1_agtr1",
    "action": "create",
    "title": "PDAC Inflammatory CAF (iCAF) — IL6+ IL8+ CXCL1/2+ CCL2+ CXCL12+ PDGFRA+ CFD+ HAS1/HAS2+ AGTR1+; desmoplastic, distant from cancer cells; IL-1/JAK-STAT3-driven",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Mouse Clec3b, Ly6c1, Col14a1. Signature set: IL6, PDGFRA, CFD, PLA2G2A, HAS1, CXCL2, CCL2, CLU, EMP1, LMNA. Master regulators: IL1R1, STAT3, NF-κB, EBF2, XBP1, HIF1α, NFE2L2, CD34. AGTR1 + HAS1/HAS2 → solid stress; losartan-therapeutic axis. ~44.4% of mouse PDPN+ CAFs. Ly6C+ sorting."
  },
  {
    "type": "cell_identity",
    "id": "pdac_caf_apcaf_mhc2_cd74_slpi",
    "action": "create",
    "title": "PDAC Antigen-Presenting CAF (apCAF) — MHC-II+ (H2-Aa/H2-Ab1/Cd74; HLA-DRA/DPA1/DQA1) SLPI+ Saa3+; CD80/CD86/CD40-absent; antigen-specific CD4+ T-cell activation via TCR ligation only",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "NEW subtype (Elyada 2019); discrete mouse cluster (10.3% PDPN+ CAFs), admixed within iCAFs in human (20.9% of CAFs HLA-DRA+CD74+). Master regulators H2-Ab1, Cd74, Bcam, F11r, Irf5, Stat1, Nfe2l2/3. Pan-CAF markers intact → true fibroblast, not EMT-derived (Kras/p53 genotype negative). Validated by RNA ISH, IHC (CD74+PDPN; PDGFRβ+HLA-DR), IMC."
  },
  {
    "type": "cell_identity",
    "id": "pdac_lipofibroblast_fabp4_car3",
    "action": "create",
    "title": "PDAC Lipofibroblast (mouse KPC cluster 7) — FABP4+ CAR3+ lipid-droplet fibroblast lineage",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Mouse KPC-only fibroblast cluster; Fabp4, Car3 lipid-droplet program; complements apCAF/iCAF/myCAF triad."
  },
  {
    "type": "cell_identity",
    "id": "pdac_malignant_ductal_classical_tff1_tff2_lyz",
    "action": "create",
    "title": "PDAC Malignant Ductal Cell — Classical Signature (TFF1+ TFF2+ LYZ+ VSIG2+ CEACAM6+)",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Human ductal subclusters 1 & 4; basal-like not detected; tumor subclusters enriched KRAS, p53, hypoxia, IFNγ/TNFα/IL2-STAT5/complement."
  },
  {
    "type": "cell_identity",
    "id": "pdac_normal_ductal_lipid_apoa1_fabp1",
    "action": "create",
    "title": "PDAC Adjacent-Normal Ductal Cell (subcluster 2) — APOA1+ FABP1+ ADIRF+ lipid-metabolism / neuroendocrine-like",
    "cl_id": "CL:0000066",
    "parent": "epithelial_cell",
    "notes": "Found only in adjacent-normal pancreas; distinct from tumor ductal subclusters."
  },
  {
    "type": "cell_identity",
    "id": "pdac_exhausted_cd8_lag3_eomes_ifng",
    "action": "create",
    "title": "PDAC Tumor-Exclusive Exhausted CD8+ T Cell — IFNG-hi LAG3+ EOMES+; broadly low GZMB/PRF1",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_cell",
    "notes": "Human PDAC tumor-exclusive exhausted CD8 subset; NK cells (NKG7+) remain activated (GZMB/PRF1/IFNG); NKT = NK subset with CD3D/CD8A."
  },
  {
    "type": "cell_identity",
    "id": "pdac_macrophage_alt_activated_spp1_marco",
    "action": "create",
    "title": "PDAC Alternatively-Activated Macrophage — SPP1+ LY6E+ MARCO+ (tumor-exclusive, immunosuppressive)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Human PDAC tumor-exclusive macrophage subcluster; neutrophil markers S100A8/S100A9/G0S2 appear in monocyte/macrophage subclusters."
  },
  {
    "type": "cell_identity",
    "id": "pdac_cdc1_clec9a_batf3_ido1",
    "action": "create",
    "title": "PDAC cDC1 — CLEC9A+ BATF3+ IRF8+ IDO1-high Dendritic Cell",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Human PDAC cDC1 with high IDO1; distinct Langerhans-like DCs CD1A+ CD207+ also present."
  },
  {
    "type": "feature",
    "id": "apcaf_antigen_presentation_without_costimulation",
    "action": "create",
    "title": "apCAF Antigen Presentation Without Costimulation — Antigen-Specific CD25/CD69 Induction in OTII CD4+ T Cells; CD80/CD86/CD40 Absent → Hypothesized Decoy/Anergy-Treg Induction",
    "cl_id": null,
    "parent": null,
    "notes": "MHCII-EGFP KPC organoid tumor → sorted GFP+ CAFs pulsed OVA323-339 → 17 h OTII co-culture. apCAFs induce CD25+CD69+; iCAFs/myCAFs do not. No costimulatory upregulation in any CAF vs CD45+ cells."
  },
  {
    "type": "feature",
    "id": "icaf_mycaf_opposing_inducers_il1_stat3_vs_tgfb_smad23",
    "action": "create",
    "title": "Opposing CAF State Inducers — IL-1/JAK-STAT3 → iCAF vs TGFβ/SMAD2-3 → myCAF",
    "cl_id": null,
    "parent": null,
    "notes": "Microenvironmental inducers of CAF subtype; human iCAFs exhibit active TGFBR2/TGFBR3 consistent with negative feedback; supported by prior iCAF/myCAF interconversion in Matrigel+organoid-conditioned medium."
  },
  {
    "type": "feature",
    "id": "apcaf_to_mycaf_2d_culture_plasticity",
    "action": "create",
    "title": "apCAF → myCAF State Transition in 2D Culture (Loss of MHC-II/Cd74/H2-Ab1/Slpi/Saa3; Gain of myCAF Markers; Pdpn Unchanged)",
    "cl_id": null,
    "parent": null,
    "notes": "Shows apCAF state is fluid and environment-dependent; MHCII-EGFP reporter required to preserve MHC-II prior to culture."
  },
  {
    "type": "feature",
    "id": "caf_mesenchymal_not_emt_origin_genotyping",
    "action": "create",
    "title": "CAF Mesenchymal (Not EMT) Origin — KrasG12D/Trp53R172H Genotype Negative in All CAF Subtypes; Positive in EpCAM+ Malignant Cells",
    "cl_id": null,
    "parent": null,
    "notes": "Despite apCAF expression of Msln, Clu, Krt19 (shared with ductal cancer genes), CAFs are genotyping-negative for tumor drivers → mesenchymal origin."
  },
  {
    "type": "feature",
    "id": "pdac_tme_immune_bias_low_fibroblast_yield",
    "action": "create",
    "title": "PDAC TME Sampling Bias — Immune-Dominated Viable Fraction (~89% human, ~87% myeloid mouse), Very Low Fibroblast Yield (~2%), Mouse T-Cell Exclusion",
    "cl_id": null,
    "parent": null,
    "notes": "Requires fibroblast-enriched FACS sorting to profile CAFs; human 962 fibroblasts, mouse 4,012; mouse shows substantially fewer B/T lymphocytes than human."
  }
]
```