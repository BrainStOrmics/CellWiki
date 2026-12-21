---
id: allen_wmb_sub_l5_it_ctx_glut
type: cell_identity
granularity: cell_type
title: Mouse L5 IT CTX Glut (Allen WMB Subclass 005 L5 IT CTX Glut)
aliases:
- 005 L5 IT CTX Glut
- L5 IT CTX Glut
- CS20230722_SUBC_005
cl_id: CL:0000679
parent: allen_wmb_it_et_glut
core_signature:
  rna:
    pos:
    - Trbc2
    - Slc17a7
    - Prrg1
    - Arhgap25
  chromatin:
    motifs:
    - Mkx
    - Satb2
    - Fezf2
    - Pou6f2
    - Lhx2
  spatial:
    pos:
    - Arhgap25
    - Cd34
    - Stxbp6
    - Cdh20
    - Gpr88
    - Serpinb8
---

# Mouse L5 IT CTX Glut (Allen WMB Subclass 005 L5 IT CTX Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `005 L5 IT CTX Glut` (`CS20230722_SUBC_005`) within class [[allen_wmb_it_et_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Trbc2[r1], +Slc17a7[r1], +Prrg1[r1], +Arhgap25[r1]; neurotransmitter `Glut`; 11 WMB clusters (~66,624 10X cells) under class [[allen_wmb_it_et_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Mkx[r1], motif:Satb2[r1], motif:Fezf2[r1], motif:Pou6f2[r1], motif:Lhx2[r1][r1].
- **Spatial** (`MERFISH`): +Arhgap25[r2], +Cd34[r2], +Stxbp6[r2], +Cdh20[r2], +Gpr88[r2], +Serpinb8[r2]; CCFv3 anatomical distribution: Isocortex[r2].
- **Aging DEGs** (`Allen Aging WMB`): AC149090.1, Aldoc, Arhgap15, Ass1, Cbln2, Cyp11a1[r3].

## Distinguishing

- Defined within [[allen_wmb_it_et_glut]] by combinatorial marker panel (Trbc2, Slc17a7, Prrg1, Arhgap25) and TFs (Mkx, Satb2, Fezf2, Pou6f2) across Isocortex[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `005 L5 IT CTX Glut` (`CS20230722_SUBC_005`).
