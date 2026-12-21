---
id: allen_wmb_sub_ependymal_nn
type: cell_identity
granularity: cell_type
title: Mouse Ependymal NN (Allen WMB Subclass 323 Ependymal NN)
aliases:
- 323 Ependymal NN
- Ependymal NN
- CS20230722_SUBC_323
cl_id: CL:0000065
parent: allen_wmb_astro_epen
core_signature:
  rna:
    pos:
    - Tmem212
    - Rarres2
  chromatin:
    motifs:
    - Foxj1
    - Myb
    - Hey1
  spatial:
    pos:
    - Ttc29
    - Hdc
    - Hoxb3
    - Scn7a
    - Lhfp
    - Cd36
---

# Mouse Ependymal NN (Allen WMB Subclass 323 Ependymal NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `323 Ependymal NN` (`CS20230722_SUBC_323`) within class [[allen_wmb_astro_epen]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Tmem212[r1], +Rarres2[r1]; neurotransmitter `NA`; 12 WMB clusters (~3,259 10X cells) under class [[allen_wmb_astro_epen]][r1].
- **TF Code** (`Allen WMB`): motif:Foxj1[r1], motif:Myb[r1], motif:Hey1[r1][r1].
- **Spatial** (`MERFISH`): +Ttc29[r2], +Hdc[r2], +Hoxb3[r2], +Scn7a[r2], +Lhfp[r2], +Cd36[r2]; CCFv3 anatomical distribution: CB, MB, HIP, HY[r2].

## Distinguishing

- Defined within [[allen_wmb_astro_epen]] by combinatorial marker panel (Tmem212, Rarres2) and TFs (Foxj1, Myb, Hey1) across CB, MB, HIP, HY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `323 Ependymal NN` (`CS20230722_SUBC_323`).
