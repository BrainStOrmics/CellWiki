---
id: allen_wmb_it_et_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain IT-ET Glut (Allen WMB 01 IT-ET Glut)
aliases:
- 01 IT-ET Glut
- IT-ET Glut
- CS20230722_CLAS_01
- Allen WMB IT-ET Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Slc17a7
    - Dcn
    - Satb2
    - Gm6260
    - Met
    - Igfn1
  chromatin:
    motifs:
    - Satb2
    - Fezf2
    - Nr2f2
    - Pou6f2
    - Zfhx4
  spatial:
    pos:
    - Dcn
    - Ccdc3
    - Rxfp1
    - Smoc2
    - Dio3
    - Met
---

# Mouse Whole-Brain IT-ET Glut (Allen WMB 01 IT-ET Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `01 IT-ET Glut` (`CS20230722_CLAS_01`), covering 26 subclasses and 402 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc17a7[r1], +Dcn[r1], +Satb2[r1], +Gm6260[r1], +Met[r1], +Igfn1[r1]; neurotransmitter class `Glut`; encompasses 26 subclasses and 402 clusters (~1,095,484 10X cells) in neighborhood `Pallium-Glut`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Satb2[r1], motif:Fezf2[r1], motif:Nr2f2[r1], motif:Pou6f2[r1], motif:Zfhx4[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Dcn[r2], +Ccdc3[r2], +Rxfp1[r2], +Smoc2[r2], +Dio3[r2], +Met[r2]; enriched CCFv3 regions: Isocortex, RHP, OLF, CTXsp, HIP, sAMY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 001 CLA-EPd-CTX Car3 Glut | 5 | Car3, Slc17a7 | Cux2, Satb2, Nr4a2, Zfhx4 |
| 002 IT EP-CLA Glut | 17 | Npsr1, Satb2, Plekha2 | Satb2, Pparg, Bcl11b, Foxo6 |
| 003 L5/6 IT TPE-ENT Glut | 10 | Susd5, Slc17a7, Mas1 | Sox9, Satb2, Fezf2, Pou6f2 |
| 004 L6 IT CTX Glut | 22 | Herc6, Slc17a7, Blnk, Sulf1, Gucy1a1 | Pou6f2, Satb2, Pparg, Bcl11b |
| 005 L5 IT CTX Glut | 11 | Trbc2, Slc17a7, Prrg1, Arhgap25 | Mkx, Satb2, Fezf2, Pou6f2 |
| 006 L4/5 IT CTX Glut | 37 | Col26a1, Satb2, Herc6, Rorb | Rorb, Satb2, Lhx2, Cux2 |
| 007 L2/3 IT CTX Glut | 18 | Stard8, Slc17a7, Ccbe1, Otof | Glis3, Satb2, Lhx2, Zfhx4 |
| 008 L2/3 IT ENT Glut | 17 | Cd44, Slc17a7, Cemip | Cux2, Satb2, Neurod2, Nr2f2 |
| 009 L2/3 IT PIR-ENTl Glut | 28 | Igfn1, Cntnap5a, Dach1, Bcl11a | Zfp536, Tbr1, Egr3, Zfhx4 |
| 010 IT AON-TT-DP Glut | 20 | Abi3bp, C1ql3, Prss23 | Zfp536, Tbr1, Egr3, Zfhx4 |
| 011 L2 IT ENT-po Glut | 6 | Lef1, Itpka | Lef1, Neurod6, Nr4a2 |
| 012 MEA Slc17a7 Glut | 23 | Zic5, Slc17a7, Crym | Zic5, Bhlhe22, Egr3 |
| 013 COAp Grxcr2 Glut | 6 | Trh, Slc17a7 | Foxo1, Neurod2, Egr3, Rorb |
| 014 LA-BLA-BMA-PA Glut | 31 | Calb2, Ccn3, C1ql3, Man1a | Id4, Fezf2, Bcl11b, Nr2f2 |
| 015 ENTmv-PA-COAp Glut | 9 | Abca8a, Sv2b, Dcn | Id4, Neurod2, Fosl2, Lhx9 |
| 016 CA1-ProS Glut | 35 | Fibcd1, Spink8 | Zfhx4, Neurod6, Fezf2, Bcl6 |
| 017 CA3 Glut | 22 | Tspan18, Slc17a7, Hes1 | Lhx9, Neurod6, Foxg1, Hopx |
| 018 L2 IT PPP-APr Glut | 11 | Ctxn3, Satb2, Tll1 | Glis3, Satb2, Pou3f3, Tox |
| 019 L2/3 IT PPP Glut | 13 | Cdc14a, Satb2, Meis2 | Cux2, Satb2, Lhx2, Tshz2 |
| 020 L2/3 IT RSP Glut | 5 | Cxcl14, Satb2, Grik3, Brinp3 | Pparg, Ovol2, Tshz2, Tox |
| 021 L4 RSP-ACA Glut | 2 | Il22, Cbln1 | Irf8, Myt1l, Tshz2 |
| 022 L5 ET CTX Glut | 34 | Lratd2, Slc17a7, Fezf2 | L3mbtl4, Fezf2, Bcl11b, Mkx |
| 023 SUB-ProS Glut | 15 | Rab38, Pou3f1, Hcn1 | Fezf2, Bcl6, Sox8, Zfpm2 |
| 024 L5 PPP Glut | 1 | Lipm | L3mbtl4, Satb2, Fezf2, Nr2f2 |
| 025 CA2-FC-IG Glut | 3 | Map3k15, Slc17a7 | Zfp536, Ovol2, Fezf2 |
| 026 NLOT Rho Glut | 1 | Sim1, Slc17a7 | Sim1, Tbr1 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `001 CLA-EPd-CTX Car3 Glut` aging DEGs: AC149090.1, Adamtsl1, Aldh1a1, Anxa11, Ar, Cavin1[r3]
- `002 IT EP-CLA Glut` aging DEGs: 4930555F03Rik, A230006K03Rik, Atp1b2, AY036118, C130073E24Rik, Ccnd1[r3]
- `003 L5/6 IT TPE-ENT Glut` aging DEGs: A2ml1, AC149090.1, Adamts3, Adcy2, Adra1a, Ar[r3]
- `004 L6 IT CTX Glut` aging DEGs: AC149090.1, Adra1a, Aldoc, Ar, Atp1b2, Bmpr1b[r3]
- `005 L5 IT CTX Glut` aging DEGs: AC149090.1, Aldoc, Arhgap15, Ass1, Cbln2, Cyp11a1[r3]
- `006 L4/5 IT CTX Glut` aging DEGs: AC149090.1, Cdh13, Dcc, Dgkb, Epha3, Fbn2[r3]
- `007 L2/3 IT CTX Glut` aging DEGs: 5330434G04Rik, AC149090.1, Adra1a, Atp1b2, Cdh18, Cntnap5b[r3]
- `008 L2/3 IT ENT Glut` aging DEGs: AC149090.1, Arc, Ephb1, Fos, Gpc5, Grin3a[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Pallium-Glut` (`Glut`) by class combinatorial signature (Slc17a7, Dcn, Satb2, Gm6260) and transcription factor code (Satb2, Fezf2, Nr2f2, Pou6f2)[r1].
- Spatially localized via whole-brain MERFISH to Isocortex, RHP, OLF, CTXsp, HIP, sAMY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_01`, 26 subclasses / 402 clusters).
