# Park et al. 2018 — Mouse Kidney Single-Cell Transcriptomic Atlas (Science)

## Overview & Experimental Design

Park et al. (2018, *Science*) profiled the **healthy adult mouse kidney** by unbiased droplet-based scRNA-seq: **57,979 cells from whole-kidney suspensions of 7 male mice (43,745 post-QC)**, resolved into **16 unsupervised clusters → 21 major cell types** defined by quantitative marker expression. The atlas was triangulated against:
- **Lineage reporters** — Nphs2Cre-mTmG (podocyte), SclCre-mTmG (endothelium), Cdh16Cre-mTmG (tubule; fig. S10)
- **Rat bulk segment RNA-seq** correlation (fig. S8) and **human immune microarray** correlation (fig. S9)
- **Downsampling triage** (40k→10k→3k→1k cells; fig. S5): rare types drop out first; clusters retained contributions from >4 of 7 batches

Two re-analyses defuse common artifacts: high mitochondrial-gene cells correlate with **solute-transport programs** (energy-demanding segments), not stress (fig. S2–S3); and clustering is not driven by mitochondrial content.

## Cell-Type Markers & Novel Identities

| Compartment | Identity | Core markers | Notes |
|---|---|---|---|
| Glomerulus | **Podocyte** | Nphs1, Nphs2, **Cdkn1c**, **Bcam** (novel) | 21/29 human monogenic proteinuria genes are podocyte-restricted |
| Glomerulus | **Endothelial** | Kdr | Also in pericyte/vSMC/mesangial subclusters (cluster 1) |
| Tubule | **Proximal tubule** (cluster 3) | Slc17a3, Slc51a, Slc16a9, Slc34a1 | Subclustered S1/S2/S3, PCT vs PST (fig. S7); CKD/plasma-metabolite/nephrolithiasis GWAS enriched |
| Tubule | **Loop of Henle** | Slc12a1 | — |
| Tubule | **DCT** | Slc12a3, Wnk4, Wnk1, Klhl3 | Mendelian BP genes DCT-specific |
| Collecting duct (UB origin) | **Principal cell** (cluster 6) | Aqp2, Aqp3, Hsd11b2, Nr3c2, Scnn1b/g; Notch2, Hes1 | Notch-receiving; low Jag1 |
| Collecting duct | **Intercalated cell** (cluster 7) | Atp6v1g3, Atp6v1b1, Adgrf5; **Jag1** | A-IC vs B-IC subclusters; Notch signal-sending; JAG1 protein IC-exclusive by IF; RTA genes |
| Collecting duct | **Transitional cell (CD-Trans, cluster 8) — NOVEL** | **Aqp2⁺ Atp6v1b1⁺**, Syt7, Parm1, Sec23b | "Double-positive"; present in all batches; low stress/cell-cycle |
| Immune | Macrophage, Neutrophil, NK | — | Separate from epithelium |
| Novel (clusters 9, 16) | Undefined | — | **Only clusters with high cell-cycle gene expression** (fig. S18) |

**Lineage geometry:** ureteric-bud-derived clusters (6–8) and metanephric-mesenchyme-derived epithelial clusters (2–5) align; immune/endothelial diverge.

## Mendelian Disease-Gene Cell-Type Specificity (Fig. 2)

- **Proteinuria (monogenic)**: 21/29 genes expressed *only* in **podocytes** → podocyte is the principal cell of monogenic proteinuria despite endothelial/PT structural changes.
- **Renal tubular acidosis (RTA)**: Atp6v1b1 etc. → **intercalated cells exclusively**.
- **Blood pressure**: DCT-specific (Wnk4/Wnk1/Klhl3/Slc12a3); PC-specific (Nr3c2, Scnn1b/g, Hsd11b2).
- **Complex traits**: BP → collecting duct; CKD/plasma metabolites/nephrolithiasis → proximal tubule.

## Collecting-Duct Plasticity & Notch Mechanism

**Pseudotime (Monocle, clusters 6–8)** places transitional cells between IC and PC — the two ends of a single interconverting spectrum (with A- vs B-IC and PC vs connecting-duct segments separated).

**Adult lineage tracing (Cre-mTmG):**
- **Aqp2Cre** (PC origin) → 61.6% AQP2⁺, 29.2% ATP6V1B1⁺, **9.2% double-positive**.
- **Atp6Cre** (IC origin) → double-positive transitional cells **and** ATP6V1B1⁻ PCs.
- **Proliferation excluded** (no cell-cycle enrichment in collecting-duct clusters).

