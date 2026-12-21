# Ramachandran et al. 2019 — Resolving the Fibrotic Niche of Human Liver Cirrhosis at Single-Cell Level

## Dossier: Cell States, Niches, and Assays of the Human Cirrhotic Liver

### 1. Study Scope and Platform

Ramachandran et al. (*Nature* 2019, DOI 10.1038/s41586-019-1631-3) generated a single-cell RNA-seq atlas of the human liver to resolve the cellular composition of the fibrotic niche in cirrhosis. Using **10x Genomics Chromium 3′ v2** (`scrna_10x_3p`), the authors sequenced **>100,000 human single cells**, then retained a **liver-resident atlas of 66,135 cells from 10 livers** (n=5 healthy, n=5 cirrhotic) spanning **21 clusters and 10 lineages**. Cirrhosis aetiologies were heterogeneous (viral, alcohol, etc.).

**Design details:**
- **FACS sorting** of both **CD45+ leucocyte** and **CD45− non-parenchymal cell (NPC)** fractions, with **PBMC (CD45+CD66b−) sequenced in parallel** as a circulating-cell reference.
- **Tissue-residency discrimination:** CXCR4 expression was higher in liver-resident cells than PBMC; contaminating blood clusters (**clusters 1 and 13**) were explicitly excluded.
- **Dissociation-artefact control:** the pipeline was designed to minimise stress artefacts (<3 h from patient to droplet encapsulation); **wedge biopsy** of non-ischaemic liver was taken before vascular inflow interruption. This maps to the curated feature `dissociation_stress_signature`.
- **Mouse comparator:** chronic **CCl4** fibrosis model, cells isolated 24 h after the final injection (active fibrogenesis).
- **Open-access gene browser:** livercellatlas.mvm.ed.ac.uk.

The three scar-associated cell populations — **SAMΦ (scar-associated macrophages)**, **SAEndo (scar-associated endothelial cells)**, and **SAMes (scar-associated mesenchymal cells)** — form the core multicellular fibrotic niche, corroborated by **spatial co-localisation** (smFISH/RNAscope + multiplex IF) within collagen-positive septae.

---

### 2. Mononuclear Phagocyte (MP) Compartment — 10 Clusters

The MP compartment resolves into **SAMΦ, Kupffer cells (KC), tissue monocytes (TMo), conventional DC (cDC1/cDC2), and cycling MP**. Four are relevant to the liver-resident homeostatic state and the cirrhosis-expanded scar niche.

#### 2.1 SAMΦ (Scar-Associated Macrophage) — Expanded in Cirrhosis
Clusters **MP(4)/MP(5) → SAMΦ(1)/SAMΦ(2)**, expanded per-liver in cirrhosis (Fig. 2c).

| Property | Evidence |
|---|---|
| **Core positive markers** | **TREM2, CD9**, MNDA (protein), SPP1, IL1B, LGALS3, CCR2, TNFSF12 (metagene signatures A & B) |
| **Hybrid phenotype** | CD163 expressed; TMo + KC features combined |
| **Negative / downregulated** | TIMD4 (no RNA-velocity toward SAMΦ); MNDA RNA downregulated |
| **Topography** | Restricted to **collagen-positive scar regions / fibrotic septae**, vs parenchymal nodules (smFISH TREM2 + MNDA IF + collagen) |
| **Ontogeny** | **Monocyte-derived, terminally differentiated**; trajectory PBMC → SAMΦ or cDC. **No KC→SAMΦ and no SAMΦ→KC.** Higher transition probability from TMo than KC into SAMΦ. |
| **Pro-fibrogenic activity** | Sorted SAMΦ conditioned media ↑ fibrillar collagen expression by primary human HSC; ↑ protein secretion of mediators (Module 1 up: SPP1, LGALS3, CCL2, CXCL8, PDGFB, VEGFA — fibrosis + angiogenesis ontologies) |
| **Cycling SAMΦ** | Cycling MP subclustering gives cDC1, cDC2, KC, SAMΦ; the cycling SAMΦ subpopulation expands in cirrhosis |
| **Putative TFs / regulons** | **HES1, EGR2** |
| **Validation** | Flow cytometry confirms TREM2+CD9+ macrophage expansion in human fibrotic liver |
| **Cross-species** | Mouse mMP(2) high for Cd9, Trem2, Spp1, Lgals3; expands in fibrosis; mSAMΦ co-culture ↑ fibrillar collagen in quiescent murine HSC; CCA clusters hSAMΦ with mMΦ(2) |

