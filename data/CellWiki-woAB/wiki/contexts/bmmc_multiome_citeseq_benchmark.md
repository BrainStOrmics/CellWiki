---
id: bmmc_multiome_citeseq_benchmark
type: context
title: BMMC Multiome & BMMC CITE-seq Benchmark Datasets (10x Multiome / ADT, Level-1 & Level-2 Annotations)
species: Homo sapiens
tissue: Bone marrow
uberon_id: UBERON:0002371
aliases: [BMMC, BMMC Multiome, BMMC CITE-seq, BMMC p10, Bone Marrow Mononuclear Cells]
conditions: [benchmark, normal]
---

# BMMC Multiome & BMMC CITE-seq Benchmark Datasets

> Bone marrow mononuclear cell (BMMC) reference datasets used by Fu 2025 as the **primary granularity-controlled benchmarks**: level-1 (broad) labels were derived from the original level-2 (fine-grained) annotations to test integration accuracy across annotation granularity. Immune-lineage context; **no new cell identities defined** [r1].

## Spatial Compartments

- **No spatial data**: BMMC is a dissociated suspension dataset; the `Spatial Compartments` slot therefore records the **assay compartments** instead [r1].
- **BMMC Multiome** — 10x Multiome, paired snRNA + scATAC per nucleus ([[multiome_10x]]) [r1]
- **BMMC CITE-seq** — paired scRNA + ADT per cell ([[cite_seq]]) [r1]
- **Subset BMMC p10** — the reported high-performer subset used for paired scRNA+scATAC scoring [r1]

## Cell Roster

> Roster is expressed at the **benchmark annotation level**, not as marker-gated identities. Level-1 = broad lineages; level-2 = fine-grained subtypes [r1].

### BMMC Multiome (level-2 fine labels)
- Broad immune lineages ([[hematopoietic_stem_cell]], [[monocyte]], [[b_cell]], [[cd4_t_cell]], [[cd8_t_cell]], [[nk_cell]]) — used as the level-2 annotation base of BMMC [r1]
- Level-1 labels are **derived by collapsing** these level-2 labels [r1]

### BMMC CITE-seq (level-2 fine labels)
- Same bone marrow immune compartment profiled with antibody-derived tags, enabling RNA↔ADT tasks [r1]

### Task placement
- **Paired scRNA+scATAC** — Seurat v4 WNN is the reported SOTA; BMMC p10 is one of its best-performing datasets along with HSPC p10 and 10x mouse brain [r1]
- **scRNA+scATAC mosaic** — MIDAS succeeds on BMMC (10k paired + 10k unpaired) while failing on [[share_seq_skin_benchmark]] [r1]
- **scRNA+ADT mosaic** — MIDAS and StabMap top embedding accuracy; on the CITE+RNA subset totalVI and MIDAS lead [r1]

## Annotation Pitfalls

- **Granularity dependence**: scores depend on whether cell-type-match is scored at level-1 or level-2 (see [[annotation_granularity_level1_vs_level2]]) [r1]
- **Level-1 labels are derived, not original**: they were collapsed from level-2 annotations, so level-1 "agreement" can mask subtype-level mixing [r1]
- **Downsampled/subsampled subset (p10)**: BMMC p10 is a subset used for scalability-restricted methods; rankings from it are not directly comparable to full-size tasks [r1]
- **Dataset-driven rank variation**: BMMC is one of several datasets; method ranks vary substantially from dataset to dataset [r1]

## References

- [r1] Fu, S., et al. (2025). Benchmarking single-cell multi-modal data integrations. Nature Methods. 10.1038/s41592-025-02737-9 | year: 2025 | if: 36.1 | weight: 35.6

## Notes

- BMMC is a **benchmark dataset context**, not an atlas entry: it asserts nothing about bone marrow cell-type markers; use the underlying [[cell_identity]] pages for gating.
- Relevant assay pages: [[multiome_10x]], [[cite_seq]], [[scatac_seq]].
- Related caveat page: scalability ceilings ([[integration_method_scalability_limits]]) apply to BMMC task sizes.