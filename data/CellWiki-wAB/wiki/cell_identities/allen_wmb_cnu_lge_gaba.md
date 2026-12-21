---
id: allen_wmb_cnu_lge_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CNU-LGE GABA (Allen WMB 09 CNU-LGE GABA)
aliases:
- 09 CNU-LGE GABA
- CNU-LGE GABA
- CS20230722_CLAS_09
- Allen WMB CNU-LGE GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Sh3rf2
    - Adora2a
    - Drd3
    - Drd1
    - Cyp26b1
    - Npffr2
  chromatin:
    motifs:
    - Foxp2
    - Six3
    - Egr3
    - Arx
    - Tshz1
  spatial:
    pos:
    - Six3
    - Scn4b
    - Drd3
    - Pdyn
    - Clic6
    - Cyp26b1
---

# Mouse Whole-Brain CNU-LGE GABA (Allen WMB 09 CNU-LGE GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `09 CNU-LGE GABA` (`CS20230722_CLAS_09`), covering 7 subclasses and 94 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Sh3rf2[r1], +Adora2a[r1], +Drd3[r1], +Drd1[r1], +Cyp26b1[r1], +Npffr2[r1]; neurotransmitter class `GABA`; encompasses 7 subclasses and 94 clusters (~115,160 10X cells) in neighborhood `Subpallium-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Foxp2[r1], motif:Six3[r1], motif:Egr3[r1], motif:Arx[r1], motif:Tshz1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Six3[r2], +Scn4b[r2], +Drd3[r2], +Pdyn[r2], +Clic6[r2], +Cyp26b1[r2]; enriched CCFv3 regions: STRv, STRd, OLF, CTXsp, sAMY, PAL[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 059 GPe-SI Sox6 Cyp26b1 Gaba | 5 | Lcp1, Sox6 | Npas1, Sox6, Prox1, Arx |
| 060 OT D3 Folh1 Gaba | 4 | Drd3, Prok2 | Foxp2, Isl1, Egr3, Tshz1 |
| 061 STR D1 Gaba | 22 | Prkch, Slc32a1, Drd1 | Ebf1, Six3, Egr3 |
| 062 STR D2 Gaba | 25 | Adora2a, Phactr1, Pcp4l1 | Sox8, Six3, Sp9, Klf5 |
| 063 STR D1 Sema5a Gaba | 11 | Rbp1, Gpr88, Alk | Six3, Egr3, Foxp2, Tox |
| 064 STR-PAL Chst9 Gaba | 15 | Chst9, Six3, Meis2 | Six3, Foxp2, Sp9, Nfib |
| 065 IA Mgp Gaba | 12 | Col23a1, Sp9, Adarb2, Foxg1, Nxph1 | Foxp2, Arx, Nfix, Rreb1 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `061 STR D1 Gaba` aging DEGs: 3222401L13Rik, Adarb2, Astn2, Basp1, Cacna2d2, Cnr1[r3]
- `062 STR D2 Gaba` aging DEGs: 3222401L13Rik, Cdh12, Cdh13, Chrm3, Col25a1, Gm10076[r3]
- `063 STR D1 Sema5a Gaba` aging DEGs: AC149090.1, C530008M17Rik, Car10, Cdh13, Gm10076, Gm16105[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA` (`GABA`) by class combinatorial signature (Sh3rf2, Adora2a, Drd3, Drd1) and transcription factor code (Foxp2, Six3, Egr3, Arx)[r1].
- Spatially localized via whole-brain MERFISH to STRv, STRd, OLF, CTXsp, sAMY, PAL[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_09`, 7 subclasses / 94 clusters).
