---
id: allen_wmb_hy_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain HY GABA (Allen WMB 12 HY GABA)
aliases:
- 12 HY GABA
- HY GABA
- CS20230722_CLAS_12
- Allen WMB HY GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Six6
    - Prdm12
    - Sp8
    - Isl1
    - Csta2
    - Tac2
  chromatin:
    motifs:
    - Myt1l
    - Dlx1
    - Meis2
    - Six6
    - Arx
  spatial:
    pos:
    - Isl1
    - Gal
    - Pax6
    - Sp8
    - Six3
    - Lhx1
---

# Mouse Whole-Brain HY GABA (Allen WMB 12 HY GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `12 HY GABA` (`CS20230722_CLAS_12`), covering 19 subclasses and 420 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Six6[r1], +Prdm12[r1], +Sp8[r1], +Isl1[r1], +Csta2[r1], +Tac2[r1]; neurotransmitter class `Dopa, Hist, GABA`; encompasses 19 subclasses and 420 clusters (~90,376 10X cells) in neighborhood `HY-EA-Glut-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Myt1l[r1], motif:Dlx1[r1], motif:Meis2[r1], motif:Six6[r1], motif:Arx[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Isl1[r2], +Gal[r2], +Pax6[r2], +Sp8[r2], +Six3[r2], +Lhx1[r2]; enriched CCFv3 regions: HY, TH, PAL, MB[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 091 ARH-PVi Six6 Dopa-Gaba | 4 | Slc6a3, Coch | Sox6, Satb2 |
| 092 TMv-PMv Tbx3 Hist-Gaba | 7 | Hdc, Gap43 | Tbx3, Barhl2 |
| 093 RT-ZI Gnb3 Gaba | 25 | Cplx3, Six3 | Creb5, Six3, Meis2 |
| 094 SCH Six6 Cdc14a Gaba | 14 | Six6, Cdc14a | Six6, Zic4, Klf5 |
| 095 DMH Prdm13 Gaba | 6 | Prdm13, Gad1, Zfhx4 | Prdm13, St18, Zfhx4 |
| 096 PVHd Gsc Gaba | 1 | Gsc, Gad1 | Gsc, Meis2 |
| 097 PVHd-SBPV Six3 Prox1 Gaba | 21 | Arx, Prox1, Isl1, Sox2ot | Arx, Prox1, Isl1, Myt1l |
| 098 AHN-SBPV-PVHd Pdrm12 Gaba | 36 | Prdm12, Lrfn5, Nr2f2, Dlx1 | Prdm12, Myt1l, Nr2f2, Dlx1 |
| 099 SBPV-PVa Six6 Satb2 Gaba | 15 | Six6, Satb2, Gria3, Grid2 | Six6, Lhx1, Tox3, Esr1 |
| 100 AHN Onecut3 Gaba | 16 | Onecut3, Slc32a1, Gda | Onecut3, Arx, Myt1l |
| 101 ZI Pax6 Gaba | 73 | Pax6, Isl1, Lingo2, Nr2f2 | Pax6, Pou6f2, Myt1l, Lhx1 |
| 102 DMH-LHA Gsx1 Gaba | 27 | Gsx1, Cntnap5a, Prox1 | Gsx1, Isl1, Prox1 |
| 103 PVHd-DMH Lhx6 Gaba | 23 | Lhx6, Glra1, Sp9 | Lhx6, St18, Npas1 |
| 104 TU-ARH Otp Six6 Gaba | 24 | Six6, Otp | Six6, Otp |
| 105 TMd-DMH Foxd2 Gaba | 9 | Sox14, Dlx1 | Sox14, Dlx1 |
| 106 PVpo-VMPO-MPN Hmx2 Gaba | 47 | Hmx2, Slc32a1, Foxg1, Gal | Hmx2, Dlx1, Foxg1, Esr1 |
| 107 DMH Hmx2 Gaba | 44 | Lef1, Dlx1, Dlk1, Gal | Hmx2, Dlx1, Nr2f2, Peg3 |
| 108 ARH-PVp Tbx3 Gaba | 11 | Tbx3, Usp29, Slc32a1, Dlk1 | Tbx3, Dlx1, Six3, Peg3 |
| 109 LGv-ZI Otx2 Gaba | 17 | Otx2, Sp9, Lrrtm4, Rmst | Otx2, Sp9, Myt1l, Tshz2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `094 SCH Six6 Cdc14a Gaba` aging DEGs: 3222401L13Rik, Aff2, Cadm2, Calb2, Cast, Chrm3[r3]
- `095 DMH Prdm13 Gaba` aging DEGs: 3222401L13Rik, Atg4a, Ccnd1, Ccnd2, Cirbp, Cmss1[r3]
- `097 PVHd-SBPV Six3 Prox1 Gaba` aging DEGs: 3222401L13Rik, Aldoc, Ass1, Ccnd2, Cirbp, Dpp10[r3]
- `098 AHN-SBPV-PVHd Pdrm12 Gaba` aging DEGs: 3222401L13Rik, Cirbp, Gm20754, Klhl13, Mid1, Slc5a5[r3]
- `099 SBPV-PVa Six6 Satb2 Gaba` aging DEGs: 3222401L13Rik, Ar, Bmper, Cirbp, Cldn34c1, Hs6st3[r3]
- `100 AHN Onecut3 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Xist[r3]
- `102 DMH-LHA Gsx1 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Ache, Anxa7, Arntl, Atg4a[r3]
- `104 TU-ARH Otp Six6 Gaba` aging DEGs: Mar1, 3222401L13Rik, 9530026P05Rik, 9530036O11Rik, 9630014M24Rik, A830018L16Rik[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `HY-EA-Glut-GABA` (`Dopa, Hist, GABA`) by class combinatorial signature (Six6, Prdm12, Sp8, Isl1) and transcription factor code (Myt1l, Dlx1, Meis2, Six6)[r1].
- Spatially localized via whole-brain MERFISH to HY, TH, PAL, MB[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_12`, 19 subclasses / 420 clusters).
