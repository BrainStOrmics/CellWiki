# Tang et al. 2023 — Pan-Cancer Single-Cell Panorama of Human Natural Killer Cells

## Dossier

### Study Scope & Cohort Architecture
Tang, F. et al. (2023, *Cell*) assemble the largest integrated pan-cancer atlas of human natural killer (NK) cells to date: **160,011 high-quality NK cells** across **716 patients, 24 cancer types, and 1,223 samples** (tumor, adjacent non-tumor, peripheral blood, lymph node/other) plus 60 healthy donor controls. 11,963 cells are newly generated (10x Genomics 5′ v3 GEX, 47 new patients across 8 cancer types); the remainder are harmonized from public compendia. Integration uses BBKNN (batch_key = patient, 40 PCs) followed by two-round Leiden clustering (res 1.0 → 0.6) and UMAP visualization; an interactive portal is released (pan-nk.cancer-pku.cn).

### Computational Gating & Purity Strategy
NK cells are defined computationally rather than by surface sorting: **CD3⁻ (CD3D/CD3G/CD3E absent)** and positive for **NCAM1 or KLRF1** (KLRF1/NKp80 is used preferentially over EOMES, which is shared with T cells and ILC1). Contaminating B (CD19, MS4A1), myeloid (LYZ, C1QA, CD68), and epithelial (EPCAM, KRT18/19) clusters are removed. QC filters: <200 genes, >10% mitochondrial UMI, Scrublet doubletScore >0.3. Purity is argued via ILC-signature absence and uniform KLRF1 expression across subsets; the authors explicitly caveat that computational gating may exclude some NK cells and that bias across tissue or developmental states is unassessed.

### Compartment Taxonomy: Three Major NK States
- **CD56^bright CD16^lo (NCAM1^hi FCGR3A^lo)** — cytokine/immunoregulatory, 5 subsets: c1-GZMH, c2-IL-7R-RGS1^lo, c3-CCL3, c4-IL-7R, c5-CREM. GZMK is *exclusive* to this compartment (GZMA/GZMB/GZMH/PRF1 dominate the dim compartment). IL18 plus IL18R1 co-expression in c2/c4 suggests an autocrine IL-18 loop; XCL1/XCL2 (c2, c4) recruit cDC1; KLRC1/NKG2A is higher than in dim NK.
- **CD56^dim CD16^hi (FCGR3A^hi)** — cytotoxic, 9 subsets (c1-IL-32, c2-CX3CR1, c4-NFKBIA, c5-MKI67, c6-DNAJB1, c7-NR4A3, c8-KLRC2, …): mature subsets express KIR family, FCGR3A, B3GAT1 (CD57); c4-NFKBIA carries the highest inflammatory score (CCL3/CCL4/CCL4L2); c5-MKI67 is the proliferative state (MKI67, STMN1); c6-DNAJB1 the stress state; c7-NR4A3 the adjacent-tissue-enriched, highly cytotoxic state; c8-KLRC2 (NKG2C^hi) the "adaptive" subset expressing LAG3 and TIGIT.
- **CD56^bright CD16^hi (NCAM1^hi FCGR3A^hi)** — a minor, pan-cancer intermediate with an intermediate transcriptome, the lowest activating/inhibitory receptor scores, and enrichment in melanoma and leukemia (especially AML); interpreted as a hypomature/transitional analog of mouse CD27⁺CD11b⁺ NK. Its rarity and poor AML survival association are both flagged.
- **Developmental axis**: KIT^hi IL7R^hi precursors = c4-IL-7R (tumor-enriched) and c2-IL-7R-RGS1^lo (blood-enriched) → CD160 gain → KIR/FCGR3A/CD57 acquisition. Multiple developmental states co-exist within tumors, decoupling migration from maturation.
- **Receptor variability**: inhibitory/activating receptor scores vary sharply across subsets, with CD56^bright CD16^hi lowest overall.

