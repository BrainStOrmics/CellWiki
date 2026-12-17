---
id: merfish_allen_wmb_spatial
type: assay
title: MERFISH Whole-Brain Spatial Transcriptomics (Allen AIBS 500-gene & Zhuang 1,122-gene)
modality: spatial
aliases:
- MERFISH-C57BL6J
- Zhuang-ABCA MERFISH
- Allen ABC MERFISH
---

# MERFISH Whole-Brain Spatial Transcriptomics (Allen AIBS 500-gene & Zhuang 1,122-gene)

> Single-molecule imaging-based spatial transcriptomics used in the Allen Mouse Whole-Brain Atlas (500-gene AIBS panel and 1,122-gene Zhuang-ABCA panel registered to CCFv3)[r1][r2].

## Detection Biases

- **Targeted gene panel**: Captures only 500 (AIBS) or 1,122 (Zhuang-ABCA) pre-selected genes; genome-wide markers absent from the panel cannot be used as negative exclusions[r1][r2].
- **High sensitivity per target**: Single-molecule detection outperforms droplet scRNA-seq for low-abundance GPCRs, ion channels, and neuropeptide receptors included in the panel[r2].

## QC & Artifact Signals

- **Segmentation bleed-through**: Dense neuronal somata (e.g., hippocampal CA1/DG, cerebellar granule layer) can produce cytoplasmic transcript spillover across adjacent cell boundaries[r2].
- **Blank barcode control**: Monitor blank-code false-positive rates and minimum transcript count/volume filters per segmented cell[r2].

## Cross-modal Alignment

- Align MERFISH cells to 10X WMB reference clusters via shared panel genes (`merfish.markers.combo` in `cl.df_CCN202307220.xlsx`) constrained by CCFv3 anatomical coordinates[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Official 1,122-gene panel list is archived at `data/raw/AllenBrain/WMB_2023_Mouse_Whole_Brain/zhuang_merfish_gene.csv`.