Note that the annotation is somewhat distinct but complementarily detailed relative to existing KB entry `kupffer_cell_cd163_vsig4` (KC only) and `macro_c1qc_phagocytic` (tumour, not scar). **SAMΦ is a novel, cirrhosis/scar-restricted entity.**

#### 2.2 Kupffer Cells (KC(1), KC(2)) — Resident, Homeostatic
Clusters **MP(6)/MP(7) → KC(1)/KC(2)**:
- **KC(1)**: CD163+ MARCO+ TIMD4+.
- **KC(2)**: MARCO+ **TIMD4−** — **selectively lost in fibrosis.**
- **TIMD4+ cell numbers are equal in healthy vs cirrhotic liver** (homeostatic loss is confined to the MARCO+TIMD4− compartment).
- KC signature = metagene C; distribution topographically distinct from SAMΦ.

This refines the existing KB `kupffer_cell_cd163_vsig4` (CD163+VSIG4+) with explicit TIMD4/MARCO stratification and a **selective-fibrotic-loss** axis.

#### 2.3 Tissue Monocytes (TMo) and cDC
Metagene signatures D/E (TMo), signature F (cDC1); cDC2 present. SAMΦ trajectory has higher transition from TMo than from KC.

#### 2.4 NAFLD/NASH Deconvolution
Whole-liver microarray deconvolution showed **SAMΦ expands in NASH**, rising with NAS and fibrosis score in two independent NAFLD cohorts, with no association with other demographic variables — supporting SAMΦ as a general fibrosis-associated unit across chronic liver disease.

---

### 3. Endothelial Compartment — 7 Subpopulations

Classical EC markers (PECAM1, CDH5 etc.) are not discriminative; the authors split ECs on **CD34, CLEC4M, PLVAP, VWA1, ACKR1, JAG1**.

#### 3.1 LSEC (Endo(1)) — Homoeostatic Sinusoidal Endothelium, Lost in Cirrhosis
- **CD34−, CLEC4M+** → **liver sinusoidal endothelial cells**.
- **Reduced in fibrotic liver.**
- This complements the KB's `lssec_clec4g_lyve1` (CLEC4G+/LYVE1+) and refines it by adding **CD34 negativity** as discriminative; overlapping but distinct marker sets.

#### 3.2 SAEndo(1) (Endo(6)) — Pro-Fibrogenic Scar Endothelium
- **CD34+ PLVAP+ VWA1+** — **expanded in cirrhosis, scar-restricted**.
- Pro-fibrogenic metagene (signature A): **PDGFD, PDGFB, LOX, LOXL2** (ECM organisation ontology).

#### 3.3 SAEndo(2) (Endo(7)) — Immunomodulatory Scar Endothelium
- **CD34+ PLVAP+ ACKR1+** — expanded in cirrhosis, scar-restricted.
- Immunomodulatory metagene (signature B); **ACKR1** is the most discriminatory marker and regulates leucocyte recruitment.
- Cirrhotic ECs show **↑ PLVAP, CD34, ACKR1** and enhanced **leucocyte transmigration** in flow-based adhesion; **attenuated by ACKR1 knockdown**.

#### 3.4 JAG1 in cirrhotic ECs
Cirrhotic primary ECs show **↑ JAG1** — linking to the Notch-JAG1 feedback loop into SAMes (Section 5).

Existence of KB entries `endothelial_ackr1_hev_like` and `endothelial_esm1_tumor_angiogenic` — but neither captures the cirrhosis-specific **PLVAP+VWA1+ / PLVAP+ACKR1+ scar-associated EC** states. **SAEndo(1)/SAEndo(2) are new scoped entities.**

---

### 4. Mesenchymal Compartment — 4 Populations

#### 4.1 Mes(1) — Vascular Smooth Muscle Cells
**MYH11+**; parallels KB `smooth_muscle_cell` / `vs_vascular_smooth_muscle`.

#### 4.2 Mes(2) — Hepatic Stellate Cells (Homeostatic)
**RGS5+**; **RGS5+ cells are absent from the fibrotic niche** — homeostatic HSC displacement during fibrogenesis. This complements KB `hepatic_stellate_cell` (COL1A1/ACTA2/DES) with an explicit **RGS5+ homeostatic** and **scar-exclusion** annotation.

