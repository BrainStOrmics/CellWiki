---
id: share_seq_skin_benchmark
type: context
title: SHARE-seq Skin Benchmark Dataset (344,592 ATAC Peaks; Mosaic RNA+ATAC Stress Test)
species: Homo sapiens
tissue: Skin
uberon_id: UBERON:0002097
aliases: [SHARE-seq skin, SHARE-seq mouse skin, skin mosaic benchmark]
conditions: [benchmark, normal]
---

# SHARE-seq Skin Benchmark Dataset

> Skin multiomics dataset in Fu 2025 and the benchmark's **high-ATAC-dimensionality stress test** (344,592 ATAC peaks). It is the paper's explicit example of an unresolved input-dimensionality effect: MIDAS achieves strong accuracy on [[bmmc_multiome_citeseq_benchmark]] but **fails on SHARE-seq**. Skin is one of only four tissue categories in the benchmark (immune, kidney, skin, brain) [r1].

## Spatial Compartments

- **No spatial readout**: SHARE-seq is a dissociated single-cell assay; the slot records the **assay compartment** instead [r1].
- **Paired compartment** — SHARE-seq profiles RNA + ATAC; used here as a **mosaic** task (paired + unpaired cells mixed) [r1]
- **Peak space** — 344,592 accessible regions, the largest ATAC feature space in the benchmark [r1]

## Cell Roster

> No new cell identities are defined by this paper. The roster below lists the **task placement** and the skin tissue slot only; skin cell types are out of scope of the source [r1].

### Skin (assay-level)
- Skin tissue category — one of the 4 tissue categories covered by the benchmark (immune, kidney, skin, brain) [r1]
- Cellular composition is **not re-annotated** in this benchmark; annotations are inherited from the original SHARE-seq study [r1]

### Task placement
- **scRNA+scATAC mosaic (8 tasks)** — SHARE-seq is the failing case for MIDAS; MultiVI, Seurat v5 Bridge and StabMap lead on usability/robustness [r1]
- **Input-dimensionality caveat** — 344,592 peaks break otherwise strong methods; the paper flags input dimensionality as an unresolved factor [r1]

## Annotation Pitfalls

- **Do not transfer BMMC-ranked methods to skin**: MIDAS is SOTA on BMMC mosaic yet fails here, so method recommendations must be dataset-checked [r1]
- **Peak-count is itself a variable**: feature-space size (hundreds of thousands of regions) is a confounder distinct from cell count (see [[integration_method_scalability_limits]]) [r1]
- **Species mixing in this benchmark**: the skin SHARE-seq data is mouse-derived while BMMC is human — cross-dataset comparisons are not species-matched [r1]
- **Mosaic ground truth is manufactured** via withheld cell matches (see [[pseudo_unpaired_benchmark_paradigm]]) [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Frontmatter `species`/`tissue` record the KB slot (`Homo sapiens` / `Skin`) for contract consistency; the SHARE-seq skin dataset in the benchmark is **mouse** [r1].
- Related pages: [[multimodal_integration_benchmark_fu2025]], [[multiome_10x]], [[scatac_seq]].
- ATAC sparsity in this dataset forces AUPR-style evaluation at cell level (see [[cross_modality_imputation_benchmark_metrics]]) [r1].