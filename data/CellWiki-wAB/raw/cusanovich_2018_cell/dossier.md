# Cusanovich et al. 2018 — A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility

## 1. Study Overview & Scope

Cusanovich et al. (2018, *Cell*) present the first **organism-wide in vivo chromatin-accessibility atlas** of an adult mammal. Using **sci-ATAC-seq** (single-cell combinatorial indexing ATAC-seq), they profile ~100,000 single nuclei from **13 adult mouse tissues / 17 samples** (8-week-old male C57BL/6J; 4 tissues replicated in a second mouse).

- **104,039** nuclei initially profiled → ~12% doublets/collisions removed → **81,173 cells** clustered.
- **436,206** accessible sites (master peak list) from ~3.9B read pairs.
- QC: per-cell minimum unique reads **656** (bone marrow replicate) to **1,734** (thymus); median unique reads/cell **8,743** (cerebellum) to **23,456** (prefrontal cortex). Nucleosomal banding scored by **FFT** (6,140 cells, 6%, excluded); ~48% (2,918) of poorly banded cells were from **testes** (sperm/progenitors, often X- or Y-only).
- **30 major Louvain clusters → iterative subclustering → 85 distinct chromatin-accessibility patterns.** 89% of 436,206 sites are DA (FDR 1%) in ≥1 cluster; 39% (167,981) cluster-restricted, 55% of those restricted to a single cluster.
- **69/85 clusters assigned to cell types** (51 by marker activity scores, 12 by classifier trained on marker-associated cells); 7 probable collisions/mixtures, 9 unknown.

**Key claim:** Chromatin accessibility captures both *cell-type identity* and *spatial/positional* and *developmental-trajectory* information, enabling cross-atlas label transfer to scRNA-seq and human-GWAS heritability enrichment at cell-type resolution.

---

## 2. Cicero Co-Accessibility & Gene Activity Scoring

- **4.4M co-accessibility connections** across clusters (median 39,502/cluster).
- Connection architecture: **50% distal–distal**, 37% distal–proximal, 11% proximal–proximal.
- **64% (232,766/362,293) of distal sites** linked to ≥1 promoter; **29% (69,071)** linked to a promoter in only *one* cluster; mean **4.9 distal sites / promoter / cluster**.
- Cicero-based **gene activity scores correlate better with expression than promoter accessibility alone**, and GO/MPO enrichments derived from activity scores drive cluster annotation. This is the paper's core methodological argument: distal regulatory wiring, not promoter accessibility, carries cell-type specificity.

---

## 3. Assay- and Marker-Defined Cell Types (representative)

| Cluster | Tissue bias | Evidence |
|---|---|---|
| **7** | 97% heart-derived, likely **cardiomyocytes** (53% of heart cells) | marker activity |
| **3** | 99% liver-derived, likely **hepatocytes** (91% of liver cells) | lipid-metabolism GO; strongest LDL/HDL/triglyceride heritability |
| **13.1** | **erythroblasts** | *Hbb-b1/Hbb-b2* promoter accessibility |
| **12.2** | **regulatory T cells** | site/gene specificity scores |
| **12.3** | **NK cells** | site/gene specificity scores |
| **12.5** | T-cell development | fewest DA sites (359); **GATA3** motif highly influential |
| **Endothelial re-clustering (9 subclusters)** | 9/9 tissue-biased (>50% one tissue; 5/9 >90%) | venous-like (**Flt4, EphB4**) vs arterial-like (**Heyl**, Notch-downstream); brain/kidney endothelium mostly separate; lung/liver split across 2, heart across 3 |
| **Monocyte/macrophage/DC (6 clusters)** | shared across tissues (unlike endothelium) | **alveolar macrophage**: lung-exclusive, *Pparg*-hi; **microglia**: brain-exclusive, *Sall1*-hi; **monocytes**: mostly bone marrow, *Cd24a*/*Vegfa*/*Cd62*; **macrophages**: heart/liver/kidney, *Mertk* |

