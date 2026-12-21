# Human Liver scRNA-seq Dossier — MacParland et al. 2018 (Nat Commun)

## Study Design & Platform
Five neurologically-deceased-donor (NDD) livers (caudate lobe, segment 1), in-situ HTK flush, **no sorting or density-gradient enrichment** (total liver homogenate, TLH), 10x Genomics 3′ v2. **8,444 cells, 20 clusters**, 5,227 UMIs and 1,313 genes/cell on average (1,073–3,255 cells/donor). QC: ≥1,500 UMI and a hepatocyte-tolerant mitochondrial cutoff (≤50%, vs the conventional 10%); no doublet filtering because (i) **binucleated hepatocytes** and (ii) suspected **tissue-trafficking plasmablasts** would be discarded. Confidence in cluster identities was raised by cross-species correlation against the mouse liver zonation atlas (Halpern 2017, nine sinusoid layers) and by IHC (CD32B/FCGR2B, MARCO).

Key caveats that recur across the entity set: NDD grafts are **mildly inflamed** (brain death); dissociation-sensitive lineages (hepatocytes, cholangiocytes) are systematically under-captured, so cluster sizes are **not** in-situ frequencies; hepatocyte zonation is *inferred by mouse correlation only* (not confirmed by smFISH/IHC in this paper); T/NK sub-resolution; tissue-resident immune-cell spatial distribution was **not** IHC-confirmed. Two separate doublet-surrogate filters (99.9% library-size) preferentially removed the AFP-negative hepatocyte cluster 14 (likely binucleates) and part of the plasma-cell cluster (likely trafficking plasmablasts) — a caution about discarding legitimate polyploid or immunoglobulin-hypertranscribing cells.

## Endothelial Axis: Three LSEC/EC States with Zonal and Tolerogenic Structure
The endothelium resolves into three clusters ordered along the porto-central axis:

| Cluster | Position | Core markers | Program |
|---|---|---|---|
| 11 (most abundant) | **Zone 1 / periportal** | CALCRL, RAMP2, F8, PECAM1, VWF, CLDN5, SOX18, CLEC14A, CAV1, MGP, SPARCL1, TM4SF1, ID1/ID3, IGFBP7, CTGF, AQP1, HSPG2, EMP1 | Adrenomedullin-sensitive; vessel development, cell-cycle arrest, cell junction, TNF activation |
| 12 (second) | **Zone 2/3 / central venous** | **FCGR2B (CD32B)**, LYVE1, STAB1, STAB2, CLEC1B, CLEC4G, FCN2, FCN3, CCL14, CCL23, CRHBP, OIT3, DNASE1L3, LIFR, ADGRL4, EGFL7, CDKN1C, RELN | **Tolerogenic/scavenger**: innate immunity, phagocytosis, leukocyte activation, antibacterial defence; VWF-low |
| 13 (least) | **Non-sinusoidal** (central vein / portal artery-vein, inferred) | ENG (CD105), PECAM1, VWF, RAMP3, INMT, PTGDS, TIMP3, RNASE1, PTPRB, LTC4S | Cluster-11-like translation/ER/TNF program; LYVE1/STAB2/CD32B-low |

The CD32B IHC is the paper's clearest experimental validation of a zonated endothelial state: strong central-venous (Zones 2/3) staining with only limited periportal labelling, corroborating the transcriptomic assignment of cluster 12. Notably, the human LSEC markers (CLEC4G, LYVE1, FCN3, CD32B, STAB2) are a **hybrid** of the canonical LSEC signature and scavenger/tolerogenic genes, and cluster 12's chemokine output (CCL14, CCL23) is a human-localization axis rather than a mouse one.

## Hepatocyte Zonation: Six Clusters, Inferred Not Proven
Pan-hepatocyte markers ALB and BCHE; **AFP is expressed in every hepatocyte cluster except #14**. Zonal assignment rests on rank correlation to mouse sinusoid layers:

- **Cluster 5 — most periportal (Zone 1).** SCD, HMGCS1, ACSS2, TM7SF2, TMEM97, CP, CRP, SLPI, ACAT2, MSMO1, LEPR; PCK1/CPS1/ARG1 (urea cycle); **A2M, CHI3L1, HAL** (zone-1 signature). Cholesterol/sterol biosynthesis, β-oxidation, gluconeogenesis.
- **Cluster 1 — midzonal/interzonal, trending periportal relative to cluster 3.** HAMP (hallmark midzonal gene), HSD11B1, GHR, APOM, APOC4-APOC2, G6PC, G0S2, PON3, FST, MCC, AQP9, PLIN1.
- **Cluster 3 — most central-venous (Zone 3).** BCHE-hi, G6PC, GHR, ALDH6A1, AR, LINC00261. P450/drug metabolism, Wnt activation, hypoxia, amino-acid biosynthesis.
- **Cluster 15 — putative interzonal** (mouse layer 4), smallest library (2,707 UMI); HPR, GSTA2, AKR1C1, MASP2, NNT, SAA4, APOA5, TTR; plus zone-3 LCM genes CYP3A4 and ADIRF. Role unresolved.
- **Cluster 6 — periportal pathway signature but no significant mouse-layer correlation**; SEC16B, SLBP, RND3, ABCD3, RHOB, GPAT4, SPTBN1, SDC2, WTAP, ACADM; immune activation, fibrinolysis, triglyceride biosynthesis. Most vulnerable to the 10% mitochondrial cutoff.
- **Cluster 14 — AFP-negative**, CYP2A7/CYP3A7/CYP2A6 (human-distinct CYP2A family), ENTPD5, C4B, SULT1A1, SERPINH1; complement activation; removed by the doublet filter.

**AFP+ vs AFP− hepatocyte DE genes** (Supp Data 5) are enriched for **cellular division and IL-6/IL-7 signalling**. Rather than a discrete hepatic progenitor cluster, the authors interpret AFP+ cells as candidate stem/progenitor cells distributed heterogeneously and **less spatially restricted than the canal-of-Hering niche model** — an important negative result against a strict anatomic stem-cell niche.

## The Two Intrahepatic Macrophage Populations
A central claim of the paper is that human liver CD68+ cells split into two functionally opposed populations:

- **Cluster 10 — non-inflammatory / immunoregulatory Kupffer cell.** MARCO (unique), CD5L, VSIG4, CPVL, CD163, CCDC88A, C5AR1, LIPA, LILRB5, **MAF**, CTSB, MS4A7, VMO1, RAB31, SLC31A2, VCAM1, **KLF4**, HMOX1, AIF1L, TMIGD3; MRC1/CD206 in mouse. **Concentrated in periportal Zone 1 by IHC** (MARCO+ fraction quantified across Zones 1–3, ≥7 replicates, one-way ANOVA). Functionally tolerogenic: VSIG4 as a co-inhibitory ligand maintaining intrahepatic tolerance, HMOX1 anti-inflammatory. **Lower TNF-α secretion** after LPS (1 µg/ml) + IFN-γ (25 ng/ml).
- **Cluster 4 — inflammatory intrahepatic CD68+ macrophage.** S100A8/S100A9/S100A12, LYZ, CSTA, CD74, VCAN, S100A6, CXCL8, HLA-DPB1/DPA1/DRA/DRB1/DRB5/DQA1, EVI2A, MNDA, TYROBP, FCN1, IL18, C1QC; **PLBD1-hi, MARCO−, CD163-lo**. Higher inflammatory-pathway enrichment and **higher TNF-α** after the same LPS+IFN-γ stimulus.

