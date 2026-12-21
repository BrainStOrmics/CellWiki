# Dossier — Stewart et al. 2019, *Science*: Spatiotemporal Immune Zonation of the Human Kidney

## Executive summary
Stewart et al. resolve the immune compartment of the healthy human kidney across **space (cortex → medulla → pelvis)**, **developmental time (7–16 post-conception weeks [PCW] → adult)**, and **cellular identity** using 10x 3' scRNA-seq of 14 adult (40,268 QC'd cells) and 6 fetal (27,203 QC'd cells) kidneys, corroborated by mass cytometry on flushed adult kidneys (n=3). The paper's central claim is that the kidney's **immune compartment is spatially zonated along a cortico-pelvic "pseudodepth" axis** that mirrors — and is wired to — the epithelial antimicrobial gradient, with the **renal pelvis acting as a neutrophil- and monocyte-recruiting antimicrobial sentinel barrier** against ascending uropathogens (UPEC).

Two organizing axes structure the data:
1. **Spatial axis (pseudodepth)**: lymphoid (B cells, T cells) are cortex-biased; myeloid mononuclear phagocytes (MNPs) deepen toward medulla/pelvis; pelvic epithelium (PE), connecting tubule (CNT) and collecting duct principal cells supply the chemotactic gradient (CX3CL1, CXCL1–3/5–6/8).
2. **Ontogenetic axis (fetal → adult)**: macrophages and DCs emerge first (7–8 PCW), monocytes/T/NK at 9 PCW, B cells at 12 PCW; fetal epithelium lacks the antimicrobial/innate-immune gene program entirely — **the renal antimicrobial barrier is post-natally acquired**.

---

## 1. Mature kidney immune compartment

### 1.1 Tissue-resident lymphoid cells
- **B cells**: resolved into **IgM+ unswitched** and class-switched **IgG+** and **IgA+** subsets. Almost exclusively **cortical** in pseudodepth — the single strongest lymphoid spatial bias in the dataset.
- **CD4+ T cells**: notably **no defined polarization program** (no clear Th1/Th2/Th17 transcriptional module) — an unusual finding for a barrier organ and a caution against importing gut/lung Th-subset taxonomies into kidney.
- **NK / NKT cluster**: an admixed NK/NKT compartment that includes **γδ TCR+ cells** and **MAIT-like** cells (KLRB1/SLC4A10-type programme).
- A shared **tissue-residency program** (Hobit/ZNF683- and Blimp1/PRDM1-associated resident-lymphocyte signature) is expressed across lymphoid populations, indicating bona fide tissue-resident rather than purely circulating lymphocytes.

### 1.2 Myeloid compartment (MNPa–d, neutrophils, mast cells, pDCs)
All mononuclear phagocytes are **ITGAX (CD11c)+ HLA-DRA (MHC-II)+**, with MHC-II highest in **MNPc**:

| Cluster | Surface phenotype | Identity | Programme | Function |
|---|---|---|---|---|
| **MNPa** | CD14+ HLA-DR+ CD36+ CX3CR1+ | classical monocyte-like | S100A8, S100A9, IL1B, LYZ; neutrophil-degranulation/antibacterial GO | **avid phagocytosis of FITC-UPEC** (p<0.05 vs MNPd) |
| **MNPb** | FCGR3A (CD16)+ CX3CR1+ | non-classical monocyte-like | defense-response genes | patrolling/phagocytic |
| **MNPc** | CD14− CD11c+ HLA-DR^hi | **cDC** — cDC1-like **CD141(THBD)+ XCR1+ CLEC9A+** and cDC2-like **CD1C+** | antigen processing/presentation, T-cell co-stimulation | antigen presentation |
| **MNPd** | CD14+ HLA-DR+ **CD206/CD163+** | M2-skewed macrophage | C1QC, MRC1, MAF, RUNX1^hi; **CX3CR1 low/absent** | **poor UPEC phagocytosis**; transcriptomically resembles **fetal MPhage1**; cortex-enriched, rare in medulla/pelvis |

The MNPd–fetal MPhage1 transcriptional similarity is an important observation: it suggests the M2-skewed CD163+ macrophage state is an **ontogenetically conserved resident program**, not merely an adult inflammatory polarization.
- Plus **neutrophils**, **mast cells**, and **pDCs** as discrete clusters.

---

## 2. Fetal kidney immune ontogeny (7–16 PCW, 6 kidneys, 27,203 cells)

**Temporal emergence sequence** (a clean developmental clock):
1. **7–8 PCW** — macrophages + some DCs present at the earliest stage (cap mesenchyme dominates the nephron).
2. **9 PCW** — monocytes, T cells, NK cells appear.
3. **12 PCW** — B cells appear.
4. Across fetal life: **CD4 > CD8** T cells.

**Myeloid composition**:
- **MPhage1** — M2-skewed, **F4/80^hi**, yolk-sac-macrophage-like; **dominates 7–10 PCW**.
- **MPhage2** — pro-inflammatory; **increases later** in gestation.
- **cDC2 > cDC1** (inverted from the adult cDC1/cDC2 balance emphasis).
- pDCs, mast cells, monocytes present; **proliferating subsets** of MPhage1, cDC2, monocytes, B and NK cells — i.e. local in-situ expansion, not only recruitment.

**Functional immaturity of fetal immune cells** (relative to adult):
- fetal B cells **unswitched**;
- fetal CD8 T: **low GZMH**, reduced TCR-signalling tone;
- reduced NK-mediated cytotoxicity;
- fetal monocytes **lower M1/pro-inflammatory scores**;
- fetal DCs **lower antigen-presentation / HLA-DRA**.

**Caveat flagged by the authors**: the fetal MNP1/MNP2 split could reflect **distinct ontogeny (yolk-sac vs fetal-liver)** *or* **tissue-stimulus reprogramming** — this is inferred from transcriptome similarity, **not fate-mapped**, and should be treated as an open question.

---

## 3. Nephron epithelium and developmental programs

- **Mature nephron**: proximal tubule (PT), loop of Henle (LOH), connecting tubule (CNT), intercalated cells (IC: A and B), principal cells (PC), podocytes, **pelvic epithelium (PE)**, transitional epithelium; plus glomerular endothelium (GE), ascending/descending vasa recta, peritubular capillaries.
- **Fetal nephrogenesis**: cap mesenchyme (CM, 7–8 PCW), renal vesicle, S-shaped body, ureteric bud; PT/LOH/CD/PE distinguished by 12 PCW.
- **Antimicrobial program is adult-acquired**: mature epithelium is enriched for innate-immune/antimicrobial GO terms, **strongest in the pelvic epithelium**: **TLR5, MYD88, SAA1, LCN2**. LCN2/SAA1 are elevated in medulla/pelvis and **induced by UPEC** in both human ex vivo kidney and murine pyelonephritis models. Fetal epithelium shows **little or no** immune-gene or antimicrobial-peptide expression.

---

## 4. Epithelial–immune crosstalk: the pelvic sentinel niche

Two chemokine axes position phagocytes and neutrophils exactly where ascending uropathogens enter:

**A. CX3CL1 → CX3CR1 axis (mononuclear phagocyte positioning)**
- **CX3CL1** is produced by **CNT** and **pelvic epithelium (PE)**; its receptor **CX3CR1** is on **MNPa, MNPb and cDCs** (but not MNPd).
- CX3CL1 protein is **highest in the pelvis** (confirmed in a CX3CL1 reporter mouse), positioning phagocytic macrophages at the ascending-UPEC entry site.

**B. CXCL8 / CXCL1–3 / CXCL5–6 → CXCR1/2 axis (neutrophil recruitment)**
- PE expresses **CXCL1, CXCL2, CXCL3, CXCL5, CXCL6, CXCL8**; some CXCL2/CXCL3 also from principal cells.
- Validated by IHC: **KRT17+ pelvic/medullary epithelial cells co-express CXCL8 and LCN2**.
- CXCL8 baseline is higher in medulla/pelvis and **increases with UPEC**; murine Cxcl1/Cxcl2 rise in medulla/pelvis after UPEC; **LysM-GFP/CD11b+ neutrophils accumulate in the PE**.
- Fetal distal nephron/PE **lacks** these neutrophil-recruiting chemokines — consistent with the post-natal acquisition of the barrier.

**Net model**: the renal pelvis is an **antimicrobial sentinel barrier** — a CXCL8/LCN2/SAA1-secreting epithelium that recruits CX3CR1+ phagocytes (via CX3CL1) and CXCR1/2+ neutrophils (via CXCL1–3/5–6/8) to the exact portal of ascending infection, with the cortical-to-pelvic "pseudodepth" gradient encoding the strength of that defence.

---

## 5. Methods, caveats, and reusable assets

- **Pseudodepth** is *inferred* from biopsy/sampling depth, not physically measured — a spatial proxy, not a coordinate.
- **Mass cytometry on flushed kidneys** was used explicitly to **minimise intravascular contamination**, providing orthogonal protein-level confirmation of the scRNA-seq clusters.
- Fetal MNP1/MNP2 ontogeny vs reprogramming remains **unresolved** (no fate mapping).
- The **absence of a clear CD4 Th-polarization program** is a negative result worth preserving as a kidney-specific constraint on cross-organ T-cell taxonomy transfer.
- Reusable assets: the **cortico-pelvic pseudodepth axis**, the **PE antimicrobial program (TLR5/MYD88/SAA1/LCN2)**, the **CX3CL1–CX3CR1 and CXCL8–CXCR1/2 positioning axes**, the **fetal immune emergence clock**, and the **MNPd ↔ fetal MPhage1 M2-macrophage conservation**.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "stewart2019_human_kidney_immune_zonation",
    "action": "create",
    "title": "Adult + Fetal Human Kidney Immune Zonation Atlas (Stewart 2019; 10x scRNA-seq 14 adult / 6 fetal kidneys + mass cytometry)",
    "cl_id": null,
    "parent": null,
    "notes": "Adult 40,268 QC'd cells from 14 kidneys; fetal 27,203 QC'd cells from 6 kidneys (7-16 PCW); pseudodepth spatial axis; mass cytometry on flushed kidneys (n=3) to exclude intravascular contamination."
  },
  {
    "type": "feature",
    "id": "kidney_cortico_pelvic_pseudodepth_immune_zonation",
    "action": "create",
    "title": "Cortico-Pelvic Pseudodepth Immune Zonation Axis (lymphoid cortical-biased; myeloid medulla/pelvis-enriched; inferred from sampling depth)",
    "cl_id": null,
    "parent": null,
    "notes": "B cells almost exclusively cortical; MNPs deepen toward medulla/pelvis; MNPd rare in medulla/pelvis vs cortex. Pseudodepth is inferred from biopsy sampling depth, not a measured physical coordinate."
  },
  {
    "type": "cell_identity",
    "id": "kidney_mononuclear_phagocyte_cd14_classical_monocyte_like",
    "action": "create",
    "title": "Kidney MNPa — CD14+ HLA-DR+ CD36+ CX3CR1+ Classical-Monocyte-Like Phagocyte (S100A8/A9, IL1B, LYZ; avid UPEC phagocytosis)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "S100A8, S100A9, IL1B, LYZ; neutrophil-degranulation/antibacterial GO terms; avid phagocytosis of FITC-UPEC vs MNPd (p<0.05); CX3CR1+ (CX3CL1-responsive)."
  },
  {
    "type": "cell_identity",
    "id": "kidney_mononuclear_phagocyte_fcgr3a_nonclassical_monocyte_like",
    "action": "create",
    "title": "Kidney MNPb — FCGR3A (CD16)+ CX3CR1+ Non-Classical-Monocyte-Like Phagocyte",
    "cl_id": "CL:0000850",
    "parent": "nonclassical_monocyte_cx3cr1_homing",
    "notes": "Defense-response gene programme; CX3CR1+; distinct from MNPa by CD16 and by lack of CD14."
  },
  {
    "type": "cell_identity",
    "id": "kidney_mononuclear_phagocyte_mnpd_cd163_m2_macrophage",
    "action": "create",
    "title": "Kidney MNPd — CD14+ HLA-DR+ CD206/CD163+ M2-Skewed Macrophage (C1QC, MRC1, MAF, RUNX1hi; CX3CR1-low; poor UPEC phagocytosis)",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Transcriptionally similar to fetal MPhage1 (yolk-sac-macrophage-like); cortex-enriched, rare in medulla/pelvis; low/absent CX3CR1; poor FITC-UPEC phagocytosis."
  },
  {
    "type": "cell_identity",
    "id": "kidney_cdc_thbd_xcr1_clec9a_cdc1_cd1c_cdc2",
    "action": "create",
    "title": "Kidney MNPc — CD14− CD11c+ HLA-DRhi Dendritic Cell (cDC1-like THBD/CD141+ XCR1+ CLEC9A+; cDC2-like CD1C+)",
    "cl_id": "CL:0000990",
    "parent": "dendritic_cell",
    "notes": "Highest MHC-II of all MNP clusters; GO antigen processing/presentation and T-cell co-stimulation; CX3CR1+ (CX3CL1-responsive)."
  },
  {
    "type": "cell_identity",
    "id": "kidney_pelvic_epithelium_antimicrobial_sentinel",
    "action": "create",
    "title": "Kidney Pelvic Epithelium (PE) — Antimicrobial Sentinel Epithelium (TLR5+ MYD88+ SAA1+ LCN2+ CXCL1/2/3/5/6/8+ CX3CL1+; KRT17+)",
    "cl_id": "CL:0000066",
    "parent": "kidney_collecting_duct_cell",
    "notes": "Strongest innate-immune/antimicrobial GO enrichment of all kidney epithelium; KRT17+ pelvic/medullary epithelial cells co-express CXCL8 and LCN2; LCN2/SAA1 elevated in medulla/pelvis and after UPEC challenge; fetal PE lacks these genes."
  },
  {
    "type": "feature",
    "id": "kidney_cx3cl1_cx3cr1_phagocyte_positioning_axis",
    "action": "create",
    "title": "Renal CX3CL1 (CNT + pelvic epithelium) → CX3CR1 (MNPa, MNPb, cDCs) Positioning Axis",
    "cl_id": null,
    "parent": null,
    "notes": "CX3CL1 protein highest in pelvis (CX3CL1 reporter mouse); positions phagocytic macrophages at the ascending-UPEC entry site; MNPd is CX3CR1-negative and therefore excluded."
  },
  {
    "type": "feature",
    "id": "kidney_cxcl8_cxcr1_2_pelvic_neutrophil_recruitment_axis",
    "action": "create",
    "title": "Pelvic Epithelium CXCL1-3/5-6/8 → CXCR1/2 Neutrophil Recruitment Axis (UPEC-inducible)",
    "cl_id": null,
    "parent": null,
    "notes": "Some CXCL2/CXCL3 also from principal cells; CXCL8 baseline higher in medulla/pelvis and rises with UPEC; murine Cxcl1/Cxcl2 rise after UPEC; LysM-GFP/CD11b+ neutrophils accumulate in PE; absent in fetal distal nephron/PE."
  },
  {
    "type": "feature",
    "id": "fetal_kidney_immune_emergence_clock",
    "action": "create",
    "title": "Fetal Kidney Immune Emergence Clock (macrophages/DCs 7-8 PCW → monocytes/T/NK 9 PCW → B cells 12 PCW; CD4>CD8)",
    "cl_id": null,
    "parent": null,
    "notes": "MPhage1 (F4/80hi, yolk-sac-like, M2-skewed) dominates 7-10 PCW; MPhage2 (pro-inflammatory) increases later; cDC2>cDC1; proliferating subsets of MPhage1, cDC2, monocytes, B and NK detected."
  },
  {
    "type": "feature",
    "id": "fetal_immune_functional_immaturity_kidney",
    "action": "create",
    "title": "Fetal Kidney Immune Functional Immaturity (unswitched B cells; low GZMH/reduced TCR signalling in CD8 T; low NK cytotoxicity; low monocyte M1 score; low DC HLA-DRA)",
    "cl_id": null,
    "parent": null,
    "notes": "Fetal epithelium also lacks antimicrobial/innate-immune genes — the renal antimicrobial barrier and AMP programme are post-natally acquired."
  },
  {
    "type": "feature",
    "id": "kidney_cd4_t_absent_polarization_program_caveat",
    "action": "create",
    "title": "Caveat — No Defined CD4+ T-Cell Polarization Programme in Kidney (Th1/Th2/Th17 taxonomy does not transfer from gut/lung)",
    "cl_id": null,
    "parent": null,
    "notes": "Negative result: adult kidney CD4 T cells show no clear cytokine/transcription-factor polarization module; constrains cross-organ T-cell subset transfer."
  },
  {
    "type": "feature",
    "id": "kidney_tissue_resident_lymphoid_hobit_blimp1_program",
    "action": "create",
    "title": "Kidney Tissue-Resident Lymphocyte Signature (Hobit/ZNF683 + Blimp1/PRDM1-associated; shared across T, NK/NKT, B)",
    "cl_id": null,
    "parent": null,
    "notes": "Indicates genuine tissue residency rather than blood contamination; mass cytometry on flushed kidneys used to exclude intravascular cells."
  },
  {
    "type": "cell_identity",
    "id": "kidney_nk_nkt_gd_t_mait_like_compartment",
    "action": "create",
    "title": "Kidney NK/NKT Cluster with γδ TCR+ and MAIT-Like Cells (unconventional T/NK admixed compartment)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "Includes γδ TCR+ cells and MAIT-like markers (KLRB1/SLC4A10-type); express tissue-residency program."
  },
  {
    "type": "assay",
    "id": "pseudodepth_spatial_inference_kidney_biopsy",
    "action": "create",
    "title": "Pseudodepth Spatial Inference from Kidney Biopsy Sampling Depth (cortex → medulla → pelvis proxy) + Flushed-Kidney Mass Cytometry Validation",
    "cl_id": null,
    "parent": null,
    "notes": "Pseudodepth is inferred, not physically measured; mass cytometry on flushed adult kidneys (n=3) minimises intravascular contamination and confirms scRNA-seq clusters at protein level."
  }
]
```