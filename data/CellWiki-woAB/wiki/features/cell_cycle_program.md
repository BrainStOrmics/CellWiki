---
id: cell_cycle_program
type: feature
feature_kind: program
title: Proliferation & Cell-Cycle Program
modalities: [rna, protein]
aliases: [Cycling program, G2M/S phase, Proliferating cluster, Ki-67+]
---

# Proliferation & Cell-Cycle Program

> Mitotic S and G2/M gene expression dominates top principal components and often pulls proliferating cells from distinct lineages into a single mixed "Cycling" cluster.

## Composition / Mapping

- **RNA** (`scRNA`/`snRNA`): `MKI67`, `TOP2A`, `PCNA`, `TYMS`, `MCM2`, `CDK1`, `CCNB1`, `CCNB2`, `UBE2C`, `STMN1`, `NUSAP1`, `BIRC5`[r1].
- **Protein** (`mIHC`/`CODEX`): `Ki-67` (`MKI67`)[r1].

## Cross-modal Behavior

- Conserved across [[scrna_10x_3p]], [[snrna_seq]], and spatial proteomics ([[mihc_codex]] `Ki-67`)[r1].

## Specificity & Pitfalls

- **Orthogonal state, not a lineage**: Resolve the underlying lineage ([[cd8_t_cell]], [[macrophage]], [[epithelial_cell]], [[b_cell]]) inside cycling clusters via lineage markers (`CD3E`, `CD68`, `EPCAM`, `MS4A1`) or S/G2M regression[r1].

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., et al. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Annotate proliferating clusters as `<lineage> (proliferating)` rather than an unrooted `Cycling cell` identity.