**Notch axis model:** IC = ligand **JAG1** (sender, Notch-off); PC = receptor **Notch2** + target TF **Hes1** (receiver, Notch-on).

**Gain-of-function (Pax8rtTA/TRE-NICD, adult tubule-inducible NICD)** → ↑AQP2⁺ cells, ↓ATP6V1B1⁺ and ↓ADGRF5⁺ (A-IC) cells; emerging PCs co-express Aqp3/Hsd11b2; confirmed by in-silico bulk deconvolution.

## Disease Relevance

- **Folic-acid murine CKD**: loss of alternating IC/PC patterning; ↑AQP2⁺, ↓ATP6V1B1⁺/ADGRF5⁺; deconvolution recapitulates IC→PC shift; **↓ total blood CO₂** = metabolic acidosis.
- **Human CKD biopsies (n=91; hypertensive + diabetic)**: higher **PC/IC ratio** vs healthy, with ↑**HES1** (active Notch) and worse histological fibrosis score — not explained by PC proliferation or IC death genes.
- **Interpretation**: the IC→PC shift is a candidate **cause of metabolic acidosis in CKD** (PCs are irreplaceable for Na/water/K balance; acid retention is partially respiratory-compensated). **Notch is proposed as a therapeutic target in chronic kidney disease.**

