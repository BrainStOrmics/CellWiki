---
id: allen_wmb_ctx_cge_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CTX-CGE GABA (Allen WMB 06 CTX-CGE GABA)
aliases:
- 06 CTX-CGE GABA
- CTX-CGE GABA
- CS20230722_CLAS_06
- Allen WMB CTX-CGE GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Vip
    - Htr3a
    - Cplx3
    - Ndnf
    - Teddm3
    - Col14a1
  chromatin:
    motifs:
    - Npas1
    - Prox1
    - Maf
    - Sall1
    - Sp8
  spatial:
    pos:
    - Vip
    - Htr3a
    - Ndnf
    - Rxfp1
    - Tac2
    - Ccbe1
---

# Mouse Whole-Brain CTX-CGE GABA (Allen WMB 06 CTX-CGE GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `06 CTX-CGE GABA` (`CS20230722_CLAS_06`), covering 4 subclasses and 101 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Vip[r1], +Htr3a[r1], +Cplx3[r1], +Ndnf[r1], +Teddm3[r1], +Col14a1[r1]; neurotransmitter class `GABA`; encompasses 4 subclasses and 101 clusters (~139,032 10X cells) in neighborhood `Subpallium-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Npas1[r1], motif:Prox1[r1], motif:Maf[r1], motif:Sall1[r1], motif:Sp8[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Vip[r2], +Htr3a[r2], +Ndnf[r2], +Rxfp1[r2], +Tac2[r2], +Ccbe1[r2]; enriched CCFv3 regions: Isocortex, OLF, HIP, RHP, CTXsp, sAMY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 046 Vip Gaba | 41 | Grpr, Vip | Sall1, Prox1, Npas1 |
| 047 Sncg Gaba | 22 | Egln3, Dlx1as, Galnt18 | Npas1, Sp8 |
| 048 RHP-COA Ndnf Gaba | 20 | Ndnf, Htr3a, Gad2, Ntng1 | Npas1, Arx, Zeb2, Myt1l |
| 049 Lamp5 Gaba | 18 | Cplx3, Ndnf | Prox1, Maf, Dlx1, Tox3 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `046 Vip Gaba` aging DEGs: Cmss1, Gm4258, Gt(ROSA)26Sor, Srgap1[r3]
- `047 Sncg Gaba` aging DEGs: Mar1, Kcnd2, Marcksl1, Thsd7b[r3]
- `048 RHP-COA Ndnf Gaba` aging DEGs: Marcksl1, Nefl, Pcdhb3, Plp1[r3]
- `049 Lamp5 Gaba` aging DEGs: Gt(ROSA)26Sor, Lin28b, Pcdh15, Prkg1, Prune2, Ptk2b[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA` (`GABA`) by class combinatorial signature (Vip, Htr3a, Cplx3, Ndnf) and transcription factor code (Npas1, Prox1, Maf, Sall1)[r1].
- Spatially localized via whole-brain MERFISH to Isocortex, OLF, HIP, RHP, CTXsp, sAMY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_06`, 4 subclasses / 101 clusters).