#### 4.3 Mes(3) — SAMes (Scar-Associated Mesenchymal Cell) — Expanded in Cirrhosis
**PDGFRA+** with high fibrillar collagens **COL1A1, COL1A2, COL3A1** and pro-fibrogenic genes; **expanded in cirrhosis**; maps to fibrotic niche. Across all clusters, **collagen I/III expression is restricted to the mesenchymal lineage**.

- **SAMesB = OSR1+** subcluster: also portal-fibroblast markers; **periportal in healthy liver, scar-associated in disease**.
- SAMesA-like subcluster also present.
- **Trajectory (pseudotime + RNA velocity): human HSC → SAMes**, with **↑ COL1A1, COL1A2, COL3A1, TIMP1** and **↓ RGS5, IGFBP5, ADAMTS1, GEM**.

#### 4.4 Mes(4) — Mesothelial Cells
Mesothelial-marker positive; not further resolved in the study. (Compare KB `vlmc_meningeal_fibroblast` / `fibroblast_col15a1_progenitor`.)

---

### 5. The Multi-Lineage Scar Interactome (CellPhoneDB)

Topographical co-localisation of SAMΦ, SAEndo, and SAMes is confirmed in the fibrotic niche; ligand–receptor inference identifies **three druggable intra-scar axes**:

| Axis | Ligand (source) | Receptor (target) | Functional validation |
|---|---|---|---|
| **SAMΦ → SAMes** | EGFR ligands | EGFR (inferred) | — |
| | **TNFSF12** | **TNFRSF12A** | Both induce primary HSC proliferation; blocked by TNFRSF12A blockade |
| | **PDGFB** | **PDGFRA** | Induces HSC proliferation; blocked by PDGFRA blockade |
| **SAEndo → SAMes** | Non-canonical Notch ligands **JAG1, JAG2, DLL4** | **NOTCH3** (PDGFRα+ SAMes) | NOTCH3 localised in the fibrotic niche; cirrhotic EC + HSC co-culture ↑ fibrillar collagen; **blocked by DBZ (Notch inhibitor)**; **NOTCH3 knockdown ↓ fibrillar collagen in HSC** |

**Druggable candidates highlighted:** **TNFRSF12A, PDGFRA, NOTCH** — a mechanistic characterisation of the hepatic fibrotic niche with explicit therapeutic relevance.

---

### 6. Reagent / Method Notes (for assay documentation)

- **scRNA-seq dissociation (liver):** pronase 5 mg/ml, collagenase B, DNase.
- **Macrophage/EC isolation & mouse work:** collagenase D + collagenase V + dispase + DNase.
- **Fixation for histology:** 4% NBF 24 h → FFPE for multiplex IF; **tyramide (Cy3/Cy5/Fluorescein)**.
- **In situ RNA validation:** **smFISH (RNAscope Hs-TREM2, ACD 420498)** — see KB assay `smfish` and `hcr_in_situ_hybridization` for related ISH families.
- **IHC:** AMEC staining for CLEC4M IHC.
- **Imaging:** AxioScan.Z1 at 20× (40× smFISH).
- **Flow-based adhesion assay:** functional validation of ACKR1-mediated leucocyte transmigration.

---

### 7. Novel Entity Framing Relative to KB

The following entities are absent from the existing catalog and are proposed:

1. **SAMΦ (scar-associated macrophage)** — TREM2+CD9+CD163+, TIMD4−, SPP1+IL1B+LGALS3+CCR2+TNFSF12+; monocyte-derived; expanded in human cirrhosis; novel parent assignment under `macrophage`.
2. **SAEndo(1) (pro-fibrogenic scar EC)** — CD34+PLVAP+VWA1+, PDGFD/PDGFB/LOX/LOXL2 meta; not present in the EC entries (which cover HEV-like, tumour-angiogenic, and organotypic states only).
3. **SAEndo(2) (immunomodulatory scar EC)** — CD34+PLVAP+ACKR1+; leucocyte-recruiting.
4. **SAMes (scar-associated mesenchymal cell)** — PDGFRA+ with COL1A1/A2/A3, TIMP1, OSR1 (SAMesB); trajectory from HSC; independent from existing myofibroblast CAF entries.
5. **Fibrotic-niche TNFSF12-TNFRSF12A / PDGFB-PDGFRA signalling axis** (feature).
6. **Fibrotic-niche JAG1/NOTCH3 axis and DBZ inhibition** (feature).
7. **Selective loss of TIMD4− MARCO+ KC(2) in fibrosis** (feature).
8. **RGS5+ homeostatic HSC displacement from fibrotic niche** (feature).

