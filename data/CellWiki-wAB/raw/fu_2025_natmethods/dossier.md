# Dossier: Fu et al. (2025) — Benchmarking Single-Cell Multi-Modal Data Integrations

**Citation:** Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. *Nature Methods*. doi:10.1038/s41592-025-02737-9

## 1. Scope and Nature of the Work

This is a **computational benchmark paper**, not an atlas or annotation study. It systematically evaluates 65 integration methods (drawn from 40 underlying algorithms) across six multi-modal integration task categories, using 101 benchmark datasets derived from 14 public single-cell multiomics studies (1,000–700,000 cells; 2–143 batches). Crucially, **no new cell types, states, or marker genes are defined** — the paper operates at the level of dataset annotations and integration quality metrics. Its KB relevance is therefore as (a) a source of **assay/benchmark context**, (b) a source of **feature-level technical caveats** (GAM requirement, pseudo-unpaired paradigm, metric-validity rules, scalability ceilings), and (c) a set of **dataset-context entities** (BMMC Multiome, SHARE-seq skin, spatial CITE-seq, etc.).

## 2. Modalities, Data Classes, and Benchmark Design

Four modalities are covered: **DNA (scATAC-seq)**, **RNA (scRNA-seq)**, **protein (ADT/CITE-seq)**, and **spatial omics**. Dimensionality contrasts are explicit and mechanistically important: mRNA spans thousands of genes; scATAC spans hundreds of thousands of accessible regions with binary, sparse signal (non-zero ratio <0.5 at cell level, forcing AUPR over AUROC at cell level, with AUROC reserved for cell-type-level tasks); protein covers tens-to-hundreds of ADTs; spatial adds subcellular resolution.

Three data-class regimes structure the benchmark:

- **Paired** — same cell measured simultaneously (17 scRNA+scATAC tasks, 13 scRNA+ADT tasks, 3 spatial multiomics tasks).
- **Unpaired ("diagonal")** — separate batches/cells per modality (14 scRNA+scATAC tasks).
- **Mosaic** — mixture of paired and unpaired (8 scRNA+scATAC, 8 scRNA+ADT).

A key design innovation is the **pseudo-unpaired paradigm**: within paired datasets, all or part of the cell-match information is deliberately removed to simulate unpaired conditions, while retained matches serve as gold-standard ground truth for alignment accuracy (FOSCTTM, cell-match rate, cell-type-match at level 1/2). On the annotation side, **granularity is controlled**: BMMC Multiome and BMMC CITE-seq level-1 (broad) labels were derived from original level-2 (fine-grained) annotations so that methods are tested across annotation granularities — a design directly relevant to KB cell-identity hierarchy reasoning.

## 3. Task Categories and Stated Top Performers

The paper's headline conclusions are:

- **Paired scRNA+scATAC (SOTA: Seurat v4 WNN)** — best biological conservation across BMMC p10, HSPC p10, and 10x mouse brain (weaker on 10x PBMC); scMDC and scMVP also strong; batch removal best for Seurat v4, scDEC, scMVP; downsample-AUC robustness (Multigrate, scMVAE, Seurat v4 WNN).
- **Paired scRNA+ADT** — totalVI, Seurat v4 WNN, bindSC top on biological conservation; bindSC, scMDC, Seurat v4 WNN top on batch removal.
- **Spatial multiomics (SOTA: SpatialGlue)** — SpatialGlue beats Harmony and STAligner on biological conservation but is worse on batch removal; STAligner is strong on both when supplied only spatial coordinates + scRNA in spatial CITE-seq. The paper explicitly flags this evaluation as thin (few tools, few high-quality public spatial datasets) and notes it did **not** compare spatial vs non-spatial integration methods.
- **Unpaired scRNA+scATAC diagonal (SOTA: GLUE)** — top accuracy, cell alignment, and robustness; the **only method scalable to 500,000 cells**. Runners-up: MaxFuse, SIMBA, UnionCom. At 10% depth, GLUE, MaxFuse, and Seurat v3 CCA survive; downsample-AUC leaders are GLUE, Seurat v4 RPCA, bindSC.
- **scRNA+scATAC mosaic** — MultiVI, **Seurat v5 Bridge**, and StabMap lead on usability/robustness; MIDAS achieves high BMMC accuracy and robustness but **fails on SHARE-seq** (344,592 ATAC peaks — input-dimensionality failure).
- **scRNA+ADT mosaic** — MIDAS and StabMap top embedding accuracy; on the CITE+RNA subset, totalVI and MIDAS lead (StabMap, sciPENN also strong).
- **Cross-modality imputation (SOTA: MIDAS)** — best in both mosaic tasks (scATAC↔RNA, ADT↔RNA), comparable to paired imputation methods at 10% target-modality depth; beats totalVI, previously reported best in a 14-method comparison that lacked MIDAS. The paper caveats this conclusion as resting on only 6 methods.

