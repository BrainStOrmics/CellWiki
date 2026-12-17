---
id: allen_wmb_sub_l6_it_ctx_glut
type: cell_identity
granularity: cell_type
title: Mouse L6 IT CTX Glut (Allen WMB Subclass 004 L6 IT CTX Glut)
aliases:
- 004 L6 IT CTX Glut
- L6 IT CTX Glut
- CS20230722_SUBC_004
cl_id: CL:0000679
parent: allen_wmb_it_et_glut
core_signature:
  rna:
    pos:
    - Herc6
    - Slc17a7
    - Blnk
    - Sulf1
    - Gucy1a1
    - Pde7b
  chromatin:
    motifs:
    - Pou6f2
    - Satb2
    - Pparg
    - Bcl11b
    - Tox
  spatial:
    pos:
    - Osr1
    - C1ql3
    - Met
    - Igfbp6
    - Ighm
    - Pou3f1
---

# Mouse L6 IT CTX Glut (Allen WMB Subclass 004 L6 IT CTX Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `004 L6 IT CTX Glut` (`CS20230722_SUBC_004`) within class [[allen_wmb_it_et_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Herc6[r1], +Slc17a7[r1], +Blnk[r1], +Sulf1[r1], +Gucy1a1[r1], +Pde7b[r1]; neurotransmitter `Glut`; 22 WMB clusters (~108,913 10X cells) under class [[allen_wmb_it_et_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Pou6f2[r1], motif:Satb2[r1], motif:Pparg[r1], motif:Bcl11b[r1], motif:Tox[r1][r1].
- **Spatial** (`MERFISH`): +Osr1[r2], +C1ql3[r2], +Met[r2], +Igfbp6[r2], +Ighm[r2], +Pou3f1[r2]; CCFv3 anatomical distribution: Isocortex[r2].
- **Aging DEGs** (`Allen Aging WMB`): AC149090.1, Adra1a, Aldoc, Ar, Atp1b2, Bmpr1b[r3].

## Distinguishing

- Defined within [[allen_wmb_it_et_glut]] by combinatorial marker panel (Herc6, Slc17a7, Blnk, Sulf1, Gucy1a1) and TFs (Pou6f2, Satb2, Pparg, Bcl11b) across Isocortex[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `004 L6 IT CTX Glut` (`CS20230722_SUBC_004`).
