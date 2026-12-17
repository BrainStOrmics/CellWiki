# Tabula Muris 2018 (Nature) — Dossier

## 1. Scope and Experimental Design

Tabula Muris is a **20-organ adult mouse whole-body single-cell transcriptomic survey** built from a single cohort of C57BL/6JN mice (3 female, 4 male; 10–15 weeks / ~3 months). All organs were harvested from the **same animals**, and organs were **perfused before dissociation**, a design choice that deliberately enables recovery of **tissue-resident immune populations** rather than perfusion-borne circulating cells.

- **Cells retained**: 100,605 (FACS 44,949; droplet 55,656).
- **Organs (20)**: aorta, bladder, bone marrow, brain (cerebellum, cortex, hippocampus, striatum), diaphragm, fat (brown, gonadal, mesenteric, subcutaneous), heart, kidney, large intestine, limb muscle, liver, lung, mammary gland, pancreas, skin, spleen, thymus, tongue, trachea.
- **Both sexes** represented in every organ (relevant to sex-dimorphic adipocyte/BAT subpopulations, e.g., brown-fat and mesenteric-fat adipocyte heterogeneity).
- **Data resources**: tabula-muris.ds.czbiohub.org (browser), Figshare (counts/metadata), GEO **GSE109774** (raw), GitHub (code).

The paper's central methodological claim is that **complementary assay design** (plate-based full-length + droplet 3′ counting) recovers both deep per-cell resolution (rare types, lowly expressed genes, isoform/variant resolution) and breadth (thousands of cells per organ, types missed by FACS). Cross-method comparisons show **Pearson r = 0.74–0.90** across 33 shared populations, and **cell-type proportion concordance r = 0.99** for spleen and kidney without marker-based pre-sorting — i.e. no systematic FACS bias.

---

## 2. Assays, QC, and Analytical Pipeline

| Layer | Specification |
|---|---|
| **Plate-based (FACS)** | Single-cell FACS index-sorted into 96-well plates; Smart-seq2-style full-length; ~814,488 reads/cell average; ≥50,000 reads cutoff; ~2× more genes/cell than droplet in bladder, liver, lung, mammary gland, trachea, tongue, spleen; libraries near saturation, so depth does not explain the gap |
| **Droplet** | 10x GemCode microfluidic 3′ end counting (3′ Gel Bead + V2 kit); ~7,709 UMIs/cell average; ≥1,000 UMI cutoff; 5,000 cells/sample/channel target |
| **QC** | ≥500 genes per cell; platform-specific read/UMI floors |
| **Normalization / feature selection** | Log-normalization; standardized log-dispersion ≥0.5 variable-gene threshold |
| **Clustering** | Seurat v2.2.1; PCA → shared nearest-neighbor graph → Louvain with resolution parameter; tSNE |
| **Annotation** | **Cluster-level**, not per-cell |
| **Controls absent** | No sample-size justification, **no randomization or blinding** (authors aware of all metadata) |

**Droplet-unique recoveries**: kidney mesangial cells, splenic dendritic cells and splenic NK cells — populations present in droplet but missed by plate-based FACS.

**Dissociation artifacts**: IEG/dissociation-associated transcripts are detectable in several organs (including limb muscle) but are **organ-specific in magnitude**; most organs show little activation, and the authors argue artifacts neither compromise cell-type identification nor cross-organ comparison.

---

## 3. Global Clustering: Cell-Type Identity Dominates Batch

Pooled FACS tSNE yields **54 clusters**, of which **25 contain cells from ≥5 organs**:

- **Clusters 3 and 48** — endothelial cells pooled across ≥5 organs.
- **Clusters 1 and 24** — mesenchymal/stromal cells across ≥4 organs.
- **Cluster 2** — B cells from fat, limb muscle, lung, spleen, marrow and liver, plus cells annotated leukocyte/lymphocyte from thymus, heart and limb muscle.

