---
id: allen_wmb_sub_cbx_purkinje_gaba
type: cell_identity
granularity: cell_type
title: Mouse CBX Purkinje Gaba (Allen WMB Subclass 313 CBX Purkinje Gaba)
aliases:
- 313 CBX Purkinje Gaba
- CBX Purkinje Gaba
- CS20230722_SUBC_313
cl_id: CL:0000121
parent: allen_wmb_cb_gaba
core_signature:
  rna:
    pos:
    - Pcp2
  chromatin:
    motifs:
    - Hes3
  spatial:
    pos:
    - Ppp1r17
    - Col5a1
    - Zfpm2
    - Corin
    - Col27a1
    - Th
---

# Mouse CBX Purkinje Gaba (Allen WMB Subclass 313 CBX Purkinje Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `313 CBX Purkinje Gaba` (`CS20230722_SUBC_313`) within class [[allen_wmb_cb_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Pcp2[r1]; neurotransmitter `GABA`; 4 WMB clusters (~34 10X cells) under class [[allen_wmb_cb_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Hes3[r1][r1].
- **Spatial** (`MERFISH`): +Ppp1r17[r2], +Col5a1[r2], +Zfpm2[r2], +Corin[r2], +Col27a1[r2], +Th[r2]; CCFv3 anatomical distribution: CB[r2].

## Distinguishing

- Defined within [[allen_wmb_cb_gaba]] by combinatorial marker panel (Pcp2) and TFs (Hes3) across CB[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `313 CBX Purkinje Gaba` (`CS20230722_SUBC_313`).
