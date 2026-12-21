---
id: allen_wmb_mb_hb_sero
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MB-HB Sero (Allen WMB 22 MB-HB Sero)
aliases:
- 22 MB-HB Sero
- MB-HB Sero
- CS20230722_CLAS_22
- Allen WMB MB-HB Sero
cl_id: CL:0000850
parent: neuron
core_signature:
  rna:
    pos:
    - Slc6a4
    - Fev
    - En1
    - Gata3
    - Lmx1b
    - Trh
  chromatin:
    motifs:
    - Gata3
    - Lmx1b
  spatial:
    pos:
    - Slc6a4
    - Slc17a8
    - Irx2
    - Calcr
    - Pax5
    - Foxa1
---

# Mouse Whole-Brain MB-HB Sero (Allen WMB 22 MB-HB Sero)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `22 MB-HB Sero` (`CS20230722_CLAS_22`), covering 1 subclasses and 32 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc6a4[r1], +Fev[r1], +En1[r1], +Gata3[r1], +Lmx1b[r1], +Trh[r1]; neurotransmitter class `Sero`; encompasses 1 subclasses and 32 clusters (~2,466 10X cells) in neighborhood `MB-HB-Glut-Sero-Dopa`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Gata3[r1], motif:Lmx1b[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Slc6a4[r2], +Slc17a8[r2], +Irx2[r2], +Calcr[r2], +Pax5[r2], +Foxa1[r2]; enriched CCFv3 regions: MB, P, MY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 216 MB-MY Tph2 Glut-Sero | 32 | Gata3, Lmx1b | Gata3, Lmx1b |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `216 MB-MY Tph2 Glut-Sero` aging DEGs: 1700042O10Rik, 3222401L13Rik, AC149090.1, Adra1b, Asb4, Calcr[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-Glut-Sero-Dopa` (`Sero`) by class combinatorial signature (Slc6a4, Fev, En1, Gata3) and transcription factor code (Gata3, Lmx1b)[r1].
- Spatially localized via whole-brain MERFISH to MB, P, MY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_22`, 1 subclasses / 32 clusters).
