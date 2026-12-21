---
id: allen_wmb_sub_l5_np_ctx_glut
type: cell_identity
granularity: cell_type
title: Mouse L5 NP CTX Glut (Allen WMB Subclass 032 L5 NP CTX Glut)
aliases:
- 032 L5 NP CTX Glut
- L5 NP CTX Glut
- CS20230722_SUBC_032
cl_id: CL:0000679
parent: allen_wmb_np_ct_l6b_glut
core_signature:
  rna:
    pos:
    - Nxph1
    - Fezf2
    - Satb2
  chromatin:
    motifs:
    - Foxp2
    - Fezf2
    - Meis2
    - Pou3f3
    - Ascl1
  spatial:
    pos:
    - Grp
    - Clic5
    - Nxph2
    - Abi3bp
    - Slc17a8
    - Slc17a7
---

# Mouse L5 NP CTX Glut (Allen WMB Subclass 032 L5 NP CTX Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `032 L5 NP CTX Glut` (`CS20230722_SUBC_032`) within class [[allen_wmb_np_ct_l6b_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Nxph1[r1], +Fezf2[r1], +Satb2[r1]; neurotransmitter `Glut`; 16 WMB clusters (~43,739 10X cells) under class [[allen_wmb_np_ct_l6b_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Foxp2[r1], motif:Fezf2[r1], motif:Meis2[r1], motif:Pou3f3[r1], motif:Ascl1[r1][r1].
- **Spatial** (`MERFISH`): +Grp[r2], +Clic5[r2], +Nxph2[r2], +Abi3bp[r2], +Slc17a8[r2], +Slc17a7[r2]; CCFv3 anatomical distribution: Isocortex[r2].
- **Aging DEGs** (`Allen Aging WMB`): 3222401L13Rik, AC149090.1, Ar, Atp1b2, Auts2, Cldn34c1[r3].

## Distinguishing

- Defined within [[allen_wmb_np_ct_l6b_glut]] by combinatorial marker panel (Nxph1, Fezf2, Satb2) and TFs (Foxp2, Fezf2, Meis2, Pou3f3) across Isocortex[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `032 L5 NP CTX Glut` (`CS20230722_SUBC_032`).
