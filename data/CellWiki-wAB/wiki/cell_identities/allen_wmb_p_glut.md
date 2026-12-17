---
id: allen_wmb_p_glut
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain P Glut (Allen WMB 23 P Glut)
aliases:
- 23 P Glut
- P Glut
- CS20230722_CLAS_23
- Allen WMB P Glut
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - Lhx4
    - Vsx2
    - Evx1os
    - Irx4
    - Gm3985
    - Lmx1a
  chromatin:
    motifs:
    - Lmx1b
    - Vsx2
    - Meis2
    - Zfhx4
    - Tfap2b
  spatial:
    pos:
    - Vsx2
    - Evx2
    - Pax5
    - Tfap2b
    - C1ql1
    - Phox2b
---

# Mouse Whole-Brain P Glut (Allen WMB 23 P Glut)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `23 P Glut` (`CS20230722_CLAS_23`), covering 18 subclasses and 288 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Lhx4[r1], +Vsx2[r1], +Evx1os[r1], +Irx4[r1], +Gm3985[r1], +Lmx1a[r1]; neurotransmitter class `Glut`; encompasses 18 subclasses and 288 clusters (~25,188 10X cells) in neighborhood `MB-HB-Glut-Sero-Dopa`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Lmx1b[r1], motif:Vsx2[r1], motif:Meis2[r1], motif:Zfhx4[r1], motif:Tfap2b[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Vsx2[r2], +Evx2[r2], +Pax5[r2], +Tfap2b[r2], +C1ql1[r2], +Phox2b[r2]; enriched CCFv3 regions: P, MB, CB, MY, HY[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 217 PB Lmx1a Glut | 47 | Lmx1a, Tfap2b | Lmx1a, Tfap2b |
| 218 PSV Lmx1a Trpv6 Glut | 4 | Sema3a, Ebf2, Tspan18, Meis2, Ankfn1 | Ebf2, Meis2, Bcl11b, Zfhx4 |
| 219 PB-SUT Tlx3 Lhx2 Glut | 2 | Bmp6, Lmx1b, Lhx2 | Lmx1b, Lhx2, Irx3 |
| 220 PB Pax5 Glut | 9 | Prkcq, Tfap2b, Arhgap36 | Tfap2b, Pax5, Bcl11b, Ebf3 |
| 221 LDT-PCG Vsx2 Lhx4 Glut | 44 | Sox1ot, Lhx4 | Sox2, Vsx2, Ebf2 |
| 222 PB Evx2 Glut | 74 | Rprml, Lhx9, Meis1, Cbln1, Gabrq | Lhx9, Meis1, Foxp2, Nhlh2 |
| 223 B-PB Nr4a2 Glut | 8 | D930028M14Rik, Evx2, Grid2 | Onecut3, Evx2, Meis2, Esr1 |
| 224 PCG-PRNr Vsx2 Nkx6-1 Glut | 23 | Vsx2, Lhx5, Zfhx4, Nr2f1, Tmem163 | Vsx2, Lhx5, Zfhx4, Nr2f1 |
| 225 PRNc-NI-SG-RPO Vsx2 Nr4a2 Glut | 13 | Vsx2, Calb1 | Vsx2, Nr4a2, Nr2f2 |
| 226 PRNc-PARN Tlx1 Glut | 8 | Lmx1b, Meis2, Pou6f2, Dlk1 | Lmx1b, Meis2, Pou6f2, Plagl1 |
| 227 PB-PSV Phox2b Glut | 3 | Phox2b, Ptger3, Slc17a6 | Phox2b, Onecut2, Lmx1b |
| 228 PSV Pvalb Lhx2 Glut | 7 | Tgfbr2, Prrxl1, Pcdh7 | Prrxl1, Lhx2, Lmx1b, Myt1l |
| 229 PB-NTS Phox2b Ebf3 Lmx1b Glut | 17 | Phox2b, Slc24a4 | Phox2b, Ebf3, Lmx1b, Mef2c |
| 230 PRNr Otp Nfib Glut | 3 | Otp, Evx1os, Ebf2 | Otp, Neurod2, Npas1 |
| 231 IPN-LDT Vsx2 Nkx6-1 Glut | 12 | Pax8, Adcyap1 | Pax8, Vsx2, Pou4f2, Peg3 |
| 232 LDT Vsx2 Nkx6-1 Nfib Glut | 9 | Pax8, Slc17a6, Nfib | Pax8, Vsx2, Nfib |
| 233 NLL-SOC Spp1 Glut | 2 | 6430553K19Rik, Spp1 | Foxp2, Onecut1, Maf |
| 235 PG-TRN-LRN Fat2 Glut | 3 | H2-Ab1, Kcnd2 | Pax6, Barhl1, Irx2 |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `221 LDT-PCG Vsx2 Lhx4 Glut` aging DEGs: 3222401L13Rik, AC149090.1, Adgrl2, Gad2, Gm38505, Gpc6[r3]
- `223 B-PB Nr4a2 Glut` aging DEGs: 3222401L13Rik, Ar, Csta2, Fmn1, Kazald1, Marcksl1[r3]
- `224 PCG-PRNr Vsx2 Nkx6-1 Glut` aging DEGs: 3222401L13Rik, Adarb2, Adgrl2, Cmss1, Epha3, Htr2c[r3]
- `225 PRNc-NI-SG-RPO Vsx2 Nr4a2 Glut` aging DEGs: Mar1, 3222401L13Rik, AC149090.1, Ar, Camk1d, Cntnap5b[r3]
- `231 IPN-LDT Vsx2 Nkx6-1 Glut` aging DEGs: 0610009B22Rik, 3222401L13Rik, AC149090.1, Etl4, Gm16083, Gt(ROSA)26Sor[r3]
- `232 LDT Vsx2 Nkx6-1 Nfib Glut` aging DEGs: 3222401L13Rik, Arhgap6, Erh, Fat3, Gm47283, Ighm[r3]
- `235 PG-TRN-LRN Fat2 Glut` aging DEGs: Mar1, 3222401L13Rik, AC149090.1, Ar, Basp1, Bc1[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-Glut-Sero-Dopa` (`Glut`) by class combinatorial signature (Lhx4, Vsx2, Evx1os, Irx4) and transcription factor code (Lmx1b, Vsx2, Meis2, Zfhx4)[r1].
- Spatially localized via whole-brain MERFISH to P, MB, CB, MY, HY[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_23`, 18 subclasses / 288 clusters).
