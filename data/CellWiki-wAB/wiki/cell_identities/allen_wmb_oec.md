---
id: allen_wmb_oec
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain OEC (Allen WMB 32 OEC)
aliases:
- 32 OEC
- OEC
- CS20230722_CLAS_32
- Allen WMB OEC
cl_id: CL:0000540
parent: neuron
core_signature:
  rna:
    pos:
    - Aqp1
    - Apod
    - Foxd3
    - Cldn5
    - Mybpc1
    - Adamts12
  chromatin:
    motifs:
    - Sox10
    - Bnc2
  spatial:
    pos:
    - Cldn5
    - Sox10
    - Frzb
    - Aqp1
    - Rgs6
    - Lgr6
---

# Mouse Whole-Brain OEC (Allen WMB 32 OEC)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `32 OEC` (`CS20230722_CLAS_32`), covering 1 subclasses and 4 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Aqp1[r1], +Apod[r1], +Foxd3[r1], +Cldn5[r1], +Mybpc1[r1], +Adamts12[r1]; neurotransmitter class `Non-neuronal / mixed`; encompasses 1 subclasses and 4 clusters (~1,132 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Sox10[r1], motif:Bnc2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Cldn5[r2], +Sox10[r2], +Frzb[r2], +Aqp1[r2], +Rgs6[r2], +Lgr6[r2]; enriched CCFv3 regions: OLF[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 328 OEC NN | 4 | Aqp1, Foxd3 | Sox10, Bnc2 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Non-neuronal / mixed`) by class combinatorial signature (Aqp1, Apod, Foxd3, Cldn5) and transcription factor code (Sox10, Bnc2)[r1].
- Spatially localized via whole-brain MERFISH to OLF[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_32`, 1 subclasses / 4 clusters).
