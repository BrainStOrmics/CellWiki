---
id: allen_wmb_cb_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CB Glut (Allen WMB 29 CB Glut)
aliases:
- 29 CB Glut
- CB Glut
- CS20230722_CLAS_29
- Allen WMB CB Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Gabra6
    - Sln
    - Lmx1a
    - Ror1
    - Cbln3
    - Calb2
  chromatin:
    motifs:
    - Pax6
    - Neurod2
    - Etv1
    - Eomes
    - Lmx1a
  spatial:
    pos:
    - Eomes
    - Svep1
    - Ctxn3
    - Col27a1
    - Slc17a7
    - Calb2
---

# Mouse Whole-Brain CB Glut (Allen WMB 29 CB Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `29 CB Glut` (`CS20230722_CLAS_29`), covering 2 subclasses and 9 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Gabra6[r1], +Sln[r1], +Lmx1a[r1], +Ror1[r1], +Cbln3[r1], +Calb2[r1]; neurotransmitter class `Glut`; encompasses 2 subclasses and 9 clusters (~141,106 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Pax6[r1], motif:Neurod2[r1], motif:Etv1[r1], motif:Eomes[r1], motif:Lmx1a[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Eomes[r2], +Svep1[r2], +Ctxn3[r2], +Col27a1[r2], +Slc17a7[r2], +Calb2[r2]; enriched CCFv3 regions: CB, MY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 314 CB Granule Glut | 5 | Gabra6, Ror1 | Pax6, Neurod2, Etv1 |
| 315 DCO UBC Glut | 4 | Sln, Lmx1a | Eomes, Lmx1a, Klf3 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Glut`) by class combinatorial signature (Gabra6, Sln, Lmx1a, Ror1) and transcription factor code (Pax6, Neurod2, Etv1, Eomes)[r1].
- Spatially localized via whole-brain MERFISH to CB, MY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_29`, 2 subclasses / 9 clusters).