## 4. Technical Caveats and Validity Rules (High KB Value)

- **GAM dependency**: 9/14 unpaired diagonal methods require an externally computed **gene activity matrix** to bridge modalities via shared genes. Both functions tested — Signac `GeneActivity` (gene body, fragment files) and Seurat `CreateGeneActivityMatrix` (promoter regions) — fail to scale to 500,000 cells (R object-length/resource limits), bottlenecking GAM-dependent tools.
- **Batch-label fairness**: batch labels were withheld as input for fairness; where optional (MultiVI, Multigrate for RNA+ATAC; totalVI, Multigrate, sciPENN for RNA+ADT), supplying them improved most metrics (e.g., totalVI graph iLISI 0.1→0.4, ARI 0.37→0.62; Multigrate iLISI 0.22→0.43, ARI 0.32→0.50; sciPENN unchanged).
- **Metric validity rules**: AUPR used when scATAC cell-level non-zero ratio <0.5; AUROC when >0.5 at cell-type level. MultiVI imputation (99.99% non-zero) could not use k-NN-smoothed ground truth; StabMap k-NN imputation evaluated against raw cell-level data.
- **Reproducibility**: deep generative models with fixed seeds (uniPort, MultiVI, Multigrate, SCALEX) are deterministic across runs; scDEC has the highest CV; SIMBA and MaxFuse (non-DL) fluctuate; MIDAS and scVAEIT exceed s.d. 0.05 on some metrics.
- **Scalability ceilings**: DCCA ≤5,000 cells; scMVAE ≤10,000 (GPU memory); scAI fails ≥50,000 (runtime); scVAEIT ~1,000 paired + 1,000 unpaired; MIDAS >10 h / 80 GB on largest RNA+ADT mosaic; StabMap ~2 min / 5 GB; Seurat v4 WNN and bindSC exceed 500 GB at 500,000 cells (RNA+ADT); Multigrate gradient explosion at 100k–500k; CiteFuse index error ≥50,000.
- **Exclusions**: scMM, DeepMAPS, GCN-SC, scVAEIT excluded from accuracy/robustness scoring due to code usability.
- **Bias caveats**: rankings vary by dataset; batch-removal metrics are limited without curated annotations (e.g., graph-output methods such as Seurat v4 WNN rely solely on graph iLISI).

## 5. Biological Context Coverage

Cell-type categories represented across benchmark datasets are limited and named at the tissue level: **immune, kidney, skin, brain**. Named benchmark datasets include **BMMC Multiome** (level-1/level-2 annotations), **BMMC CITE-seq**, **HSPC**, **10x mouse brain**, **10x PBMC**, **SHARE-seq skin**, and **spatial CITE-seq**. No marker-based cell identities are defined in this paper; the KB cell-identity catalog is untouched except as the target of downstream integration.

## 6. KB Integration Assessment

The existing catalog already holds the relevant modality assays (`scatac_seq`, `cite_seq`, `scrna_10x_3p`, `multiome_10x`, `visium_spatial`, `xenium_spatial`, `cosmx_spatial`). What is **missing** is the computational-integration layer: this benchmark paper defines no assay protocol of its own, but it establishes the reference taxonomy of integration tasks, the GAM bridge artifact, the pseudo-unpaired benchmarking paradigm, and the anchor dataset contexts (BMMC, SHARE-seq skin, spatial CITE-seq). The manifest below creates those context and feature pages and updates the two assay pages most directly implicated (CITE-seq/ADT and 10x Multiome) with benchmark-derived caveats.