```json entity-manifest
[
  {"type": "context", "id": "park2018_mouse_kidney_scrna_atlas", "action": "create", "title": "Mouse Kidney Single-Cell Transcriptomic Atlas (Park 2018; 43,745 cells, 7 male mice, 21 cell types)", "cl_id": null, "parent": null, "notes": "Unbiased droplet scRNA-seq of whole healthy adult mouse kidney; 16 clusters → 21 cell types; validated by Nphs2Cre/SclCre/Cdh16Cre reporters, rat segment bulk RNA-seq, human immune microarray."},
  {"type": "cell_identity", "id": "kidney_podocyte_nphs1_nphs2", "action": "create", "title": "Kidney Podocyte (Nphs1+ Nphs2+; novel Cdkn1c+ Bcam+; 21/29 monogenic proteinuria genes restricted)", "cl_id": "CL:0000653", "parent": "epithelial_cell", "notes": "Glomerular visceral epithelial cell; proteinuria GWAS hub."},
  {"type": "cell_identity", "id": "kidney_proximal_tubule_s1_s2_s3", "action": "create", "title": "Kidney Proximal Tubule Cell (S1/S2/S3; Slc17a3+ Slc51a+ Slc16a9+ Slc34a1+; CKD & plasma-metabolite GWAS)", "cl_id": "CL:0000236", "parent": "kidney_tubule_epithelial_cell", "notes": "Cluster 3; PCT vs PST subclusters; uric acid/bile acid/carnitine/phosphate transporters."},
  {"type": "cell_identity", "id": "kidney_principal_cell_aqp2", "action": "create", "title": "Collecting-Duct Principal Cell (Aqp2+ Aqp3+ Hsd11b2+ Nr3c2+ Scnn1b/g; Notch2+ Hes1+ Notch-receiving)", "cl_id": "CL:0002072", "parent": "kidney_collecting_duct_cell", "notes": "Cluster 6; ureteric-bud-derived; BP Mendelian genes Nr3c2/Scnn1b/Scnn1g/Hsd11b2."},
  {"type": "cell_identity", "id": "kidney_intercalated_cell_atp6v1b1", "action": "create", "title": "Collecting-Duct Intercalated Cell (Atp6v1g3+ Atp6v1b1+ Adgrf5+; Jag1+ Notch-sending; A-IC vs B-IC)", "cl_id": "CL:0002074", "parent": "kidney_collecting_duct_cell", "notes": "Cluster 7; RTA genes; JAG1 protein exclusive to ICs by IF; enriched for proton-transport and redox genes."},
  {"type": "cell_identity", "id": "kidney_collecting_duct_transitional_cell", "action": "create", "title": "Collecting-Duct Transitional Cell (CD-Trans; Aqp2+ Atp6v1b1+ double-positive; Syt7+ Parm1+ Sec23b+) — NOVEL", "cl_id": null, "parent": "kidney_collecting_duct_cell", "notes": "Cluster 8; present in all 7 batches; low stress/cell-cycle; lies between IC and PC on Monocle pseudotime and interconverts via lineage tracing."},
  {"type": "cell_identity", "id": "kidney_dct_slc12a3_wnk", "action": "create", "title": "Distal Convoluted Tubule Cell (Slc12a3+ Wnk4+ Wnk1+ Klhl3+; Mendelian BP genes)", "cl_id": "CL:0002305", "parent": "kidney_tubule_epithelial_cell", "notes": "Thiazide-sensitive Na-Cl cotransporter; Gordon/PHA1 syndrome genes."},
  {"type": "cell_identity", "id": "kidney_loop_of_henle_slc12a1", "action": "create", "title": "Ascending Loop of Henle Cell (Slc12a1+ Na/K/2Cl cotransporter; Bartter type 1)", "cl_id": "CL:0002306", "parent": "kidney_tubule_epithelial_cell", "notes": "Also descending limb (DLH) cluster in stromal/vascular subcluster 1."},
  {"type": "cell_identity", "id": "kidney_renal_endothelial_kdr", "action": "create", "title": "Kidney Endothelial Cell (Kdr/VEGFR2+; SclCre-lineage; glomerular + peritubular capillary)", "cl_id": "CL:0000115", "parent": "endothelial_cell", "notes": "Cluster 1 subclusters; SclCre-mTmG validation; distinctly separate from epithelium and collecting duct."},
  {"type": "cell_identity", "id": "kidney_pericyte_vsmc_mesangial_like", "action": "create", "title": "Kidney Pericyte / Vascular Smooth Muscle / Mesangial-Like Mural Cell", "cl_id": "CL:0000669", "parent": "pericyte", "notes": "Subcluster of cluster 1; stromal compartment; adjacent to endothelium and descending loop of Henle."},
  {"type": "feature", "id": "notch_jag1_hes1_intercalated_to_principal_axis", "action": "create", "title": "Collecting-Duct Notch Axis: IC JAG1 (sender) → PC Notch2/Hes1 (receiver); NICD gain-of-function converts IC→PC", "cl_id": null, "parent": null, "notes": "Directional signaling: Jag1 high in IC, Notch2/Hes1 high in PC. Adult Pax8rtTA/TRE-NICD increases AQP2+ cells and decreases ATP6V1B1+/ADGRF5+ cells; proposed therapeutic target for chronic kidney disease."},
  {"type": "feature", "id": "collecting_duct_ic_pc_interconversion_plasticity", "action": "create", "title": "Collecting-Duct Plasticity — IC↔PC Interconversion (Aqp2Cre 9.2% double+, Atp6Cre→PCs; not proliferation-driven)", "cl_id": null, "parent": null, "notes": "Monocle pseudotime (clusters 6–8): transitional cells lie between IC and PC. Proliferation excluded by cell-cycle-gene absence."},
  {"type": "feature", "id": "monogenic_kidney_disease_celltype_specificity", "action": "create", "title": "Mendelian Kidney Disease Gene Cell-Type Restriction (21/29 proteinuria → podocyte; RTA → IC; BP → DCT/PC; CKD/metabolites → PT)", "cl_id": null, "parent": null, "notes": "Figure 2 specificity map; identifies cell types at which genetic risk acts."},
  {"type": "feature", "id": "ckd_ic_to_pc_shift_metabolic_acidosis", "action": "create", "title": "CKD IC→PC Shift with HES1 Up and Fibrosis (folic-acid CKD model + 91 human CKD biopsies)", "cl_id": null, "parent": null, "notes": "Loss of alternating IC/PC patterning in FA model; ↑AQP2+/↓ATP6V1B1+/ADGRF5+; ↓blood CO2; human CKD shows higher PC/IC ratio and increased HES1; proposed driver of CKD metabolic acidosis."},
  {"type": "cell_identity", "id": "kidney_tubule_epithelial_cell", "action": "create", "title": "Kidney Tubule Epithelial Cell (broad lineage; Cdh16Cre-mTmG; metanephric-mesenchyme-derived clusters 2–5)", "cl_id": "CL:0000066", "parent": "epithelial_cell", "notes": "Parent plate for PT, DCT, loop-of-Henle pages; validated by Cdh16Cre reporter."},
  {"type": "cell_identity", "id": "kidney_collecting_duct_cell", "action": "create", "title": "Kidney Collecting-Duct Cell (ureteric-bud-derived, clusters 6–8; parent of PC, IC, and CD-Trans)", "cl_id": "CL:0002071", "parent": "kidney_tubule_epithelial_cell", "notes": "Dual-origin segregation from metanephric-mesenchyme epithelium; contains Aqp2/Atp6v1b1 transition continuum."}
]
```