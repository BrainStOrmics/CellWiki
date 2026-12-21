---
id: allen_wmb_th_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain TH Glut (Allen WMB 18 TH Glut)
aliases:
- 18 TH Glut
- TH Glut
- CS20230722_CLAS_18
- Allen WMB TH Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Igkc
    - Ntng1
    - Snx31
    - Mrvi1
    - Gbx2
    - Trpm6
  chromatin:
    motifs:
    - Gbx2
    - Shox2
    - Zic5
    - Sox5
    - Foxp2
  spatial:
    pos:
    - Tnnt1
    - Edaradd
    - Cd247
    - Adgrf5
    - Ctxn3
    - C1ql3
---

# Mouse Whole-Brain TH Glut (Allen WMB 18 TH Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `18 TH Glut` (`CS20230722_CLAS_18`), covering 8 subclasses and 113 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Igkc[r1], +Ntng1[r1], +Snx31[r1], +Mrvi1[r1], +Gbx2[r1], +Trpm6[r1]; neurotransmitter class `Glut`; encompasses 8 subclasses and 113 clusters (~115,401 10X cells) in neighborhood `TH-EPI-Glut`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Gbx2[r1], motif:Shox2[r1], motif:Zic5[r1], motif:Sox5[r1], motif:Foxp2[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Tnnt1[r2], +Edaradd[r2], +Cd247[r2], +Adgrf5[r2], +Ctxn3[r2], +C1ql3[r2]; enriched CCFv3 regions: TH, HIP, MB[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 147 AD Serpinb7 Glut | 2 | C1ql2, Zic1 | Zbtb16, Shox2, Zic5, Gbx2 |
| 148 AV Col27a1 Glut | 2 | Npsr1, Trpm6 | Pparg, Shox2, Zic1, Sox5 |
| 149 PVT-PT Ntrk1 Glut | 16 | Bcl11b, Gbx2, Zic5 | Bcl11b, Gbx2, Zic5 |
| 150 CM-IAD-CL-PCN Sema5b Glut | 15 | Sema5b, Gbx2, Edaradd | Bhlhe22, Gbx2, Foxp2, Nfia |
| 151 TH Prkcd Grin2c Glut | 42 | Slc9a3r1, Shox2, Unc13c | Sox5, Shox2, Gbx2, Lef1 |
| 152 RE-Xi Nox4 Glut | 14 | Nox4, Shox2, Rgs16 | Rreb1, Shox2, Gbx2, Zic5 |
| 153 MG-POL-SGN Nts Glut | 6 | Otof, Gbx2, Lhfp | Smad3, Gbx2, Lef1, Esrrg |
| 154 PF Fzd5 Glut | 16 | Ctxn3, Fzd5 | Gli3, Shox2, Sox2 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `TH-EPI-Glut` (`Glut`) by class combinatorial signature (Igkc, Ntng1, Snx31, Mrvi1) and transcription factor code (Gbx2, Shox2, Zic5, Sox5)[r1].
- Spatially localized via whole-brain MERFISH to TH, HIP, MB[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_18`, 8 subclasses / 113 clusters).
