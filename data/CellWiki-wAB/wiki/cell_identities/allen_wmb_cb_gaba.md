---
id: allen_wmb_cb_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CB GABA (Allen WMB 28 CB GABA)
aliases:
- 28 CB GABA
- CB GABA
- CS20230722_CLAS_28
- Allen WMB CB GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Slc6a5
    - Zfp385c
    - Il22
    - Bmp6
    - Sorcs3
    - Pcp2
  chromatin:
    motifs:
    - Tfap2b
    - Pax2
    - Smad3
    - Zic5
    - Nr2f2
  spatial:
    pos:
    - Skor1
    - Slc6a5
    - Ntn1
    - Tfap2b
    - Ppp1r17
    - Igfbp2
---

# Mouse Whole-Brain CB GABA (Allen WMB 28 CB GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `28 CB GABA` (`CS20230722_CLAS_28`), covering 6 subclasses and 30 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc6a5[r1], +Zfp385c[r1], +Il22[r1], +Bmp6[r1], +Sorcs3[r1], +Pcp2[r1]; neurotransmitter class `GABA-Glyc, GABA`; encompasses 6 subclasses and 30 clusters (~50,880 10X cells) in neighborhood `MB-HB-CB-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Tfap2b[r1], motif:Pax2[r1], motif:Smad3[r1], motif:Zic5[r1], motif:Nr2f2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Skor1[r2], +Slc6a5[r2], +Ntn1[r2], +Tfap2b[r2], +Ppp1r17[r2], +Igfbp2[r2]; enriched CCFv3 regions: CB, MY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 308 DCO Il22 Gly-Gaba | 10 | Tmem204, Slc6a5 | Zic5, Pax2, Nr2f2 |
| 309 CB PLI Gly-Gaba | 9 | Bmp6, Slc6a5, Zic1, Shisa9, Rgs6 | Neurod6, Tfap2b, Pax2, Zic1 |
| 310 CBX Golgi Gly-Gaba | 2 | Zfp385c, Slc6a5 | Id3, Tfap2b, Myt1l |
| 311 CBX MLI Megf11 Gaba | 4 | Homer3, Tfap2b, Sorcs3, Cacna1e | Smad3, Tfap2b, Hopx |
| 312 CBX MLI Cdh22 Gaba | 1 | 4930523C07Rik, Cacng2, Shisa8 | Smad3, Tfap2b, En2 |
| 313 CBX Purkinje Gaba | 4 | Pcp2 | Hes3 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-CB-GABA` (`GABA-Glyc, GABA`) by class combinatorial signature (Slc6a5, Zfp385c, Il22, Bmp6) and transcription factor code (Tfap2b, Pax2, Smad3, Zic5)[r1].
- Spatially localized via whole-brain MERFISH to CB, MY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_28`, 6 subclasses / 30 clusters).
