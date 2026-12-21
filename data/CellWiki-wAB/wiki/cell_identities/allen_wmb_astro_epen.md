---
id: allen_wmb_astro_epen
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain Astro-Epen (Allen WMB 30 Astro-Epen)
aliases:
- 30 Astro-Epen
- Astro-Epen
- CS20230722_CLAS_30
- Allen WMB Astro-Epen
cl_id: CL:0000127
parent: astrocyte
core_signature:
  rna:
    pos:
    - Gfap
    - Gja1
    - S1pr1
    - Aqp4
    - Dao
    - Tmem212
  chromatin:
    motifs:
    - Rfx4
    - Nr2f1
    - Pax3
    - Zic4
    - Prdm16
  spatial:
    pos:
    - Gja1
    - Gfap
    - Ttc29
    - Aqp4
    - Hdc
    - B230323A14Rik
---

# Mouse Whole-Brain Astro-Epen (Allen WMB 30 Astro-Epen)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `30 Astro-Epen` (`CS20230722_CLAS_30`), covering 10 subclasses and 60 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Gfap[r1], +Gja1[r1], +S1pr1[r1], +Aqp4[r1], +Dao[r1], +Tmem212[r1]; neurotransmitter class `Non-neuronal / mixed`; encompasses 10 subclasses and 60 clusters (~308,681 10X cells) in neighborhood `NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Rfx4[r1], motif:Nr2f1[r1], motif:Pax3[r1], motif:Zic4[r1], motif:Prdm16[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Gja1[r2], +Gfap[r2], +Ttc29[r2], +Aqp4[r2], +Hdc[r2], +B230323A14Rik[r2]; enriched CCFv3 regions: CB, OLF, HY, MB, HIP, Isocortex[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 316 Bergmann NN | 1 | Dao, Gdf10 | Pax3, Gli1 |
| 317 Astro-CB NN | 1 | Dao, Cyp26b1 | Rfx4, Pax3, Etv4, Zic4 |
| 318 Astro-NT NN | 10 | Aqp4, Cd38, Agt, Itih3 | Rfx4, Dbx2, Prdm16, Nr2f1 |
| 319 Astro-TE NN | 13 | Gja1, Lhx2, Gpc5, Nr2f1 | Rfx4, Lhx2, Sox9, Nr2f1 |
| 320 Astro-OLF NN | 6 | Gja1, Hs3st3a1 | Rfx4, Olig1, Lhx2, Prdm16 |
| 321 Astroependymal NN | 6 | Gfap, Slit2, Slc7a11, Zic4 | Rfx4, Zic4, Zfhx4, Nr2f1 |
| 322 Tanycyte NN | 8 | Gpr50, Apoe | Sox9, Nkx2-4 |
| 323 Ependymal NN | 12 | Tmem212, Rarres2 | Foxj1, Myb, Hey1 |
| 324 Hypendymal NN | 1 | Sspo, Spag17 | Msx1, Spdef |
| 325 CHOR NN | 2 | Ttr, Kl | Msx1, Lmx1a |

## Distinguishing

- Distinguished within Allen WMB neighborhood `NN-IMN-GC` (`Non-neuronal / mixed`) by class combinatorial signature (Gfap, Gja1, S1pr1, Aqp4) and transcription factor code (Rfx4, Nr2f1, Pax3, Zic4)[r1].
- Spatially localized via whole-brain MERFISH to CB, OLF, HY, MB, HIP, Isocortex[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_30`, 10 subclasses / 60 clusters).