**Caveat noted by the authors:** Flt4/EphB4 may also mark adult capillaries (Partanen 2000; Taylor 2007) — a marker-specificity caution for arterial/venous assignments.

---

## 4. Spatial / Positional Heterogeneity in Chromatin

- **Prefrontal cortex:** excitatory neurons vs interneurons separated from glia, microglia, endothelium. Excitatory neurons show a **laminar gradient along the cluster axis**: *Cux2*-linked elements accessible at the "top" (layers II–IV); *Foxp2* at the "bottom" (layer VI). Interneurons: both express *Slc32a1*; only one subset also carries **MafB/Lhx5** (medial ganglionic eminence identity).
- **Kidney:** clusters organize along a **glomerulus → collecting duct axis**, mirroring spatial scRNA-seq zonation (Der et al. 2017; Park et al. 2018). Single-cell-type renal genes are accessible in only one cluster.

This establishes that **chromatin accessibility is a positional/zonational readout** in addition to a cell-identity readout.

---

## 5. Bone-Marrow Hematopoiesis Trajectory (Monocle 2)

- Root + **5 branches (F1–F5)** inferred from bone-marrow cells.
- **Enhancer-set enrichment:** erythroid enhancers → F4; lymphoid → F2; myeloid → F5 (plus F1, F3), modestly at root.
- **Lineage markers** (activity ~0 at root, rising on one branch): *Cd3e*, *Cd19*, *Hbb-b1*, *Cd11b/Itgam*. Progenitor marker **Cd34** is high at root and drops to ~0 at termini except F1.
- Tentative branch assignments: **B cells (F2), T cells (F3), erythrocytes (F4), monocytes (F5)**.
- **Neutrophils** (~37% of marrow expected, *Elane*) were **not identified** — plausibly fragile nuclei lost during FACS sorting (a sampling caveat).
- **β-globin LCR (HS1–6):** Cicero links grow along the erythroid branch (F4) with adult *Hbb-b1/Hbb-b2*, 3′HS1 and −62/60 and −85 HS elements; **fetal/embryonic globins are not linked**; weak LCR links appear in lymphoid/myeloid — demonstrating **erythroid-specific, developmental-stage-restricted enhancer–promoter wiring** directly from regulatory topology.

---

## 6. Transcriptional / TF "Grammar" via Basset CNN

- A **Basset CNN** was trained per 85 clusters (600 first-layer filters; **278 assigned to known motifs** via TomTom); filter ablation/importance + per-cell aggregate motif scores used.
- **MEF2** filter influential in cardiomyocytes, neurons, hematopoietic progenitors; **PPAR** filter in hepatocytes, enterocytes, kidney epithelium; a **novel broadly influential filter** dominates everywhere except non-cerebellar neurons, sperm, and others.
- Result: a small set of TF-motif filters accounts for much of cell-type-specific accessibility — a motif-level "grammar" aligned with the expression TF grammar from Tabula Muris (see KB `transcription_factor_grammar_136_tf_atlas_entanglement`).

---

## 7. Cross-Atlas Integration with scRNA-seq

- PCA on combined **scRNA-seq expression + sci-ATAC gene activity scores**, with **KNN label transfer** from scRNA-seq atlases (Han et al. 2018; Tabula Muris).
- Good concordance for many tissues, but **unreliable for class-imbalanced tissues** (e.g., thymus) and for cell types absent from one dataset.
- **Cell-type proportions discordant across studies** (concordant in kidney; poor in lung and brain even between two scRNA-seq studies).
- Specific label mismatches: podocytes/endothelium ↔ "stromal cells" (Han); collecting duct ↔ "epithelial cells" (Han).

---

## 8. Human GWAS Heritability Enrichment (LDSC on Ortholog Lifts)

