---
id: allen_wmb_sub_str_d1_gaba
type: cell_identity
granularity: cell_type
title: Mouse STR D1 Gaba (Allen WMB Subclass 061 STR D1 Gaba)
aliases:
- 061 STR D1 Gaba
- STR D1 Gaba
- CS20230722_SUBC_061
cl_id: CL:0000617
parent: allen_wmb_cnu_lge_gaba
core_signature:
  rna:
    pos:
    - Prkch
    - Slc32a1
    - Drd1
  chromatin:
    motifs:
    - Ebf1
    - Six3
    - Egr3
  spatial:
    pos:
    - Pdyn
    - Drd3
    - Scn4b
    - Ebf1
    - Gli3
    - Crh
---

# Mouse STR D1 Gaba (Allen WMB Subclass 061 STR D1 Gaba)

> Canonical Allen Brain Mouse Whole-Brain subclass `061 STR D1 Gaba` (`CS20230722_SUBC_061`) within class [[allen_wmb_cnu_lge_gaba]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Prkch[r1], +Slc32a1[r1], +Drd1[r1]; neurotransmitter `GABA`; 22 WMB clusters (~36,287 10X cells) under class [[allen_wmb_cnu_lge_gaba]][r1].
- **TF Code** (`Allen WMB`): motif:Ebf1[r1], motif:Six3[r1], motif:Egr3[r1][r1].
- **Spatial** (`MERFISH`): +Pdyn[r2], +Drd3[r2], +Scn4b[r2], +Ebf1[r2], +Gli3[r2], +Crh[r2]; CCFv3 anatomical distribution: STRd, STRv, PAL, sAMY, OLF[r2].
- **Aging DEGs** (`Allen Aging WMB`): 3222401L13Rik, Adarb2, Astn2, Basp1, Cacna2d2, Cnr1[r3].

## Distinguishing

- Defined within [[allen_wmb_cnu_lge_gaba]] by combinatorial marker panel (Prkch, Slc32a1, Drd1) and TFs (Ebf1, Six3, Egr3) across STRd, STRv, PAL, sAMY, OLF[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `061 STR D1 Gaba` (`CS20230722_SUBC_061`).
