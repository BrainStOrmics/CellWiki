---
id: allen_wmb_sub_peri_nn
type: cell_identity
granularity: cell_type
title: Mouse Peri NN (Allen WMB Subclass 331 Peri NN)
aliases:
- 331 Peri NN
- Peri NN
- CS20230722_SUBC_331
cl_id: CL:0000669
parent: allen_wmb_vascular
core_signature:
  rna:
    pos:
    - Kcnj8
  chromatin:
    motifs:
    - Tbx18
    - Tbx2
  spatial:
    pos:
    - Abcc9
    - Kcnj8
    - Igf2
    - Angpt1
---

# Mouse Peri NN (Allen WMB Subclass 331 Peri NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `331 Peri NN` (`CS20230722_SUBC_331`) within class [[allen_wmb_vascular]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Kcnj8[r1]; neurotransmitter `NA`; 2 WMB clusters (~24,907 10X cells) under class [[allen_wmb_vascular]][r1].
- **TF Code** (`Allen WMB`): motif:Tbx18[r1], motif:Tbx2[r1][r1].
- **Spatial** (`MERFISH`): +Abcc9[r2], +Kcnj8[r2], +Igf2[r2], +Angpt1[r2]; CCFv3 anatomical distribution: Isocortex, CB, OLF, MB, MY[r2].

## Distinguishing

- Defined within [[allen_wmb_vascular]] by combinatorial marker panel (Kcnj8) and TFs (Tbx18, Tbx2) across Isocortex, CB, OLF, MB, MY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `331 Peri NN` (`CS20230722_SUBC_331`).
