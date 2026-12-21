---
id: allen_wmb_sub_sst_gaba
type: cell_identity
granularity: cell_type
title: Mouse Sst Gaba (Allen WMB Subclass 053 Sst Gaba)
aliases:
- 053 Sst Gaba
- Sst Gaba
- CS20230722_SUBC_053
cl_id: CL:0000617
parent: allen_wmb_ctx_mge_gaba
core_signature:
  rna:
    pos:
    - Rbp4
    - Lhx6
    - Reln
  chromatin:
    motifs:
    - Mafb
    - Npas1
    - Sox6
    - Zeb2
  spatial:
    pos:
    - Moxd1
    - Rbp4
    - Edaradd
    - Pdyn
    - Npas1
    - Crh
---

# Mouse Sst Gaba (Allen WMB Subclass 053 Sst Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `053 Sst Gaba` (`CS20230722_SUBC_053`) within class [[allen_wmb_ctx_mge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Rbp4[r1], +Lhx6[r1], +Reln[r1]; neurotransmitter `GABA`; 73 WMB clusters (~67,388 10X cells) under class [[allen_wmb_ctx_mge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Mafb[r1], motif:Npas1[r1], motif:Sox6[r1], motif:Zeb2[r1][r1].
- **Spatial** (`MERFISH`): +Moxd1[r2], +Rbp4[r2], +Edaradd[r2], +Pdyn[r2], +Npas1[r2], +Crh[r2]; CCFv3 anatomical distribution: Isocortex, RHP, CTXsp, OLF, HIP[r2].
- **Aging DEGs** (`Allen Aging WMB`): Arhgap6, Epha3, Marcksl1, Nefl[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_mge_gaba]] by combinatorial marker panel (Rbp4, Lhx6, Reln) and TFs (Mafb, Npas1, Sox6, Zeb2) across Isocortex, RHP, CTXsp, OLF, HIP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `053 Sst Gaba` (`CS20230722_SUBC_053`).
