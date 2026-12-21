---
id: allen_wmb_sub_microglia_nn
type: cell_identity
granularity: cell_type
title: Mouse Microglia NN (Allen WMB Subclass 334 Microglia NN)
aliases:
- 334 Microglia NN
- Microglia NN
- CS20230722_SUBC_334
cl_id: CL:0000129
parent: allen_wmb_immune
core_signature:
  rna:
    pos:
    - C1qa
    - Tmem119
  chromatin:
    motifs:
    - Fli1
    - Sall1
  spatial:
    pos:
    - Ctss
    - Slc1a3
---

# Mouse Microglia NN (Allen WMB Subclass 334 Microglia NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `334 Microglia NN` (`CS20230722_SUBC_334`) within class [[allen_wmb_immune]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +C1qa[r1], +Tmem119[r1]; neurotransmitter `NA`; 1 WMB clusters (~86,232 10X cells) under class [[allen_wmb_immune]][r1].
- **TF Code** (`Allen WMB`): motif:Fli1[r1], motif:Sall1[r1][r1].
- **Spatial** (`MERFISH`): +Ctss[r2], +Slc1a3[r2]; CCFv3 anatomical distribution: Isocortex, OLF, STRd, MB, HIP[r2].

## Distinguishing

- Defined within [[allen_wmb_immune]] by combinatorial marker panel (C1qa, Tmem119) and TFs (Fli1, Sall1) across Isocortex, OLF, STRd, MB, HIP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `334 Microglia NN` (`CS20230722_SUBC_334`).
