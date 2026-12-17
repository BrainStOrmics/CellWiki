---
id: allen_wmb_vascular
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain Vascular (Allen WMB 33 Vascular)
aliases:
- 33 Vascular
- Vascular
- CS20230722_CLAS_33
- Allen WMB Vascular
cl_id: CL:0000115
parent: endothelial_cell
core_signature:
  rna:
    pos:
    - Slc47a1
    - Apod
    - Acta2
    - Kcnj8
    - Ly6c1
    - Igf2
  chromatin:
    motifs:
    - Foxc1
    - Foxd1
    - Bnc2
    - Aff3
    - Mafb
  spatial:
    pos:
    - Igf2
    - Ccn3
    - Dcn
    - Acta2
    - Cldn5
    - Bmp4
---

# Mouse Whole-Brain Vascular (Allen WMB 33 Vascular)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `33 Vascular` (`CS20230722_CLAS_33`), covering 5 subclasses and 19 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc47a1[r1], +Apod[r1], +Acta2[r1], +Kcnj8[r1], +Ly6c1[r1], +Igf2[r1]; neurotransmitter class `Non-neuronal / mixed`; encompasses 5 subclasses and 19 clusters (~137,493 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Foxc1[r1], motif:Foxd1[r1], motif:Bnc2[r1], motif:Aff3[r1], motif:Mafb[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Igf2[r2], +Ccn3[r2], +Dcn[r2], +Acta2[r2], +Cldn5[r2], +Bmp4[r2]; enriched CCFv3 regions: CB, OLF, Isocortex, MB, MY, P[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 329 ABC NN | 3 | Slc47a1 | Foxd1, Bnc2 |
| 330 VLMC NN | 8 | Apod, Slc6a13 | Foxc1, Aff3, Mafb |
| 331 Peri NN | 2 | Kcnj8 | Tbx18, Tbx2 |
| 332 SMC NN | 3 | Acta2 | Foxc1, Sox6, Nr4a1 |
| 333 Endo NN | 3 | Ly6c1 | Id1, Zfp366 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Non-neuronal / mixed`) by class combinatorial signature (Slc47a1, Apod, Acta2, Kcnj8) and transcription factor code (Foxc1, Foxd1, Bnc2, Aff3)[r1].
- Spatially localized via whole-brain MERFISH to CB, OLF, Isocortex, MB, MY, P[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_33`, 5 subclasses / 19 clusters).
