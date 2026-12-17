---
id: allen_wmb_lsx_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain LSX GABA (Allen WMB 10 LSX GABA)
aliases:
- 10 LSX GABA
- LSX GABA
- CS20230722_CLAS_10
- Allen WMB LSX GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Prdm12
    - Col6a3
    - Sp8
    - Lhx8
    - Arhgef38
    - Fgf3
  chromatin:
    motifs:
    - Prdm12
    - Prdm16
    - Myt1l
    - Zic5
    - Isl1
  spatial:
    pos:
    - Sp8
    - Clic6
    - Igfbpl1
    - Met
    - Nts
    - Isl1
---

# Mouse Whole-Brain LSX GABA (Allen WMB 10 LSX GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `10 LSX GABA` (`CS20230722_CLAS_10`), covering 6 subclasses and 146 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Prdm12[r1], +Col6a3[r1], +Sp8[r1], +Lhx8[r1], +Arhgef38[r1], +Fgf3[r1]; neurotransmitter class `GABA`; encompasses 6 subclasses and 146 clusters (~30,313 10X cells) in neighborhood `Subpallium-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Prdm12[r1], motif:Prdm16[r1], motif:Myt1l[r1], motif:Zic5[r1], motif:Isl1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Sp8[r2], +Clic6[r2], +Igfbpl1[r2], +Met[r2], +Nts[r2], +Isl1[r2]; enriched CCFv3 regions: LSX, PAL, OLF[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 067 LSX Sall3 Pax6 Gaba | 8 | Prdm12, Eya4, Gria1 | Prdm12, Pax6, Sall3 |
| 068 LSX Otx2 Gaba | 24 | Otx2os1, Ptk2b, Slc32a1 | Otx2, Sp9, Six3 |
| 069 LSX Nkx2-1 Gaba | 41 | C130074G19Rik, Lbhd2, Slc32a1, Tox | Zic5, Sp8, Prdm16, Zic4 |
| 070 LSX Prdm12 Slit2 Gaba | 34 | Prdm12, Hs3st2, Shisa9, Runx1t1 | Prdm12, Myt1l, Prdm16, Isl1 |
| 071 LSX Prdm12 Zeb2 Gaba | 25 | Ano1, Myo5b, Zeb2, Slc18a2 | Prdm12, Myt1l, Zeb2, Isl1 |
| 072 LSX Sall3 Lmo1 Gaba | 14 | Col6a3, Trpc4, Ptprm | Prdm12, Zic5, Zeb2, Myt1l |

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA` (`GABA`) by class combinatorial signature (Prdm12, Col6a3, Sp8, Lhx8) and transcription factor code (Prdm12, Prdm16, Myt1l, Zic5)[r1].
- Spatially localized via whole-brain MERFISH to LSX, PAL, OLF[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_10`, 6 subclasses / 146 clusters).
