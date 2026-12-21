---
id: allen_wmb_sub_chor_nn
type: cell_identity
granularity: cell_type
title: Mouse CHOR NN (Allen WMB Subclass 325 CHOR NN)
aliases:
- 325 CHOR NN
- CHOR NN
- CS20230722_SUBC_325
cl_id: CL:0000127
parent: allen_wmb_astro_epen
core_signature:
  rna:
    pos:
    - Ttr
    - Kl
  chromatin:
    motifs:
    - Msx1
    - Lmx1a
  spatial:
    pos:
    - Igf2
    - Prlr
    - Meis1
    - Slc17a8
---

# Mouse CHOR NN (Allen WMB Subclass 325 CHOR NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `325 CHOR NN` (`CS20230722_SUBC_325`) within class [[allen_wmb_astro_epen]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Ttr[r1], +Kl[r1]; neurotransmitter `NA`; 2 WMB clusters (~476 10X cells) under class [[allen_wmb_astro_epen]][r1].
- **TF Code** (`Allen WMB`): motif:Msx1[r1], motif:Lmx1a[r1][r1].
- **Spatial** (`MERFISH`): +Igf2[r2], +Prlr[r2], +Meis1[r2], +Slc17a8[r2]; CCFv3 anatomical distribution: CB[r2].

## Distinguishing

- Defined within [[allen_wmb_astro_epen]] by combinatorial marker panel (Ttr, Kl) and TFs (Msx1, Lmx1a) across CB[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `325 CHOR NN` (`CS20230722_SUBC_325`).
