---
id: allen_wmb_sub_snc_vta_ramb_foxa1_dopa
type: cell_identity
granularity: cell_type
title: Mouse SNc-VTA-RAmb Foxa1 Dopa (Allen WMB Subclass 215 SNc-VTA-RAmb Foxa1 Dopa)
aliases:
- 215 SNc-VTA-RAmb Foxa1 Dopa
- SNc-VTA-RAmb Foxa1 Dopa
- CS20230722_SUBC_215
cl_id: CL:0000700
parent: allen_wmb_mb_dopa
core_signature:
  rna:
    pos:
    - Slc6a3
    - Ntn1
  chromatin:
    motifs:
    - Pitx3
    - En1
  spatial:
    pos:
    - Slc6a3
    - Foxa2
    - Npbwr1
    - Vip
    - Ebf2
    - Chrnb3
---

# Mouse SNc-VTA-RAmb Foxa1 Dopa (Allen WMB Subclass 215 SNc-VTA-RAmb Foxa1 Dopa)

> Canonical Allen Brain Mouse Whole-Brain subclass `215 SNc-VTA-RAmb Foxa1 Dopa` (`CS20230722_SUBC_215`) within class [[allen_wmb_mb_dopa]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc6a3[r1], +Ntn1[r1]; neurotransmitter `Dopa`; 43 WMB clusters (~4,301 10X cells) under class [[allen_wmb_mb_dopa]][r1].
- **TF Code** (`Allen WMB`): motif:Pitx3[r1], motif:En1[r1][r1].
- **Spatial** (`MERFISH`): +Slc6a3[r2], +Foxa2[r2], +Npbwr1[r2], +Vip[r2], +Ebf2[r2], +Chrnb3[r2]; CCFv3 anatomical distribution: MB, HY[r2].
- **Aging DEGs** (`Allen Aging WMB`): 3222401L13Rik, Marcksl1, Slc5a5, Zc3hav1[r3].

## Distinguishing

- Defined within [[allen_wmb_mb_dopa]] by combinatorial marker panel (Slc6a3, Ntn1) and TFs (Pitx3, En1) across MB, HY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `215 SNc-VTA-RAmb Foxa1 Dopa` (`CS20230722_SUBC_215`).
