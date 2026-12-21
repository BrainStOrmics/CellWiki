---
id: allen_wmb_sub_endo_nn
type: cell_identity
granularity: cell_type
title: Mouse Endo NN (Allen WMB Subclass 333 Endo NN)
aliases:
- 333 Endo NN
- Endo NN
- CS20230722_SUBC_333
cl_id: CL:0000115
parent: allen_wmb_vascular
core_signature:
  rna:
    pos:
    - Ly6c1
  chromatin:
    motifs:
    - Id1
    - Zfp366
  spatial:
    pos:
    - Cldn5
    - Vegfc
    - Adgrf5
    - Car4
    - Unc13c
---

# Mouse Endo NN (Allen WMB Subclass 333 Endo NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `333 Endo NN` (`CS20230722_SUBC_333`) within class [[allen_wmb_vascular]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Ly6c1[r1]; neurotransmitter `NA`; 3 WMB clusters (~88,011 10X cells) under class [[allen_wmb_vascular]][r1].
- **TF Code** (`Allen WMB`): motif:Id1[r1], motif:Zfp366[r1][r1].
- **Spatial** (`MERFISH`): +Cldn5[r2], +Vegfc[r2], +Adgrf5[r2], +Car4[r2], +Unc13c[r2]; CCFv3 anatomical distribution: Isocortex, MB, CB, OLF, MY[r2].

## Distinguishing

- Defined within [[allen_wmb_vascular]] by combinatorial marker panel (Ly6c1) and TFs (Id1, Zfp366) across Isocortex, MB, CB, OLF, MY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `333 Endo NN` (`CS20230722_SUBC_333`).
