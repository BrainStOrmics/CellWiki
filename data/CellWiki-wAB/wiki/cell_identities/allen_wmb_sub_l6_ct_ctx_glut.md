---
id: allen_wmb_sub_l6_ct_ctx_glut
type: cell_identity
granularity: cell_type
title: Mouse L6 CT CTX Glut (Allen WMB Subclass 030 L6 CT CTX Glut)
aliases:
- 030 L6 CT CTX Glut
- L6 CT CTX Glut
- CS20230722_SUBC_030
cl_id: CL:0000679
parent: allen_wmb_np_ct_l6b_glut
core_signature:
  rna:
    pos:
    - Syt6
    - Tbr1
    - Rprm
  chromatin:
    motifs:
    - Foxp2
    - Satb2
    - Pou3f3
    - Zfpm2
    - Pou6f2
  spatial:
    pos:
    - Arhgap25
    - Hs3st4
    - Syt6
    - Rxfp1
    - Serpinb8
    - Cpa6
---

# Mouse L6 CT CTX Glut (Allen WMB Subclass 030 L6 CT CTX Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `030 L6 CT CTX Glut` (`CS20230722_SUBC_030`) within class [[allen_wmb_np_ct_l6b_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Syt6[r1], +Tbr1[r1], +Rprm[r1]; neurotransmitter `Glut`; 22 WMB clusters (~201,912 10X cells) under class [[allen_wmb_np_ct_l6b_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Foxp2[r1], motif:Satb2[r1], motif:Pou3f3[r1], motif:Zfpm2[r1], motif:Pou6f2[r1][r1].
- **Spatial** (`MERFISH`): +Arhgap25[r2], +Hs3st4[r2], +Syt6[r2], +Rxfp1[r2], +Serpinb8[r2], +Cpa6[r2]; CCFv3 anatomical distribution: Isocortex, OLF, STRd[r2].
- **Aging DEGs** (`Allen Aging WMB`): AC149090.1, Ccnd2, Cdh12, Cntn3, Epha3, Gm40518[r3].

## Distinguishing

- Defined within [[allen_wmb_np_ct_l6b_glut]] by combinatorial marker panel (Syt6, Tbr1, Rprm) and TFs (Foxp2, Satb2, Pou3f3, Zfpm2) across Isocortex, OLF, STRd[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `030 L6 CT CTX Glut` (`CS20230722_SUBC_030`).
