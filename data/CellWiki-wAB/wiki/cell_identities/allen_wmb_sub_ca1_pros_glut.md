---
id: allen_wmb_sub_ca1_pros_glut
type: cell_identity
granularity: cell_type
title: Mouse CA1-ProS Glut (Allen WMB Subclass 016 CA1-ProS Glut)
aliases:
- 016 CA1-ProS Glut
- CA1-ProS Glut
- CS20230722_SUBC_016
cl_id: CL:0000679
parent: allen_wmb_it_et_glut
core_signature:
  rna:
    pos:
    - Fibcd1
    - Spink8
  chromatin:
    motifs:
    - Zfhx4
    - Neurod6
    - Fezf2
    - Bcl6
    - Satb2
  spatial:
    pos:
    - Dcn
    - Fibcd1
    - Apela
    - Igfbp4
    - Kl
    - Pou3f1
---

# Mouse CA1-ProS Glut (Allen WMB Subclass 016 CA1-ProS Glut)

> Canonical Allen Brain Mouse Whole-Brain subclass `016 CA1-ProS Glut` (`CS20230722_SUBC_016`) within class [[allen_wmb_it_et_glut]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Fibcd1[r1], +Spink8[r1]; neurotransmitter `Glut`; 35 WMB clusters (~31,474 10X cells) under class [[allen_wmb_it_et_glut]][r1].
- **TF Code** (`Allen WMB`): motif:Zfhx4[r1], motif:Neurod6[r1], motif:Fezf2[r1], motif:Bcl6[r1], motif:Satb2[r1][r1].
- **Spatial** (`MERFISH`): +Dcn[r2], +Fibcd1[r2], +Apela[r2], +Igfbp4[r2], +Kl[r2], +Pou3f1[r2]; CCFv3 anatomical distribution: HIP, RHP, CTXsp[r2].
- **Aging DEGs** (`Allen Aging WMB`): 9530026P05Rik, Clmp, Dpysl5, Gm42418, Hap1, Htr2c[r3].

## Distinguishing

- Defined within [[allen_wmb_it_et_glut]] by combinatorial marker panel (Fibcd1, Spink8) and TFs (Zfhx4, Neurod6, Fezf2, Bcl6) across HIP, RHP, CTXsp[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `016 CA1-ProS Glut` (`CS20230722_SUBC_016`).
