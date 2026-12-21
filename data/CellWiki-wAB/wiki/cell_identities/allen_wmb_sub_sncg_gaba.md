---
id: allen_wmb_sub_sncg_gaba
type: cell_identity
granularity: cell_type
title: Mouse Sncg Gaba (Allen WMB Subclass 047 Sncg Gaba)
aliases:
- 047 Sncg Gaba
- Sncg Gaba
- CS20230722_SUBC_047
cl_id: CL:0000617
parent: allen_wmb_ctx_cge_gaba
core_signature:
  rna:
    pos:
    - Egln3
    - Dlx1as
    - Galnt18
  chromatin:
    motifs:
    - Npas1
    - Sp8
  spatial:
    pos:
    - Htr3a
    - Vip
    - Rxfp1
    - Tnc
    - Tac2
    - Ror1
---

# Mouse Sncg Gaba (Allen WMB Subclass 047 Sncg Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `047 Sncg Gaba` (`CS20230722_SUBC_047`) within class [[allen_wmb_ctx_cge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Egln3[r1], +Dlx1as[r1], +Galnt18[r1]; neurotransmitter `GABA`; 22 WMB clusters (~18,840 10X cells) under class [[allen_wmb_ctx_cge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Npas1[r1], motif:Sp8[r1][r1].
- **Spatial** (`MERFISH`): +Htr3a[r2], +Vip[r2], +Rxfp1[r2], +Tnc[r2], +Tac2[r2], +Ror1[r2]; CCFv3 anatomical distribution: Isocortex, RHP, OLF, CTXsp, HIP[r2].
- **Aging DEGs** (`Allen Aging WMB`): Mar1, Kcnd2, Marcksl1, Thsd7b[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_cge_gaba]] by combinatorial marker panel (Egln3, Dlx1as, Galnt18) and TFs (Npas1, Sp8) across Isocortex, RHP, OLF, CTXsp, HIP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `047 Sncg Gaba` (`CS20230722_SUBC_047`).
