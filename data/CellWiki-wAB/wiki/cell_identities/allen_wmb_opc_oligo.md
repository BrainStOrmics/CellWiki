---
id: allen_wmb_opc_oligo
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain OPC-Oligo (Allen WMB 31 OPC-Oligo)
aliases:
- 31 OPC-Oligo
- OPC-Oligo
- CS20230722_CLAS_31
- Allen WMB OPC-Oligo
cl_id: CL:0000128
parent: oligodendrocyte
core_signature:
  rna:
    pos:
    - Pdgfra
    - 9630013A20Rik
    - Cldn11
    - Olig1
    - Gpr17
    - Bmp4
  chromatin:
    motifs:
    - Olig2
    - Myt1
    - Sox10
    - St18
  spatial:
    pos:
    - Sox10
    - Bmp4
    - Mog
    - Opalin
    - C1ql1
    - Kif11
---

# Mouse Whole-Brain OPC-Oligo (Allen WMB 31 OPC-Oligo)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `31 OPC-Oligo` (`CS20230722_CLAS_31`), covering 2 subclasses and 23 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Pdgfra[r1], +9630013A20Rik[r1], +Cldn11[r1], +Olig1[r1], +Gpr17[r1], +Bmp4[r1]; neurotransmitter class `Non-neuronal / mixed`; encompasses 2 subclasses and 23 clusters (~545,179 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Olig2[r1], motif:Myt1[r1], motif:Sox10[r1], motif:St18[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Sox10[r2], +Bmp4[r2], +Mog[r2], +Opalin[r2], +C1ql1[r2], +Kif11[r2]; enriched CCFv3 regions: MB, Isocortex, MY, P, TH, STRd[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 326 OPC NN | 6 | Pdgfra | Olig2, Myt1 |
| 327 Oligo NN | 17 | Cldn11, Gjc3 | Sox10, St18 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Non-neuronal / mixed`) by class combinatorial signature (Pdgfra, 9630013A20Rik, Cldn11, Olig1) and transcription factor code (Olig2, Myt1, Sox10, St18)[r1].
- Spatially localized via whole-brain MERFISH to MB, Isocortex, MY, P, TH, STRd[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_31`, 2 subclasses / 23 clusters).
