# Tikhonova et al. 2019 — The Bone Marrow Microenvironment at Single-Cell Resolution

## Dossier Summary

Tikhonova et al. (Nature 2019) profiled the mouse bone marrow (BM) vascular and perivascular stromal niche at single-cell resolution using lineage-specific Cre drivers crossed to Rosa26-LSL-tdTomato (VEcad-Cre for vasculature, Lepr-Cre for perivascular/MSPCs, Col2.3-Cre for osteoblasts). After FACS-enrichment of CD45⁻/Ter119⁻/tdTomato⁺ cells and 10x Genomics scRNA-seq, 17,374 cells (9,622 steady state; 7,752 post-5-FU) were analyzed with Seurat CCA batch correction and MAST differential expression. The study defines **11 steady-state niche clusters**, resolves an adipogenic↔osteogenic **LepR⁺ MSC pseudotime continuum**, demonstrates a coordinated **5-FU stress response** (Ang/Il7/Bmp4/Wnt5a up; Dll4/Dll1/Sele/Wnt4 down), and functionally establishes **endothelial Dll4** (not Dll1) as the key vascular Notch ligand controlling HSC myeloid bias.

**Key findings:**
- **11 steady-state niche clusters** spanning vascular endothelial (V1 arterial Sca1^hi; V2 sinusoidal Stab2^hi), LepR⁺ perivascular MSPCs (P1 MGP^hi, P2 LPL^hi adipogenic; P3 WIF1^hi, P4 SPP1^hi osteo-primed), and osteolineage (O1 Col16a1^hi, O2 Fbn1^hi Igf1^hi, O3 Bglap^hi Car3^hi), plus a cycling MKI67⁺ cluster.
- **LepR⁺ MSC pseudotime** organises adipogenic (P1/P2) ↔ osteogenic (P3/P4) poles; 5-FU elicits a novel adipo-primed P5 state and expands P2 at the expense of the osteolineage.
- **Arteriolar and sinusoidal endothelium** are major sources of Cxcl12, Kitl, Dll4, Dll1, Ang, Sele; **perivascular cells** provide Cxcl12, Kitl, Il7, Il15, Il34, Csf1, Bmp4, Ccl19, Ccl2.
- **VEc-Dll4^i3COIN deletion** reduces CLPs, B and T cells, and thymic ETPs while expanding GMP and Gr1⁺CD11b⁺ myeloid cells, inducing a premature myeloid program across HSPCs; Dll1 deletion has no hematopoietic effect.

---

## Biological Interpretation

### Vascular Endothelial Compartments
Two transcriptionally distinct endothelium subsets anchor the niche:
- **V1 arterial EC** (Ly6a/Sca1^high, Icam2, Podxl, Cxcl12, Kitl) — Sca1⁺CD34⁺Ly6C⁺ by flow; the arteriolar niche.
- **V2 sinusoidal EC** (Stab2^high, Flt4, Icam1) — the sinusoidal niche, consistent with EMCN⁺ sinusoidal endothelium previously described.

Both contribute Ang, Dll1/Dll4 and Sele; arterial EC are especially Cxcl12/Kitl-rich.

### LepR⁺ Perivascular MSPC Pseudotime
The LepR⁺ MSC compartment is a **pseudotime continuum** between:
- **Adipogenic pole (P1 MGP^hi, P2 LPL^hi)** — Vcam1^hi, CD63^low, CFU-F-enriched, Esm1⁺, correlating with human CD45⁻CD271⁺ MSCs.
- **Osteogenic pole (P3 WIF1^hi, P4 SPP1^hi IBSP^hi)** — CD200/CD63, trabecular-localised.

This maps cleanly onto existing CAR-cell taxonomy (adipo-CAR vs osteo-CAR; Ng2⁺ MSC apex) and mirrors the Cxcl12-abundant reticular cell duality.

### Osteolineage States
Col2.3⁺ osteoblasts resolve into three states: O1 (Col16a1^hi Tnn^hi; Ostn, Angptl2, Edil3, Wnt5a; Mmp14⁺), O2 (Fbn1^hi Igf1^hi; primary Igf1 source, Cd9⁺), and O3 (Bglap^hi Car3^hi; mature, highest Col1a1). O2 co-expresses chondrocyte genes (Col10a1), consistent with osteogenic transdifferentiation capacity.

