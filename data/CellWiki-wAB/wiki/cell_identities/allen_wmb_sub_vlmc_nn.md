---
id: allen_wmb_sub_vlmc_nn
type: cell_identity
granularity: cell_type
title: Mouse VLMC NN (Allen WMB Subclass 330 VLMC NN)
aliases:
- 330 VLMC NN
- VLMC NN
- CS20230722_SUBC_330
cl_id: CL:0000115
parent: allen_wmb_vascular
core_signature:
  rna:
    pos:
    - Apod
    - Slc6a13
  chromatin:
    motifs:
    - Foxc1
    - Aff3
    - Mafb
  spatial:
    pos:
    - Igf2
    - Dcn
    - Fbln2
    - Tfap2b
    - Cyp26b1
    - Rbp4
---

# Mouse VLMC NN (Allen WMB Subclass 330 VLMC NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `330 VLMC NN` (`CS20230722_SUBC_330`) within class [[allen_wmb_vascular]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Apod[r1], +Slc6a13[r1]; neurotransmitter `NA`; 8 WMB clusters (~9,104 10X cells) under class [[allen_wmb_vascular]][r1].
- **TF Code** (`Allen WMB`): motif:Foxc1[r1], motif:Aff3[r1], motif:Mafb[r1][r1].
- **Spatial** (`MERFISH`): +Igf2[r2], +Dcn[r2], +Fbln2[r2], +Tfap2b[r2], +Cyp26b1[r2], +Rbp4[r2]; CCFv3 anatomical distribution: CB, OLF, Isocortex, MB, MY[r2].

## Distinguishing

- Defined within [[allen_wmb_vascular]] by combinatorial marker panel (Apod, Slc6a13) and TFs (Foxc1, Aff3, Mafb) across CB, OLF, Isocortex, MB, MY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `330 VLMC NN` (`CS20230722_SUBC_330`).