Heterogeneity scoring showed biologically coherent mixed-organ clusters score **low**, whereas cluster 53 (astrocytes admixed with epithelial cells, n random) displays the highest heterogeneity — an annotation warning sign. Because annotation was **cluster-level**, mis-annotation is confined to populations **<30 cells** (**<4% of the dataset**); the worked example is 10 thymus "leukocyte"-annotated cells inside the 2,379-cell endothelial cluster 3, which are *Pecam1*+ endothelium.

**Conclusion driving the cross-organ design**: cell-type identity is the dominant axis of variance; tissue-of-origin and dissociation are secondary. This is the empirical justification for assembling cross-organ "clusters" (aorta EC ≈ brain EC ≈ lung EC) and for treating the atlas as a **cell-type-first reference** rather than an organ-first one.

---

## 4. Collective T-Cell Analysis (5 clusters within FACS T cells)

| Cluster | Identity | Defining markers |
|---|---|---|
| **0** | Thymic V(D)J recombination; **uncommitted double-positive** | *Rag1*, *Rag2*, *Dntt* (TdT); *Cd4*+ *Cd8a*+ |
| **4** | **Proliferating thymic pre-T cells** (post-VDJ expansion) | cell-cycle program |
| **3** | **Cd5^high thymic T**, consistent with positive selection | *Cd5* high |
| **2** | Mostly **non-thymic, activated T cells** | *Il2ra*, *Il2rb*; **MHC class II *H2-Aa*, *H2-Ab1*** |
| **1** | **Mature T cells, primarily splenic** | canonical mature T program |

Clusters 1–3 are predominantly single-positive (*Cd4*+ or *Cd8a*+) mature T cells. **Cluster 2's MHC class II expression by adult mouse T cells** is a headline finding: MHC-II was previously considered restricted to professional APCs in mouse (though documented in human T cells). Because the analysis is on perfused organs, these are tissue-adjacent activated T, not simply blood contamination.

---

## 5. Transcription-Factor Framework (the paper's most transferable result)

- **1,016 TFs** are expressed somewhere in the atlas.
- **TF-only** hierarchical clustering of averaged per-cell-type profiles reproduces the cell-ontology dendrogram with **entanglement = 0.11**, outperforming cell-surface markers (**0.22**), RNA-splicing factors (**0.25**), and both combined (**0.34**).
- **136 TFs** suffice (random-forest variable selection) to define **all cell types across all organs**.
- Per-cell-type distinguishing TF sets range from **2 to 813 TFs** and are **not unique** to each type — i.e. a shared, combinatorial TF grammar rather than private marker codes.
- Published reprogramming cocktails are recapitulated by the data, and for **hepatocytes, satellite cells and oligodendrocytes**, published reprogramming TFs are the **top variables** segregating those types — meaning the atlas itself nominates new reprogramming factor sets.

---

## 6. Notable New Biology

1. **Potential new roles for *Neurog3*, *Hex3* and *Prss53* in adult pancreas** — adult pancreatic neurogenin-3 expression is unexpected outside embryogenesis and implies an ongoing endocrine-progenitor-like compartment.
2. **A *Chodl*-expressing population in limb muscle** — a novel marker-defined limb-muscle cell type.
3. **Transcriptional heterogeneity among brain endothelial cells** — in-vivo EC diversity within CNS vasculature.
4. **MHC class II expression by adult mouse T cells** (see §4).
5. **Organ-distinguishing transcription-factor sets** for the four cross-organ shared types (epithelial, endothelial, B, T), enabling systematic comparison of organ-specific regulatory programs within one cell type.

---

## 7. Cross-Organ Cell-Type Composition and Sex-Dimorphism Relevance

