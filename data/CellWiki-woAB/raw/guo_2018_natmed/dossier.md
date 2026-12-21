# Guo 2018 (Nat Med) — Global Characterization of T Cells in NSCLC by Single-Cell Sequencing

## 1. Study Design & Cohort
- **Cohort**: 14 treatment-naïve NSCLC patients (11 LUAD, 3 SqCC); **12,346 T cells** profiled by deep full-length scRNA-seq.
- **Compartments**: tumor (T), adjacent normal lung (N), peripheral blood (B) — matched multi-site sampling enabling inter-tissue clonal-sharing analysis.
- **Sorting**: CD3/CD4/CD8/CD25 FACS; **8,038 cells with reconstructed αβ TCR** (5,015 unique TCRs; 3,023 clonally expanded, clone size 2–75).
- **Analytic stack**: t-SNE + densityClust (9,055 cells → **16 clusters**), Monocle v2 trajectory (n=3,700 CD8, MAIT excluded), CIBERSORT deconvolution of TCGA-LUAD for prognosis.
- **Quality control**: ~1.04M read pairs/cell; blood-vs-tissue isolation showed no systematic expression/quality bias.

## 2. CD8+ T-Cell Compartment (7 clusters)
| Cluster | State | Key features |
|---|---|---|
| CD8-C1-LEF1 | Naïve | LEF1+; blood-dominated; negligible clonal expansion |
| CD8-C2-CD28 | Intermediate | Shares TCRs with C3 (P<2.2e-16) |
| CD8-C3-CX3CR1 | Effector/EM, migratory | **CX3CR1hi, PRF1/GZMA/GZMBhi, PDCD1/CTLA4/HAVCR2lo**; enriched blood/adjacent normal (R_O/E>1); highest clonal fraction + blood–tissue clonal sharing; FACS-validated (CX3CR1+ CD8 higher in blood vs tumor, P=0.019) |
| CD8-C4-GZMK | Pre-exhausted / Trm-like | **ITGAE(CD103)lo, PDCD1hi**; central trajectory node; exhaustion score < C6 |
| CD8-C5-ZNF683 | Pre-exhausted / Trm-like | **ITGAEhi, PDCD1lo**; higher C5:C6 ratio → better OS in TCGA-LUAD (P=0.01) |
| CD8-C6-LAYN | Exhausted (terminal) | Tumor-exclusive; **ITGAEhi, PDCD1/CTLA4/HAVCR2/LAG3/TIGIT hi**; terminus of exhaustion trajectory |
| CD8-C7-SLC4A10 | MAIT-like | Distinct TCR; excluded from trajectory |

- **Trajectory**: branched — C6 (exhaustion) opposite C1 (naïve) and C3 (effector); C2/C4/C5 intermediate. **9% (158/1,669) clones span ≥2 clusters** → state transitions.
- **Trm markers** (CD69, ITGAE, CXCR6, ITGA1) globally elevated in tumor-resident CD8 but heterogeneous across C4/C5/C6; validated by ITGAE/PD-1/CTLA-4 flow cytometry.

## 3. CD4+ Compartment (9 clusters, incl. 2 Treg)
- **CD4-C1-CCR7** — naïve, blood-dominated, negligible clonal expansion.
- **CD4-C2-ANXA1, C4-CD69, C5-EOMES, C6-GZMA** — bridging/intermediate states.
- **CD4-C3-GNLY** — effector/EM, Th1-like (**TBX21hi**); cytotoxic genes high, exhaustion low; blood/adjacent-normal enriched; highest CD4 clonal expansion + inter-tissue TCR sharing.
- **CD4-C7-CXCL13** — exhausted CD4 with **TFH-like** features (**BCL6, IL21, CXCL13, ICOS hi; CXCR5 lo**; PDCD1/CTLA4/HAVCR2/TIGIT hi); tumor-enriched.
- **Tregs**:
  - **CD4-C8-FOXP3** — blood-predominant, low clonality.
  - **CD4-C9-CTLA4** — tumor-resident suppressive Treg; more clonally expanded, cluster-specific; 404 genes ≥2-fold vs C8 (overlapping published tumor-Treg signatures across melanoma, breast, colon, lung).
  - Within C9: **bimodal TNFRSF9(4-1BB)** → TNFRSF9+ (n=519) activated/antigen-experienced vs TNFRSF9− (n=420) resting. 260 genes higher in TNFRSF9+ (REL, LAYN, **IL1R2**) — this 260-gene signature predicts worse LUAD survival (Cox P=0.0005); IL1R2 alone prognostic (P=0.0005). The whole-404-gene signature is not prognostic.

