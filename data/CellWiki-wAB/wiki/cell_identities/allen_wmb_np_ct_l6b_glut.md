---
id: allen_wmb_np_ct_l6b_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain NP-CT-L6b Glut (Allen WMB 02 NP-CT-L6b Glut)
aliases:
- 02 NP-CT-L6b Glut
- NP-CT-L6b Glut
- CS20230722_CLAS_02
- Allen WMB NP-CT-L6b Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Ccn2
    - Cplx3
    - Krt80
    - Hs3st4
    - Nxph3
    - Rxfp1
  chromatin:
    motifs:
    - Foxp2
    - Satb2
    - Pou6f2
    - Fezf2
    - Nr2f2
  spatial:
    pos:
    - Arhgap25
    - Rxfp1
    - Clic5
    - Sla
    - Hs3st4
    - Moxd1
---

# Mouse Whole-Brain NP-CT-L6b Glut (Allen WMB 02 NP-CT-L6b Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `02 NP-CT-L6b Glut` (`CS20230722_CLAS_02`), covering 8 subclasses and 83 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Ccn2[r1], +Cplx3[r1], +Krt80[r1], +Hs3st4[r1], +Nxph3[r1], +Rxfp1[r1]; neurotransmitter class `Glut`; encompasses 8 subclasses and 83 clusters (~310,198 10X cells) in neighborhood `Pallium-Glut`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Foxp2[r1], motif:Satb2[r1], motif:Pou6f2[r1], motif:Fezf2[r1], motif:Nr2f2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Arhgap25[r2], +Rxfp1[r2], +Clic5[r2], +Sla[r2], +Hs3st4[r2], +Moxd1[r2]; enriched CCFv3 regions: Isocortex, RHP, OLF, CTXsp, HIP, STRd[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 027 L6b EPd Glut | 7 | Calca, Satb2 | Pou6f2, Satb2, Fezf2, Bcl11b |
| 028 L6b/CT ENT Glut | 14 | Cplx3, Nxph3, Npr3 | Foxp2, Satb2, Nr2f2, Zeb2 |
| 029 L6b CTX Glut | 12 | Clic5, Cplx3 | Foxp2, Satb2, Pou6f2, Zfpm2 |
| 030 L6 CT CTX Glut | 22 | Syt6, Tbr1, Rprm | Foxp2, Satb2, Pou3f3, Zfpm2 |
| 031 CT SUB Glut | 3 | Sntb1, Prss35, Ankrd33b | Foxp2, Tbr1, Rorb, Nr2f2 |
| 032 L5 NP CTX Glut | 16 | Nxph1, Fezf2, Satb2 | Foxp2, Fezf2, Meis2, Pou3f3 |
| 033 NP SUB Glut | 6 | Crybg1, Nxph3 | Mafa, Fezf2, Rorb, Nr4a2 |
| 034 NP PPP Glut | 3 | Aox3, Rxfp1 | Foxp2, Satb2, Pou3f3, Nr2f2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `028 L6b/CT ENT Glut` aging DEGs: 1700016P03Rik, AC149090.1, Arc, Bach2, Cacna2d3, Ccnd2[r3]
- `029 L6b CTX Glut` aging DEGs: AC149090.1, Ccnd2, Daam2, Epha3, F2r, Glra3[r3]
- `030 L6 CT CTX Glut` aging DEGs: AC149090.1, Ccnd2, Cdh12, Cntn3, Epha3, Gm40518[r3]
- `031 CT SUB Glut` aging DEGs: 2410018L13Rik, Arc, AY036118, B3glct, Bach2, Cadps2[r3]
- `032 L5 NP CTX Glut` aging DEGs: 3222401L13Rik, AC149090.1, Ar, Atp1b2, Auts2, Cldn34c1[r3]
- `033 NP SUB Glut` aging DEGs: 2410018L13Rik, AC149090.1, Ar, AY036118, Cog7, Cyp26b1[r3]
- `034 NP PPP Glut` aging DEGs: 5330434G04Rik, Angpt1, Ar, Auts2, Caln1, Ccnd2[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Pallium-Glut` (`Glut`) by class combinatorial signature (Ccn2, Cplx3, Krt80, Hs3st4) and transcription factor code (Foxp2, Satb2, Pou6f2, Fezf2)[r1].
- Spatially localized via whole-brain MERFISH to Isocortex, RHP, OLF, CTXsp, HIP, STRd[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_02`, 8 subclasses / 83 clusters).