The most abundant populations captured by **both** methods are **epithelial cells and leukocytes**, but FACS captured broader cell-type diversity. Organ-level gene/UMI yield varies widely (bladder ~4,900 genes/cell FACS vs ~2,900 droplet vs ~900 microwell-seq; kidney ~1,400 FACS / ~1,900 droplet / ~500 microwell-seq), which is a **platform-by-organ confound** that must be controlled when comparing cell-type abundances across the atlas.

Both sexes are represented in every organ; the fat depot panel (brown, gonadal, mesenteric, subcutaneous) supports sex- and depot-stratified adipocyte subclustering — a gap this paper fills relative to earlier single-depot mouse adipocyte atlases, and the mouse analogue of the human hAd1–hAd7 taxonomy.

---

## 8. Method-Caveat Ledger (for downstream use)

- **Cluster-level annotation only** — singletons and <30-cell states are invisible; granular sub-states require re-clustering within organ.
- **Droplet vs FACS gene-detection gap** (~2× in seven organs) — do not interpret gene-count differences as biological.
- **No randomization/blinding**, no power calculation — the atlas is a descriptive reference, not powered for rare-state discovery.
- **Perfusion depletes circulating blood lineages** — an intended feature for resident-immune analysis, but means blood-associated states (e.g. circulating B/T) are under-represented.
- **Dissociation profiles are organ-specific**, so cross-organ DEG lists will contain organ-specific artifact structure.
- **Mixed-organ clusters are the design, not a defect** — cell-type identity dominates (clusters 1/2/3/24/48), but tissue-of-origin effects remain and require organ covariates in differential models.

---