## 4. Exhaustion Signature
- **90-gene exhaustion score** (exhausted CD8); overlaps HCC/melanoma/LCMV-derived programs; **23-gene human common set**; 14 human-specific genes: **CXCL13, SIRPG, ENTPD1, MYO7A, SARDH, IGFLR1, CD27, PARK7, ITM2A, VCAM1, SNAP47, TPI1, CCND2, TNFRSF1B**.
- Trajectory axes: component 1 ≈ exhaustion (CD8) / cytotoxicity (CD4); component 2 ≈ cytotoxicity + inverse naïveness (CD8) / exhaustion (CD4).

## 5. Prognostic Stratification (TCGA-LUAD)
- High **pre-exhausted (C4/C5) : exhausted (C6)** ratio → better OS (P=0.01); not seen in SqCC.
- **Two TIL groups**: Group 1 (better OS, P=0.001) = CD8-C4-GZMK + TNFRSF9− Tregs + CD4-C5-EOMES; Group 2 = CD8-C6-LAYN + CD4-C7-CXCL13 + TNFRSF9+ activated Tregs.

## 6. Immunotherapy Target Landscape (Fig 4e,f)
- **PDCD1** — high in CD8-C6-LAYN, CD4-C5-EOMES, CD4-C7-CXCL13.
- **CTLA4** — high in suppressive tumor Tregs and exhausted CD8.
- **LAG3** — almost exclusive to CD8+ T cells.
- **CD27** — broadly expressed across tumor-infiltrating T cells.

