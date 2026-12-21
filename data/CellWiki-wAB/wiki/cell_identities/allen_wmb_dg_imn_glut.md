---
id: allen_wmb_dg_imn_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain DG-IMN Glut (Allen WMB 04 DG-IMN Glut)
aliases:
- 04 DG-IMN Glut
- DG-IMN Glut
- CS20230722_CLAS_04
- Allen WMB DG-IMN Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Prox1
    - Dsp
    - Draxin
    - Itpka
    - C1ql3
    - Mex3a
  chromatin:
    motifs:
    - Prox1
    - Glis3
    - Egr3
    - Tbr1
    - Sox4
  spatial:
    pos:
    - Glis3
    - St18
    - Igfbpl1
    - Smoc2
    - Npnt
    - Eomes
---

# Mouse Whole-Brain DG-IMN Glut (Allen WMB 04 DG-IMN Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `04 DG-IMN Glut` (`CS20230722_CLAS_04`), covering 2 subclasses and 16 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Prox1[r1], +Dsp[r1], +Draxin[r1], +Itpka[r1], +C1ql3[r1], +Mex3a[r1]; neurotransmitter class `Glut`; encompasses 2 subclasses and 16 clusters (~84,352 10X cells) in neighborhood `Pallium-Glut; NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Prox1[r1], motif:Glis3[r1], motif:Egr3[r1], motif:Tbr1[r1], motif:Sox4[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Glis3[r2], +St18[r2], +Igfbpl1[r2], +Smoc2[r2], +Npnt[r2], +Eomes[r2]; enriched CCFv3 regions: HIP, CTXsp, sAMY, OLF, Isocortex[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 037 DG Glut | 9 | Prox1, Itpka, C1ql3 | Prox1, Glis3, Egr3 |
| 038 DG-PIR Ex IMN | 7 | Mex3a, Neurod1 | Prox1, Tbr1, Sox4, Pou3f3 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `037 DG Glut` aging DEGs: Uba52, Camk2d, Gm48530, Gm10076, Gm47283, Nrxn3[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Pallium-Glut; NN-IMN-GC` (`Glut`) by class combinatorial signature (Prox1, Dsp, Draxin, Itpka) and transcription factor code (Prox1, Glis3, Egr3, Tbr1)[r1].
- Spatially localized via whole-brain MERFISH to HIP, CTXsp, sAMY, OLF, Isocortex[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_04`, 2 subclasses / 16 clusters).