This is a functional-vs-marker dissociation worth preserving: CD163, traditionally the "Kupffer/resident" marker, is *relatively lower* in the bona fide resident population than in recently recruited inflammatory macrophages — while CD5L, VSIG4, MARCO and MAF carry the residency program. The periportal enrichment of the resident population also makes it a candidate element of the **zone-1 myeloid niche**, aligning with the periportal LSEC and cholangiocyte chemokine output (CCL14/CCL23, CXCL1/CXCL6) in this same dataset.

## Lymphoid Compartments
- **Cluster 2 — αβ CD69+ CD8A+ T cell, putative tissue-resident memory (TRM-like).** CD2, CD3D/E, TRAC, TRBC1/2, CD8A, **CD69**, CD52, CCL5, CCL4L2, GZMK, GZMA, PYHIN1, JUNB, IL7R, DUSP2, IFNG, LTB, IL32. **S1PR1, CD38 and IL2RA (CD25) are not enriched** — the argument against a "newly activated non-memory" state: CD69 antagonises S1PR1, licensing tissue retention. **52% KLRB1 (CD161)+**, so MAIT cells are likely nested inside this cluster (semi-invariant TRAV1-2/TRAJ TCR; requires TCR clonotyping to split).
- **Cluster 9 — unconventional γδ T cell.** TRDC, TRGC1, TBX21 (T-bet), KLRB1, FCGR3A (CD16), NKG7, GNLY, GZMB, PRF1, KLRD1, KLRF1, CST7, CTSW, S100B, FGFBP2, HOPX, SPON2, IFITM1, CD247, CLIC3, CD7, ADGRG1.
- **Cluster 18 — proliferating γδ T cell, putative phosphoantigen-reactive.** 79% G2/M; STMN1 (top DE), MKI67, HMGB2, TYMS, KIAA0101, UBE2C, TUBA1B, ASPM, CENPA, TOP2A, PCNA, AURKB, BIRC5, NUSAP1, CCNB1; CD4-lo/CD8-lo, TRDC+. Identity cue = signature shared with PBMC phosphoantigen-reactive γδ cells.
- **Cluster 8 — NK-like innate lymphocyte, putative long-lived / cytokine-producing.** **CD16− (FCGR3A-negative) and ITGA1 (CD49a)-negative**; only 23% NCR1 (NKp46)+ and 18% NCAM1 (CD56)+; **EOMES+**. CD7, KLRD1 (CD94), GZMK, KLRC1, KLRB1, KLRF1, IL2RB, CD160, CCL3, CCL4, NKG7, TXK, ALOX5AP, TRDC, CD69, TMIGD2, XCL1, XCL2, DUSP2, MATK, CD247. The T/NK sub-clustering of clusters 2/8/9/18 yielded **9 populations** of conventional/unconventional T and NK-like cells (Supp Data 6, Supp Fig 19) — i.e. the surface resolution of this dataset stops short of a definitive liver NK taxonomy.
- **Cluster 16 — mature antigen-inexperienced (naive) B cell.** MS4A1 (CD20), CD19, CD22, CD52, IGHD, LTB, CD37, CD79B, BANK1, IRF8, BIRC3, P2RX5, VPREB3, **TCL1A**, TNFRSF13C, HLA-DQB1, CD74, SELL, STAG3; **CD27 and CD138 absent** (not memory, not plasma).
- **Cluster 7 — plasma cell (tissue-resident ASC).** JCHAIN, MZB1, CD79A, CD38, CD27, SSR4, IL16; IGLC2/3/7, IGKC, IGHG1–4, IGHGP, IGHA1/2, IGHM, IGLV3-1; **MS4A1 (CD20) reduced**. Partly lost to the 99.9%-UMI doublet filter (suspected trafficking plasmablasts). Periportal IgA+ plasma cells are described by histology in the literature but were **not confirmed in situ here**.
- **Cluster 19 — residual erythrocyte / blood contamination (1.1%).** HBB, SLC25A37, CA1, ALAS2 — interpreted as confirmation that the in-situ HTK flush cleared most circulating cells (no red-cell lysis was performed).

