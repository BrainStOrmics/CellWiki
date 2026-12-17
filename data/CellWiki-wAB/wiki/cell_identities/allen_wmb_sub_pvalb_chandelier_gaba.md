---
id: allen_wmb_sub_pvalb_chandelier_gaba
type: cell_identity
granularity: cell_type
title: Mouse Pvalb chandelier Gaba (Allen WMB Subclass 051 Pvalb chandelier Gaba)
aliases:
- 051 Pvalb chandelier Gaba
- Pvalb chandelier Gaba
- CS20230722_SUBC_051
cl_id: CL:0000617
parent: allen_wmb_ctx_mge_gaba
core_signature:
  rna:
    pos:
    - Pvalb
    - Vipr2
  chromatin:
    motifs:
    - Maf
    - Lhx6
    - Nfib
    - Scrt2
    - Zbtb7c
  spatial:
    pos:
    - C1ql1
    - Nxph2
    - Car4
    - Mctp2
    - Nkx2-1
    - Tmem132c
---

# Mouse Pvalb chandelier Gaba (Allen WMB Subclass 051 Pvalb chandelier Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `051 Pvalb chandelier Gaba` (`CS20230722_SUBC_051`) within class [[allen_wmb_ctx_mge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Pvalb[r1], +Vipr2[r1]; neurotransmitter `GABA`; 2 WMB clusters (~3,470 10X cells) under class [[allen_wmb_ctx_mge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Maf[r1], motif:Lhx6[r1], motif:Nfib[r1], motif:Scrt2[r1], motif:Zbtb7c[r1][r1].
- **Spatial** (`MERFISH`): +C1ql1[r2], +Nxph2[r2], +Car4[r2], +Mctp2[r2], +Nkx2-1[r2], +Tmem132c[r2]; CCFv3 anatomical distribution: HIP, Isocortex, OLF, RHP[r2].
- **Aging DEGs** (`Allen Aging WMB`): 3222401L13Rik, Ass1, Ddah1, Grik1, Lrrc38, Marcksl1[r3].

## Distinguishing

- Defined within [[allen_wmb_ctx_mge_gaba]] by combinatorial marker panel (Pvalb, Vipr2) and TFs (Maf, Lhx6, Nfib, Scrt2) across HIP, Isocortex, OLF, RHP[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `051 Pvalb chandelier Gaba` (`CS20230722_SUBC_051`).
