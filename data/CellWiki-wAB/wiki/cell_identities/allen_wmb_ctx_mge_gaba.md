---
id: allen_wmb_ctx_mge_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain CTX-MGE GABA (Allen WMB 07 CTX-MGE GABA)
aliases:
- 07 CTX-MGE GABA
- CTX-MGE GABA
- CS20230722_CLAS_07
- Allen WMB CTX-MGE GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Cort
    - Lhx6
    - Dmrt2
    - Rbp4
    - Sst
    - Pdyn
  chromatin:
    motifs:
    - Lhx6
    - Arid5a
    - Nr2e1
    - Maf
    - Nfib
  spatial:
    pos:
    - Moxd1
    - Rbp4
    - Edaradd
    - Pdyn
    - Crhbp
    - Npas1
---

# Mouse Whole-Brain CTX-MGE GABA (Allen WMB 07 CTX-MGE GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `07 CTX-MGE GABA` (`CS20230722_CLAS_07`), covering 4 subclasses and 105 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Cort[r1], +Lhx6[r1], +Dmrt2[r1], +Rbp4[r1], +Sst[r1], +Pdyn[r1]; neurotransmitter class `GABA`; encompasses 4 subclasses and 105 clusters (~122,085 10X cells) in neighborhood `Subpallium-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Lhx6[r1], motif:Arid5a[r1], motif:Nr2e1[r1], motif:Maf[r1], motif:Nfib[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Moxd1[r2], +Rbp4[r2], +Edaradd[r2], +Pdyn[r2], +Crhbp[r2], +Npas1[r2]; enriched CCFv3 regions: Isocortex, RHP, HIP, OLF, CTXsp, sAMY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 050 Lamp5 Lhx6 Gaba | 8 | Mctp2, Lhx6, Cryab | Arid5a, Lhx6, Nr2e1 |
| 051 Pvalb chandelier Gaba | 2 | Pvalb, Vipr2 | Maf, Lhx6, Nfib, Scrt2 |
| 052 Pvalb Gaba | 22 | Rbp4, Lhx6, Zfp804b | Creb5, Lhx6, Klf5 |
| 053 Sst Gaba | 73 | Rbp4, Lhx6, Reln | Mafb, Npas1, Sox6, Zeb2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `050 Lamp5 Lhx6 Gaba` aging DEGs: Akain1, B020031H02Rik, Chrm3, Dpysl3, Fat1, Igf1[r3]
- `051 Pvalb chandelier Gaba` aging DEGs: 3222401L13Rik, Ass1, Ddah1, Grik1, Lrrc38, Marcksl1[r3]
- `052 Pvalb Gaba` aging DEGs: AC149090.1, Cntnap5b, Fstl5, Gt(ROSA)26Sor, Kazald1, Marcksl1[r3]
- `053 Sst Gaba` aging DEGs: Arhgap6, Epha3, Marcksl1, Nefl[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA` (`GABA`) by class combinatorial signature (Cort, Lhx6, Dmrt2, Rbp4) and transcription factor code (Lhx6, Arid5a, Nr2e1, Maf)[r1].
- Spatially localized via whole-brain MERFISH to Isocortex, RHP, HIP, OLF, CTXsp, sAMY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_07`, 4 subclasses / 105 clusters).
