---
id: allen_wmb_mb_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MB Glut (Allen WMB 19 MB Glut)
aliases:
- 19 MB Glut
- MB Glut
- CS20230722_CLAS_19
- Allen WMB MB Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Tfap2d
    - Barhl1
    - Shox2
    - C1ql4
    - Foxb1
    - Bnc2
  chromatin:
    motifs:
    - Shox2
    - Bnc2
    - Barhl1
    - Ebf2
    - Tcf7l2
  spatial:
    pos:
    - Tfap2d
    - Barhl1
    - D130079A08Rik
    - Shox2
    - Bnc2
    - Npsr1
---

# Mouse Whole-Brain MB Glut (Allen WMB 19 MB Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `19 MB Glut` (`CS20230722_CLAS_19`), covering 37 subclasses and 661 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Tfap2d[r1], +Barhl1[r1], +Shox2[r1], +C1ql4[r1], +Foxb1[r1], +Bnc2[r1]; neurotransmitter class `Glut, Chol, Dopa`; encompasses 37 subclasses and 661 clusters (~120,504 10X cells) in neighborhood `MB-HB-Glut-Sero-Dopa`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Shox2[r1], motif:Bnc2[r1], motif:Barhl1[r1], motif:Ebf2[r1], motif:Tcf7l2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Tfap2d[r2], +Barhl1[r2], +D130079A08Rik[r2], +Shox2[r2], +Bnc2[r2], +Npsr1[r2]; enriched CCFv3 regions: MB, TH, CB, HY, P, MY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 155 PRC-PAG Pax6 Glut | 26 | Pax6, Slc17a6, Barhl2 | Pax6, Barhl2, Lin28b |
| 156 MB-ant-ve Dmrta2 Glut | 9 | Emx2, Dmrta2, Glra1, Cdh18 | Emx2, Dmrta2, Uncx, Myt1l |
| 157 RN Spp1 Glut | 1 | Spp1, Ttc6 | Pou4f1, Esrrb, Uncx |
| 158 MRN-PAG Nkx6-1 Glut | 5 | Pitx2, Slc30a3 | Pitx2, Pax5 |
| 159 IF-RL-CLI-PAG Foxa1 Glut | 14 | Dmrta2, Ebf3, Prkg1, Nfib | Dmrta2, Ebf3, Nfib, Foxa2 |
| 160 PAG-SC Neurod2 Meis2 Glut | 17 | Otx2os1, Shox2, Barhl1 | Barhl1, Shox2, Nfib |
| 161 PAG Pou4f3 Glut | 15 | Pou4f3, Sgcz, Ebf2 | Pou4f3, Myt1l, Ebf2 |
| 162 CUN Evx2 Lhx2 Glut | 28 | Otx2, Lhx9, Evx2, Tenm2 | Evx2, Ebf2, En1, Myt1l |
| 163 APN C1ql2 Glut | 7 | Esrrb, Tfap2d, C1ql2 | Esrrb, Tfap2d, Foxp2 |
| 164 APN C1ql4 Glut | 9 | Ctxn3, C1ql4 | Tfap2d, Maf, Nr2f2, Onecut2 |
| 165 PAG-MRN Pou3f1 Glut | 27 | C1ql4, Shox2, Calb1 | Irx1, Shox2, Foxp2, Ebf2 |
| 166 MRN Pou3f1 C1ql4 Glut | 13 | C1ql4, Shox2, Cacng3 | Tcf7l2, Ebf3, Irx2, Pou6f2 |
| 167 PRC-PAG Tcf7l2 Irx2 Glut | 28 | Zic4, Tfap2d, Lingo2, Irx2, Syt17 | Zic4, Tfap2d, Peg3, Irx2 |
| 168 SPA-SPFm-SPFp-POL-PIL-PoT Sp9 Glut | 82 | Sp9, Slc17a6, Klhl1, Tcf7l2, Dlgap2 | Sp9, Shox2, Zfp536, Tcf7l2 |
| 169 PAG-SC Pou4f1 Zic1 Glut | 33 | Barhl1, Lhx9, Zic1, Tcf7l2, Zfhx4 | Barhl1, Lhx9, Zic1, Tcf7l2 |
| 170 PAG-MRN Tfap2b Glut | 37 | Tfap2b, Bnc2, Shox2, Cck | Tfap2b, Bnc2, Shox2 |
| 171 PAG Pou4f1 Bnc2 Glut | 22 | Bnc2, Shox2, 4930438E09Rik, Sorcs3 | Bnc2, Shox2, Ebf2, Tox |
| 172 PAG Pou4f1 Ebf2 Glut | 44 | Barhl1, Ebf2, D130079A08Rik, Kit, Lrrtm4 | Barhl1, Ebf2, Pou4f1, Bcl11a |
| 173 PAG Pou4f2 Glut | 33 | Sox6, Shox2, BC039966, Tenm2, Barhl1 | Sox6, Shox2, Barhl1, Zfhx4 |
| 174 PAG Pou4f2 Mesi2 Glut | 27 | Gli3, Shox2, Npas1, Ntng2, Pou4f1 | Gli3, Shox2, Npas1, Pou4f1 |
| 175 SC Bnc2 Glut | 8 | Sox6, Shox2, Csgalnact1, Bnc2 | Sox6, Shox2, Bnc2, Tcf7l2 |
| 176 SCig Foxb1 Glut | 30 | Foxb1, Tfap2b, Sox6 | Foxb1, Tfap2b, Sox6 |
| 177 SCig-an-PPT Foxb1 Glut | 11 | Foxb1, B130024G19Rik | Foxb1, Tcf7l2, Nr2f2 |
| 178 SCig Foxb1 Otx2 Glut | 4 | Foxb1, Nfix | Foxb1, Nfix |
| 179 SCdg-PAG Tfap2b Glut | 7 | Tfap2b, Bnc2, D130079A08Rik | Tfap2b, Bnc2, Sox5, Myt1l |
| 180 SCiw Pitx2 Glut | 19 | Pitx2, Bnc2 | Pitx2, Bnc2 |
| 181 IC Tfap2d Maf Glut | 38 | Tfap2d, En1, Irx2, Zfhx4 | Tfap2d, En1, Irx2, Zfhx4 |
| 182 CUN-PPN Evx2 Meis2 Glut | 32 | Evx2, C1ql4, Slc5a7 | Evx2, Myt1l, En1, Meis2 |
| 183 PBG Mtnr1a Glut-Chol | 1 | Mtnr1a, Evx1os | Ikzf1, Evx1 |
| 184 PAG Tcf24 Glut | 1 | Tcf24 | Nkx2-1, Otp, Onecut3 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `155 PRC-PAG Pax6 Glut` aging DEGs: 3222401L13Rik, 6330411D24Rik, AC149090.1, Adgrl2, Chsy3, Gm30382[r3]
- `159 IF-RL-CLI-PAG Foxa1 Glut` aging DEGs: 3222401L13Rik, AC149090.1, Gm47283, Slc5a5, Spink10, Tsix[r3]
- `160 PAG-SC Neurod2 Meis2 Glut` aging DEGs: 4732463B04Rik, AC149090.1, Arxes1, Erh, Fmn1, Gm47283[r3]
- `161 PAG Pou4f3 Glut` aging DEGs: 3222401L13Rik, AC149090.1, Erh, Gm47283, Gpx3, Kcnq5[r3]
- `162 CUN Evx2 Lhx2 Glut` aging DEGs: 3222401L13Rik, AC149090.1, BC039966, Ccnd1, Ccnd2, Egr1[r3]
- `165 PAG-MRN Pou3f1 Glut` aging DEGs: 3222401L13Rik, AC149090.1, Gm47283, Slc5a5, Tsix[r3]
- `167 PRC-PAG Tcf7l2 Irx2 Glut` aging DEGs: 3222401L13Rik, AC149090.1, BC039966, Gm47283, Isca1, Slc15a2[r3]
- `169 PAG-SC Pou4f1 Zic1 Glut` aging DEGs: 3222401L13Rik, AC149090.1, BC039966, Egr1, Erh, Gm47283[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-Glut-Sero-Dopa` (`Glut, Chol, Dopa`) by class combinatorial signature (Tfap2d, Barhl1, Shox2, C1ql4) and transcription factor code (Shox2, Bnc2, Barhl1, Ebf2)[r1].
- Spatially localized via whole-brain MERFISH to MB, TH, CB, HY, P, MY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_19`, 37 subclasses / 661 clusters).
