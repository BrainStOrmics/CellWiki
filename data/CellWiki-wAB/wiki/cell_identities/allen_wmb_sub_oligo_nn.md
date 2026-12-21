---
id: allen_wmb_sub_oligo_nn
type: cell_identity
granularity: cell_type
title: Mouse Oligo NN (Allen WMB Subclass 327 Oligo NN)
aliases:
- 327 Oligo NN
- Oligo NN
- CS20230722_SUBC_327
cl_id: CL:0000128
parent: allen_wmb_opc_oligo
core_signature:
  rna:
    pos:
    - Cldn11
    - Gjc3
  chromatin:
    motifs:
    - Sox10
    - St18
  spatial:
    pos:
    - Sox10
    - Bmp4
    - Mog
    - Opalin
    - Egflam
    - C030029H02Rik
---

# Mouse Oligo NN (Allen WMB Subclass 327 Oligo NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `327 Oligo NN` (`CS20230722_SUBC_327`) within class [[allen_wmb_opc_oligo]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Cldn11[r1], +Gjc3[r1]; neurotransmitter `NA`; 17 WMB clusters (~422,574 10X cells) under class [[allen_wmb_opc_oligo]][r1].
- **TF Code** (`Allen WMB`): motif:Sox10[r1], motif:St18[r1][r1].
- **Spatial** (`MERFISH`): +Sox10[r2], +Bmp4[r2], +Mog[r2], +Opalin[r2], +Egflam[r2], +C030029H02Rik[r2]; CCFv3 anatomical distribution: MB, Isocortex, TH, MY, P[r2].

## Distinguishing

- Defined within [[allen_wmb_opc_oligo]] by combinatorial marker panel (Cldn11, Gjc3) and TFs (Sox10, St18) across MB, Isocortex, TH, MY, P[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `327 Oligo NN` (`CS20230722_SUBC_327`).
