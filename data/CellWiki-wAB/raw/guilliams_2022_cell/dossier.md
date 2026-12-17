# Spatial Proteogenomics of Hepatic Macrophage Niches (Guilliams et al., 2022 — *Cell*)

## 1. Study Scope & Design

Guilliams et al. (2022, *Cell*, IF 45.5) built a **cross-species spatial proteogenomic atlas** of hepatic myeloid cells, combining:

- **ScRNA-seq** (ex vivo AND in vivo enzymatic digestion; parallel workflows to expose digestion artifacts)
- **SnRNA-seq** (sucrose-gradient nuclei prep; preserves true in-situ cell frequencies)
- **CITE-seq** (107–161-antibody murine panel; 198-antibody human panel; surface proteomics resolves T-cell subsets whose transcriptomes overlap)
- **10x Visium spatial transcriptomics** (tissue + capsule-embedded sections) with a **100-oligo CITE-seq antibody panel**
- **MICS** (MACSima Imaging Cyclic Staining: 60-plex mouse / 100-plex human multiplex protein imaging)
- **Molecular Cartography** (100-plex spatial mRNA), **RNAScope + surface-protein co-staining**, confocal microscopy, 21-color flow cytometry
- **Differential NicheNet** (predicted ligand-receptor axes; cross-checked in vivo)
- **TotalVI/scVI** integration and clustering

**Species (7):** mouse, human, macaque, pig, hamster, chicken, zebrafish.
**Scale:** mouse atlas 185,894 cells/nuclei across 17 cell types; human atlas 167,598 cells/nuclei from 19 biopsies (sc/snRNA-seq), 4 Visium sections, 15 microscopy specimens.

## 2. Critical Methodological Findings

### 2.1 The "KC2" / "B cell2" Artifact
Two published clusters reported by prior studies are **LSEC doublets**: they co-express CD206/ESAM/CD26/CD31/CD38 (all LSEC markers) and **share no unique DEGs**. Conclusion: the liver contains **only ONE bona fide Kupffer cell population** (VSIG4+ FOLR2+ CD5L+ CXCL13+). A total of 11 myeloid clusters were resolved in the murine atlas.

### 2.2 Digestion vs Nuclei
SnRNA-seq yields fewer genes/cell but **best recapitulates true in vivo cell frequencies**. Enzymatic digestion, in particular, biases the myeloid fraction and induces a distinct dissociation-stress signature.

### 2.3 T-cell Resolution Requires Proteomics
T-cell transcriptomes overlap heavily pathologically; DEP (derived from CITE-seq ADTs) is necessary to separate naive CD4/CD8, Tregs, TH1, CTLs, TH17 — a generalizable lesson for scRNA-only studies of liver immune cells.

## 3. Murine Hepatic Myeloid Taxonomy

| Cluster | Identity | Defining Markers | Location |
|---|---|---|---|
| KC | Kupffer cell | VSIG4, FOLR2, CD5L, CXCL13(hii) | periportal + mid zones |
| 8 | Bile-duct LAM | GPNMB+, TREM2+, SPP1+, CD207− | bile ducts (PV) |
| 7 | CD207+ mac | Cd207+, Cx3cr1+ | capsule AND central vein |
| 6 | Peritoneal mac (Gata6+) | contaminants | surface wash |
| 11 | Transitioning monocyte | Ccr2+ Chil3+ | PV + CV |
| — | moKC (Timd4−) | Timd4−; arises in NASH | — |
| — | cDC1 | Xcr1+, Clec9a+ (CD103 partial) | portal vein |
| — | cDC2 | Cd209a+, Mgl2+, Clec10a+ | portal vein |
| — | pDC, ILC1, NK, B cell | discrete clusters | — |

**LAM biology:** bile-duct LAMs (GPNMB+ TREM2+ SPP1+) express more *Il1b* at steady state than KCs but are **hypo-responsive to LPS/TLR4 in vivo**, suggesting a tolerance program; both pro- and anti-inflammatory cytokines are lower.