```json entity-manifest
[
  {
    "type": "context",
    "id": "tabula_muris_2018_20_organ_mouse_atlas",
    "action": "create",
    "title": "Tabula Muris 20-Organ Adult Mouse Single-Cell Atlas (Schaum 2018; FACS + droplet, 100,605 cells, 3F/4M C57BL/6JN, perfused organs, GSE109774)",
    "cl_id": null,
    "parent": null,
    "notes": "Umbrella context page for the Nature 2018 Tabula Muris. Records: 20 organs from the same 7 mice; perfused organs enabling tissue-resident immune capture; dual assay (FACS plate-based full-length + 10x droplet 3'); 100,605 retained cells (44,949 FACS / 55,656 droplet); resources tabula-muris.ds.czbiohub.org, Figshare, GEO GSE109774; both sexes per organ; fat depots = brown, gonadal, mesenteric, subcutaneous."
  },
  {
    "type": "assay",
    "id": "tabula_muris_dual_facs_droplet_paired_platform",
    "action": "create",
    "title": "Tabula Muris Dual-Platform Design — FACS Plate-Based Full-Length + 10x Droplet 3' Counting on the Same Tissue",
    "cl_id": null,
    "parent": null,
    "notes": "Cross-method comparison: 33 shared populations, bulk profile Pearson r = 0.74-0.90; spleen and kidney cell-type proportion r = 0.99 without marker-based sorting; FACS ~814,488 reads/cell vs droplet ~7,709 UMIs/cell; FACS yields ~2x more genes/cell in bladder, liver, lung, mammary gland, trachea, tongue, spleen but comparable in heart and marrow (libraries near saturation); droplet uniquely recovers kidney mesangial cells and splenic DC/NK; QC >=500 genes, >=50,000 reads (FACS) or >=1,000 UMI (droplet); Seurat v2.2.1, log-dispersion 0.5 variable genes, Louvain + tSNE."
  },
  {
    "type": "cell_identity",
    "id": "tabula_muris_lec_chodl_limb_muscle",
    "action": "create",
    "title": "Lymphatic Endothelial Cell, Chodl+ (Novel Limb-Muscle Endothelial Population; Tabula Muris)",
    "cl_id": "CL:0002138",
    "parent": "endothelial_cell",
    "notes": "Newly reported in Tabula Muris 2018: a Chodl-expressing cell population found in limb muscle. Annotated here as lymphatic endothelial (Chodl is a canonical LEC gene); note the paper's own framing as a novel marker-defined limb-muscle population and that the parent endothelial_cell already hosts LYVE1+ and PROX1+ LEC children. Orthogonal to the human/mouse liver LEC2/eLTo and cardiac L-EC pages."
  },
  {
    "type": "cell_identity",
    "id": "tabula_muris_brain_endothelial_heterogeneous",
    "action": "create",
    "title": "Brain Endothelial Cell — Transcriptionally Heterogeneous In Vivo (Tabula Muris 20-Organ Survey)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "One of the paper's four explicit notable discoveries: transcriptional heterogeneity among brain endothelial cells in the 20-organ mouse survey. Container page for cross-organ EC comparison (Tabula Muris clusters 3 and 48, endothelial cells pooled from >=5 organs; cluster 3 n=2,379 with 10 mis-annotated thymus 'leukocyte' cells that are Pecam1+ endothelium). Distinct from the mouse embryonic brain EC subclusters (Cytl1+, Clu+, Fabp4+) already in the KB, which are developmental rather than adult whole-body."
  },
  {
    "type": "cell_identity",
    "id": "tabula_muris_endothelial_cell_crossorgan_cluster",
    "action": "create",
    "title": "Cross-Organ Endothelial Cell Cluster (Tabula Muris FACS Clusters 3 & 48; >=5 Organs)",
    "cl_id": "CL:0000115",
    "parent": "endothelial_cell",
    "notes": "Evidence that cell-type identity dominates tissue-of-origin in the 20-organ pooled FACS tSNE: endothelial cells from >=5 organs co-cluster (clusters 3 and 48). Useful as the empirical anchor for cross-organ EC aggregation pages. Contrast the mesenchymal/stromal analogue (clusters 1 and 24, >=4 organs) and the B-cell cross-organ cluster (cluster 2)."
  },
  {
    "type": "cell_identity",
    "id": "thymic_double_positive_rag_dntt_t_cell",
    "action": "create",
    "title": "Thymic Double-Positive Uncommitted T Cell (Rag1+ Rag2+ Dntt/TdT+; Cd4+ Cd8a+; Tabula Muris T-cell cluster 0)",
    "cl_id": "CL:0000809",
    "parent": "t_cell",
    "notes": "Cluster 0 of the collective 5-cluster FACS T-cell analysis: V(D)J recombination ongoing, Rag1/Rag2/Dntt (TdT) high, Cd4 and Cd8a co-expressed. Earliest stage on the Tabula Muris thymic T axis (cluster 0 -> cluster 4 proliferating pre-T -> cluster 3 Cd5-high positive selection -> clusters 1/2 mature)."
  },
  {
    "type": "cell_identity",
    "id": "thymic_pre_t_cell_proliferating_post_vdj",
    "action": "create",
    "title": "Proliferating Thymic Pre-T Cell (Post-V(D)J Expansion; Tabula Muris T-cell cluster 4)",
    "cl_id": "CL:0000893",
    "parent": "t_cell",
    "notes": "Cluster 4 of the Tabula Muris collective T-cell analysis: proliferating thymic pre-T cells representing the post-V(D)J-rearrangement expansion burst. Positioned between the Rag1/Rag2/Dntt+ double-positive cluster 0 and the Cd5-high (positive-selection-like) cluster 3. Links to the cell_cycle_program feature."
  },
  {
    "type": "cell_identity",
    "id": "thymic_cd5_high_positive_selection_t_cell",
    "action": "create",
    "title": "Cd5-high Thymic T Cell — Positive-Selection-Like State (Tabula Muris T-cell cluster 3)",
    "cl_id": "CL:0000809",
    "parent": "t_cell",
    "notes": "Cluster 3 of the Tabula Muris collective T-cell analysis, defined by high Cd5 and interpreted by the authors as consistent with positive selection. Predominantly single-positive (Cd4+ or Cd8a+) mature-differentiating thymocytes. Immune checkpoint relevance: Cd5 dosage tracks TCR signal strength."
  },
  {
    "type": "cell_identity",
    "id": "activated_t_cell_mhc_class_ii_expression",
    "action": "create",
    "title": "Activated Non-Thymic T Cell Expressing MHC Class II (H2-Aa+ H2-Ab1+ IL2RA/b-high; Tabula Muris T-cell cluster 2)",
    "cl_id": "CL:0000899",
    "parent": "t_cell",
    "notes": "Tabula Muris T-cell cluster 2: mostly non-thymic activated T cells with high-affinity IL-2 receptor (Il2ra, Il2rb) and MHC class II (H2-Aa, H2-Ab1) expression. Headline finding: MHC-II was thought restricted to professional APCs in mouse (already documented in human T cells). Tissue-resident rather than blood-derived because the survey used perfused organs. Cross-references feature mhc_class_ii_expression_activated_mouse_t_cell."
  },
  {
    "type": "cell_identity",
    "id": "mature_splenic_t_cell_resting",
    "action": "create",
    "title": "Mature Splenic T Cell (Resting/Non-Activated; Tabula Muris T-cell cluster 1)",
    "cl_id": "CL:0000898",
    "parent": "t_cell",
    "notes": "Cluster 1 of the Tabula Muris collective T-cell analysis: mature T cells, predominantly splenic, mostly single-positive Cd4+ or Cd8a+, non-activated (contrast cluster 2 with Il2ra/Il2rb + MHC-II). Serves as the naive/mature homeostatic anchor on the 5-cluster T axis."
  },
  {
    "type": "feature",
    "id": "mhc_class_ii_expression_activated_mouse_t_cell",
    "action": "create",
    "title": "MHC Class II Expression by Adult Mouse T Cells (H2-Aa/H2-Ab1; previously thought APC-restricted in mouse)",
    "cl_id": null,
    "parent": null,
    "notes": "One of the four explicit notable discoveries of Tabula Muris 2018. Adult mouse T cells (T-cell cluster 2, non-thymic, activated, Il2ra+/Il2rb+) express MHC class II H2-Aa and H2-Ab1. Previously held to be restricted to professional APCs in mouse (known in human T cells). Conceptually links to human CD8+ MHC-II predictive signature (HLA-DRA/DQA1/DQB1/CD74) in the KB; plausible caveat: could partly reflect ambient/APC-droplet admixture, but the authors report it as a finding in perfused, plate-based data."
  },
  {
    "type": "feature",
    "id": "transcription_factor_grammar_136_tf_atlas_entanglement",
    "action": "create",
    "title": "Transcription-Factor Grammar of Cell Types — 1,016 TFs Expressed, 136 TFs Suffice, Entanglement 0.11 vs 0.22 Surface Markers / 0.25 Splicing Factors",
    "cl_id": null,
    "parent": null,
    "notes": "Tabula Muris TF framework: 1,016 TFs expressed across the atlas; TF-only hierarchical clustering of averaged cell-type profiles reproduces the cell-ontology dendrogram with entanglement 0.11, vs 0.22 for cell-surface markers, 0.25 for RNA-splicing factors, 0.34 for both combined. Random-forest variable selection yields 136 TFs sufficient to define all cell types across all organs. Per-type distinguishing TF sets range 2-813 TFs and are not unique to each type. Published reprogramming cocktails are recapitulated, and for hepatocytes, satellite cells and oligodendrocytes the published reprogramming TFs are the top variables segregating those cell types."
  },
  {
    "type": "feature",
    "id": "tf_set_reprogramming_factor_nomination",
    "action": "create",
    "title": "TF-Set Nomination of New Cellular Reprogramming Schemes (published cocktails recovered; hepatocyte, satellite cell, oligodendrocyte top variables)",
    "cl_id": null,
    "parent": null,
    "notes": "Actionable corollary of the TF framework (feature tf_grammar child): the atlas recovers published reprogramming factor sets and identifies top-variable TFs for hepatocytes, satellite cells and oligodendrocytes, thereby nominating untested reprogramming cocktails. Reuse pattern: treat as a design heuristic for direct-conversion experiments; independent of tabula_muris_bone_marrow_satellite_cell-style identity pages."
  },
  {
    "type": "feature",
    "id": "tabula_muris_limb_muscle_chodl_novel_population",
    "action": "create",
    "title": "Chodl-Expressing Novel Cell Population in Limb Muscle",
    "cl_id": null,
    "parent": null,
    "notes": "Explicitly flagged as a novel / previously unreported expression phenomenon in Tabula Muris 2018. Paired cell-identity page: tabula_muris_lec_chodl_limb_muscle. Chodl is a canonical lymphatic endothelial marker in other contexts, so the finding also raises the question of unannotated limb-muscle lymphatics."
  },
  {
    "type": "feature",
    "id": "adult_pancreas_neurog3_hex3_prss53_novel_roles",
    "action": "create",
    "title": "Potential New Roles for Neurog3, Hex3 and Prss53 in Adult Pancreas",
    "cl_id": null,
    "parent": null,
    "notes": "Tabula Muris notable discovery. Adult pancreatic expression of Neurog3 (neurogenin-3) is unexpected given its canonical embryonic endocrine-progenitor role, implying a retained endocrine-progenitor-like or delta-cell-adjacent compartment; Hex3 and Prss53 likewise nominated. Cross-reference the KB's pancreatic islet alpha/beta/epsilon and pancreatic_ductal_cell_cftr pages when refining."
  },
  {
    "type": "feature",
    "id": "tabula_muris_celltype_identity_dominates_batch",
    "action": "create",
    "title": "Cell-Type Identity Dominates Batch, Tissue-of-Origin and Dissociation Effects (54 FACS clusters; 25 spanning >=5 organs; <4% mis-annotation)",
    "cl_id": null,
    "parent": null,
    "notes": "Central methodological claim. Pooled FACS tSNE: 54 clusters, 25 with cells from >=5 organs; endothelial in clusters 3 and 48 (>=5 organs), mesenchymal/stromal in clusters 1 and 24 (>=4 organs), B cells across fat, limb muscle, lung, spleen, marrow and liver in cluster 2. Heterogeneity scoring: coherent mixed-organ clusters score low; cluster 53 (astrocytes + epithelial) is the highest-heterogeneity warning case. Cluster-level annotation means mis-annotation limited to populations <30 cells (<4% of dataset); worked example: 10 thymus 'leukocyte'-annotated cells in cluster 3 (n=2,379) are Pecam1+ endothelium. Consequence: tissue-of-origin and dissociation are secondary axes, justifying cross-organ cell-type aggregation."
  },
  {
    "type": "feature",
    "id": "tabula_muris_gene_detection_platform_organ_confound",
    "action": "create",
    "title": "Platform-by-Organ Gene-Detection Confound (FACS ~2x droplet genes/cell in 7 organs, comparable in heart and marrow)",
    "cl_id": null,
    "parent": null,
    "notes": "Quantified detection gap that must be controlled in cross-organ comparisons: genes/cell differs by organ and platform — bladder ~4,900 FACS / ~2,900 droplet / ~900 microwell-seq; kidney ~1,400 FACS / ~1,900 droplet / ~500 microwell-seq. FACS yields ~2x droplet genes/cell in bladder, liver, lung, mammary gland, trachea, tongue and spleen, but is comparable in heart and marrow; authors argue sequencing depth is not the cause (libraries near saturation). Also records the dissection/artifact ledger: IEG and dissociation markers are organ-specific in magnitude and do not prevent cell-type identification; and the study had no sample-size justification, no randomization and no blinding."
  }
]
```