### Tissue & Cancer-Type Heterogeneity
CD56^bright CD16^lo-rich cancers include nasopharyngeal carcinoma and basal cell carcinoma; CD56^dim CD16^hi-rich include renal carcinoma and lung cancer; colorectal and HCC show no clear skew. Tumor-vs-adjacent comparisons show reduced dim populations in lung/renal, reversed dominance in breast/esophageal, and mirror-symmetric composition in colorectal. Subset preferences: c2-CX3CR1 enriched in pancreatic/breast/melanoma; c4-NFKBIA and c7-NR4A3 decline from HNSCC/thyroid toward esophageal/nasopharyngeal. Uterine corpus endometrial carcinoma, basal cell carcinoma, and esophageal cancer form a cluster defined by abundant c5-CREM and minimal c4-IL-7R. Both organ-context and malignancy contribute to composition.

### RGS1 as a Tissue-Infiltrating NK Marker
RGS1 is expressed almost exclusively in tumor and adjacent non-tumor NK cells, pan-cancer and across patients, and anti-correlates with migration signals KLF2/SELL. It outperforms conventional residency markers — ITGA1 (CD49a), ITGAE (CD103), CXCR6 are poorly detected at the scRNA-seq level, and CD69 is broadly expressed including blood. **RGS1 + CD69** gives the highest AUC for blood-vs-non-blood discrimination, and RGS1 alone has the lowest blood detection. Mechanism (G-protein signaling attenuation reducing chemotaxis) is inferred, and whether RGS1 marks all tissue-entering versus bona fide resident NK is unresolved.

### Tumor-Associated NK (TaNK) Cells — the c6-DNAJB1 State
TaNK is **CD56^dim CD16^hi c6-DNAJB1**, marked by DNAJB1 and HSPA1A (HSP40), validated by mIF/flow (CD56^dim CD16^hi HSP40⁺) in liver cancer (6 HCC, 1 ICC) where it is enriched in tumor over paired adjacent liver. Its mitochondrial gene level matches c7-NR4A3, arguing the stress phenotype is not a dissociation artifact. SCENIC implicates KLF6 and EGR3 regulons (cytotoxicity inhibition); TaNK expresses NR4A1 (versus NR4A2/3 in c7-NR4A3), proposed as an intrinsic dysfunction mediator. RNA velocity (new data only) shows blood → tumor flow with RGS1 rising and c6-DNAJB1 as the terminal, lowest-cytotoxicity/highest-stress state. Functionally TaNK shows lower granzyme B/perforin and higher CD158a (KIR2DL1) and CD158e (KIR3DL1). Critically, **PDCD1 and CTLA4 are barely expressed**, so TaNK is not a direct anti-PD-1/CTLA-4 target despite sharing a stress-high, inhibitory-receptor-high phenotype with exhausted CD8⁺ T cells. High TaNK signal predicts poorer overall survival (TCGA deconvolution), and higher TaNK proportions occur in ICB non-responders across breast, melanoma, lung, and urothelial carcinoma (caveats: not conditioned on other immune populations, epigenetics unexplored, limited in vitro validation).

### TME Regulators of NK Function
CellPhoneDB identifies myeloid cells (all except mast cells) as the strongest interaction partners of CD56^dim CD16^hi NK, exceeding T cells. **LAMP3⁺ DCs (mregDC)** are the top interactors, engaging predicted **IL-15–IL-15R** and **NECTIN2 (PVRL2)–TIGIT** axes; LAMP3⁺ DCs express the highest IL15, PVRL2, and PVR among immune populations (IL-15 confirmed by flow), co-localize with NK cells by mIF, and their TCGA abundance correlates with CD56^dim CD16^hi NK. Tumor-infiltrating LAMP3⁺ DCs express less IL15 than adjacent-tissue counterparts, and NK cells physically adjacent to LAMP3⁺ DCs have lower granzyme B (n=19 near vs 26 far). **ANXA1⁺ NK cells** (enriched in TaNK) are predicted to signal to myeloid cells; macrophages adjacent to ANXA1⁺ NK show lower CD86 and higher TGFβ by mIF in HCC and lung cancer — a putative suppression of pro-inflammatory macrophages. MDSCs, Tregs, and TAMs are noted as additional hypothesized suppressors.

