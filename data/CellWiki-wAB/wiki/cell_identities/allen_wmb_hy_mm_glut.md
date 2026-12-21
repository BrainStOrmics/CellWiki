---
id: allen_wmb_hy_mm_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain HY MM Glut (Allen WMB 16 HY MM Glut)
aliases:
- 16 HY MM Glut
- HY MM Glut
- CS20230722_CLAS_16
- Allen WMB HY MM Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Foxb1
    - Sall3
    - Tacstd2
    - Gpc6
    - Nid1
    - Postn
  chromatin:
    motifs:
    - Foxb1
    - Lhx1
    - Sox5
    - L3mbtl4
    - Sall3
  spatial:
    pos:
    - Foxb1
    - Drd3
    - Arhgap28
    - Pitx2
    - Adra1b
    - Moxd1
---

# Mouse Whole-Brain HY MM Glut (Allen WMB 16 HY MM Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `16 HY MM Glut` (`CS20230722_CLAS_16`), covering 2 subclasses and 13 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Foxb1[r1], +Sall3[r1], +Tacstd2[r1], +Gpc6[r1], +Nid1[r1], +Postn[r1]; neurotransmitter class `Glut`; encompasses 2 subclasses and 13 clusters (~13,730 10X cells) in neighborhood `HY-EA-Glut-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Foxb1[r1], motif:Lhx1[r1], motif:Sox5[r1], motif:L3mbtl4[r1], motif:Sall3[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Foxb1[r2], +Drd3[r2], +Arhgap28[r2], +Pitx2[r2], +Adra1b[r2], +Moxd1[r2]; enriched CCFv3 regions: HY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 143 MM-ant Foxb1 Glut | 6 | Tacstd2, Foxb1, Gpc6 | Foxb1, Lhx1, Sox5, L3mbtl4 |
| 144 MM Foxb1 Glut | 7 | Sall3, Foxb1 | Sall3, Foxb1 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `143 MM-ant Foxb1 Glut` aging DEGs: 3222401L13Rik, Ar, AY036118, Bcl11a, Cirbp, Cmss1[r3]
- `144 MM Foxb1 Glut` aging DEGs: 3222401L13Rik, 9530059O14Rik, Cast, Cirbp, Dpp10, Gm49980[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `HY-EA-Glut-GABA` (`Glut`) by class combinatorial signature (Foxb1, Sall3, Tacstd2, Gpc6) and transcription factor code (Foxb1, Lhx1, Sox5, L3mbtl4)[r1].
- Spatially localized via whole-brain MERFISH to HY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_16`, 2 subclasses / 13 clusters).
