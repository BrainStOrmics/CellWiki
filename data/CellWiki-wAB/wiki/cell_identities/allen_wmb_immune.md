---
id: allen_wmb_immune
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain Immune (Allen WMB 34 Immune)
aliases:
- 34 Immune
- Immune
- CS20230722_CLAS_34
- Allen WMB Immune
cl_id: CL:0000129
parent: microglia
core_signature:
  rna:
    pos:
    - Cd74
    - Mrc1
    - C1qa
    - Tmem119
    - S100a9
    - Maf
  chromatin:
    motifs:
    - Fli1
    - Runx1
    - Sall1
    - Etv1
    - Trps1
  spatial:
    pos:
    - Fyb
    - Ctss
    - Lsp1
    - Igf1
    - Cd36
    - Cd247
---

# Mouse Whole-Brain Immune (Allen WMB 34 Immune)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `34 Immune` (`CS20230722_CLAS_34`), covering 5 subclasses and 11 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Cd74[r1], +Mrc1[r1], +C1qa[r1], +Tmem119[r1], +S100a9[r1], +Maf[r1]; neurotransmitter class `Non-neuronal / mixed`; encompasses 5 subclasses and 11 clusters (~92,580 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Fli1[r1], motif:Runx1[r1], motif:Sall1[r1], motif:Etv1[r1], motif:Trps1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Fyb[r2], +Ctss[r2], +Lsp1[r2], +Igf1[r2], +Cd36[r2], +Cd247[r2]; enriched CCFv3 regions: CB, Isocortex, MB, MY, OLF, HIP[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 334 Microglia NN | 1 | C1qa, Tmem119 | Fli1, Sall1 |
| 335 BAM NN | 2 | Mrc1, Maf | Fli1, Etv1, Runx1, Trps1 |
| 336 Monocytes NN | 1 | S100a9 | Spi1, Mxd1 |
| 337 DC NN | 3 | Cd74 | Runx1, Batf3 |
| 338 Lymphoid NN | 4 | Cd52, Gimap3 | Ikzf1, Ikzf3 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Non-neuronal / mixed`) by class combinatorial signature (Cd74, Mrc1, C1qa, Tmem119) and transcription factor code (Fli1, Runx1, Sall1, Etv1)[r1].
- Spatially localized via whole-brain MERFISH to CB, Isocortex, MB, MY, OLF, HIP[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_34`, 5 subclasses / 11 clusters).
