---
id: allen_wmb_mb_dopa
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MB Dopa (Allen WMB 21 MB Dopa)
aliases:
- 21 MB Dopa
- MB Dopa
- CS20230722_CLAS_21
- Allen WMB MB Dopa
cl_id: CL:0000700
parent: neuron
core_signature:
  rna:
    pos:
    - Slc6a3
    - 9030622O22Rik
    - Npw
    - Gna14
    - Vip
    - Ntn1
  chromatin:
    motifs:
    - Pitx3
    - En1
  spatial:
    pos:
    - Slc6a3
    - Foxa2
    - Npbwr1
    - Vip
    - Ebf2
    - Chrnb3
---

# Mouse Whole-Brain MB Dopa (Allen WMB 21 MB Dopa)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `21 MB Dopa` (`CS20230722_CLAS_21`), covering 1 subclasses and 43 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc6a3[r1], +9030622O22Rik[r1], +Npw[r1], +Gna14[r1], +Vip[r1], +Ntn1[r1]; neurotransmitter class `Dopa`; encompasses 1 subclasses and 43 clusters (~4,301 10X cells) in neighborhood `MB-HB-Glut-Sero-Dopa`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Pitx3[r1], motif:En1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Slc6a3[r2], +Foxa2[r2], +Npbwr1[r2], +Vip[r2], +Ebf2[r2], +Chrnb3[r2]; enriched CCFv3 regions: MB, HY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 215 SNc-VTA-RAmb Foxa1 Dopa | 43 | Slc6a3, Ntn1 | Pitx3, En1 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `215 SNc-VTA-RAmb Foxa1 Dopa` aging DEGs: 3222401L13Rik, Marcksl1, Slc5a5, Zc3hav1[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-Glut-Sero-Dopa` (`Dopa`) by class combinatorial signature (Slc6a3, 9030622O22Rik, Npw, Gna14) and transcription factor code (Pitx3, En1)[r1].
- Spatially localized via whole-brain MERFISH to MB, HY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_21`, 1 subclasses / 43 clusters).