**32 curated phenotypes:** 55/85 clusters enriched for ≥1; 28/32 enriched in ≥1 cell type. Autoimmune (lupus, celiac, Crohn's) → **leukocytes**; neurological (bipolar, educational attainment, schizophrenia) → **neurons**; enrichments were *mostly absent in bulk-tissue peak sets*, demonstrating the value of cell-resolution cCREs.

Notable cell-type hits:
- **IgA deficiency** → T cell clusters.
- **Bipolar disorder** → strongest in **excitatory neurons** (multiple neuronal clusters).
- **Alzheimer's disease** → **not neurons**; strongest in **microglia** (≈ monocyte/macrophage cluster 6).
- **UK Biobank (405 traits, N_eff ≥ 5,000, h² ≥ 0.01):** 273 traits enriched in ≥1 cell type; 74/85 clusters enriched for ≥1 trait. **BMI/body size → brain cell types**; **asthma and allergic rhinitis → T cell subsets 12.1/12.2**; **heart attack → liver endothelial cluster 25.3 only**; **gout → kidney proximal tubule**.

---

## 9. Tissue Coverage & Explicit Caveats

- Post-filtering cell yield ranged **2,278 (cerebellum) to 9,996 (lung)**.
- **Isolation protocol not robust for pancreas and skeletal muscle**; intestinal sci-ATAC-seq yielded little expected biological variation (only one likely enterocyte cluster).
- Single-cell data sparse → analyses rely on **pseudo-bulk per cell type**, so only **common cell types are powered**; rare types underpowered. Labels are explicitly **preliminary / resolution-dependent**.
- Resource: `atlas.gs.washington.edu/mouse-atac`.

---

## 10. Relation to Existing KB

- **Assay backbone already present:** `sci_atac_seq_polyploid_nucleus_workflow` (sci-ATAC-seq combinatorial indexing) — reused; this paper is the organism-wide application.
- **Existing cross-atlas/annotation features** (`snrna_scrna_identity_concordance_benchmark`, `pseudo_unpaired_benchmark_paradigm`) are precedent for cross-modality label transfer but not equivalent to this atlas's KNN-based ATAC→RNA label transfer.
- **TF grammar** overlaps `transcription_factor_grammar_136_tf_atlas_entanglement` (motif-level analog here, but at ATAC-filter level).
- **New entities needed:** the sci-ATAC mouse atlas context itself (**context**), the chromatin-state cell identities that are tissue-restricted (cardiomyocyte / hepatocyte / erythroblast clusters anchored by marker activity), the monocyte/macrophage/DC chromatin partitions including microglia, the tissue-biased endothelial chromatin states (including arterial/venous chromatin axis and heart-attack–enriched liver endothelial cluster), the bone-marrow pseudotime hematopoiesis trajectory, the β-globin LCR developmental enhancer wiring, the PF cortical laminar chromatin gradient, the kidney zonal chromatin axis, and the LDSC cell-type heritability enrichment assay.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "sci_atac_mouse_cell_atlas_cusanovich2018",
    "action": "create",
    "title": "Mouse In Vivo Chromatin Accessibility Atlas — sci-ATAC-seq (Cusanovich 2018; 81,173 nuclei, 13 tissues, 85 chromatin patterns)",
    "cl_id": null,
    "parent": null,
    "notes": "Organism-wide sci-ATAC-seq atlas of 13 adult mouse tissues / 17 samples (81,173 nuclei after doublet removal; 436,206 accessible sites; 85 Louvain-subclustered chromatin patterns; 69/85 assigned). Anchor context for all new chromatin-state entities; resource atlas.gs.washington.edu/mouse-atac. Complements existing assay `sci_atac_seq_polyploid_nucleus_workflow`."
  },
  {
    "type": "cell_identity",
    "id": "cardiomyocyte_chromatin_atac_heart_cluster7",
    "action": "create",
    "title": "Cardiomyocyte Chromatin State — Heart-Exclusive Cluster 7 (97% heart-derived; MEF2-filter-influential)",
    "cl_id": "CL:0000746",
    "parent": "cardiomyocyte",
    "notes": "Largest heart chromatin cluster (53% of heart cells); marker-activity defined; MEF2 CNN filter highly influential across myocardial states. MEF2 also influential in neurons and hematopoietic progenitors."
  },
  {
    "type": "cell_identity",
    "id": "hepatocyte_chromatin_atac_liver_cluster3",
    "action": "create",
    "title": "Hepatocyte Chromatin State — Liver-Exclusive Cluster 3 (99% liver-derived; lipid-metabolism GO; strongest LDL/HDL/TG heritability)",
    "cl_id": "CL:0000182",
    "parent": "hepatocyte",
    "notes": "91% of liver cells in cluster 3; PPAR-motif filter influential; strongest heritability enrichment for LDL/HDL/triglyceride traits. Partner to `hepatocyte_lsec_cozonation_scavenger_module` (zonation framing from liver-specific atlases)."
  },
  {
    "type": "cell_identity",
    "id": "erythroblast_chromatin_atac_beta_globin_cluster13",
    "action": "create",
    "title": "Erythroblast Chromatin State — β-Globin Promoter-Accessible Cluster 13.1",
    "cl_id": "CL:0000765",
    "parent": "erythroblast_fetal_haemoglobin_switch",
    "notes": "Identified by Hbb-b1/Hbb-b2 promoter accessibility; the adult erythroid chromatin state to which the β-globin LCR (HS1–6) Cicero links wire along bone-marrow branch F4 (see feature `beta_globin_lcr_developmental_enhancer_wiring`)."
  },
  {
    "type": "cell_identity",
    "id": "regulatory_t_cell_chromatin_atac_cluster12_2",
    "action": "create",
    "title": "Regulatory T Cell Chromatin State — T/NK Cluster 12.2 (site/gene specificity scores)",
    "cl_id": "CL:0000815",
    "parent": "cd4_treg",
    "notes": "Subdivision of the lymphoid cluster 12 by site/gene specificity; sister cluster 12.3 = NK, 12.5 = T-cell development (fewest DA sites, 359; GATA3 motif highly influential). Hematopoietic ATAC counterpart to snATAC Treg states (e.g. `regulatory_t_cell_foxp3_chromatin`)."
  },
  {
    "type": "cell_identity",
    "id": "nk_cell_chromatin_atac_cluster12_3",
    "action": "create",
    "title": "NK Cell Chromatin State — T/NK Cluster 12.3 (site/gene specificity scores)",
    "cl_id": "CL:0000623",
    "parent": "nk_cell",
    "notes": "Subcluster of 12 resolved by site/gene specificity scores; NK chromatin partition distinct from 12.2 Treg and 12.5 T-cell-development state."
  },
  {
    "type": "cell_identity",
    "id": "t_cell_development_chromatin_atac_cluster12_5_gata3",
    "action": "create",
    "title": "T-Cell Development Chromatin State — Cluster 12.5 (fewest DA sites; GATA3 motif highly influential)",
    "cl_id": "CL:0000827",
    "parent": "early_lymphoid_t_lymphocyte_gata3",
    "notes": "GATA3-motif dominance and minimal DA-site count (359) identify this as an immature/thymic T-program chromatin state; convergence point with `early_lymphoid_t_lymphocyte_gata3` and Tabula Muris thymic clusters 0/3/4."
  },
  {
    "type": "cell_identity",
    "id": "alveolar_macrophage_chromatin_atac_pparg",
    "action": "create",
    "title": "Alveolar Macrophage Chromatin State — Lung-Exclusive, PPARG-Activity-High",
    "cl_id": "CL:0000583",
    "parent": "alveolar_macrophage_cd69_resident",
    "notes": "Lung-exclusive macrophage chromatin cluster defined by high Pparg activity; atlas demonstrates myeloid chromatin profiles are largely tissue-shared EXCEPT alveolar macrophage (Pparg) and microglia (Sall1) — a specificity contrast to endothelium."
  },
  {
    "type": "cell_identity",
    "id": "microglia_chromatin_atac_sall1_brain_exclusive",
    "action": "create",
    "title": "Microglia Chromatin State — Brain-Exclusive, SALL1-Activity-High (AD heritability-enriched cluster 6)",
    "cl_id": "CL:0000129",
    "parent": "microglia",
    "notes": "Brain-exclusive myeloid chromatin cluster with Sall1 accessibility (Lavin et al. 2014); strongest Alzheimer's disease LDSC heritability enrichment among 85 clusters (NOT neurons). Converges with `microglia_ad_pd_risk_element_spi1` and `microglial_spi1_spi1_motif_pd_ad_risk_axis`."
  },
  {
    "type": "cell_identity",
    "id": "monocyte_chromatin_atac_bone_marrow",
    "action": "create",
    "title": "Monocyte Chromatin State — Mostly Bone-Marrow-Derived (Cd24a, Vegfa, Cd62-accessible)",
    "cl_id": "CL:0000576",
    "parent": "monocyte",
    "notes": "One of 6 myeloid chromatin clusters; source-tissue enrichment bone marrow; monocyte chromatin is tissue-shared rather than tissue-specialized (contrast with endothelium)."
  },
  {
    "type": "cell_identity",
    "id": "tissue_macrophage_chromatin_atac_heart_liver_kidney_mertk",
    "action": "create",
    "title": "Tissue Macrophage Chromatin State — Heart/Liver/Kidney, MERTK-Accessible",
    "cl_id": "CL:0000235",
    "parent": "macrophage",
    "notes": "Macrophage chromatin cluster spanning heart, liver and kidney with Mertk accessibility; proportion of heart/liver/kidney-derived cells far exceeds lung/brain specialization, reinforcing the tissue-shared myeloid finding."
  },
  {
    "type": "cell_identity",
    "id": "arterial_venous_endothelial_chromatin_axis_atac",
    "action": "create",
    "title": "Arterial–Venous Endothelial Chromatin Axis (Heyl/Notch-downstream arterial vs Flt4/EphB4 venous; 9 tissue-biased EC subclusters)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Re-clustering of the endothelial cluster yields 9 subclusters, all tissue-biased (>50% one tissue; 5/9 >90%). Venous-like (Flt4, EphB4 activity) vs arterial-like (Heyl, Notch-downstream) axis; brain and kidney endothelium separately resolved; lung/liver split across 2, heart across 3. CAVEAT noted by authors: Flt4/EphB4 may also mark adult capillaries (Partanen 2000; Taylor 2007)."
  },
  {
    "type": "cell_identity",
    "id": "liver_endothelial_chromatin_cluster25_3_heart_attack",
    "action": "create",
    "title": "Liver Endothelial Chromatin Cluster 25.3 — Sole Heart-Attack (MI) Heritability-Enriched Cluster",
    "cl_id": "CL:0000115",
    "parent": "lssec_clec4g_lyve1",
    "notes": "Of the UK Biobank heart-attack trait (405-trait scan), only liver endothelial subcluster 25.3 showed heritability enrichment — a striking tissue-endothelial rather than cardiac-myocyte attribution requiring follow-up."
  },
  {
    "type": "cell_identity",
    "id": "proximal_tubule_chromatin_cluster_gout_atac",
    "action": "create",
    "title": "Kidney Proximal Tubule Chromatin State — Gout-Heritability-Enriched Cluster (Glomerulus→Collecting-Duct Landscape)",
    "cl_id": "CL:0002306",
    "parent": "kidney_proximal_tubule_s1_s2_s3",
    "notes": "Gout heritability enrichment localizes specifically to proximal tubule; kidney clusters organize chromatically along a glomerulus → collecting duct axis mirroring spatial scRNA-seq (Der et al. 2017; Park et al. 2018). Single-cell-type renal gene accessibility is restricted to a single cluster."
  },
  {
    "type": "feature",
    "id": "beta_globin_lcr_developmental_enhancer_wiring",
    "action": "create",
    "title": "β-Globin LCR (HS1–6) Developmental Enhancer Wiring Along Erythroid Pseudotime Branch F4",
    "cl_id": null,
    "parent": null,
    "notes": "Cicero co-accessibility links between HS1–6 and adult Hbb-b1/Hbb-b2, 3'HS1, −62/60 and −85 hypersensitive sites grow progressively along erythroid branch F4; fetal/embryonic globins are NOT linked; weak LCR links appear in lymphoid/myeloid. Demonstrates developmental-stage-specific enhancer–promoter topology from single-cell ATAC; complement to `fetal_haemoglobin_gower_to_fetal_switch`."
  },
  {
    "type": "feature",
    "id": "pseudotime_enhancer_branch_hematopoiesis_f1_f5",
    "action": "create",
    "title": "Bone-Marrow Pseudotime Branch Enhancer Sets (F1–F5; Erythroid F4 / Lymphoid F2 / Myeloid F5+F1+F3)",
    "cl_id": null,
    "parent": null,
    "notes": "Monocle 2 pseudotime on marrow cells gives root + 5 branches: erythroid enhancers enrich to F4; lymphoid to F2; myeloid to F5 (modestly also F1, F3) and at root. Cd3e/Cd19/Hbb-b1/Itgam activity rise on single branches; Cd34 high at root, drops to ~0 at termini except F1. Tentative assignments: B=F2, T=F3, erythrocytes=F4, monocytes=F5. Neutrophils (Elane; ~37% of marrow expected) absent — likely fragile-nuclei FACS loss."
  },
  {
    "type": "feature",
    "id": "pfc_excitatory_laminar_chromatin_gradient_cux2_foxp2",
    "action": "create",
    "title": "Prefrontal-Cortex Excitatory-Neuron Laminar Chromatin Gradient — Cux2 (Layers II–IV) vs Foxp2 (Layer VI)",
    "cl_id": null,
    "parent": null,
    "notes": "sci-ATAC separates excitatory neurons, interneurons, glia, microglia and endothelium; excitatory neurons an axis where Cux2-linked elements are accessible at one pole and Foxp2 at the other. Interneurons: Slc32a1 shared, but only one subset carries MafB/Lhx5 (MGE identity). Complement to Cortical scRNA laminar gradients in KB."
  },
  {
    "type": "feature",
    "id": "kidney_glomerulus_collecting_duct_chromatin_axis",
    "action": "create",
    "title": "Kidney Glomerulus → Collecting-Duct Chromatin Zonation Axis (mirroring spatial scRNA-seq)",
    "cl_id": null,
    "parent": null,
    "notes": "Kidney chromatin clusters organize along a glomerulus → collecting-duct axis (Der et al. 2017; Park et al. 2018). Single-cell-type renal genes are accessible in only one cluster (e.g. gout-enrichment in proximal tubule). Demonstrates chromatin zonality mirrors anatomical position."
  },
  {
    "type": "feature",
    "id": "tissue_biased_endothelium_chromatin_specialization",
    "action": "create",
    "title": "Tissue-Biased Endothelial Chromatin Specialization (9/9 EC subclusters tissue-biased; 5/9 >90% one tissue)",
    "cl_id": null,
    "parent": null,
    "notes": "Endothelial re-clustering yields 9 tissue-biased subclusters, with brain and kidney endothelium cleanly separate; lung/liver split across 2 and heart across 3 subclusters. Contrasts sharply with myeloid chromatin which is largely tissue-shared (except alveolar macrophage and microglia). Arterial (Heyl, Notch) vs venous (Flt4, EphB4) axis runs across. Authors caution Flt4/EphB4 also mark adult capillaries."
  },
  {
    "type": "feature",
    "id": "ldsc_cell_type_heritability_enrichment_gwas_lift",
    "action": "create",
    "title": "LDSC Cell-Type Heritability Enrichment of Human GWAS on Sci-ATAC Mouse Ortholog Lifts (32 curated traits; 405 UK Biobank traits)",
    "cl_id": null,
    "parent": null,
    "notes": "Method: LDSC stratified heritability on 436,206 mouse peaks lifted to human orthologs. 32 curated traits: 55/85 clusters enriched for ≥1, 28/32 enriched at ≥1 cell type. Autoimmune → leukocytes; neurological/psychiatric (bipolar, EA, SCZ) → neurons; AD → microglia (not neurons); UK Biobank scan (405 traits, N_eff≥5k, h²≥0.01) found 273 traits enriched in ≥1 cell type and 74/85 clusters driving ≥1 trait. Enrichments largely absent in bulk-tissue peak sets. Related KB: `cell_type_stratified_ldsc_gwas_enrichment`, `t1d_gwas_ccre_cell_type_enrichment_lymphocyte`."
  },
  {
    "type": "assay",
    "id": "cicero_coaccessibility_gene_activity_atac",
    "action": "create",
    "title": "Cicero Co-Accessibility & Gene Activity Score Workflow (4.4M connections; promoter-linked distal regulatory wiring)",
    "cl_id": null,
    "parent": null,
    "notes": "Cicero co-accessibility over 436,206 sites (4.4M connections; median 39,502/cluster; 50% distal–distal / 37% distal–proximal / 11% proximal–proximal; 64% of distal sites promoter-linked; 29% linked to promoter in only one cluster). Gene activity scores built from promoter+linked-cis-elements correlate better with expression than promoter accessibility alone; GO/MPO enrichments derived from activity scores. Core methodology of Cusanovich 2018."
  },
  {
    "type": "assay",
    "id": "basset_cnn_tf_motif_filter_grammar_per_cluster",
    "action": "create",
    "title": "Per-Cluster Basset CNN TF-Motif Filter Grammar (600 filters; 278 assigned motifs via TomTom; filter ablation)",
    "cl_id": null,
    "parent": null,
    "notes": "Train a Basset CNN per each of 85 clusters; 600 first-layer filters; 278 assigned to known motifs (TomTom); filter ablation/importance + per-cell aggregate motif scores. Findings: MEF2 filter influential in cardiomyocytes, neurons, hematopoietic progenitors; PPAR in hepatocytes, enterocytes, kidney epithelium; a novel broadly influential filter everywhere except non-cerebellar neurons and sperm. Motif-level analog to `transcription_factor_grammar_136_tf_atlas_entanglement`."
  },
  {
    "type": "assay",
    "id": "scatac_scrna_knn_label_transfer_integration",
    "action": "create",
    "title": "Sci-ATAC → scRNA-seq KNN Label Transfer (PCA on combined expression + gene activity scores)",
    "cl_id": null,
    "parent": null,
    "notes": "Combine scRNA-seq expression with sci-ATAC gene activity scores, PCA, KNN label transfer (scRNA references: Han et al. 2018; Tabula Muris 2017). Good concordance for many tissues; unreliable for class-imbalanced tissues (e.g. thymus) and cell types absent from one reference. Proportions discordant across studies (concordant in kidney; poor in lung/brain). Discrepant labels: podocytes/endothelium ↔ 'stromal cells' (Han), collecting duct ↔ 'epithelial cells'. Related: `snrna_scrna_identity_concordance_benchmark`, `pseudo_unpaired_benchmark_paradigm`."
  },
  {
    "type": "assay",
    "id": "fft_nucleosomal_banding_qc_sciatac",
    "action": "create",
    "title": "FFT Nucleosomal-Banding QC for sci-ATAC-seq (6,140 cells / 6% excluded; 48% of fails from testes)",
    "cl_id": null,
    "parent": null,
    "notes": "Fast-Fourier-transform scoring of nucleosomal banding quality; applied across 100,000 nuclei. ~6% of cells excluded as poorly-banded; ~48% (2,918) of poorly-banded cells from testes, often X- or Y-only (sperm/progenitors). Per-cell min unique reads 656 (BM) to 1,734 (thymus); median 8,743 (cerebellum) to 23,456 (prefrontal cortex). Logged caveat: neutrophil (Elane+) absence from bone marrow is 'possibly fragile nuclei lost during FACS'."
  }
]
```