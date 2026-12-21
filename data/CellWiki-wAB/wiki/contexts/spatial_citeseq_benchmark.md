---
id: spatial_citeseq_benchmark
type: context
title: Spatial CITE-seq Benchmark Dataset (Spatial Multiomics; STAligner & SpatialGlue Evaluation)
species: Homo sapiens
tissue: Multi-tissue
uberon_id: null
aliases: [spatial CITE-seq, spatial multiomics benchmark, SpatialGlue evaluation set]
conditions: [benchmark, multi-modal-integration]
---

# Spatial CITE-seq Benchmark Dataset

> The spatial CITE-seq dataset of Fu 2025 — one of only **3 spatial multiomics tasks** in the benchmark. STAligner performs strongly on both biological conservation and batch removal when supplied only spatial coordinates + scRNA; SpatialGlue wins on biological conservation but loses on batch removal. The paper explicitly caveats the spatial evaluation as **thin** (few tools, few high-quality public spatial datasets) and **does not** compare spatial against non-spatial integration methods [r1].

## Spatial Compartments

- **Spatial coordinates as the only shared anchor** — spatial CITE-seq tasks are integrated using physical coordinates plus the scRNA (or scATAC) modality [r1]
- **Subcellular-resolution multiomics** — spatial plus protein/transcriptome, with ADT features at tens-to-hundreds of antibodies (see [[cite_seq]]) [r1]
- **Not benchmarked against non-spatial methods** — no comparison arm exists between spatial and non-spatial integrators [r1]

## Cell Roster

> No cell identities are defined by this benchmark; only methods are scored. The roster below is the **task-type roster** [r1].

### Spatial task category
- **Spatial multiomics (3 tasks)** — of which spatial CITE-seq is one; dataset count is the binding constraint on statistical power [r1]
- **Evaluated integrators** — SpatialGlue (SOTA biological conservation), STAligner (strong on both axes in spatial CITE-seq), Harmony (worse on conservation) [r1]

### Reported trade-off
- **Biological conservation** — SpatialGlue wins [r1]
- **Batch removal** — SpatialGlue loses; STAligner is strong on both when given only spatial coordinates + scRNA [r1]

## Annotation Pitfalls

- **DO NOT extrapolate to other spatial platforms**: only 3 spatial tasks exist; results are not a general statement about spatial integration [r1]
- **No spatial-vs-nonspatial baseline**: the paper explicitly declines this comparison, so "spatial methods are better" is unsupported [r1]
- **Conservation and batch removal decouple**: a method that wins one axis can lose the other (SpatialGlue vs STAligner) [r1]
- **Annotation availability gates metrics**: batch-removal metrics are limited where curated annotations are absent [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Tissue identity of the spatial CITE-seq specimen is not enumerated among the paper's four tissue categories (immune, kidney, skin, brain) in the benchmark summary; frontmatter therefore records `Multi-tissue` with `uberon_id: null` [r1].
- Related pages: [[multimodal_integration_benchmark_fu2025]], [[cite_seq]], [[integration_method_scalability_limits]].
- Spatial platform assays in the KB: [[visium_spatial]], [[xenium_spatial]], [[cosmx_spatial]].