---
id: allen_wmb_sub_ca3_glut
type: cell_identity
granularity: cell_type
title: Mouse CA3 Glut (Allen WMB Subclass 017 CA3 Glut)
aliases:
- 017 CA3 Glut
- CA3 Glut
- CS20230722_SUBC_017
cl_id: CL:0000679
parent: allen_wmb_it_et_glut
core_signature:
  rna:
    pos:
    - Tspan18
    - Slc17a7
    - Hes1
  chromatin:
    motifs:
    - Lhx9
    - Neurod6
    - Foxg1
    - Hopx
    - Hes1
  spatial:
    pos:
    - Smoc2
    - St18
    - Osr1
    - Popdc3
    - Dio3
    - Vit
---

# Mouse CA3 Glut (Allen WMB Subclass 017 CA3 Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `017 CA3 Glut` (`CS20230722_SUBC_017`) within class [[allen_wmb_it_et_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Tspan18[r1], +Slc17a7[r1], +Hes1[r1]; neurotransmitter `Glut`; 22 WMB clusters (~5,229 10X cells) under class [[allen_wmb_it_et_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Lhx9[r1], motif:Neurod6[r1], motif:Foxg1[r1], motif:Hopx[r1], motif:Hes1[r1][r1].
- **Spatial** (`MERFISH`): +Smoc2[r2], +St18[r2], +Osr1[r2], +Popdc3[r2], +Dio3[r2], +Vit[r2]; CCFv3 anatomical distribution: HIP, CTXsp, OLF, sAMY[r2].
- **Aging DEGs** (`Allen Aging WMB`): Fdps, Gm10754, Gm42418, Gm47283, Gm48530, Gstp1[r3].

## Distinguishing

- Defined within [[allen_wmb_it_et_glut]] by combinatorial marker panel (Tspan18, Slc17a7, Hes1) and TFs (Lhx9, Neurod6, Foxg1, Hopx) across HIP, CTXsp, OLF, sAMY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `017 CA3 Glut` (`CS20230722_SUBC_017`).
