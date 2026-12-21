---
id: allen_wmb_cnu_mge_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CNU-MGE GABA (Allen WMB 08 CNU-MGE GABA)
aliases:
- 08 CNU-MGE GABA
- CNU-MGE GABA
- CS20230722_CLAS_08
- Allen WMB CNU-MGE GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Lhx8
    - Gbx1
    - Lhx6
    - Moxd1
    - Hhip
    - Slc5a7
  chromatin:
    motifs:
    - Lhx6
    - St18
    - Sox2
    - Zic1
    - Maf
  spatial:
    pos:
    - Lhx8
    - Moxd1
    - Sox6
    - Chat
    - Crhbp
    - Arhgap28
---

# Mouse Whole-Brain CNU-MGE GABA (Allen WMB 08 CNU-MGE GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `08 CNU-MGE GABA` (`CS20230722_CLAS_08`), covering 5 subclasses and 105 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Lhx8[r1], +Gbx1[r1], +Lhx6[r1], +Moxd1[r1], +Hhip[r1], +Slc5a7[r1]; neurotransmitter class `GABA, Chol`; encompasses 5 subclasses and 105 clusters (~18,849 10X cells) in neighborhood `Subpallium-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Lhx6[r1], motif:St18[r1], motif:Sox2[r1], motif:Zic1[r1], motif:Maf[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Lhx8[r2], +Moxd1[r2], +Sox6[r2], +Chat[r2], +Crhbp[r2], +Arhgap28[r2]; enriched CCFv3 regions: PAL, STRv, sAMY, STRd, OLF, CTXsp[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 054 STR Prox1 Lhx6 Gaba | 10 | Gna14, Lhx6 | St18, Maf, Sox2 |
| 055 STR Lhx8 Gaba | 6 | Lhx8, St18 | St18, Lhx6, Zic1 |
| 056 Sst Chodl Gaba | 18 | Lhx6, Hhip | L3mbtl4, Lhx6, Sox2, Rarb |
| 057 NDB-SI-MA-STRv Lhx8 Gaba | 55 | Gbx1, Lhx6, Sox6 | Gbx1, Lhx6, Sox6 |
| 058 PAL-STR Gaba-Chol | 16 | Chat, Lhx8 | Nkx2-1, Zic1, Nfib, Tshz2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `054 STR Prox1 Lhx6 Gaba` aging DEGs: Aldoc, Gng13, Gt(ROSA)26Sor, Marcksl1, Myo16, Prkcg[r3]
- `056 Sst Chodl Gaba` aging DEGs: AW551984, Cntnap5b, Ddah1, Erbb4, Gpc6, Gt(ROSA)26Sor[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA` (`GABA, Chol`) by class combinatorial signature (Lhx8, Gbx1, Lhx6, Moxd1) and transcription factor code (Lhx6, St18, Sox2, Zic1)[r1].
- Spatially localized via whole-brain MERFISH to PAL, STRv, sAMY, STRd, OLF, CTXsp[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_08`, 5 subclasses / 105 clusters).
