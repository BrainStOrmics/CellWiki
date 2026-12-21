---
id: allen_wmb_sub_l5_et_ctx_glut
type: cell_identity
granularity: cell_type
title: Mouse L5 ET CTX Glut (Allen WMB Subclass 022 L5 ET CTX Glut)
aliases:
- 022 L5 ET CTX Glut
- L5 ET CTX Glut
- CS20230722_SUBC_022
cl_id: CL:0000679
parent: allen_wmb_it_et_glut
core_signature:
  rna:
    pos:
    - Lratd2
    - Slc17a7
    - Fezf2
  chromatin:
    motifs:
    - L3mbtl4
    - Fezf2
    - Bcl11b
    - Mkx
  spatial:
    pos:
    - Crym
    - Grp
    - Scn4b
    - Qrfpr
    - Egln3
    - Npnt
---

# Mouse L5 ET CTX Glut (Allen WMB Subclass 022 L5 ET CTX Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `022 L5 ET CTX Glut` (`CS20230722_SUBC_022`) within class [[allen_wmb_it_et_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Lratd2[r1], +Slc17a7[r1], +Fezf2[r1]; neurotransmitter `Glut`; 34 WMB clusters (~24,721 10X cells) under class [[allen_wmb_it_et_glut]][r1].
- **TF Code** (`Allen WMB`): motif:L3mbtl4[r1], motif:Fezf2[r1], motif:Bcl11b[r1], motif:Mkx[r1][r1].
- **Spatial** (`MERFISH`): +Crym[r2], +Grp[r2], +Scn4b[r2], +Qrfpr[r2], +Egln3[r2], +Npnt[r2]; CCFv3 anatomical distribution: Isocortex, OLF, RHP[r2].
- **Aging DEGs** (`Allen Aging WMB`): Galntl6, Gm10754, Gnal, Gpc5, Gt(ROSA)26Sor, Maml3[r3].

## Distinguishing

- Defined within [[allen_wmb_it_et_glut]] by combinatorial marker panel (Lratd2, Slc17a7, Fezf2) and TFs (L3mbtl4, Fezf2, Bcl11b, Mkx) across Isocortex, OLF, RHP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `022 L5 ET CTX Glut` (`CS20230722_SUBC_022`).
