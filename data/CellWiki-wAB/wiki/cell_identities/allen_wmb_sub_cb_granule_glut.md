---
id: allen_wmb_sub_cb_granule_glut
type: cell_identity
granularity: cell_type
title: Mouse CB Granule Glut (Allen WMB Subclass 314 CB Granule Glut)
aliases:
- 314 CB Granule Glut
- CB Granule Glut
- CS20230722_SUBC_314
cl_id: CL:0000679
parent: allen_wmb_cb_glut
core_signature:
  rna:
    pos:
    - Gabra6
    - Ror1
  chromatin:
    motifs:
    - Pax6
    - Neurod2
    - Etv1
  spatial:
    pos:
    - Svep1
    - Col27a1
    - Slc17a7
    - Eomes
    - Barhl1
    - St18
---

# Mouse CB Granule Glut (Allen WMB Subclass 314 CB Granule Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `314 CB Granule Glut` (`CS20230722_SUBC_314`) within class [[allen_wmb_cb_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Gabra6[r1], +Ror1[r1]; neurotransmitter `Glut`; 5 WMB clusters (~133,778 10X cells) under class [[allen_wmb_cb_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Pax6[r1], motif:Neurod2[r1], motif:Etv1[r1][r1].
- **Spatial** (`MERFISH`): +Svep1[r2], +Col27a1[r2], +Slc17a7[r2], +Eomes[r2], +Barhl1[r2], +St18[r2]; CCFv3 anatomical distribution: CB, MY[r2].

## Distinguishing

- Defined within [[allen_wmb_cb_glut]] by combinatorial marker panel (Gabra6, Ror1) and TFs (Pax6, Neurod2, Etv1) across CB, MY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `314 CB Granule Glut` (`CS20230722_SUBC_314`).
