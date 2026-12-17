---
id: allen_wmb_cnu_hya_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CNU-HYa Glut (Allen WMB 13 CNU-HYa Glut)
aliases:
- 13 CNU-HYa Glut
- CNU-HYa Glut
- CS20230722_CLAS_13
- Allen WMB CNU-HYa Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Samd3
    - Dmrta2
    - Fezf1
    - Trp73
    - Bsx
    - Tbr1
  chromatin:
    motifs:
    - Myt1l
    - Egr3
    - Nr2f2
    - Meis2
    - Foxg1
  spatial:
    pos:
    - Barhl2
    - Emx2
    - Drd3
    - Skor1
    - Onecut3
    - Otp
---

# Mouse Whole-Brain CNU-HYa Glut (Allen WMB 13 CNU-HYa Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `13 CNU-HYa Glut` (`CS20230722_CLAS_13`), covering 13 subclasses and 236 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Samd3[r1], +Dmrta2[r1], +Fezf1[r1], +Trp73[r1], +Bsx[r1], +Tbr1[r1]; neurotransmitter class `Glut, Glut-GABA`; encompasses 13 subclasses and 236 clusters (~45,685 10X cells) in neighborhood `HY-EA-Glut-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Myt1l[r1], motif:Egr3[r1], motif:Nr2f2[r1], motif:Meis2[r1], motif:Foxg1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Barhl2[r2], +Emx2[r2], +Drd3[r2], +Skor1[r2], +Onecut3[r2], +Otp[r2]; enriched CCFv3 regions: PAL, HY, sAMY, OLF, CTXsp, LSX[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 110 BST-po Iigp1 Glut | 1 | Cpa6, Gm31938 | Zfp114, Dmrtb1, Sox5 |
| 111 TRS-BAC Sln Glut | 5 | Adgrd1, Sln | Eomes, Ebf2 |
| 112 GPi Tbr1 Cngb3 Gaba-Glut | 3 | Cngb3, Grm5 | Pax6, Tbr1 |
| 113 MEA-COA-BMA Ccdc42 Glut | 16 | Kcnh3, Scn5a, Adcyap1, Csmd3, Trhr | Egr3, Zbtb7c, Nr2f2, Zim1 |
| 114 COAa-PAA-MEA Barhl2 Glut | 40 | Kcnh3, Nxph4, Lhx9, Fam155a | Lhx2, Barhl2, Egr3, Myt1l |
| 115 MS-SF Bsx Glut | 19 | Bmp7, Isl1 | Onecut3, Isl1, Zic1 |
| 116 AVPV-MEPO-SFO Tbr1 Glut | 26 | Gng8, Gad2, Tbr1 | Emx2, Zic1, Lhx9, Tub |
| 117 LHA Barhl2 Glut | 14 | Samd3, AW551984, Lingo2, Meis2, Prlr | Tbr1, Barhl2, Tox, Meis2 |
| 118 ADP-MPO Trp73 Glut | 20 | Trp73, Nrsn2 | Trp73, Myt1l, Zfhx3 |
| 119 SI-MA-LPO-LHA Skor1 Glut | 70 | Il31ra, Dmrta2, Galntl6 | Dmrta2, Myt1l, Meis2, Tshz2 |
| 120 MEA Otp Foxp2 Glut | 5 | Megf10, Slc17a6, Stc1 | Otp, Egr3, Foxp2 |
| 121 MEA-BST Otp Zic2 Glut | 10 | Otp, Zic4, Cxcl14 | Otp, Zic4, Foxg1, Nr2f2 |
| 122 LHA-MEA Otp Glut | 7 | Otp, Lhx2, Nrgn | Otp, Lhx2, Foxg1 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `116 AVPV-MEPO-SFO Tbr1 Glut` aging DEGs: 3222401L13Rik, Ar, Ccnd1, Ccnd2, Cmss1, Gm13481[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `HY-EA-Glut-GABA` (`Glut, Glut-GABA`) by class combinatorial signature (Samd3, Dmrta2, Fezf1, Trp73) and transcription factor code (Myt1l, Egr3, Nr2f2, Meis2)[r1].
- Spatially localized via whole-brain MERFISH to PAL, HY, sAMY, OLF, CTXsp, LSX[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_13`, 13 subclasses / 236 clusters).