**CD207+ macs** are present at the **capsule AND central vein** (rare at portal vein); capsule-only presence in healthy liver depends on dissection — capsule macrophages and CV macrophages co-cluster.

## 4. Human Hepatic Myeloid & Conserved Identification

- **KC identification:** top-25 murine KC gene signature → human KCs; **preferentially mid-zonal** in human (mice are periportal–mid).
- **Best protein marker:** VSIG4 (validated by flow + confocal on frozen and paraffin; plus FOLR2, CD163, CD169). CD5L mRNA is KC-specific.
- **Cluster 9 / TIMD4−** cells = putative **recently recruited monocyte-derived KCs** → human KC pool is a **mixture of embryonic and monocyte-derived** cells.
- **Mac1 (IGSF21+)** — low-count population whose transcriptome resembles moKCs → candidate **moKC precursor** (unconfirmed).
- **Human LAMs:** exist in **immature and mature forms**, are **present in all patients (not fibrosis-specific)**, trend up with >10% steatosis, and shift from **bile-duct/portal zones (lean) → peri-central (steatotic)**.
- **Capsule macrophages not detected in human** (biopsy lacks capsule).

## 5. CD45− Niche Architecture

**Murine:** central-vein ECs, LSECs, portal-vein ECs, lymphatic ECs; **Myh11+ VSMCs** around hepatic artery/portal vein/CV; **Mfap4+ Svep1+ Clic5− Reln−** CV fibroblasts; **Clic5+ Reln+ bile-duct fibroblasts**; capsule-restricted mesothelial cells + fibroblasts; HSCs.

**Human:** conserved EC/SC/hepatocyte subsets; **DESMIN+ portal fibroblast** subset seen by MICS but **missed by snRNA-seq** (surface markers for human SCs were not obtained — a key limitation).

**Murine NASH (Western diet 24–36 wk):** ↑fibroblasts; HSC–fibroblast overlap (possible trajectory); **Ccl2+ Cd44+ Vcam1+** fibroblasts enriched **periportally in steatotic regions** = candidate LAM-recruiting niche.

## 6. Functional Regulatory Axes

### 6.1 The ALK1–BMP9/10 Axis (Essential KC Maintenance; Conserved Across 7 Species)
- **Ligand:** stellate-cell **GDF2 (BMP9) / BMP10**
- **Receptor:** KC **ACVRL1 / ALK1**
- **Conservation:** predicted to induce conserved KC genes in all 7 species (mouse→human→zebrafish)
- **Genetics:** *Fcgr1-Cre × Acvrl1fl/fl* (CD64+ macrophages) → near-complete loss of VSIG4+ KCs; *Clec4f-Cre × Acvrl1fl/fl* (differentiated KC) → similar phenotype ⇒ ALK1 required for **maintenance**
- **BM chimera + KC depletion (Clec4f-Dtr + DT, shielded liver):** ALK1-KO BM outcompeted by day 7 in the KC pool but **not** in monocytes and only marginally in VSIG4− macrophages ⇒ ALK1 also required for **early KC development**
- **Trap experiments:** ALK1-Fc trap blocks KC development; TGFβRII-Fc has only minor effect ⇒ the driver is **BMP9/10→ALK1→SMAD4**, not TGF-β
- This is described as "mac–stromal cross-talk using a signaling axis beyond classical growth factors."

### 6.2 LAM Induction Is Lipid-Driven, Not Niche-Derived
No conserved LAM-specific ligand-receptor pairs were found in the Differential NicheNet analysis. In vitro, **acetylated LDL (ac-LDL)** induces LAM genes in mouse BM monocytes + CSF1, supporting a **lipid-driven** mechanism.

### 6.3 Human KC Localization Chemokines (Predicted)
LSEC-derived **CCL23** and **CCL14** and hepatocyte-derived **CCL16** all signal through KC **CCR1** (human-specific receptor; ligands peri-centrally located).

