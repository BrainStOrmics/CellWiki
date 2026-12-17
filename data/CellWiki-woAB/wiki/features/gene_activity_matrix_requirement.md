---
id: gene_activity_matrix_requirement
type: feature
feature_kind: program
title: Gene Activity Matrix (GAM) Requirement for Unpaired scRNA+scATAC Integration
aliases: [GAM, Gene Activity Matrix, gene activity score, CreateGeneActivityMatrix, Signac GeneActivity]
modalities: [chromatin, rna]
key_cells: []
---

# Gene Activity Matrix (GAM) Requirement for Unpaired scRNA+scATAC Integration

> **9 of 14** unpaired scRNA+scATAC ("diagonal") integration methods require an **externally computed gene activity matrix** to bridge modalities over shared genes. Both standard implementations fail to scale to 500,000 cells, bottlenecking every GAM-dependent tool — the central technical caveat of Fu 2025 [r1].

## Composition / Mapping

- A GAM projects scATAC peak space (hundreds of thousands of regions) onto **gene space**, so that chromatin and transcriptome can be compared gene-by-gene [r1]
- Two implementations were tested [r1]:
  - **Signac `GeneActivity`** — scores the **gene body** from fragment files
  - **Seurat `CreateGeneActivityMatrix`** — scores **promoter regions**
- The GAM is computed **outside** the integration method, so it is a *preprocessing dependency* rather than part of the model [r1]

## Cross-modal Behavior

- **Required by 9/14 diagonal methods** — the remaining methods bridge modalities by other means (e.g., co-embedding, matching) [r1]
- **Scaling failure**: neither Signac `GeneActivity` nor Seurat `CreateGeneActivityMatrix` scales to **500,000 cells**; both hit R object-length / resource limits, which propagates as a hard ceiling for all GAM-dependent tools [r1]
- **Consequence for the SOTA**: GLUE — the only unpaired diagonal method scalable to 500,000 cells — is therefore the practical choice at atlas scale (see [[integration_method_scalability_limits]]) [r1]

## Specificity & Pitfalls

- **Not a biological signal**: the GAM is a computational bridge, not a measurement; a method's poor diagonal performance may reflect GAM quality, not its model [r1]
- **Promoter vs gene-body choice changes the input** — the two functions are not interchangeable, and the benchmark does not isolate their effect [r1]
- **Peak-space dimensionality compounds the problem**: high-dimensional ATAC inputs (e.g., 344,592 peaks in [[share_seq_skin_benchmark]]) stress both the GAM and the method [r1]
- **Paired benchmarks avoid this entirely** — paired RNA+ATAC tasks ([[multiome_10x]]) do not require a GAM, so paired rankings cannot be transferred to unpaired tasks [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- Underlying assay: [[scatac_seq]]; paired counterpart: [[multiome_10x]].
- Benchmark context: [[multimodal_integration_benchmark_fu2025]].
- Practical guidance: for unpaired scATAC+scRNA work above ~10^5 cells, budget for GAM infeasibility and prefer methods that do not require it [r1].