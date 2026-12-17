---
id: allen_wmb_mh_lh_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MH-LH Glut (Allen WMB 17 MH-LH Glut)
aliases:
- 17 MH-LH Glut
- MH-LH Glut
- CS20230722_CLAS_17
- Allen WMB MH-LH Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Gpr151
    - Syt15
    - Gng8
    - Sox1ot
    - Pou4f1
    - Nfam1
  chromatin:
    motifs:
    - Nr4a2
    - Pou4f1
    - Sox6
    - Zic4
    - Shox2
  spatial:
    pos:
    - D130009I18Rik
    - D130079A08Rik
    - Wif1
    - Chat
    - Tac2
    - Lpar1
---

# Mouse Whole-Brain MH-LH Glut (Allen WMB 17 MH-LH Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `17 MH-LH Glut` (`CS20230722_CLAS_17`), covering 2 subclasses and 35 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Gpr151[r1], +Syt15[r1], +Gng8[r1], +Sox1ot[r1], +Pou4f1[r1], +Nfam1[r1]; neurotransmitter class `Glut`; encompasses 2 subclasses and 35 clusters (~10,770 10X cells) in neighborhood `TH-EPI-Glut`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Nr4a2[r1], motif:Pou4f1[r1], motif:Sox6[r1], motif:Zic4[r1], motif:Shox2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +D130009I18Rik[r2], +D130079A08Rik[r2], +Wif1[r2], +Chat[r2], +Tac2[r2], +Lpar1[r2]; enriched CCFv3 regions: TH, HIP[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 145 MH Tac2 Glut | 21 | Ano1, Gng8 | Sox6, Nr4a2, Pou4f1 |
| 146 LH Pou4f1 Sox1 Glut | 14 | Sox1ot, Pou4f1 | Pou4f1, Zic4, Shox2, Nr4a2 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `TH-EPI-Glut` (`Glut`) by class combinatorial signature (Gpr151, Syt15, Gng8, Sox1ot) and transcription factor code (Nr4a2, Pou4f1, Sox6, Zic4)[r1].
- Spatially localized via whole-brain MERFISH to TH, HIP[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_17`, 2 subclasses / 35 clusters).
