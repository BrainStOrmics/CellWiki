---
id: allen_wmb_sub_lamp5_lhx6_gaba
type: cell_identity
granularity: cell_type
title: Mouse Lamp5 Lhx6 Gaba (Allen WMB Subclass 050 Lamp5 Lhx6 Gaba)
aliases:
- 050 Lamp5 Lhx6 Gaba
- Lamp5 Lhx6 Gaba
- CS20230722_SUBC_050
cl_id: CL:0000617
parent: allen_wmb_ctx_mge_gaba
core_signature:
  rna:
    pos:
    - Mctp2
    - Lhx6
    - Cryab
  chromatin:
    motifs:
    - Arid5a
    - Lhx6
    - Nr2e1
  spatial:
    pos:
    - Nkx2-1
    - Mctp2
    - Edaradd
    - Lamp5
    - Wif1
    - Tgfbr2
---

# Mouse Lamp5 Lhx6 Gaba (Allen WMB Subclass 050 Lamp5 Lhx6 Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `050 Lamp5 Lhx6 Gaba` (`CS20230722_SUBC_050`) within class [[allen_wmb_ctx_mge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Mctp2[r1], +Lhx6[r1], +Cryab[r1]; neurotransmitter `GABA`; 8 WMB clusters (~8,913 10X cells) under class [[allen_wmb_ctx_mge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Arid5a[r1], motif:Lhx6[r1], motif:Nr2e1[r1][r1].
- **Spatial** (`MERFISH`): +Nkx2-1[r2], +Mctp2[r2], +Edaradd[r2], +Lamp5[r2], +Wif1[r2], +Tgfbr2[r2]; CCFv3 anatomical distribution: HIP, RHP, Isocortex, CTXsp, OLF[r2].
- **Aging DEGs** (`Allen Aging WMB`): Akain1, B020031H02Rik, Chrm3, Dpysl3, Fat1, Igf1[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_mge_gaba]] by combinatorial marker panel (Mctp2, Lhx6, Cryab) and TFs (Arid5a, Lhx6, Nr2e1) across HIP, RHP, Isocortex, CTXsp, OLF[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `050 Lamp5 Lhx6 Gaba` (`CS20230722_SUBC_050`).
