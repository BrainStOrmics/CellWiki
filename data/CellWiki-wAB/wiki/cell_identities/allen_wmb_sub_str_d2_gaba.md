---
id: allen_wmb_sub_str_d2_gaba
type: cell_identity
granularity: cell_type
title: Mouse STR D2 Gaba (Allen WMB Subclass 062 STR D2 Gaba)
aliases:
- 062 STR D2 Gaba
- STR D2 Gaba
- CS20230722_SUBC_062
cl_id: CL:0000617
parent: allen_wmb_cnu_lge_gaba
core_signature:
  rna:
    pos:
    - Adora2a
    - Phactr1
    - Pcp4l1
  chromatin:
    motifs:
    - Sox8
    - Six3
    - Sp9
    - Klf5
  spatial:
    pos:
    - Scn4b
    - Six3
    - Clic6
    - Drd2
    - Calcr
    - Dio3
---

# Mouse STR D2 Gaba (Allen WMB Subclass 062 STR D2 Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `062 STR D2 Gaba` (`CS20230722_SUBC_062`) within class [[allen_wmb_cnu_lge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Adora2a[r1], +Phactr1[r1], +Pcp4l1[r1]; neurotransmitter `GABA`; 25 WMB clusters (~36,963 10X cells) under class [[allen_wmb_cnu_lge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Sox8[r1], motif:Six3[r1], motif:Sp9[r1], motif:Klf5[r1][r1].
- **Spatial** (`MERFISH`): +Scn4b[r2], +Six3[r2], +Clic6[r2], +Drd2[r2], +Calcr[r2], +Dio3[r2]; CCFv3 anatomical distribution: STRd, STRv, sAMY, PAL, OLF[r2].
- **Aging DEGs** (`Allen Aging WMB`): 3222401L13Rik, Cdh12, Cdh13, Chrm3, Col25a1, Gm10076[r3].

## Distinguishing

- Defined within [[allen_wmb_cnu_lge_gaba]] by combinatorial marker panel (Adora2a, Phactr1, Pcp4l1) and TFs (Sox8, Six3, Sp9, Klf5) across STRd, STRv, sAMY, PAL, OLF[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `062 STR D2 Gaba` (`CS20230722_SUBC_062`).