### 6.4 DLL–NOTCH
A conserved homeostatic LSEC–KC crosstalk, **not** tumor- or fibrosis-specific. FOLR2 is likewise **not** tumor-specific.

## 7. Steatosis / Disease Findings (Human & Mouse)

- **Human steatosis:** separate Visium cluster from healthy; steatosis is **peri-central** (CYP2E1+); neutrophils and monocytes/monocyte-derived cells enriched peri-centrally; **CTLs not increased** (no fibrosis/NASH in these biopsies). Murine WD-NASH does show ↑CTLs.
- **WD LAMs are more mature** (↓monocyte genes, ↑mac markers) and ↓*Il1b*, ↓*Tnf*, ↓*Il10* — possibly protective.
- Overall cell distribution is largely unaffected by steatosis except for myeloid shifts.

## 8. Caveats & Limitations

1. **Human n** = 19 sc/snRNA-seq biopsies, 4 Visium, 15 microscopy → patient heterogeneity; large cohorts required.
2. Human **stromal cells** only retrieved by snRNA-seq → no CITE-seq surface markers; small fibroblast subsets under-sampled.
3. No good confocal **surface markers for cDC subsets** (CD103 insufficient).
4. mRNA puncta + dendritic morphology make single-cell resolution of cDC2 vs macrophage ambiguous → resolved by **RNAScope + protein** co-detection.
5. Roles of **bile-duct LAMs** remain to be functionally defined; HSC→fibroblast trajectory unvalidated in vivo.

## 9. Conceptual Synthesis

Guilliams et al. establish that **the hepatic macrophage niche is not an undifferentiated monocyte sink**: KCs require an obligate stromal BMP9/10–ALK1 signal for both early establishment and lifelong maintenance, and the niche is spatially structured into distinct zones (periportal/mid, bile-duct, capsule/CV). The identifaction of the "KC2" cluster as an LSEC doublet, the demonstration that monocyte-derived KCs populate the adult human liver, and the cross-species conservation of the ALK1 axis are the three central re-interpretations of the existing liver myeloid literature.

