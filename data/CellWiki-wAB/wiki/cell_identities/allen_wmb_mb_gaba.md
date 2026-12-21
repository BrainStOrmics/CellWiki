---
id: allen_wmb_mb_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MB GABA (Allen WMB 20 MB GABA)
aliases:
- 20 MB GABA
- MB GABA
- CS20230722_CLAS_20
- Allen WMB MB GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Pax7
    - Gata3
    - Sox14
    - Tfap2b
    - Dmbx1
    - Otx1
  chromatin:
    motifs:
    - Gata3
    - Pax7
    - Pax5
    - Peg3
    - Lef1
  spatial:
    pos:
    - Pax7
    - Sox14
    - Gata3
    - Tfap2b
    - Pax5
    - Pax8
---

# Mouse Whole-Brain MB GABA (Allen WMB 20 MB GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `20 MB GABA` (`CS20230722_CLAS_20`), covering 24 subclasses and 451 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Pax7[r1], +Gata3[r1], +Sox14[r1], +Tfap2b[r1], +Dmbx1[r1], +Otx1[r1]; neurotransmitter class `GABA`; encompasses 24 subclasses and 451 clusters (~82,032 10X cells) in neighborhood `MB-HB-CB-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Gata3[r1], motif:Pax7[r1], motif:Pax5[r1], motif:Peg3[r1], motif:Lef1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Pax7[r2], +Sox14[r2], +Gata3[r2], +Tfap2b[r2], +Pax5[r2], +Pax8[r2]; enriched CCFv3 regions: MB, TH, P, CB, HY, HIP[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 191 PAG-MRN Rln3 Gaba | 3 | Rln3 | Nkx2-2, Nr4a2, Gata3 |
| 192 PPN-CUN-PCG Otp En1 Gaba | 19 | Pax7, En1 | Pax7, En1 |
| 193 MRN-PPN-CUN Pax8 Gaba | 11 | Pax5, Otp, Pax8, En2 | Pax5, Otp, Pax8, En2 |
| 194 MRN-VTN-PPN Pax5 Cdh23 Gaba | 14 | Cdh23, Pax5, Gad2 | Pax5, Sox14, Pax8, Lhx1 |
| 195 SNr-VTA Pax5 Npas1 Gaba | 9 | Gm4675, Gabra1, Npas1 | Sp9, Pax5, Npas1 |
| 196 PAG-PPN Pax5 Sox21 Gaba | 19 | Sox21, Pax5, Col23a1 | Sox21, Pax5, Nfib, En1 |
| 197 SNr Six3 Gaba | 4 | Six3os1, Irx3 | Six3, Irx3 |
| 198 IC Six3 En2 Gaba | 44 | Six3os1, Gata3, Car8, Kcnmb2, Lingo2 | Six3, Gata3, Emx2, Nfia |
| 199 PAG-MRN-RN Foxa2 Gaba | 23 | 9030622O22Rik, Gad1 | Foxa2, Pax5, Peg3 |
| 200 PAG-ND-PCG Onecut1 Gaba | 26 | Onecut1, Gata3, Lingo2 | Onecut1, Gata3, Peg3 |
| 201 PAG-RN Nkx2-2 Otx1 Gaba | 38 | Nkx2-2, Slc32a1, Tfap2b | Nkx2-2, Gata3, Meis2, Pou3f3 |
| 202 PRT Tcf7l2 Gaba | 37 | Tcf7l2, Gata3, Slc30a3, Syt6 | Tcf7l2, Gata3 |
| 203 LGv-SPFp-SPFm Nkx2-2 Tcf7l2 Gaba | 36 | Tcf7l2, Gata3, Nkx2-2 | Tcf7l2, Gata3, Nkx2-2 |
| 204 SC Otx2 Gcnt4 Gaba | 4 | Gcnt4, Pax7, Syt4 | Maf, Pax7, Zic1 |
| 205 SC-PAG Lef1 Emx2 Gaba | 28 | Lef1, Pax7, Ptprk, Pdzrn4 | Lef1, Pax7, Foxp2, Tfap2b |
| 206 SCm-PAG Cdh23 Gaba | 21 | Lef1, Gata3, Cdh23, Lingo2 | Lef1, Gata3, Tfap2b, Zic1 |
| 207 SCs Dmbx1 Gaba | 19 | Fibcd1, Dmbx1, Gabrg3 | Dmbx1, Sox2, Zfpm2 |
| 208 SC Lef1 Otx2 Gaba | 5 | Lef1, Pax7, Tmem132d, Otx2os1 | Lef1, Pax7, Tfap2b, Otx2 |
| 209 SCs Pax7 Nfia Gaba | 14 | Shox2, Pax7, Nfib | Shox2, Pax7, Nfib |
| 210 PRT Mecom Gaba | 21 | Mecom, Gad1 | Mecom, Gata3 |
| 211 SC Tnnt1 Gli3 Gaba | 8 | Gli3, Gata3, Ebf3 | Gli3, Gata3, Ebf3 |
| 212 SCs Lef1 Gli3 Gaba | 8 | Gli3, Pax7 | Gli3, Pax7 |
| 213 SCsg Gabrr2 Gaba | 31 | Cplx3, Otx2os1, Grm5 | Lef1, Otx2, Rorb, Meis2 |
| 214 IPN Otp Crisp1 Gaba | 9 | Cnksr3, Slc32a1 | Mafa, Pax7, Meis2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `193 MRN-PPN-CUN Pax8 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Ccnd2, Kazald1, Slc15a2[r3]
- `194 MRN-VTN-PPN Pax5 Cdh23 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Gm20629, Ighm, Kazald1, Slc5a5[r3]
- `195 SNr-VTA Pax5 Npas1 Gaba` aging DEGs: BC039966, Marcksl1, Slc5a5, Uba52[r3]
- `196 PAG-PPN Pax5 Sox21 Gaba` aging DEGs: 3222401L13Rik, 9530059O14Rik, AC149090.1, Ano3, Arhgap6, Cdk18[r3]
- `197 SNr Six3 Gaba` aging DEGs: Ar, BC039966, Cacna2d1, Crim1, Epha3, Marcksl1[r3]
- `198 IC Six3 En2 Gaba` aging DEGs: AC149090.1, Arhgap6, Ccnd2, Cdh12, Fstl5, Kazald1[r3]
- `199 PAG-MRN-RN Foxa2 Gaba` aging DEGs: AC149090.1, Gm47283, Kazald1, Plp1, Slc5a5, Srgap1[r3]
- `200 PAG-ND-PCG Onecut1 Gaba` aging DEGs: 3222401L13Rik, AC149090.1, Adgrl2, Baiap3, Cacna2d1, Calb2[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-CB-GABA` (`GABA`) by class combinatorial signature (Pax7, Gata3, Sox14, Tfap2b) and transcription factor code (Gata3, Pax7, Pax5, Peg3)[r1].
- Spatially localized via whole-brain MERFISH to MB, TH, P, CB, HY, HIP[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_20`, 24 subclasses / 451 clusters).