## Mesenchymal / Epithelial Remainder
- **Cluster 20 — hepatic stellate cell.** ACTA2, COL1A1/COL1A2/COL3A1, TAGLN, SPARC, **RBP1** (vitamin-A storage), DCN, MYL9, TPM2, MEG3, BGN, IGFBP7/3/6, CYR61, OLFML3, CCL2, COLEC11, CTGF, HGF. Resident in the **space of Disse**, between LSECs and hepatocytes. The transcriptional signature is **activated/fibrogenic** — a caution that donor-derived HSCs are not transcriptionally quiescent, and that "qHSC" signatures should not be assumed from NDD material.
- **Cluster 17 — cholangiocyte.** SOX9, EPCAM, KRT19, KRT7, TFF1/2/3, SCGB3A1, FXYD2, DEFB1, CD24, LCN2, **CXCL1/CXCL6**, PIGR, LGALS2/4, TACSTD2, ELF3, SPP1, MUC5B; CLDN4, CLDN10, MMP7, CFTR. Periportal genes include KRT7/19, CXCL6, **SFRP5**, CLDN10, BICC1, AQP1, ERICH5 — i.e. this cholangiocyte cluster co-expresses a Wnt-antagonist (SFRP5) and neutrophil chemoattractants, and thus participates in the zone-1 signalling landscape alongside periportal LSEC and resident KC.

## Methods-Level Observations Worth Recording as Features
1. **Hepatocyte-tolerant mitochondrial cutoff (≤50%)** is a deliberate departure from ≤10–20%: strict mito filtering would delete the parenchymal majority.
2. **Selective deferral of doublet filtering** in a tissue containing binucleated hepatocytes and immunoglobulin-hypertranscribing plasma cells — the 99.9%-UMI filter that was applied as a check preferentially deleted exactly those two populations (cluster 14, part of cluster 7), which is the diagnostic sign that a "doublet" filter is behaving as a **cell-biology filter**.
3. **Zonation by cross-species correlation only.** No smFISH, no IHC for hepatocyte zonal markers in this study; and cluster 6/14 have periportal pathway signatures with *no* significant mouse-layer correlation, i.e. pathway-based and correlation-based zonal assignment can disagree.
4. **IHC validation asymmetry**: only CD32B (LSEC zonation) and MARCO (KC zone-1 bias) were validated; **the spatial distribution of resident B, plasma, T and NK cells was not confirmed**.
5. **TCR deficiency** in this platform (10x 3′ v2, no V(D)J) makes MAIT-vs-αβ CD8 TRM unresolvable inside cluster 2 — a platform-determined resolution ceiling rather than a biological claim.