```json entity-manifest
[
  {
    "type": "context",
    "id": "multimodal_integration_benchmark_fu2025",
    "action": "create",
    "title": "Single-Cell Multi-Modal Integration Benchmark (Fu 2025; 101 Datasets, 65 Methods, 6 Task Categories)",
    "cl_id": null,
    "parent": null,
    "notes": "Paper-level benchmark context: 14 public multiomics studies expanded to 101 benchmark datasets (1,000-700,000 cells; 2-143 batches), 65 methods from 40 algorithms across 6 tasks (17 paired RNA+ATAC, 13 paired RNA+ADT, 3 spatial, 14 unpaired diagonal, 8 RNA+ATAC mosaic, 8 RNA+ADT mosaic). SOTA: Seurat v4 WNN (paired RNA+ATAC), GLUE (unpaired diagonal), SpatialGlue (spatial), MIDAS (cross-modality imputation, 6-method subset caveat). Tissue coverage limited to immune, kidney, skin, brain. No new cell identities defined."
  },
  {
    "type": "context",
    "id": "bmmc_multiome_citeseq_benchmark",
    "action": "create",
    "title": "BMMC Multiome & BMMC CITE-seq Benchmark Datasets (10x Multiome / ADT, Level-1 & Level-2 Annotations)",
    "cl_id": null,
    "parent": null,
    "notes": "Bone marrow mononuclear cell reference datasets used in Fu 2025 as the primary granularity-controlled benchmarks: level-1 (broad) labels derived from original level-2 (fine-grained) annotations to test accuracy across annotation granularity. BMMC p10 is a reported high performer subset for Seurat v4 WNN. BMMC also the setting where MIDAS succeeded (10k paired + 10k unpaired) while failing on SHARE-seq. Immune-lineage context; no new cell identities defined."
  },
  {
    "type": "context",
    "id": "share_seq_skin_benchmark",
    "action": "create",
    "title": "SHARE-seq Skin Benchmark Dataset (344,592 ATAC Peaks; Mosaic RNA+ATAC Stress Test)",
    "cl_id": null,
    "parent": null,
    "notes": "Skin multiomics dataset in Fu 2025; the high-ATAC-dimensionality stress test (344,592 peaks) on which MIDAS fails despite strong BMMC performance -- the paper's explicit example of unresolved input-dimensionality effects. Skin is one of four tissue categories in the benchmark."
  },
  {
    "type": "context",
    "id": "spatial_citeseq_benchmark",
    "action": "create",
    "title": "Spatial CITE-seq Benchmark Dataset (Spatial Multiomics; STAligner & SpatialGlue Evaluation)",
    "cl_id": null,
    "parent": null,
    "notes": "The spatial CITE-seq dataset of Fu 2025, one of only 3 spatial multiomics tasks. STAligner performs strongly on both biological conservation and batch removal when supplied only spatial coordinates + scRNA; SpatialGlue wins on biological conservation but loses on batch removal. Paper caveats the spatial evaluation as thin (few tools, few public spatial datasets) and does not compare spatial vs non-spatial methods."
  },
  {
    "type": "feature",
    "id": "gene_activity_matrix_requirement",
    "action": "create",
    "title": "Gene Activity Matrix (GAM) Requirement for Unpaired scRNA+scATAC Integration",
    "cl_id": null,
    "parent": null,
    "notes": "9/14 unpaired scRNA+scATAC diagonal methods require an externally computed GAM to bridge modalities via shared genes. Functions tested: Signac GeneActivity (gene body, fragment files) and Seurat CreateGeneActivityMatrix (promoter regions). Neither scales to 500,000 cells (R object-length / resource limits), bottlenecking all GAM-dependent tools -- a central technical caveat from Fu 2025."
  },
  {
    "type": "feature",
    "id": "pseudo_unpaired_benchmark_paradigm",
    "action": "create",
    "title": "Pseudo-Unpaired Benchmarking Paradigm (Withheld Cell Matches as Alignment Gold Standard)",
    "cl_id": null,
    "parent": null,
    "notes": "Fu 2025 design in which all or part of the cell-match information in paired datasets is removed to simulate unpaired conditions, while retained matches serve as gold-standard ground truth for alignment accuracy (FOSCTTM, cell-match rate, cell-type-match at level 1/2). Enables fair scoring of diagonal/mosaic methods without external ground truth."
  },
  {
    "type": "feature",
    "id": "cross_modality_imputation_benchmark_metrics",
    "action": "create",
    "title": "Cross-Modality Imputation in Benchmark Integration: AUPR/AUROC Validity Rules & Sparsity Caveats",
    "cl_id": null,
    "parent": null,
    "notes": "Fu 2025 metric-validity rules: scATAC non-zero ratio <0.5 at cell level -> AUPR used; >0.5 at cell-type level -> AUROC used. MultiVI imputation (99.99% non-zero) could not be evaluated against k-NN-smoothed ground truth; StabMap k-NN imputation evaluated against raw cell-level data. MIDAS SOTA for imputation in both mosaic tasks, comparable to paired imputation methods at 10% target-modality depth, but the conclusion rests on a 6-method comparison."
  },
  {
    "type": "feature",
    "id": "integration_method_scalability_limits",
    "action": "create",
    "title": "Scalability Ceilings of Single-Cell Integration Methods (Cell-Count & Memory Limits)",
    "cl_id": null,
    "parent": null,
    "notes": "Fu 2025 reported ceilings: DCCA <=5,000 cells; scMVAE <=10,000 (GPU memory); scAI fails >=50,000 (runtime); scVAEIT ~1,000 paired + 1,000 unpaired; MIDAS >10 h / 80 GB on largest RNA+ADT mosaic; StabMap ~2 min / 5 GB; Seurat v4 WNN and bindSC exceed 500 GB at 500,000 cells (RNA+ADT); Multigrate gradient explosion at 100k-500k; CiteFuse index error >=50,000; GLUE is the only unpaired diagonal method scalable to 500,000 cells. scMM, DeepMAPS, GCN-SC, scVAEIT excluded for code usability."
  },
  {
    "type": "feature",
    "id": "integration_batch_label_supply_effect",
    "action": "create",
    "title": "Effect of Supplying Batch Labels on Integration Accuracy (Optional-Batch Methods)",
    "cl_id": null,
    "parent": null,
    "notes": "Fu 2025 withheld batch labels as input for fairness; where optional, supplying them improved most metrics: totalVI graph iLISI 0.1->0.4, ARI 0.37->0.62; Multigrate iLISI 0.22->0.43, ARI 0.32->0.50; sciPENN unchanged. Optional-batch methods: MultiVI, Multigrate (RNA+ATAC); totalVI, Multigrate, sciPENN (RNA+ADT). Also notes graph-output methods (e.g., Seurat v4 WNN) rely solely on graph iLISI when annotations are not curated."
  },
  {
    "type": "feature",
    "id": "annotation_granularity_level1_vs_level2",
    "action": "create",
    "title": "Annotation Granularity Control (Level-1 Broad vs Level-2 Fine Labels) in Integration Benchmarking",
    "cl_id": null,
    "parent": null,
    "notes": "Fu 2025 derived level-1 (broad) cell-type labels from original level-2 (fine-grained) annotations in BMMC Multiome and BMMC CITE-seq to test integration accuracy across annotation granularity levels. Directly relevant to KB cell-identity hierarchy depth: integration scores depend on the level at which 'cell-type-match' is scored."
  },
  {
    "type": "assay",
    "id": "cite_seq",
    "action": "update",
    "title": "CITE-seq / Antibody-Derived Tags (ADT)",
    "cl_id": null,
    "parent": null,
    "notes": "Update from Fu 2025: ADT modality has tens-to-hundreds of features (vs thousands of genes for RNA, hundreds of thousands of regions for scATAC); 13 paired scRNA+ADT and 8 mosaic scRNA+ADT benchmark tasks; totalVI, Seurat v4 WNN, bindSC top biological conservation, bindSC/scMDC/Seurat v4 WNN top batch removal; MIDAS SOTA for ADT<->RNA imputation; Seurat v4 WNN and bindSC exceed 500 GB at 500,000 cells in RNA+ADT mode."
  },
  {
    "type": "assay",
    "id": "multiome_10x",
    "action": "update",
    "title": "10x Multiome (Paired snRNA + scATAC)",
    "cl_id": null,
    "parent": null,
    "notes": "Update from Fu 2025: 17 paired scRNA+scATAC benchmark tasks; Seurat v4 WNN SOTA on biological conservation (best on BMMC p10, HSPC p10, 10x mouse brain; weaker on 10x PBMC); scATAC sparsity (non-zero ratio <0.5 at cell level) forces AUPR-based evaluation; ATAC peak dimensionality (e.g., SHARE-seq 344,592 peaks) can break otherwise strong methods (MIDAS); unpaired/diagonal analogues require GAM bridging with known scaling limits."
  },
  {
    "type": "assay",
    "id": "scatac_seq",
    "action": "update",
    "title": "Single-cell ATAC-seq (scATAC-seq)",
    "cl_id": null,
    "parent": null,
    "notes": "Update from Fu 2025: scATAC features are hundreds of thousands of binary accessible regions, far sparser than mRNA; cell-level non-zero ratio <0.5 (AUPR) vs cell-type-level >0.5 (AUROC) dictates metric choice; gene activity matrices (Signac GeneActivity gene-body, Seurat CreateGeneActivityMatrix promoter) are the standard cross-modality bridge but fail to scale to 500,000 cells."
  }
]
```