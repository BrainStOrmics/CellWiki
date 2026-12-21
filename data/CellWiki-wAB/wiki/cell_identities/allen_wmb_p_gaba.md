---
id: allen_wmb_p_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain P GABA (Allen WMB 26 P GABA)
aliases:
- 26 P GABA
- P GABA
- CS20230722_CLAS_26
- Allen WMB P GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Otp
    - Sox14
    - Slc6a5
    - Gm4881
    - Foxd3
    - Vmn1r207-ps
  chromatin:
    motifs:
    - Otp
    - Meis2
    - En1
    - Lhx1
    - St18
  spatial:
    pos:
    - Otp
    - Pax7
    - Crhbp
    - Sox14
    - Gata3
    - En1
---

# Mouse Whole-Brain P GABA (Allen WMB 26 P GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `26 P GABA` (`CS20230722_CLAS_26`), covering 20 subclasses and 206 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Otp[r1], +Sox14[r1], +Slc6a5[r1], +Gm4881[r1], +Foxd3[r1], +Vmn1r207-ps[r1]; neurotransmitter class `GABA, GABA-Glyc, Glut-GABA`; encompasses 20 subclasses and 206 clusters (~19,807 10X cells) in neighborhood `MB-HB-CB-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Otp[r1], motif:Meis2[r1], motif:En1[r1], motif:Lhx1[r1], motif:St18[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Otp[r2], +Pax7[r2], +Crhbp[r2], +Sox14[r2], +Gata3[r2], +En1[r2]; enriched CCFv3 regions: P, MB, MY, CB, HY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 263 CS-RPO Meis2 Gaba | 26 | Otp, G630016G05Rik, Bhlhe22, Calb2, Crnde | Otp, Meis2, Bhlhe22, Lhx1 |
| 264 PRNc Otp Gly-Gaba | 31 | Otp, Slc6a5, Lhx1os | Otp, En1, Meis2, Lhx1 |
| 265 PB Sst Gly-Gaba | 5 | Col23a1, Pax2, Sst | Tfap2b, Pax2, Ebf1 |
| 266 PRNc Prox1 Brs3 Gly-Gaba | 1 | Brs3, Hmcn1 | Otp, Neurod2, St18, Meis2 |
| 267 CS-PRNr-PCG Tmem163 Otp Gaba | 17 | Otp, Irx2, Onecut2, Nr2f1 | Otp, Irx2, Onecut2, Nr2f1 |
| 268 CS-PRNr-DR En1 Sox2 Gaba | 18 | Sox1ot, En1, Sox14, Gad1 | Sox2, En1, Sox14, Irx3 |
| 269 LDT Fgf7 Gaba | 3 | Fgf7, Grm5 | Nr4a2, Pax5, Nfib |
| 270 LDT-DTN Gata3 Nfix Gaba | 9 | Sp9, Gata3, 9530026P05Rik, Tenm2 | Sp9, Gata3, St18, Zfpm2 |
| 271 NI-RPO Gata3 Nr4a2 Gaba | 17 | Slc17a8, Slc32a1, Vwa5b1, Meis2 | Sox2, Gata2, Irx2, Meis2 |
| 272 LDT-PCG-CS Gata3 Lhx1 Gaba | 15 | Gm38505, Ebf3, Lhx1os, Gad1, Sox1ot | Sox2, Ebf3, Lhx1, Gata3 |
| 273 PDTg-PCG Pax6 Gaba | 9 | Pax6, Tal1, B130024G19Rik | Pax6, Tal1, Irx2 |
| 274 PDTg Otp Shroom3 Gaba | 2 | Rxfp1, Otp | Otp, Foxp2, Zeb2, Lhx1 |
| 275 PDTg Otp Olig3 Gaba | 3 | Olig3 | Olig3 |
| 276 LDT-PCG St18 Gaba | 12 | Otp, St18, Tmem163, Ebf1 | Otp, St18, Ebf2, Foxo1 |
| 277 DTN-LDT-IPN Otp Pax3 Gaba | 25 | Vmn1r207-ps, Pax7 | Pax3, Otp, Foxo1 |
| 278 NLL Gata3 Gly-Gaba | 8 | Gata2, Oprd1, Kcnh8 | Gata3, Maf, Meis2, En1 |
| 279 PSV Pax2 Gly-Gaba | 2 | Pax2, St3gal1, Pcdh20, Acan | Maf, Pax2, Meis2, Zfhx3 |
| 280 NLL-po Pax7 Gaba | 1 | Pax7, Spp1 | Pax7, Rreb1, Nfia |
| 281 POR Gata3 Gly-Gaba | 1 | Dkk1 | Sox9, En1, Hoxb3 |
| 282 POR Spp1 Gly-Gaba | 1 | Cox8b, Slc6a5 | Nkx6-1, Six4 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `263 CS-RPO Meis2 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Etl4, Gm16083, Kcnq5, Lrrtm4[r3]
- `264 PRNc Otp Gly-Gaba` aging DEGs: 3222401L13Rik, Cmss1, Ighm, Kazald1, Marcksl1, Slc5a5[r3]
- `267 CS-PRNr-PCG Tmem163 Otp Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Cmss1, Kazald1, Nkain3, Ptprk[r3]
- `268 CS-PRNr-DR En1 Sox2 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Adgrl2, C130073E24Rik, Cbfa2t3, Chn2[r3]
- `269 LDT Fgf7 Gaba` aging DEGs: AC149090.1, Etl4, Gng5, Hs6st3, Marcksl1, Slc5a5[r3]
- `270 LDT-DTN Gata3 Nfix Gaba` aging DEGs: 3222401L13Rik, 9530026P05Rik, Baiap3, Cmss1, Lars2, Lrrc8a[r3]
- `271 NI-RPO Gata3 Nr4a2 Gaba` aging DEGs: 3222401L13Rik, Adgrl2, Camk1d, Cmss1, Epha7, Fbxl7[r3]
- `272 LDT-PCG-CS Gata3 Lhx1 Gaba` aging DEGs: 3222401L13Rik, Ar, Epha3, Marcksl1, Slc5a5[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-CB-GABA` (`GABA, GABA-Glyc, Glut-GABA`) by class combinatorial signature (Otp, Sox14, Slc6a5, Gm4881) and transcription factor code (Otp, Meis2, En1, Lhx1)[r1].
- Spatially localized via whole-brain MERFISH to P, MB, MY, CB, HY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_26`, 20 subclasses / 206 clusters).
