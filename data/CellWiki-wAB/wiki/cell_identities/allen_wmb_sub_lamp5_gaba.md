---
id: allen_wmb_sub_lamp5_gaba
type: cell_identity
granularity: cell_type
title: Mouse Lamp5 Gaba (Allen WMB Subclass 049 Lamp5 Gaba)
aliases:
- 049 Lamp5 Gaba
- Lamp5 Gaba
- CS20230722_SUBC_049
cl_id: CL:0000617
parent: allen_wmb_ctx_cge_gaba
core_signature:
  rna:
    pos:
    - Cplx3
    - Ndnf
  chromatin:
    motifs:
    - Prox1
    - Maf
    - Dlx1
    - Tox3
    - Tshz1
  spatial:
    pos:
    - Ndnf
    - Dock5
    - Lamp5
    - Rxfp1
    - Hcrtr2
    - Tac2
---

# Mouse Lamp5 Gaba (Allen WMB Subclass 049 Lamp5 Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `049 Lamp5 Gaba` (`CS20230722_SUBC_049`) within class [[allen_wmb_ctx_cge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Cplx3[r1], +Ndnf[r1]; neurotransmitter `GABA`; 18 WMB clusters (~54,484 10X cells) under class [[allen_wmb_ctx_cge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Prox1[r1], motif:Maf[r1], motif:Dlx1[r1], motif:Tox3[r1], motif:Tshz1[r1][r1].
- **Spatial** (`MERFISH`): +Ndnf[r2], +Dock5[r2], +Lamp5[r2], +Rxfp1[r2], +Hcrtr2[r2], +Tac2[r2]; CCFv3 anatomical distribution: Isocortex, OLF, RHP, CTXsp, HIP[r2].
- **Aging DEGs** (`Allen Aging WMB`): Gt(ROSA)26Sor, Lin28b, Pcdh15, Prkg1, Prune2, Ptk2b[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_cge_gaba]] by combinatorial marker panel (Cplx3, Ndnf) and TFs (Prox1, Maf, Dlx1, Tox3) across Isocortex, OLF, RHP, CTXsp, HIP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `049 Lamp5 Gaba` (`CS20230722_SUBC_049`).
