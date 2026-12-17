---
id: allen_wmb_sub_pvalb_gaba
type: cell_identity
granularity: cell_type
title: Mouse Pvalb Gaba (Allen WMB Subclass 052 Pvalb Gaba)
aliases:
- 052 Pvalb Gaba
- Pvalb Gaba
- CS20230722_SUBC_052
cl_id: CL:0000617
parent: allen_wmb_ctx_mge_gaba
core_signature:
  rna:
    pos:
    - Rbp4
    - Lhx6
    - Zfp804b
  chromatin:
    motifs:
    - Creb5
    - Lhx6
    - Klf5
  spatial:
    pos:
    - Moxd1
    - Lpl
    - Corin
    - Pvalb
    - Cartpt
    - Rbp4
---

# Mouse Pvalb Gaba (Allen WMB Subclass 052 Pvalb Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `052 Pvalb Gaba` (`CS20230722_SUBC_052`) within class [[allen_wmb_ctx_mge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Rbp4[r1], +Lhx6[r1], +Zfp804b[r1]; neurotransmitter `GABA`; 22 WMB clusters (~42,314 10X cells) under class [[allen_wmb_ctx_mge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Creb5[r1], motif:Lhx6[r1], motif:Klf5[r1][r1].
- **Spatial** (`MERFISH`): +Moxd1[r2], +Lpl[r2], +Corin[r2], +Pvalb[r2], +Cartpt[r2], +Rbp4[r2]; CCFv3 anatomical distribution: Isocortex, RHP, OLF, CTXsp, HIP[r2].
- **Aging DEGs** (`Allen Aging WMB`): AC149090.1, Cntnap5b, Fstl5, Gt(ROSA)26Sor, Kazald1, Marcksl1[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_mge_gaba]] by combinatorial marker panel (Rbp4, Lhx6, Zfp804b) and TFs (Creb5, Lhx6, Klf5) across Isocortex, RHP, OLF, CTXsp, HIP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `052 Pvalb Gaba` (`CS20230722_SUBC_052`).
