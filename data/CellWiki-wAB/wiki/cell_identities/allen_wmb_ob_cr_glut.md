---
id: allen_wmb_ob_cr_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain OB-CR Glut (Allen WMB 03 OB-CR Glut)
aliases:
- 03 OB-CR Glut
- OB-CR Glut
- CS20230722_CLAS_03
- Allen WMB OB-CR Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Eomes
    - Trp73
    - Ms4a15
    - Brca1
    - Cck
    - Ndnf
  chromatin:
    motifs:
    - Eomes
    - Mkx
    - Trp73
    - Ebf3
  spatial:
    pos:
    - Eomes
    - Abi3bp
    - Igfbp2
    - Lhx9
    - Kcnmb2
    - C1ql1
---

# Mouse Whole-Brain OB-CR Glut (Allen WMB 03 OB-CR Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `03 OB-CR Glut` (`CS20230722_CLAS_03`), covering 2 subclasses and 16 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Eomes[r1], +Trp73[r1], +Ms4a15[r1], +Brca1[r1], +Cck[r1], +Ndnf[r1]; neurotransmitter class `Glut`; encompasses 2 subclasses and 16 clusters (~4,767 10X cells) in neighborhood `Pallium-Glut`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Eomes[r1], motif:Mkx[r1], motif:Trp73[r1], motif:Ebf3[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Eomes[r2], +Abi3bp[r2], +Igfbp2[r2], +Lhx9[r2], +Kcnmb2[r2], +C1ql1[r2]; enriched CCFv3 regions: OLF, HIP, RHP, Isocortex[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 035 OB Eomes Ms4a15 Glut | 11 | Eomes, Cck | Eomes, Mkx |
| 036 HPF CR Glut | 5 | Trp73, Ndnf | Trp73, Ebf3 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `036 HPF CR Glut` aging DEGs: Angpt1, C530008M17Rik, Calb2, Ccnd2, Chsy3, Clvs1[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Pallium-Glut` (`Glut`) by class combinatorial signature (Eomes, Trp73, Ms4a15, Brca1) and transcription factor code (Eomes, Mkx, Trp73, Ebf3)[r1].
- Spatially localized via whole-brain MERFISH to OLF, HIP, RHP, Isocortex[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_03`, 2 subclasses / 16 clusters).