### Acute 5-FU Stress Response
Chemoablation causes loss of BM cellularity, LSK and vascular/perivascular cells, with coordinated niche reprogramming: **Ang** ↑ (vascular), **Il7/Bmp4** ↑ (perivascular), **Wnt5a** ↑ (osteo); **Dll4/Dll1/Sele** ↓ (vascular), **Wnt4** ↓ (perivascular). Cycling fraction rises from ~0.7% to 5.4%; a novel adipo-primed **P5** state appears.

### Dll4-Dependent Notch Control of Hematopoiesis
Using VEc-Dll4^i3COIN (Cdh5-CreERT2) and VEc-Dll1^fl/fl models, the authors show **endothelial Dll4** — not Dll1 — is required for lymphoid progenitor (CLP) maintenance and B/T cell output; its loss biases HSPCs toward myeloid fate (↑GMP gate, ↑Gr1⁺CD11b⁺, ↓B220⁺/CD3⁺, ↓thymic ETP), repositioning HSC identity toward a premature myeloid program.

---
```json entity-manifest
[
  {
    "type": "context",
    "id": "tikhonova2019_bone_marrow_microenvironment_scrna",
    "action": "create",
    "title": "Mouse Bone Marrow Vascular/Perivascular Niche Atlas — Cre-tdTomato Lineage-Sorted scRNA-seq (Tikhonova 2019; VEcad-Cre/Lepr-Cre/Col2.3-Cre; 17,374 cells, steady-state vs 5-FU)",
    "cl_id": null,
    "parent": null,
    "notes": "Context for the Tikhonova 2019 Nature BM niche dataset. VEcad-Cre (vasculature), Lepr-Cre (perivascular/MSPCs), Col2.3-Cre (osteoblasts) crossed to Rosa26-LSL-tdTomato; CD45-/Ter119-/tdT+ sort; 10x scRNA-seq; Seurat CCA batch correction; MAST DE; 9,622 steady state + 7,752 5-FU cells."
  },
  {
    "type": "cell_identity",
    "id": "bm_endothelial_arteriolar_sca1_ly6a",
    "action": "update",
    "title": "Bone Marrow Arterial Endothelial Cell (Sca-1/Ly6a+ Cdh5+ Pecam1+ Pdpn− CD31+; Alpl+ Cxcl12-low)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Tikhonova 2019 V1 arterial EC cluster: Ly6a/Sca1-high, Icam2/CD102, Podxl; also Cxcl12, Kitl enriched; flow Sca1+ CD34+ Ly6C+. Major source of Ang, Dll4, Dll1, Sele. Existing page covers Sca1+/Cxcl12-low arteriolar endothelium — reuse exact id and add V1 markers/Podxl/Icam2 and Dll4/Ang secretion."
  },
  {
    "type": "cell_identity",
    "id": "bm_endothelial_sinusoidal_emcn",
    "action": "update",
    "title": "Bone Marrow Sinusoidal Endothelial Cell (Emcn+; widespread incl. sub-endosteal; sinusoidal niche anchor)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Tikhonova 2019 V2 sinusoidal EC: Stab2-high, Flt4/Vegfr3, Icam1/CD54; source of Dll4, Dll1, Dll1, Ang, Sele. Existing EMCN+ sinusoidal endothel page — reuse exact id and add Stab2/Flt4/Icam1 markers."
  },
  {
    "type": "cell_identity",
    "id": "adipo_car_cell_perisinusoidal_cxcl12",
    "action": "update",
    "title": "Adipo-CAR Cell — Peri-Sinusoidal Cxcl12+ Alpl− Leptin-Receptor-hi Bone Marrow Stromal Cell (VCAM1+ CD200-mid CD61-lo)",
    "cl_id": "CL:0002506",
    "parent": "ng2_msc_bone_marrow_pseudotime_apex",
    "notes": "Tikhonova 2019 P1/P2 adipogenic LepR+ MSPCs: MGP-high (P1) and LPL-high (P2), Vcam1-high, CD63-low, CFU-F enriched, Esm1+; high correlation with human CD45-CD271+ MSC signature. Major source of Cxcl12, Kitl, Il7, Il15, Il34, Csf1, Bmp4, Ccl19, Ccl2. 5-FU expands P2 and creates novel adipo-primed P5. Reuse adipo_car page and integrate P1/P2/P5 states."
  },
  {
    "type": "cell_identity",
    "id": "osteo_car_cell_arteriolar_cxcl12_alpl",
    "action": "update",
    "title": "Osteo-CAR Cell — Cxcl12+ Alpl+ Sp7-high LepR-low Bone Marrow Stromal Cell (CD200-hi CD61-hi; arteriolar and non-vascular)",
    "cl_id": "CL:0002506",
    "parent": "ng2_msc_bone_marrow_pseudotime_apex",
    "notes": "Tikhonova 2019 P3 (WIF1-high) and P4 (SPP1-high IBSP-high) osteo-primed LepR+ cells; CD200/CD63 trabecular-localised; osteogenic pole of the LepR+ pseudotime continuum. Reuse osteo_car exact id and add P3/P4 markers/CD200/CD63/Ibsp."
  },
  {
    "type": "feature",
    "id": "lepR_msc_adipo_osteo_pseudotime_continuum_5fu_p5",
    "action": "create",
    "title": "LepR+ MSC Adipogenic↔Osteogenic Pseudotime Continuum + 5-FU-Induced Adipo-Primed P5 State",
    "cl_id": null,
    "parent": null,
    "notes": "Tikhonova 2019: LepR+ MSPCs form a continuous pseudotime axis P1/P2 (MGP-high/LPL-high, adipogenic) ↔ P3/P4 (WIF1-high/SPP1-high IBSP-high, osteogenic); under 5-FU an adipo-primed P5 state (n=161) emerges with P2 expansion and osteolineage contraction. Links adipo-CAR and osteo-CAR cell identities."
  },
  {
    "type": "feature",
    "id": "bone_marrow_niche_four_compartment_spatial_map",
    "action": "update",
    "title": "Bone Marrow Four-Niche Spatial Map (Endosteal / Arteriolar / Sinusoidal / Non-Vascular)",
    "cl_id": null,
    "parent": null,
    "notes": "Tikhonova 2019 directly supports the four-compartment niche: arterial EC (V1) define arteriolar; sinusoidal EC (V2) define sinusoidal; LepR+ perivascular cells and Col2.3+ osteolineage supply the endosteal and non-vascular compartments. Add Tikhonova V1/V2/P1–P4/O1–O3 mapping."
  },
  {
    "type": "feature",
    "id": "bone_marrow_5fu_stress_niche_response_program",
    "action": "create",
    "title": "Bone Marrow 5-FU Acute Stress Response Program (Ang/Il7/Bmp4/Wnt5a up; Dll4/Dll1/Sele/Wnt4 down; cycling 0.7%→5.4%; P5 emergence)",
    "cl_id": null,
    "parent": null,
    "notes": "Tikhonova 2019 5-FU (150 mg/kg i.p., d5) response: loss of BM cellularity, LSK, vascular and perivascular populations; vascular Ang up and Dll4/Dll1/Sele down; perivascular Il7/Bmp4 up and Wnt4 down; osteo Wnt5a up; Mki67+ cycling cluster expands from ~0.7% to 5.4%; novel P5 adipo-primed LepR+ state. Replicate scRNA correlations r=0.63 vascular, r=0.88 LepR+."
  },
  {
    "type": "feature",
    "id": "endothelial_dll4_notch_hspc_myeloid_bias_axis",
    "action": "create",
    "title": "Endothelial Dll4–Notch HSPC Control Axis (Dll4, not Dll1, maintains CLPs/B/T output; loss drives myeloid bias and premature myeloid program)",
    "cl_id": null,
    "parent": null,
    "notes": "Tikhonova 2019 VEc-Dll4^i3COIN (Cdh5-CreERT2): ↓CLPs, ↑GMP gate, ↓B220+ B cells/CD3+ T cells, ↑Gr1+CD11b+ myeloid, ↓thymic cellularity/ETP; premature myeloid program in HSC and all downstream progenitors (21,116 HSPC scRNA-seq). VEc-Dll1^fl/fl has no hematopoietic effect. Dll4/Dll1 enriched in vascular endothelium vs Jag1."
  },
  {
    "type": "cell_identity",
    "id": "osteolineage_bone_marrow_three_state_o1_o2_o3",
    "action": "create",
    "title": "Col2.3+ Bone Marrow Osteolineage States O1 (Col16a1hi Tnnhi, Mmp14+), O2 (Fbn1hi Igf1hi, primary Igf1 source), O3 (Bglaphi Car3hi, mature osteoblast)",
    "cl_id": null,
    "parent": "fibroblast",
    "notes": "Tikhonova 2019 Col2.3-Cre osteoblast clusters: O1 expresses Ostn, Angptl2, Edil3 (Del-1), Wnt5a; O2 co-expresses chondrocyte genes (Col10a1), Cd9+; O3 is mature with highest Col1a1. Extra Col2.3-only clusters include vascular (C4), glial (C5), stromal-like (C6). No existing osteoblast cell_identity in catalog — create as new."
  }
]
```