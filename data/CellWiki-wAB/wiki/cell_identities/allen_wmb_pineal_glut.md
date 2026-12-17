---
id: allen_wmb_pineal_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain Pineal Glut (Allen WMB 25 Pineal Glut)
aliases:
- 25 Pineal Glut
- Pineal Glut
- CS20230722_CLAS_25
- Allen WMB Pineal Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Crx
    - Cngb3
    - Ush2a
  chromatin:
    motifs:
    - Tulp1
  spatial:
    pos:
    - Prom1
    - Col8a1
    - Otx2
---

# Mouse Whole-Brain Pineal Glut (Allen WMB 25 Pineal Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `25 Pineal Glut` (`CS20230722_CLAS_25`), covering 1 subclasses and 1 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Crx[r1], +Cngb3[r1], +Ush2a[r1]; neurotransmitter class `Glut`; encompasses 1 subclasses and 1 clusters (~504 10X cells) in neighborhood `MB-HB-Glut-Sero-Dopa; NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Tulp1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Prom1[r2], +Col8a1[r2], +Otx2[r2]; enriched CCFv3 regions: Whole mouse brain (CCFv3)[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 262 Pineal Crx Glut | 1 | Crx | Tulp1 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-Glut-Sero-Dopa; NN-IMN-GC` (`Glut`) by class combinatorial signature (Crx, Cngb3, Ush2a) and transcription factor code (Tulp1)[r1].
- Spatially localized via whole-brain MERFISH to Whole mouse brain (CCFv3)[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_25`, 1 subclasses / 1 clusters).