### Tumor vs Adjacent Functional Shifts in CD56^bright NK
c3-CCL3 shows reduced CCL3/CCL4 cytokine output in tumors, and c5-CREM shows reduced XCL1/XCL2 in most cancers, implying attenuated cDC1 recruitment from the tumor cytokine arm.

### Peripheral Blood NK Cells & Adaptive NK
Across 9 blood scRNA datasets and 35 healthy donors, healthy circulating NK is consistent, whereas patient blood NK deviates substantially — more in CD56^dim CD16^hi than CD56^bright CD16^lo — with cancer-type-specific composition shifts (e.g., c3-CCL3 expanded in colorectal, HNSCC, renal, HCC). The **c8-KLRC2 adaptive NK** subset is enriched in blood of colorectal and gastric cancer (Ro/e >1), uniquely expresses MHC class II genes, and patient-derived adaptive NK cells show higher functional gene expression and MHC class II by flow (HCC), indicating an activated state and enrichment of positive-regulation-of-immune-effector-process pathways.

### Analytical Toolkit Reported
AUCell signature scoring; SCENIC (grnboost2, new data); RNA velocity (velocyto/scVelo, dynamical mode, new data only); pseudotime; Ro/e tissue-preference ratios; hierarchical clustering of cancer types by subset proportions; cosine-distance blood comparisons; CellPhoneDB permutation LR testing; multiplex IF (OlyVIA/Halo v3.3); FACS for intracellular IL-15, granzyme B, perforin, CD158a/e, and MHC class II.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "pan_cancer_nk_atlas_tang2023",
    "action": "create",
    "title": "Pan-Cancer Human NK Cell Single-Cell Atlas (Tang 2023; 716 patients, 24 cancer types, 160,011 NK cells)",
    "cl_id": null,
    "parent": null,
    "notes": "Cohort context for Tang et al. 2023 Cell. 1,223 samples across tumor/adjacent/blood/lymph node plus 60 healthy donors; 11,963 newly generated NK cells (10x 5' v3); BBKNN + two-round Leiden; interactive portal pan-nk.cancer-pku.cn."
  },
  {
    "type": "assay",
    "id": "bbknn_batch_integration",
    "action": "create",
    "title": "BBKNN Batch-Effect Removal via k-Nearest-Neighbor Graph Construction (batch_key=patient, 40 PCs)",
    "cl_id": null,
    "parent": null,
    "notes": "Used by Tang 2023 to integrate 160,011 NK cells across patients before two-round Leiden clustering (res 1.0 then 0.6) and UMAP."
  },
  {
    "type": "assay",
    "id": "computational_cell_gating_scrna",
    "action": "create",
    "title": "Computational Cell-Type Gating in scRNA-seq (marker-based inclusion/exclusion, e.g. CD3- / NCAM1+ or KLRF1+ NK gating, Scrublet doublet filtering)",
    "cl_id": null,
    "parent": null,
    "notes": "Tang 2023 gates NK cells in silico as CD3- (CD3D/CD3G/CD3E) and NCAM1+ or KLRF1+; removes B/myeloid/epithelial clusters; Scrublet >0.3 discarded. Authors caveat bias across tissue/developmental states is unassessed."
  },
  {
    "type": "cell_identity",
    "id": "nk_cd56bright_cd16low",
    "action": "create",
    "title": "CD56bright CD16lo Immunoregulatory NK Cell Compartment (NCAM1hi FCGR3Alo; c1-GZMH, c2-IL-7R-RGS1lo, c3-CCL3, c4-IL-7R, c5-CREM)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "Pan-cancer compartment (Tang 2023), 5 subsets. GZMK exclusive to this compartment; IL18 + IL18R1 autocrine loop in c2/c4; XCL1/XCL2 for cDC1 recruitment; high KLRC1/NKG2A. NK precursors KIT-hi IL7R-hi = c4-IL-7R (tumor-enriched) and c2-IL-7R-RGS1lo (blood-enriched)."
  },
  {
    "type": "cell_identity",
    "id": "nk_cd56dim_cd16hi_cytotoxic",
    "action": "create",
    "title": "CD56dim CD16hi Cytotoxic NK Cell Compartment (FCGR3Ahi; 9 subsets incl. c1-IL-32, c2-CX3CR1, c4-NFKBIA, c5-MKI67, c6-DNAJB1, c7-NR4A3, c8-KLRC2)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "Dominant cytotoxic NK compartment in Tang 2023; PRF1/GZMB/GZMA/GZMH-high; mature subsets express KIR family, FCGR3A, B3GAT1 (CD57). Strongest myeloid interaction potential (CellPhoneDB)."
  },
  {
    "type": "cell_identity",
    "id": "nk_cd56bright_cd16hi_transitional",
    "action": "create",
    "title": "CD56bright CD16hi Hypomature/Transitional NK Cell (NCAM1hi FCGR3Ahi; lowest activating/inhibitory receptor scores)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "Rare pan-cancer intermediate between CD56bright CD16lo and CD56dim CD16hi; intermediate transcriptome, hypothesized analog of mouse CD27+CD11b+ NK; enriched in melanoma and leukemia (esp. AML), where hypomaturation links to worse survival. Authors caution it is rarely detectable by scRNA-seq."
  },
  {
    "type": "cell_identity",
    "id": "nk_tank_dnajb1_hsp40",
    "action": "create",
    "title": "Tumor-Associated NK (TaNK) Cell — CD56dim CD16hi c6-DNAJB1, DNAJB1+ HSPA1A(HSP40)+ Stress-High, Cytotoxicity-Low",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Terminal RNA-velocity state (Tang 2023); low GZMB/perforin, high CD158a(KIR2DL1)/CD158e(KIR3DL1); KLF6 and EGR3 regulons by SCENIC; NR4A1-high (vs NR4A2/3 in c7-NR4A3); PDCD1/CTLA4 barely expressed (not a direct ICB target). Validated by mIF/flow in liver cancer; high TaNK predicts poorer OS (TCGA) and ICB non-response."
  },
  {
    "type": "cell_identity",
    "id": "nk_klrc2_adaptive_mhc2",
    "action": "create",
    "title": "Adaptive NK Cell (KLRC2/NKG2C-hi c8-KLRC2; LAG3+ TIGIT+ MHC-II+)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Enriched in blood of colorectal and gastric cancer (Ro/e >1); uniquely expresses MHC class II genes; elevated functional genes confirmed by flow (HCC); activated state enriched for positive regulation of immune effector process."
  },
  {
    "type": "cell_identity",
    "id": "nk_proliferative_mki67",
    "action": "create",
    "title": "Proliferative NK Cell (c5-MKI67; MKI67+ STMN1+ CD56dim CD16hi)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Cycling CD56dim CD16hi NK subset in Tang 2023 pan-cancer atlas; MKI67 and STMN1 high."
  },
  {
    "type": "cell_identity",
    "id": "nk_cx3cr1_tissue_enriched",
    "action": "create",
    "title": "CX3CR1+ CD56dim CD16hi NK Cell (c2-CX3CR1; Pancreatic/Breast/Melanoma-Enriched)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Tumor-type-biased subset enriched in pancreatic, breast, and melanoma in Tang 2023."
  },
  {
    "type": "cell_identity",
    "id": "nk_nr4a3_adjacent_cytotoxic",
    "action": "create",
    "title": "NR4A3+ Highly Cytotoxic NK Cell (c7-NR4A3; Adjacent-Non-Tumor-Enriched, NR4A2/NR4A3-high)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Tang 2023 subset enriched in adjacent non-tumor tissue; high NR4A2/NR4A3 and highest cytotoxicity; frequencies decline from HNSCC/thyroid toward esophageal/nasopharyngeal. Reference comparator for TaNK NR4A1 expression."
  },
  {
    "type": "cell_identity",
    "id": "nk_nfkbia_inflammatory",
    "action": "create",
    "title": "NFKBIA+ Inflammatory NK Cell (c4-NFKBIA; Highest Inflammatory Score, CCL3/CCL4/CCL4L2-high)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56dim_cd16hi_cytotoxic",
    "notes": "Tang 2023 subset with highest inflammatory signature score among NK subsets; frequency declines from HNSCC/thyroid to esophageal/nasopharyngeal."
  },
  {
    "type": "cell_identity",
    "id": "nk_crem_xcl1_cdc1_recruiter",
    "action": "create",
    "title": "CREM+ NK Cell Subset (c5-CREM; XCL1/XCL2-high cDC1-recruiting; abundant in UCEC/BCC/ESCA)",
    "cl_id": "CL:0000623",
    "parent": "nk_cd56bright_cd16low",
    "notes": "Tang 2023 subset defining a cancer-type cluster (uterine corpus endometrial carcinoma, basal cell carcinoma, esophageal cancer). XCL1/XCL2 reduced in tumors of most cancers, implying attenuated cDC1 recruitment."
  },
  {
    "type": "feature",
    "id": "rgs1_tissue_infiltrating_nk_marker",
    "action": "create",
    "title": "RGS1 as Pan-Cancer Tissue-Infiltrating NK Marker (anti-correlated with KLF2/SELL; RGS1+CD69 highest AUC blood-vs-non-blood)",
    "cl_id": null,
    "parent": null,
    "notes": "RGS1 exclusive to tumor/adjacent NK, barely in blood; outperforms ITGA1, ITGAE, CXCR6 (poorly detected in scRNA-seq) and CD69 (blood-expressed). Whether RGS1 marks all tissue-entering or only resident NK is unresolved; chemotaxis-attenuation mechanism inferred."
  },
  {
    "type": "feature",
    "id": "lamp3_dc_il15_nectin2_nk_support_axis",
    "action": "create",
    "title": "LAMP3+ DC (mregDC)–NK IL-15/IL15R & NECTIN2–TIGIT Support Axis (Tumor-Associated IL-15 Loss)",
    "cl_id": null,
    "parent": null,
    "notes": "Tang 2023: LAMP3+ DCs are the strongest CellPhoneDB interactors of CD56dim CD16hi NK and express the highest IL15, PVRL2, PVR among immune cells; co-localize by mIF and correlate in TCGA. Tumor LAMP3+ DCs express less IL15 than adjacent; NK near LAMP3+ DCs show lower granzyme B (19 near vs 26 far)."
  },
  {
    "type": "feature",
    "id": "anxa1_nk_myeloid_suppression_axis",
    "action": "create",
    "title": "ANXA1+ NK → Myeloid ANXA1–FPR Axis (Macrophage CD86-low, TGFB-high)",
    "cl_id": null,
    "parent": null,
    "notes": "Tang 2023: ANXA1+ NK cells (enriched in TaNK) predicted to signal to myeloid cells; adjacent macrophages show lower CD86 and higher TGFbeta by mIF in HCC and lung cancer — putative suppression of pro-inflammatory macrophages."
  },
  {
    "type": "feature",
    "id": "tank_survival_icb_nonresponse_axis",
    "action": "create",
    "title": "TaNK (c6-DNAJB1) Abundance as Prognostic & Immunotherapy-Response Axis (poorer OS; enriched in ICB non-responders)",
    "cl_id": null,
    "parent": null,
    "notes": "Tang 2023: high TaNK signal = poorer overall survival (TCGA deep-learning deconvolution); higher TaNK proportions in ICB non-responders (breast, melanoma scRNA; bulk melanoma, lung, metastatic urothelial carcinoma). Caveat: not conditioned on other immune cell types."
  }
]
```