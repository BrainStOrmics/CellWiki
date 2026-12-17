---
id: allen_wmb_hy_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain HY Glut (Allen WMB 14 HY Glut)
aliases:
- 14 HY Glut
- HY Glut
- CS20230722_CLAS_14
- Allen WMB HY Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Bsx
    - Foxb1
    - Fezf1
    - Pitx2
    - Nr5a1
    - Otp
  chromatin:
    motifs:
    - Nkx2-1
    - Sim1
    - Lmx1a
    - Myt1l
    - Peg3
  spatial:
    pos:
    - Otp
    - Pitx2
    - Nkx2-4
    - Nkx2-1
    - Calcr
    - Foxb1
---

# Mouse Whole-Brain HY Glut (Allen WMB 14 HY Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `14 HY Glut` (`CS20230722_CLAS_14`), covering 19 subclasses and 339 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Bsx[r1], +Foxb1[r1], +Fezf1[r1], +Pitx2[r1], +Nr5a1[r1], +Otp[r1]; neurotransmitter class `Glut`; encompasses 19 subclasses and 339 clusters (~66,984 10X cells) in neighborhood `HY-EA-Glut-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Nkx2-1[r1], motif:Sim1[r1], motif:Lmx1a[r1], motif:Myt1l[r1], motif:Peg3[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Otp[r2], +Pitx2[r2], +Nkx2-4[r2], +Nkx2-1[r2], +Calcr[r2], +Foxb1[r2]; enriched CCFv3 regions: HY, TH, PAL, MB, sAMY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 123 DMH Nkx2-4 Glut | 6 | Tafa4, Asb4 | Bsx, Nkx2-4, Prox1 |
| 124 MPN-MPO-PVpo Hmx2 Glut | 32 | Foxg1, Sfta3-ps, Slc17a6 | Foxg1, Lhx5, Myt1l, Nkx2-1 |
| 125 DMH Hmx2 Glut | 11 | Hmx2, Lef1, Slc17a6 | Onecut3, Isl1, Rorb |
| 126 ARH-PVp Tbx3 Glut | 11 | Tbx3, Slc17a6, Bsx | Tbx3, Myt1l, Nhlh2, Nkx2-1 |
| 127 DMH-LHA Vgll2 Glut | 5 | Vgll2 | Rfx4, Lhx9 |
| 128 VMH Fezf1 Glut | 11 | Fezf1, Sfta3-ps, Htr7 | Fezf1, Nkx2-1, Peg3 |
| 129 VMH Nr5a1 Glut | 19 | Nr5a1, Lingo2 | Nr5a1, Myt1l |
| 130 LHA Pmch Glut | 5 | Parpbp, Pmch | Otx1, Nkx2-1 |
| 131 LHA-AHN-PVH Otp Trh Glut | 15 | Sim2, Sgcz | Sim2, Sim1 |
| 132 AHN-RCH-LHA Otp Fezf1 Glut | 24 | Otp, Fezf1, Ebf1 | Otp, Fezf1, Ebf1 |
| 133 PVH-SO-PVa Otp Glut | 23 | Otp, Pdyn, Tns1, Cadps2, Unc5d | Otp, Sim1, Creb3l2, Lhx5 |
| 134 PH-ant-LHA Otp Bsx Glut | 42 | Otp, Bsx, Slc17a6 | Otp, Bsx, Sim1 |
| 135 STN-PSTN Pitx2 Glut | 31 | Cdh23, Lmx1a | Lmx1a, Barhl2, Ebf2 |
| 136 PMv-TMv Pitx2 Glut | 14 | Irx3, Lmx1a, Gabrg3, C1ql3 | Irx3, Lmx1a, Nr4a2, Peg3 |
| 137 PH-an Pitx2 Glut | 7 | Pax7, Slc17a6 | Pax7, Sim1 |
| 138 PH Pitx2 Glut | 17 | Irx3, Lmx1a, Dmrta2, Grid2, Lncenc1 | Irx3, Lmx1a, Dmrta2, Peg3 |
| 139 PH-LHA Foxb1 Glut | 24 | Foxb1, Pitx2, Frmpd4 | Foxb1, Pitx2, Thrb, Mkx |
| 140 PMd-LHA Foxb1 Glut | 14 | Foxb1, Emx2 | Foxb1, Emx2 |
| 141 PH-SUM Foxa1 Glut | 28 | Lmx1a, Zeb2, Gap43 | Lmx1a, Zeb2, Pitx2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `123 DMH Nkx2-4 Glut` aging DEGs: 3222401L13Rik, 9530026P05Rik, 9530059O14Rik, 9630014M24Rik, AC149090.1, Asxl3[r3]
- `124 MPN-MPO-PVpo Hmx2 Glut` aging DEGs: 3222401L13Rik, 9530059O14Rik, 9630014M24Rik, Alcam, Bdnf, Brinp3[r3]
- `125 DMH Hmx2 Glut` aging DEGs: 3222401L13Rik, 9330179D12Rik, 9530059O14Rik, Ar, Ccnd1, Ccnd2[r3]
- `126 ARH-PVp Tbx3 Glut` aging DEGs: Mar1, 3222401L13Rik, AC149090.1, Alk, AY036118, Brinp3[r3]
- `128 VMH Fezf1 Glut` aging DEGs: 3222401L13Rik, 9530059O14Rik, AC149090.1, AY036118, Ccnd2, Cmss1[r3]
- `129 VMH Nr5a1 Glut` aging DEGs: 3222401L13Rik, AY036118, Banf2, Ccnd2, Cirbp, Dcc[r3]
- `131 LHA-AHN-PVH Otp Trh Glut` aging DEGs: 3222401L13Rik, Cyb5r3[r3]
- `132 AHN-RCH-LHA Otp Fezf1 Glut` aging DEGs: 3222401L13Rik, AC149090.1, Ccnd1, Ighm, Kcnc2, Myo16[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `HY-EA-Glut-GABA` (`Glut`) by class combinatorial signature (Bsx, Foxb1, Fezf1, Pitx2) and transcription factor code (Nkx2-1, Sim1, Lmx1a, Myt1l)[r1].
- Spatially localized via whole-brain MERFISH to HY, TH, PAL, MB, sAMY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_14`, 19 subclasses / 339 clusters).
