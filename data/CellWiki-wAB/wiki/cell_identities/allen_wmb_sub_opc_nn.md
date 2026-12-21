---
id: allen_wmb_sub_opc_nn
type: cell_identity
granularity: cell_type
title: Mouse OPC NN (Allen WMB Subclass 326 OPC NN)
aliases:
- 326 OPC NN
- OPC NN
- CS20230722_SUBC_326
cl_id: CL:0002453
parent: allen_wmb_opc_oligo
core_signature:
  rna:
    pos:
    - Pdgfra
  chromatin:
    motifs:
    - Olig2
    - Myt1
  spatial:
    pos:
    - Sox10
    - Kif11
    - Mcm6
    - C1ql1
    - Col27a1
    - Ccbe1
---

# Mouse OPC NN (Allen WMB Subclass 326 OPC NN)

> Canonical Allen Brain Mouse Whole-Brain subclass `326 OPC NN` (`CS20230722_SUBC_326`) within class [[allen_wmb_opc_oligo]][r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Pdgfra[r1]; neurotransmitter `NA`; 6 WMB clusters (~122,605 10X cells) under class [[allen_wmb_opc_oligo]][r1].
- **TF Code** (`Allen WMB`): motif:Olig2[r1], motif:Myt1[r1][r1].
- **Spatial** (`MERFISH`): +Sox10[r2], +Kif11[r2], +Mcm6[r2], +C1ql1[r2], +Col27a1[r2], +Ccbe1[r2]; CCFv3 anatomical distribution: OLF, MB, Isocortex, CB, MY[r2].

## Distinguishing

- Defined within [[allen_wmb_opc_oligo]] by combinatorial marker panel (Pdgfra) and TFs (Olig2, Myt1) across OLF, MB, Isocortex, CB, MY[r1][r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Directly maps to Allen Brain Cell Atlas MERFISH/10X subclass `326 OPC NN` (`CS20230722_SUBC_326`).