```json entity-manifest
[
  {
    "type": "context",
    "id": "hepatic_myeloid_spatial_proteogenomics_guilliams2022",
    "action": "create",
    "title": "Hepatic Macrophage Niche Spatial Proteogenomics Atlas (Guilliams 2022; 185,894 mouse + 167,598 human cells, sc/snRNA-seq + CITE-seq + Visium + MICS, 7 species)",
    "cl_id": null,
    "parent": null,
    "notes": "Cross-species (mouse, human, macaque, pig, hamster, chicken, zebrafish) spatial proteogenomic study of hepatic macrophage niches; 19 human biopsies sc/snRNA-seq, 4 Visium, 15 microscopy; Differential NicheNet; TotalVI/scVI."
  },
  {
    "type": "cell_identity",
    "id": "kupffer_cell_vsig4_folr2_cd5l_clec4f",
    "action": "update",
    "title": "Kupffer Cell (VSIG4+ FOLR2+ CD5L+ CXCL13+; single bona fide hepatic macrophage population; periportal-mid zonal in mouse, mid-zonal in human)",
    "cl_id": "CL:0000863",
    "parent": "kupffer_cell_cd163_vsig4",
    "notes": "KB already holds this cell as kupffer_cell_cd163_vsig4; update with Guilliams 2022: ALK1/ACVRL1-dependent, BMP9/10 from stellate cells, periportal-mid zone in mouse and mid-zonal in human; 'KC2' cluster previously reported is an LSEC doublet; FOLR2 is NOT tumor-specific."
  },
  {
    "type": "cell_identity",
    "id": "kupffer_cell_monocyte_derived_timd4_neg",
    "action": "create",
    "title": "Monocyte-Derived Kupffer Cell (moKC; TIMD4−; recruited during NASH/steatosis; human cluster 9)",
    "cl_id": "CL:0000863",
    "parent": "kupffer_cell_cd163_vsig4",
    "notes": "TIMD4− Kupffer cells arising from monocyte→KC continuum during Western diet NASH (24–36 wk) in mouse; human cluster 9 TIMD4− cells are recent moKC recruits; the KC pool mixes embryonic- and monocyte-derived cells; ALK1 required for early KC development."
  },
  {
    "type": "cell_identity",
    "id": "lam_bile_duct_gpnmb_trem2_spp1",
    "action": "create",
    "title": "Bile-Duct Lipid-Associated Macrophage (LAM; GPNMB+ TREM2+ SPP1+ CD207−; Il1b-high at steady state but LPS-hyporesponsive)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Murine cluster 8; localized around bile ducts (portal vein); GO immune response; expresses more Il1b at steady state than KCs yet is hypo-responsive to LPS/TLR4 in vivo (probable tolerance); present in all human patients (not fibrosis-specific); human LAMs shift from portal to peri-central in steatotic regions; ac-LDL induces LAM genes in vitro ⇒ lipid-driven, no conserved LAM-specific LR pairs."
  },
  {
    "type": "cell_identity",
    "id": "capsule_central_vein_macrophage_cd207",
    "action": "create",
    "title": "CD207+ Cx3cr1+ Macrophage (capsule AND central-vein; rare at portal vein)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Murine cluster 7 combines capsule-restricted and central-vein macrophages; rare at capsule in healthy liver without dissection; capsule macrophages not detected in human biopsies (no capsule)."
  },
  {
    "type": "cell_identity",
    "id": "hepatic_transitioning_monocyte_ccr2_chil3",
    "action": "create",
    "title": "Hepatic Transitioning Monocyte (Ccr2+ Chil3+; portal- and central-vein; intermediate monocyte→macrophage/KC)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "Murine cluster 11; intermediate between classical monocyte and patrolling monocyte/macrophage; site of the moKC developmental path."
  },
  {
    "type": "cell_identity",
    "id": "capsule_mac1_igsf21_mokc_precursor",
    "action": "create",
    "title": "Mac1 — IGSF21+ Low-Number Human Population (transcriptome resembles moKCs; candidate monocyte-derived KC precursor, unconfirmed)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "Human; extremely low abundance; transcriptome resembles reported moKCs; candidate moKC precursor but functional confirmation lacking (Guilliams 2022 human limitation)."
  },
  {
    "type": "cell_identity",
    "id": "hepatic_cv_fibroblast_mfap4_svep1",
    "action": "create",
    "title": "Central-Vein Hepatic Fibroblast (Mfap4+ Svep1+ Clic5− Reln−)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "CD45− murine central-vein-associated fibroblast identified by Guilliams 2022 spatial proteogenomics; sits in the CV niche with CD207+ macrophages; complementary to Clic5+ Reln+ bile-duct fibroblasts."
  },
  {
    "type": "cell_identity",
    "id": "hepatic_bileduct_fibroblast_clic5_reln",
    "action": "create",
    "title": "Bile-Duct Hepatic Fibroblast (Clic5+ Reln+); plus Ccl2+ Cd44+ Vcam1+ peri-portal steatotic fibroblast in NASH",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Murine bile-duct-associated fibroblast; a Ccl2+ Cd44+ Vcam1+ subset is enriched periportally in steatotic NASH regions and is the candidate LAM-recruiting niche; HSC-fibroblast overlap in NASH suggests a possible trajectory; human DESMIN+ portal fibroblasts are visible by MICS but missed by snRNA-seq."
  },
  {
    "type": "cell_identity",
    "id": "hepatic_portal_fibroblast_desmin_human",
    "action": "create",
    "title": "Human Portal DESMIN+ Fibroblast (detected by MICS multiplex imaging; missed by snRNA-seq)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Human portal-zone DESMIN+ fibroblast subset revealed only by MACSima cyclic protein imaging (100-plex) in Guilliams 2022; shows snRNA-seq dropout of human stromal subsets; no surface markers obtained for human stellate cells (key limitation)."
  },
  {
    "type": "feature",
    "id": "alk1_bmp9_bmp10_kc_maintenance_axis",
    "action": "create",
    "title": "ALK1 (ACVRL1)–BMP9/BMP10 KC-Stromal Axis (stellate-cell GDF2/BMP10 → KC ALK1 → SMAD4; conserved in 7 species; essential for KC development and maintenance)",
    "cl_id": null,
    "parent": null,
    "notes": "Fcgr1-Cre×Acvrl1fl/fl and Clec4f-Cre×Acvrl1fl/fl give near-complete loss of VSIG4+ KCs; BM chimera + Clec4f-Dtr depletion shows ALK1-KO BM outcompeted in the KC pool by day 7 (not monocytes); ALK1-Fc trap blocks KC development, TGFβRII-Fc has only minor effect ⇒ driver is BMP9/10-ALK1-SMAD4, not TGF-β; conserved across mouse, human, macaque, pig, hamster, chicken, zebrafish."
  },
  {
    "type": "feature",
    "id": "kc2_lsec_doublet_artifact_b_cell2",
    "action": "create",
    "title": "KC2 / B cell2 LSEC Doublet Artifact (no unique DEGs; CD206/ESAM/CD26/CD31/CD38 = LSEC markers) — only ONE bona fide Kupffer cell population",
    "cl_id": null,
    "parent": null,
    "notes": "Re-analysis of published KC2/B cell2 clusters: co-expression of CD206/ESAM/CD26/CD31/CD38 (all LSEC markers) with no unique DEGs; conclusion is that these are LSEC doublets rather than a second Kupffer cell state. Related to heterotypic doublet artifacts but a specific literature-invalidating instance."
  },
  {
    "type": "feature",
    "id": "lam_lipid_driven_induction_acetylated_ldl",
    "action": "create",
    "title": "LAM Lipid-Driven Induction (acetylated LDL + CSF1 → LAM genes in BM monocytes; no conserved LAM-specific ligand-receptor pairs)",
    "cl_id": null,
    "parent": null,
    "notes": "Differential NicheNet found no conserved LAM-specific LR pairs; ac-LDL + CSF1 induces LAM genes in mouse BM monocytes in vitro ⇒ induction is lipid-driven, not niche-cell-contact-driven; LAMs present in all human patients (not fibrosis-specific), shift peri-centrally in steatosis."
  },
  {
    "type": "feature",
    "id": "human_kc_localization_ccr1_ccl23_ccl14_ccl16",
    "action": "create",
    "title": "Human KC Localization Chemokine Axis (LSEC CCL23/CCL14 + hepatocyte CCL16 → KC CCR1; human-specific receptor, mouse uses other chemokines)",
    "cl_id": null,
    "parent": null,
    "notes": "Predicted by Differential NicheNet; human KCs are mid-zonal while murine KCs are periportal-mid; CCR1 is human-specific in this context; ligands peri-centrally located."
  },
  {
    "type": "feature",
    "id": "hepatic_lsec_kc_notch_crosstalk_homeostatic",
    "action": "create",
    "title": "Conserved Homeostatic LSEC–KC DLL–NOTCH Crosstalk (not tumor- or fibrosis-specific; FOLR2 is not tumor-specific)",
    "cl_id": null,
    "parent": null,
    "notes": "LSEC–KC DLL–NOTCH communication is conserved and homeostatic; explicitly not enriched in HCC or fibrosis; contrasts with FOLR2 which was previously proposed as tumor-specific but is shown not to be."
  },
  {
    "type": "assay",
    "id": "mics_macsima_cyclic_protein_imaging",
    "action": "create",
    "title": "MICS — MACSima Imaging Cyclic Staining (60-plex murine / 100-plex human bulk-cyclic protein imaging)",
    "cl_id": null,
    "parent": null,
    "notes": "Used by Guilliams 2022 to visualize hepatic macrophage and stromal niches; revealed the human DESMIN+ portal fibroblast missed by snRNA-seq; complements MICS with Molecular Cartography (100-plex spatial mRNA) and RNAScope + surface-protein co-staining."
  }
]
```