---

### 8. Context

The dataset also serves as a **cross-disease comparator** to existing liver entries (`aizarani2019_human_liver_atlas`, `liver_cancer_time_timelaser_xue2022`) — non-diseased vs cirrhotic vs tumour. It should be captured as its own **context page** for the cirrhosis atlas.

---

```json entity-manifest
[
  {
    "type": "cell_identity",
    "id": "samphi_scar_associated_macrophage_trem2_cd9",
    "action": "create",
    "title": "Scar-Associated Macrophage (SAMΦ) — TREM2+ CD9+ CD163+ TIMD4− SPP1+ IL1B+ (Cirrhosis-Expanded)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Ramachandran 2019 clusters MP(4)/MP(5) → SAMΦ(1)/SAMΦ(2). Core pos TREM2, CD9, SPP1, IL1B, LGALS3, CCR2, TNFSF12; CD163+; TIMD4−, MNDA RNA-down. Monocyte-derived, terminally differentiated; no KC↔SAMΦ trajectory. Expanded in cirrhosis, scar-restricted (smFISH TREM2 + collagen). Pro-fibrogenic: conditioned media ↑ HSC fibrillar collagen; up SPP1/LGALS3/CCL2/CXCL8/PDGFB/VEGFA. TFs HES1, EGR2. Cycling SAMΦ subpopulation expands. Cross-species match to mouse mMP(2). NAFLD deconvolution shows expansion in NASH with fibrosis score. Distinct from tumour TAM entries (macro_spp1_trem2_suppressive_tnbc, spp1_macrophage)."
  },
  {
    "type": "cell_identity",
    "id": "kupffer_cell_timd4_marco_fibrosis_loss",
    "action": "create",
    "title": "Kupffer Cell Fibrotic-Loss Substate — TIMD4− MARCO+ KC(2) Selectively Depleted in Cirrhosis (KC(1) TIMD4+ Retained)",
    "cl_id": "CL:0000863",
    "parent": "kupffer_cell_cd163_vsig4",
    "notes": "Ramachandran 2019 clusters MP(6)/MP(7) → KC(1) TIMD4+MARCO+CD163+ vs KC(2) TIMD4− MARCO+CD163+. TIMD4+ KC numbers EQUAL healthy vs cirrhotic; selective loss of MARCO+ KC(2) in fibrosis. KC signature = metagene C; topographically distinct from SAMΦ. Refines kupffer_cell_cd163_vsig4 by adding the TIMD4/MARCO stratification."
  },
  {
    "type": "cell_identity",
    "id": "saendo1_profibrogenic_plvap_vwa1_scar",
    "action": "create",
    "title": "Scar-Associated Endothelial Cell, Pro-Fibrogenic Type — CD34+ PLVAP+ VWA1+ (SAEndo(1); Endo(6), Cirrhosis-Expanded)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Ramachandran 2019 Endo(6) = SAEndo(1). CD34+ PLVAP+ VWA1+; expanded in cirrhosis, scar-restricted. Pro-fibrogenic metagene (signature A) incl. PDGFD, PDGFB, LOX, LOXL2 (ECM organisation ontology). Present in fibrotic niche alongside SAMΦ and SAMes. Not equivalent to tumour-angiogenic ESM1+ EC (endothelial_esm1_tumor_angiogenic) or HEV-like ACKR1+ EC (endothelial_ackr1_hev_like)."
  },
  {
    "type": "cell_identity",
    "id": "saendo2_immunomodulatory_ackr1_scar",
    "action": "create",
    "title": "Scar-Associated Endothelial Cell, Immunomodulatory Type — CD34+ PLVAP+ ACKR1+ (SAEndo(2); Endo(7), Cirrhosis-Expanded)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Ramachandran 2019 Endo(7) = SAEndo(2). CD34+ PLVAP+ ACKR1+; expanded in cirrhosis, scar-restricted. Immunomodulatory metagene (signature B); ACKR1 is the most discriminatory marker and regulates leucocyte recruitment. Cirrhotic ECs ↑ PLVAP/CD34/ACKR1 and ↑ leucocyte transmigration in flow adhesion; attenuated by ACKR1 knockdown. Cirrhotic ECs also ↑ JAG1 (Notch-axis substrate for SAMes)."
  },
  {
    "type": "cell_identity",
    "id": "sames_scar_associated_mesenchymal_pdgfra",
    "action": "create",
    "title": "Scar-Associated Mesenchymal Cell (SAMes) — PDGFRA+ COL1A1/COL1A2/COL3A1 TIMP1+ (Cirrhosis-Expanded; HSC-Derived)",
    "cl_id": "CL:0000057",
    "parent": "fibroblast",
    "notes": "Ramachandran 2019 Mes(3). PDGFRA+; high COL1A1/COL1A2/COL3A1; expanded in cirrhosis; maps to fibrotic niche. SAMesB = OSR1+ subcluster (portal-fibroblast markers; periportal in healthy, scar-associated in disease). Human HSC → SAMes trajectory (pseudotime + RNA velocity): ↑ COL1A1/A2/A3, TIMP1; ↓ RGS5, IGFBP5, ADAMTS1, GEM. Collagen I/III restricted to mesenchymal lineage across all clusters. Target of SAEndo JAG1/JAG2/DLL4→NOTCH3 and SAMΦ TNFSF12/PDGFB signalling."
  },
  {
    "type": "cell_identity",
    "id": "hsc_rgs5_homeostatic_scar_excluded",
    "action": "create",
    "title": "Homeostatic Hepatic Stellate Cell — RGS5+ (Mes(2)); Absent from the Fibrotic Niche",
    "cl_id": "CL:0000632",
    "parent": "hepatic_stellate_cell",
    "notes": "Ramachandran 2019 Mes(2): RGS5+ HSC; explicitly absent from the fibrotic niche. RGS5, IGFBP5, ADAMTS1, GEM downregulated along HSC→SAMes trajectory. Complements hepatic_stellate_cell (COL1A1/ACTA2/DES) by defining the homeostatic mesenchyme that is displaced in cirrhosis."
  },
  {
    "type": "feature",
    "id": "fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis",
    "action": "create",
    "title": "SAMΦ → SAMes Pro-Fibrogenic Axis (TNFSF12→TNFRSF12A and PDGFB→PDGFRA, plus EGFR ligands)",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019 CellPhoneDB within fibrotic niche. SAMΦ supplies TNFSF12 and PDGFB and EGFR ligands to PDGFRA+ SAMes. Both TNFSF12 and PDGF-BB induce primary human HSC proliferation; blocked by TNFRSF12A and PDGFRA blockade. SAMΦ conditioned media ↑ human HSC proliferation ex vivo. Druggable intra-scar pathway."
  },
  {
    "type": "feature",
    "id": "fibrotic_neck_saendo_jag_notch3_axis_dbz",
    "action": "create",
    "title": "SAEndo → SAMes JAG1/JAG2/DLL4 → NOTCH3 Axis (DBZ- and NOTCH3-knockdown-Sensitive)",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019 CellPhoneDB. SAEndo (cirrhotic ECs, JAG1-high) supply non-canonical Notch ligands JAG1/JAG2/DLL4 to NOTCH3 on PDGFRα+ SAMes. NOTCH3 localised in fibrotic niche. Cirrhotic EC + primary HSC co-culture ↑ fibrillar collagen; inhibited by Notch inhibitor dibenzazepine (DBZ); NOTCH3 knockdown in HSC ↓ fibrillar collagen."
  },
  {
    "type": "feature",
    "id": "fibrotic_niche_three_cell_scar_core",
    "action": "create",
    "title": "The Hepatic Fibrotic Niche — Co-Localised SAMΦ + SAEndo + SAMes Ternary Scar Core",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019. Topographical co-localisation of SAMΦ (TREM2+CD9+), SAEndo (CD34+PLVAP+VWA1+/ACKR1+) and SAMes (PDGFRA+) within collagen-positive septae, validated by smFISH/RNAscope Hs-TREM2, multiplex IF (tyramide Cy3/Cy5/Fluorescein) and AMEC-CLEC4M IHC. Reciprocal ligand-receptor wiring (TNFSF12-TNFRSF12A, PDGFB-PDGFRA, JAG1-NOTCH3). Druggable targets: TNFRSF12A, PDGFRA, NOTCH."
  },
  {
    "type": "feature",
    "id": "kupffer_timd4_marco_selective_fibrotic_loss",
    "action": "create",
    "title": "Selective Loss of TIMD4− MARCO+ Kupffer Cells (KC(2)) in Human Cirrhosis",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019. TIMD4+ KC numbers equal healthy vs cirrhotic liver, but MARCO+ TIMD4− KC(2) are selectively depleted in fibrosis. Separates homeostatic KC(1) retention from KC(2) fibrosis-associated attrition; complements kupffer_cell_cd163_vsig4 and NAFLD SAMΦ expansion (rising with NAS/fibrosis score across two independent cohorts)."
  },
  {
    "type": "feature",
    "id": "samphi_profibrogenic_metagene_module1",
    "action": "create",
    "title": "SAMΦ Module 1 (PBMC → SAMΦ Activation Program) — SPP1 / LGALS3 / CCL2 / CXCL8 / PDGFB / VEGFA",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019 monocyte→SAMΦ transition up-program: SPP1, LGALS3, CCL2, CXCL8, PDGFB, VEGFA (fibrosis + angiogenesis ontologies); coordinated with TFs HES1 and EGR2. Encodes the pro-fibrogenic, pro-angiogenic secretion programme of scar-associated macrophages."
  },
  {
    "type": "context",
    "id": "human_cirrhotic_liver_cd45_npc_ramachandran2019",
    "action": "create",
    "title": "Human Cirrhotic vs Healthy Liver CD45+ / CD45− NPC Atlas (Ramachandran 2019; 66,135 cells, 10 livers, 10x 3' v2)",
    "cl_id": null,
    "parent": null,
    "notes": "FACS-sorted CD45+ and CD45− NPC fractions from 5 healthy and 5 cirrhotic human livers; parallel PBMC (CD45+CD66b−) reference. CXCR4-high tissue-residency filter excludes contaminating blood clusters 1 and 13. Dissociation <3 h; wedge biopsy of non-ischaemic liver. Mouse CCl4 comparator (24 h after last injection). Open browser livercellatlas.mvm.ed.ac.uk. Cross-disease complement to aizarani2019_human_liver_atlas and liver_cancer_time_timelaser_xue2022."
  },
  {
    "type": "assay",
    "id": "scrna_10x_3p_liver_cd45_sort_ramachandran2019",
    "action": "create",
    "title": "Liver CD45+/CD45− FACS-Sorted 10x 3' scRNA-seq Workflow (Pronase/Collagenase B dissociation; <3 h pre-encapsulation)",
    "cl_id": null,
    "parent": null,
    "notes": "Dissociation: pronase 5 mg/ml, collagenase B, DNase; wedge biopsy of non-ischaemic liver pre-vascular-inflow. Parallel PBMC (CD45+CD66b−) reference for residency filter (CXCR4). Mouse-work dissociation: collagenase D + collagenase V + dispase + DNase; CCl4 model 24 h after final injection. Fixation/imaging: 4% NBF 24 h → FFPE; tyramide-Cy3/Cy5/Fluorescein multiplex IF; RNAscope smFISH (Hs-TREM2, ACD 420498); AMEC CLEC4M IHC; AxioScan.Z1 20×/40×. Flow-based adhesion assay for ACKR1-mediated leucocyte transmigration."
  },
  {
    "type": "assay",
    "id": "sc_aggregation_cross_species_human_mouse_liver",
    "action": "create",
    "title": "Cross-Species Human–Mouse scRNA Cluster Aggregation (CCA) Validating Conserved Scar Macrophage States",
    "cl_id": null,
    "parent": null,
    "notes": "Ramachandran 2019: canonical correlation analysis (CCA) between human cirrhotic liver MP clusters and murine CCl4-fibrosis MP clusters. hSAMΦ clusters with mouse mSAMΦ (mMP(2)), a Cd9+Trem2+Spp1+Lgals3+ injury-specific population expanded in murine fibrosis; mSAMΦ co-culture ↑ fibrillar collagen in quiescent murine HSC. Supports translational conservation of the scar macrophage state."
  }
]
```