## 7. Biology Takeaways
1. Exhaustion in NSCLC is bracketed by **two distinct "pre-exhausted" Trm-like states** (ITGAE-lo/PD-1-hi vs ITGAE-hi/PD-1-lo) that are prognostically favorable relative to terminal Tex.
2. Tumor Tregs are **intratumorally clonally expanded** and split into TNFRSF9+ activated (prognostically adverse) and TNFRSF9− resting states.
3. Clonal sharing between blood/normal and tumor compartments is strongest for effector C3/CX3CR1 and CD4-C3-GNLY, implying **peripheral replenishment** of the inflammatory/cytotoxic axis rather than exclusive local expansion.
4. LAG3, PDCD1 and CTLA4 show non-overlapping, subtype-restricted expression — supporting **state-selective** checkpoint targeting rather than uniform pan-T depletion.
5. The CXCL13+ TFH-like CD4 population is tumor-restricted and shares exhaustion markers with CD8-C6, making it a notable immune-checkpoint node (CXCL13⁺ CD4 and CD8 are now recognized as a tumor-reactive lineage axis).

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "guo2018_nsclc_t_cell_scrnaseq_atlas",
    "action": "create",
    "title": "NSCLC T-Cell Single-Cell Atlas (Guo 2018; 12,346 T cells, 14 treatment-naïve patients, tumor/adjacent normal/blood + paired TCR)",
    "cl_id": null,
    "parent": null,
    "notes": "New context for Guo et al. 2018 Nat Med. 12,346 T cells (11 LUAD, 3 SqCC); 8,038 TCR-reconstructed; 16 clusters; Monocle v2 trajectory; CIBERSORT deconvolution of TCGA-LUAD."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_c3_cx3cr1_effector_migratory_nsclc",
    "action": "create",
    "title": "CD8-C3-CX3CR1 Effector/Effector-Memory T Cell — CX3CR1-hi PRF1/GZMA/GZMB-hi PDCD1/CTLA4/HAVCR2-lo (blood/adjacent-normal enriched; highest clonal fraction, inter-tissue clonal sharing)",
    "cl_id": "CL:0000908",
    "parent": "cd8_t_emra_cx3cr1_blood_restricted",
    "notes": "Distinct from existing cd8_t_temra_cx3cr1: NSCLC-specific C3 cluster with blood-tissue clonal sharing (migratory), leukocyte-transendothelial-migration KEGG program, FACS-validated CX3CR1+ CD8 enrichment in blood (P=0.019)."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_c4_gzmk_pre_exhausted_trm_like",
    "action": "create",
    "title": "CD8-C4-GZMK Pre-Exhausted Trm-Like T Cell — GZMK+ ITGAE(CD103)-lo PDCD1-hi; central trajectory node",
    "cl_id": "CL:0000625",
    "parent": "cd8_t_gzmk_tex_transitional",
    "notes": "NSCLC C4; pre-exhausted/Trm-like, ITGAE-lo PDCD1-hi, intermediate exhaustion score between C1/C3 and C6; favorable TIL-composition group 1."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_c5_znf683_pre_exhausted_trm_like",
    "action": "create",
    "title": "CD8-C5-ZNF683 Pre-Exhausted Trm-Like T Cell — ZNF683+ ITGAE-hi PDCD1-lo; high C5:C6 ratio predicts better LUAD OS",
    "cl_id": "CL:0000905",
    "parent": "cd8_t_trm_znf683_cxcr6",
    "notes": "NSCLC C5; ITGAE-hi PDCD1-lo Trm-like; C5:C6 ratio prognostic in TCGA-LUAD (P=0.01), absent in SqCC; more abundant in NSCLC than HCC."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_c6_layn_exhausted_terminal_nsclc",
    "action": "create",
    "title": "CD8-C6-LAYN Terminally Exhausted T Cell — Tumor-exclusive; LAYN+ ITGAE-hi PDCD1/CTLA4/HAVCR2/LAG3/TIGIT-hi; terminus of exhaustion trajectory",
    "cl_id": "CL:0002054",
    "parent": "cd8_t_exhausted_layn",
    "notes": "Guo 2018 NSCLC-specific CXCL13-independent exhaustion cluster; nearly tumor-exclusive; terminal Monocle state; PDCD1-hi, CTLA4-hi, LAG3, TIGIT, HAVCR2."
  },
  {
    "type": "cell_identity",
    "id": "cd8_t_c7_slc4a10_mait_like_nsclc",
    "action": "create",
    "title": "CD8-C7-SLC4A10 MAIT-Like T Cell — SLC4A10+ with distinct αβ TCR; excluded from exhaustion trajectory",
    "cl_id": "CL:0000911",
    "parent": "mait_traj33_trama_antigen_axis",
    "notes": "Guo 2018 C7; MAIT-like, distinct TCR repertoire; explicitly excluded from CD8 trajectory inference as a non-conventional branch."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_c3_gnly_cytotoxic_effector_nsclc",
    "action": "create",
    "title": "CD4-C3-GNLY Effector/EM Th1-Like Cytotoxic CD4+ T Cell — TBX21-hi PRF1/GZMA/GZMB-hi, exhaustion-low; highest CD4 clonal expansion + inter-tissue TCR sharing",
    "cl_id": "CL:0000624",
    "parent": "cd4_t_temra_gnly",
    "notes": "Guo 2018 CD4-C3; blood/adjacent-normal enriched; migratory; highest CD4 clonal expansion and blood-tissue clonal sharing."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_c7_cxcl13_tfh_like_exhausted_nsclc",
    "action": "create",
    "title": "CD4-C7-CXCL13 TFH-Like Exhausted CD4+ T Cell — BCL6+ IL21+ CXCL13+ ICOS-hi CXCR5-lo PDCD1/CTLA4/HAVCR2/TIGIT-hi; tumor-enriched",
    "cl_id": "CL:0002054",
    "parent": "cd4_t_cxcl13_th1_tfh_mixed",
    "notes": "Guo 2018 C7; tumor-enriched exhausted CD4 with TFH-like features; distinct CXCR5-lo phenotype; group 2 prognostic TIL composition."
  },
  {
    "type": "cell_identity",
    "id": "cd4_t_c9_ctla4_tumor_treg_foxp3_tnfrsf9_bimodal",
    "action": "create",
    "title": "CD4-C9-CTLA4 Tumor-Resident Suppressive Treg — clonally expanded, cluster-specific; bimodal TNFRSF9(4-1BB) splitting activated (REL/LAYN/IL1R2+) vs resting states",
    "cl_id": "CL:0000815",
    "parent": "cd4_t_treg_ctla4_tumor_enriched",
    "notes": "404 genes ≥2-fold vs blood C8-FOXP3 Treg; TNFRSF9+ subset (n=519) 260-gene signature predicts worse LUAD OS (P=0.0005); IL1R2 alone prognostic; shares tumor Treg signatures from melanoma/breast/colon/lung."
  },
  {
    "type": "feature",
    "id": "nsclc_pre_exhausted_to_exhausted_ratio_prognostic_axis",
    "action": "create",
    "title": "Pre-Exhausted (C4/C5) : Exhausted (C6) CD8 Ratio as LUAD Prognostic Axis — High ratio predicts better OS (P=0.01); two TIL-composition groups",
    "cl_id": null,
    "parent": null,
    "notes": "TCGA-LUAD deconvolution (CIBERSORT). Group 1 (better OS, P=0.001) = C4-GZMK + TNFRSF9− Tregs + CD4-C5-EOMES; Group 2 = C6-LAYN + CD4-C7-CXCL13 + TNFRSF9+ Tregs. Absent in SqCC."
  },
  {
    "type": "feature",
    "id": "nsclc_90gene_exhaustion_signature_human_specific_core",
    "action": "create",
    "title": "90-Gene NSCLC Exhaustion Signature — 23-gene human common core + 14 human-specific genes (CXCL13, ENTPD1, SIRPG, IL1R2, VCAM1, TNFRSF1B, ...)",
    "cl_id": null,
    "parent": null,
    "notes": "Derived from CD8-C6-LAYN; overlaps HCC/melanoma/LCMV exhaustion programs; 14 human-specific: CXCL13, SIRPG, ENTPD1, MYO7A, SARDH, IGFLR1, CD27, PARK7, ITM2A, VCAM1, SNAP47, TPI1, CCND2, TNFRSF1B."
  },
  {
    "type": "feature",
    "id": "nsclc_treg_tnfrsf9_260gene_prognostic_signature",
    "action": "create",
    "title": "TNFRSF9+ Tumor-Treg 260-Gene Signature (REL, LAYN, IL1R2, ...) predicts worse LUAD survival (P=0.0005); whole-404-gene Treg signature is not prognostic",
    "cl_id": null,
    "parent": null,
    "notes": "Guo 2018 CD4-C9 sub-stratification; IL1R2 alone predictive (P=0.0005, Cox)."
  },
  {
    "type": "feature",
    "id": "nsclc_checkpoint_expression_state_selectivity_pdcd1_ctla4_lag3_cd27",
    "action": "create",
    "title": "State-Selective Checkpoint Expression in NSCLC TILs — PDCD1 (CD8-C6, CD4-C5-EOMES, CD4-C7-CXCL13), CTLA4 (tumor Treg + exhausted CD8), LAG3 (CD8-restricted), CD27 (broadly expressed)",
    "cl_id": null,
    "parent": null,
    "notes": "Guo 2018 Fig 4e,f; supports subtype-selective checkpoint targeting."
  },
  {
    "type": "assay",
    "id": "paired_tcr_clonotype_sharing_inter_tissue_nsclc",
    "action": "create",
    "title": "Paired αβ-TCR Clonotype Sharing Analysis Across Tumor / Adjacent Normal / Blood in NSCLC (8,038 cells, 5,015 unique TCRs, 3,023 expanded)",
    "cl_id": null,
    "parent": null,
    "notes": "Guo 2018 workflow: 9% (158/1,669) CD8 clones span ≥2 clusters; blood-tissue sharing highest for C3-CX3CR1 and CD4-C3-GNLY; clone size 2–75."
  },
  {
    "type": "assay",
    "id": "monocle2_branched_exhaustion_trajectory_nsclc",
    "action": "create",
    "title": "Monocle v2 Branched Exhaustion Trajectory of NSCLC CD8+ T Cells (n=3,700, MAIT excluded) — Component 1 ≈ exhaustion, Component 2 ≈ cytotoxicity/inverse naïveness",
    "cl_id": null,
    "parent": null,
    "notes": "Guo 2018 trajectory: C6 (exhaustion) opposite C1 (naïve) and C3 (effector); C2/C4/C5 intermediate; mirrors CD4 with reversed component axes."
  },
  {
    "type": "feature",
    "id": "nsclc_clonal_sharing_migratory_effector_axis_cx3cr1_gnly",
    "action": "create",
    "title": "Blood–Tissue Clonal Sharing of Migratory Effector States (CD8-C3-CX3CR1 and CD4-C3-GNLY) — peripheral replenishment of the cytotoxic/inflammatory axis",
    "cl_id": null,
    "parent": null,
    "notes": "Guo 2018 TCR-sharing evidence; both clusters show highest clonal fraction, inter-tissue sharing and leukocyte-transendothelial-migration gene programs."
  }
]
```