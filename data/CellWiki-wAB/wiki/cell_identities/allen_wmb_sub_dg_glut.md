---
id: allen_wmb_sub_dg_glut
type: cell_identity
granularity: cell_type
title: Mouse DG Glut (Allen WMB Subclass 037 DG Glut)
aliases:
- 037 DG Glut
- DG Glut
- CS20230722_SUBC_037
cl_id: CL:0000679
parent: allen_wmb_dg_imn_glut
core_signature:
  rna:
    pos:
    - Prox1
    - Itpka
    - C1ql3
  chromatin:
    motifs:
    - Prox1
    - Glis3
    - Egr3
  spatial:
    pos:
    - Glis3
    - St18
    - Smoc2
    - Npnt
    - Dio3
    - Scn7a
---

# Mouse DG Glut (Allen WMB Subclass 037 DG Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `037 DG Glut` (`CS20230722_SUBC_037`) within class [[allen_wmb_dg_imn_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Prox1[r1], +Itpka[r1], +C1ql3[r1]; neurotransmitter `Glut`; 9 WMB clusters (~82,343 10X cells) under class [[allen_wmb_dg_imn_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Prox1[r1], motif:Glis3[r1], motif:Egr3[r1][r1].
- **Spatial** (`MERFISH`): +Glis3[r2], +St18[r2], +Smoc2[r2], +Npnt[r2], +Dio3[r2], +Scn7a[r2]; CCFv3 anatomical distribution: HIP, sAMY[r2].
- **Aging DEGs** (`Allen Aging WMB`): Uba52, Camk2d, Gm48530, Gm10076, Gm47283, Nrxn3[r3].

## Distinguishing

- Defined within [[allen_wmb_dg_imn_glut]] by combinatorial marker panel (Prox1, Itpka, C1ql3) and TFs (Prox1, Glis3, Egr3) across HIP, sAMY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `037 DG Glut` (`CS20230722_SUBC_037`).
