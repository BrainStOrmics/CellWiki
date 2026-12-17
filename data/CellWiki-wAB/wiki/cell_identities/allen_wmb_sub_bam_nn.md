---
id: allen_wmb_sub_bam_nn
type: cell_identity
granularity: cell_type
title: Mouse BAM NN (Allen WMB Subclass 335 BAM NN)
aliases:
- 335 BAM NN
- BAM NN
- CS20230722_SUBC_335
cl_id: CL:0000129
parent: allen_wmb_immune
core_signature:
  rna:
    pos:
    - Mrc1
    - Maf
  chromatin:
    motifs:
    - Fli1
    - Etv1
    - Runx1
    - Trps1
  spatial:
    pos:
    - Fyb
    - Igf1
---

# Mouse BAM NN (Allen WMB Subclass 335 BAM NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `335 BAM NN` (`CS20230722_SUBC_335`) within class [[allen_wmb_immune]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Mrc1[r1], +Maf[r1]; neurotransmitter `NA`; 2 WMB clusters (~5,626 10X cells) under class [[allen_wmb_immune]][r1].
- **TF Code** (`Allen WMB`): motif:Fli1[r1], motif:Etv1[r1], motif:Runx1[r1], motif:Trps1[r1][r1].
- **Spatial** (`MERFISH`): +Fyb[r2], +Igf1[r2]; CCFv3 anatomical distribution: CB, MY, MB, Isocortex, P[r2].

## Distinguishing

- Defined within [[allen_wmb_immune]] by combinatorial marker panel (Mrc1, Maf) and TFs (Fli1, Etv1, Runx1, Trps1) across CB, MY, MB, Isocortex, P[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `335 BAM NN` (`CS20230722_SUBC_335`).