## Cross-Paper Context
The hepatocyte zonation reasoning depends on Halpern 2017 (mouse lobule layers). The two-macrophage split prefigures the LSEC–KC DLL–NOTCH crosstalk and human KC CCR1 localization (CCL23/CCL14) later assembled in the hepatic-myeloid spatial proteogenomics atlas. The LSEC clusters (11/12/13) sit upstream of the cirrhotic scar-associated endothelium (SAEndo1/2), and cluster 20's activated-stellate signature sits upstream of the Hepatic Stellate Cell → SAMes fibrotic continuum.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "macparland2018_human_liver_scrna_atlas",
    "action": "create",
    "title": "Healthy Human Liver scRNA-seq Atlas — Total Liver Homogenate, 5 NDD Donors, 10x 3' v2 (MacParland 2018; 8,444 cells, 20 clusters)",
    "cl_id": null,
    "parent": null,
    "notes": "Caudate-lobe, in-situ HTK-flushed, unsorted total liver homogenate; 10x 3' v2; QC >=1500 UMI and hepatocyte-tolerant <=50% mito cutoff; no doublet filtering (binucleated hepatocytes, trafficking plasmablasts). Cross-species zonation correlation to Halpern 2017 + CD32B/MARCO IHC. Caveats: NDD grafts mildly inflamed; dissociation-sensitive lineages under-captured; cluster sizes != in-situ frequencies; T/NK sub-resolution."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_periportal_zone1_scd_hmgcs1_cp",
    "action": "create",
    "title": "Periportal (Zone 1) Hepatocyte — SCD+ HMGCS1+ CP+ CRP+ A2M+ CHI3L1+ HAL+; PCK1/CPS1/ARG1 Urea-Cycle High (MacParland cluster 5)",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "Most periportal hepatocyte cluster, assigned by strongest correlation to the mouse most-periportal sinusoid layer. Cholesterol/sterol biosynthesis (SCD, HMGCS1, MSMO1, ACAT2, TM7SF2, TMEM97), beta-oxidation/gluconeogenesis, active immune pathways. Zone-1 signature A2M/CHI3L1/HAL; LEPR+, ALB+, BCHE+. Zonation inferred by mouse correlation only, not confirmed by smFISH/IHC."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_midzonal_hamp_hsd11b1_apom",
    "action": "create",
    "title": "Midzonal / Interzonal Hepatocyte — HAMP-high HSD11B1+ GHR+ APOM+ APOC4-APOC2+ G6PC+ AQP9+ (MacParland cluster 1)",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "HAMP (hepcidin) is the hallmark midzonal mouse gene; correlates to mouse sinusoid layers 2-3 (more periportal than cluster 3). Additional markers TKFC, G0S2, PON3, C1orf53, TTC36, GOLT1A, RCAN1, FST, MCC, PLIN1, BCHE. Less proliferative than immune clusters by cell-cycle prediction."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_central_venous_zone3_bche_aldh6a1",
    "action": "create",
    "title": "Central-Venous (Zone 3) Hepatocyte — BCHE-high G6PC+ GHR+ ALDH6A1+ AR+ LINC00261+; P450 / Drug Metabolism / Wnt / Hypoxia Program (MacParland cluster 3)",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "Most central-venous hepatocyte cluster by strongest correlation with the mouse central-venous sinusoid layer. P450/drug metabolism, Wnt activation, hypoxia, amino-acid biosynthesis, glycolysis. Markers PLIN1, RP4-710M16.2, RP11-390F4.3, ALB+. Zonation inferred by mouse correlation only."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_interzonal_cyp3a4_adirf_hpr",
    "action": "create",
    "title": "Putative Interzonal Hepatocyte — CYP3A4+ ADIRF+ HPR+ GSTA2+ MASP2+ NNT+ TTR+; Smallest Hepatocyte Library (MacParland cluster 15)",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "Correlates to mouse sinusoid layer 4; smallest hepatocyte library size (2,707 UMI/cell). CYP3A4 and ADIRF are mouse zone-3 LCM genes. Additional markers AKR1C1, SAA4, MRPS18C, OCIAD1, APOA5. Origin and role explicitly unresolved."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_afp_pos_progenitor_il6_il7_signaling",
    "action": "create",
    "title": "AFP+ Hepatocyte — Candidate Hepatic Stem/Progenitor State, Enriched for Cell Division and IL-6/IL-7 Signaling; NOT a Discrete Cluster",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "AFP is expressed in every hepatocyte cluster except cluster 14, so AFP+ cells do not form a discrete progenitor cluster. AFP+ vs AFP- hepatocyte DE genes (Supp Data 5) enrich for cellular division and IL-6/IL-7 signaling. Interpretation: candidate stem/progenitor cells that are heterogeneous and LESS spatially restricted than the canal-of-Hering niche model. Useful negative result against a strict anatomic stem-cell niche."
  },
  {
    "type": "cell_identity",
    "id": "lsec_periportal_zone1_calcrl_ramp2_f8_cldn5",
    "action": "create",
    "title": "Periportal (Zone 1) LSEC — CALCRL+ RAMP2+ F8+ PECAM1+ VWF+ CLDN5+ SOX18+ CLEC14A+ MGP+ SPARCL1+ AQP1+ (MacParland cluster 11)",
    "cl_id": "CL:0000180",
    "parent": "lssec_clec4g_lyve1",
    "notes": "Most abundant endothelial cluster. Adrenomedullin-sensitive (CALCRL/RAMP2). Program: vessel development, cell-cycle arrest, cell junction, apoptosis, translation/ER targeting, TNF activation. CD32B-LOW, LYVE1-LOW, STAB2-LOW, CD14-little. Also CAV1, TM4SF1, ID1/ID3, IGFBP7, ADIRF, CTGF, CD9, C7, SRPX, GNG11, HSPG2, EMP1, PCAT-enriched genes absent. Less proliferative than immune cells."
  },
  {
    "type": "cell_identity",
    "id": "lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic",
    "action": "create",
    "title": "Central-Venous (Zone 2/3) Tolerogenic Scavenger LSEC — FCGR2B (CD32B)+ LYVE1+ STAB1+ STAB2+ CLEC1B+ CLEC4G+ FCN2+ FCN3+ CCL14+ CCL23+ (MacParland cluster 12)",
    "cl_id": "CL:0000180",
    "parent": "lssec_clec4g_lyve1",
    "notes": "Second most abundant endothelial cluster; VWF-low. IHC for CD32B protein confirms central-venous enrichment and limited periportal staining — the paper's strongest experimental validation of a zonated endothelial state. Innate immunity, phagocytosis, leukocyte activation, antibacterial defence. Also CRHBP, S100A13, GNG11, IFI27, OIT3, RAMP3, SGK1, DNASE1L3, LIFR, SPARC, ADGRL4, EGFL7, PCAT19, CDKN1C, RELN (zone-3 gene). CCL14/CCL23 chemokine output is a human-specific macrophage-localization axis."
  },
  {
    "type": "cell_identity",
    "id": "endothelial_non_sinusoidal_central_vein_eng_ptgds_timp3",
    "action": "create",
    "title": "Non-Sinusoidal Hepatic Endothelium (Central Vein / Portal Artery-Vein, inferred) — ENG (CD105)+ PECAM1+ VWF+ RAMP3+ INMT+ PTGDS+ TIMP3+ RNASE1+ PTPRB+ (MacParland cluster 13)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Least abundant endothelial cluster; LYVE1, STAB2 and CD32B low/absent, and zone-1-associated genes (C7, MGP, ID1, LDB2, CD9, AQP1, SOX18) depleted. Shares the cluster-11 program (translation, ER targeting, TNF activation). Anatomic assignment (central vein vs portal vessel) is inferred, not directly validated."
  },
  {
    "type": "cell_identity",
    "id": "kupffer_cell_marco_cd5l_vsig4_klf4_maf_tolerogenic",
    "action": "create",
    "title": "Non-Inflammatory Immunoregulatory Kupffer Cell — MARCO+ CD5L+ VSIG4+ KLF4+ MAF+ HMOX1+; Periportal (Zone 1) Enriched by IHC; Low TNF-alpha After LPS/IFN-gamma (MacParland cluster 10)",
    "cl_id": "CL:0000863",
    "parent": "kupffer_cell_cd163_vsig4",
    "notes": "Long-lived sessile liver-resident macrophage; tolerogenic. MARCO is unique to this subset; MRC1 (CD206) is the mouse analogue. Markers also CPVL, CD163, CCDC88A, C5AR1, LIPA, LILRB5, CTSB, MS4A7, VMO1, RAB31, SLC31A2, TTYH3, VCAM1, AIF1L, TMIGD3. MARCO+ fraction quantified across lobule Zones 1-3 (>=7 replicates, one-way ANOVA) with periportal concentration by IHC. VSIG4 = co-inhibitory ligand maintaining intrahepatic tolerance; HMOX1 anti-inflammatory. FUNCTIONAL POINT: CD163 is relatively LOWER here than in the inflammatory macrophage population, so CD163 is a poor residency discriminator in human liver."
  },
  {
    "type": "cell_identity",
    "id": "intrahepatic_macrophage_inflammatory_plbd1_s100a8_s100a12",
    "action": "create",
    "title": "Inflammatory Intrahepatic CD68+ Macrophage — PLBD1-high MARCO-negative CD163-low; S100A8/A9/A12+ VCAN+ CXCL8+ HLA-DR/DP/DQ-high; High TNF-alpha After LPS/IFN-gamma (MacParland cluster 4)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Transcriptionally resembles recently recruited inflammatory macrophages (PLBD1-hi, CD163-lo, MARCO-negative); present in all five livers. Markers LYZ, CSTA, CD74, S100A6, HLA-DPB1/DPA1/DRA/DRB1/DRB5/DQA1, EVI2A, MNDA, TYROBP, FCN1, IL18, C1QC. Enriched inflammatory pathways; produces MORE TNF-alpha than MARCO+ Kupffer cells after the same LPS (1 ug/ml) + IFN-gamma (25 ng/ml) stimulus — the direct functional discriminator between the two intrahepatic macrophage populations."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_trm_like_cd69_s1pr1_neg_klrb1_mait_nested",
    "action": "create",
    "title": "Putative Liver Tissue-Resident Memory CD8+ alpha-beta T Cell — CD69+ CD8A+ GZMK+ CCL5+ IL7R+; S1PR1/CD38/IL2RA NOT Enriched, 52% KLRB1+ (MAIT Likely Nested) (MacParland cluster 2)",
    "cl_id": "CL:0000905",
    "parent": "cd8_t_trm_znf683",
    "notes": "Predominant T-cell population in the liver. CD2, CD3D/E, TRAC, TRBC1/2, CD52, CCL4L2, GZMK, GZMA, PYHIN1, JUNB, DUSP2, IFNG, LTB, IL32. Absence of S1PR1/CD38/IL2RA enrichment is the argument against a newly-activated non-memory state; CD69 antagonises S1PR1, licensing retention. 52% KLRB1 (CD161)+ indicates MAIT cells are nested inside this cluster and cannot be split without TCR clonotyping (10x 3' v2 has no V(D)J)."
  },
  {
    "type": "cell_identity",
    "id": "gd_t_cell_liver_tbx21_fcgr3a_nkg7",
    "action": "create",
    "title": "Hepatic Unconventional gamma-delta T Cell — TRDC+ TRGC1+ TBX21 (T-bet)+ FCGR3A (CD16)+ KLRB1+ NKG7+ GNLY+ GZMB+ PRF1+ FGFBP2+ (MacParland cluster 9)",
    "cl_id": "CL:0000798",
    "parent": "t_cell",
    "notes": "CD3D+ unconventional T cell expressing gamma-delta TCR chains. Also KLRD1, KLRF1, CST7, CTSW, S100B, HOPX, SPON2, IFITM1, GZMA, CD247, CLIC3, CD7, ADGRG1, CCL5, PTGDS. Combines innate-lymphocyte cytotoxic machinery (GNLY/PRF1/NKG7/KLRF1) with NK-type FcR (FCGR3A) and T-bet, i.e. an innate-like, cytolytic gamma-delta state."
  },
  {
    "type": "cell_identity",
    "id": "gd_t_proliferating_stmn1_phosphoantigen_reactive",
    "action": "create",
    "title": "Proliferating Hepatic gamma-delta T Cell (79% G2/M) — STMN1-highest MKI67+ TOP2A+ CCNB1+; Signature Shared with PBMC Phosphoantigen-Reactive gamma-delta T Cells (MacParland cluster 18)",
    "cl_id": "CL:0000798",
    "parent": "gd_t_cell_liver_tbx21_fcgr3a_nkg7",
    "notes": "CD3+, CD4-lo, CD8-lo, TRDC+. STMN1 is the top DE gene; also HMGB2, TYMS, KIAA0101, UBE2C, TUBA1B, ASPM, CENPA, TOP2A, PCNA, AURKB, BIRC5, NUSAP1, TROAP, TUBB, H2AFX, CENPF, H2AFZ, GNLY, NKG2A. Identity assigned by transcriptional overlap with peripheral-blood phosphoantigen-reactive gamma-delta cells; a rare dividing intrahepatic lymphocyte state."
  },
  {
    "type": "cell_identity",
    "id": "nk_like_lymphocyte_cd16neg_cd49a_neg_eomes_gzmk_xcl1",
    "action": "create",
    "title": "Liver NK-Like Innate Lymphocyte — FCGR3A (CD16)-negative and ITGA1 (CD49a)-negative, EOMES+ GZMK+ KLRD1+ NCR1-low NCAM1-low; Putative Long-Lived / Cytokine-Producing NK (MacParland cluster 8)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "CD16-negative and CD49a-negative with only 23% NCR1 (NKp46)+ and 18% NCAM1 (CD56)+. Markers CD7, KLRD1 (CD94), GZMK, KLRC1, KLRB1, KLRF1, IL2RB, CD160, CCL3, CCL4, NKG7, TXK, ALOX5AP, TRDC, CD69, TMIGD2, CLIC3, XCL1, XCL2, MATK, IFITM1, CD247. EOMES+ and CD69+ with XCL1/XCL2 chemokine output; may parallel long-lived liver NK cells. T/NK sub-clustering of clusters 2/8/9/18 yielded 9 populations (Supp Data 6, Supp Fig 19) — surface resolution stops short of a definitive liver NK taxonomy."
  },
  {
    "type": "feature",
    "id": "scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast",
    "action": "create",
    "title": "Doublet Filtering as a Cell-Biology Filter — 99.9%-UMI Cutoff Selectively Removes Binucleate Hepatocytes (cluster 14) and Trafficking Plasmablasts (part of cluster 7)",
    "cl_id": null,
    "parent": null,
    "notes": "MacParland 2018 deferred doublet filtering both because liver contains binucleated hepatocytes and because tissue-trafficking plasma cells hypertranscribe immunoglobulin; the diagnostic was that the 99.9% library-size filter preferentially deleted the AFP-negative hepatocyte cluster (#14) and part of the plasma-cell cluster (#7). Generalizable caveat: a 'doublet' filter can behave as a cell-type filter for polyploid or immunoglobulin-saturated populations. Companion methodology in the same study: hepatocyte-tolerant <=50% mitochondrial cutoff (vs standard 10%), because strict mito filtering would delete the parenchymal majority."
  },
  {
    "type": "feature",
    "id": "hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation",
    "action": "create",
    "title": "Hepatocyte Zonation by Cross-Species Mouse-Layer Correlation Only — Pathway-Based and Correlation-Based Zonal Assignment Can Disagree (clusters 6 and 14 periportal-like yet no significant correlation)",
    "cl_id": null,
    "parent": null,
    "notes": "MacParland 2018 assigned hepatocyte zonal position by rank correlation to the Halpern 2017 mouse lobule sinusoid layers (9 layers), with NO smFISH or IHC confirmation of hepatocyte zonal markers in human tissue. Clusters 6 and 14 show periportal-type pathway signatures (fibrinolysis / complement activation / immune activation) yet no significant mouse-layer correlation, and cluster 15 differs by only one layer — demonstrating that pathway-based and correlation-based zonal calls can disagree. Combined with the hepatocyte under-capture caveat, human hepatocyte zonal atlases should be treated as partial and tiered."
  }
]
```