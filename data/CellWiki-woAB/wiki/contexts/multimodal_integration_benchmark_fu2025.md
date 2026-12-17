---
id: multimodal_integration_benchmark_fu2025
type: context
title: Single-Cell Multi-Modal Integration Benchmark (Fu 2025; 101 Datasets, 65 Methods, 6 Task Categories)
species: Homo sapiens
tissue: Multi-tissue
uberon_id: null
aliases: [Fu2025 integration benchmark, multimodal integration benchmark, scMultiome benchmark]
conditions: [benchmark, multi-modal-integration]
---

# Single-Cell Multi-Modal Integration Benchmark (Fu 2025)

> Computational benchmark of 65 single-cell integration methods (40 underlying algorithms) across 101 benchmark datasets, derived from 14 public multiomics studies (1,000–700,000 cells; 2–143 batches), spanning **6 task categories** and 4 modalities (scRNA, scATAC, ADT/protein, spatial). **Defines no new cell identities** — its KB value is the reference taxonomy of integration tasks, the technical caveat layer, and the anchor dataset contexts [r1].

## Spatial Compartments

- **Not a tissue atlas**: this page is a *computational* context; `Spatial Compartments` here indexes the **modality/task compartments** rather than anatomical niches [r1].
- **Paired compartment** — same cell measured in ≥2 modalities (17 scRNA+scATAC, 13 scRNA+ADT, 3 spatial) [r1].
- **Unpaired ("diagonal") compartment** — separate cells/batches per modality (14 scRNA+scATAC tasks) [r1].
- **Mosaic compartment** — mixed paired + unpaired cells in one task (8 scRNA+scATAC, 8 scRNA+ADT) [r1].
- **Spatial compartment** — subcellular-resolution multiomics, evaluated only in [[spatial_citeseq_benchmark]] [r1].

## Cell Roster

> The paper defines **no marker-based cell identities**. Roster entries below are the *benchmark dataset contexts* whose annotations drive scoring, not cell types.

### Benchmark anchor datasets
- [[bmmc_multiome_citeseq_benchmark]] — BMMC Multiome & BMMC CITE-seq; granularity-controlled (level-1 vs level-2) benchmarks [r1]
- [[share_seq_skin_benchmark]] — SHARE-seq skin; 344,592 ATAC peaks; high-dimensionality mosaic stress test [r1]
- [[spatial_citeseq_benchmark]] — spatial CITE-seq; one of only 3 spatial multiomics tasks [r1]

### Task categories & stated SOTA
- **Paired scRNA+scATAC (17 tasks)** — SOTA **Seurat v4 WNN** on biological conservation (best on BMMC p10, HSPC p10, 10x mouse brain; weaker on 10x PBMC); scMDC and scMVP also strong; batch removal best for Seurat v4, scDEC, scMVP [r1]
- **Paired scRNA+ADT (13 tasks)** — totalVI, Seurat v4 WNN, bindSC top on biological conservation; bindSC, scMDC, Seurat v4 WNN top on batch removal [r1]
- **Spatial multiomics (3 tasks)** — SOTA **SpatialGlue** on biological conservation but worse batch removal; STAligner strong on both in spatial CITE-seq [r1]
- **Unpaired scRNA+scATAC diagonal (14 tasks)** — SOTA **GLUE** (accuracy, alignment, robustness); runners-up MaxFuse, SIMBA, UnionCom [r1]
- **scRNA+scATAC mosaic (8 tasks)** — MultiVI, Seurat v5 Bridge, StabMap lead on usability/robustness; MIDAS strong on BMMC but fails on [[share_seq_skin_benchmark]] [r1]
- **scRNA+ADT mosaic (8 tasks)** — MIDAS and StabMap top embedding accuracy; on the CITE+RNA subset totalVI and MIDAS lead [r1]
- **Cross-modality imputation** — SOTA **MIDAS** in both mosaic tasks (see [[cross_modality_imputation_benchmark_metrics]]) [r1]

## Annotation Pitfalls

- **No new cell identities**: rank differences across datasets are dataset-driven; do not read a ranking as a cell-type claim [r1].
- **Tissue coverage is narrow**: only **immune, kidney, skin, brain** categories are represented — generalization to other tissues is untested [r1].
- **Batch labels withheld for fairness**: supplying optional batch labels improves most metrics (see [[integration_batch_label_supply_effect]]) [r1].
- **Unpaired tasks are bridged via gene activity matrices**, which do not scale to 500,000 cells (see [[gene_activity_matrix_requirement]]) [r1].
- **Unpaired/mosaic ground truth is manufactured**: cell matches are withheld then reused as gold standard (see [[pseudo_unpaired_benchmark_paradigm]]) [r1].
- **Batch-removal metrics are annotation-limited**: graph-output methods (e.g., Seurat v4 WNN) rely solely on graph iLISI when annotations are absent [r1].

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- **Scope guard**: this is a computational, not an atlas, context — `species`/`tissue` are recorded as `Homo sapiens` / `Multi-tissue` only to satisfy the context contract; the benchmark also contains mouse datasets (10x mouse brain, mouse skin) [r1].
- **Scale range**: 1,000–700,000 cells and 2–143 batches per dataset; scalability ceilings of individual methods are documented in [[integration_method_scalability_limits]] [r1].
- **Excluded methods**: scMM, DeepMAPS, GCN-SC, scVAEIT excluded from accuracy/robustness scoring for code usability [r1].
- **Modality dimensionality contrasts**: mRNA (thousands of genes) vs scATAC (hundreds of thousands of regions) vs ADT (tens–hundreds of antibodies) vs spatial [r1]; assay-level pages: [[multiome_10x]], [[cite_seq]], [[scatac_seq]].