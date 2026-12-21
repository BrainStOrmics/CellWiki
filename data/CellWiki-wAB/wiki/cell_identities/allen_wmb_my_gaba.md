---
id: allen_wmb_my_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain MY GABA (Allen WMB 27 MY GABA)
aliases:
- 27 MY GABA
- MY GABA
- CS20230722_CLAS_27
- Allen WMB MY GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Slc6a5
    - Dmbx1
    - Gbx2
    - Pax8
    - Skor1
    - Hoxb8
  chromatin:
    motifs:
    - Pax2
    - Hoxb5
    - Gbx2
    - Lhx1
    - Dmbx1
  spatial:
    pos:
    - Pax8
    - Slc6a5
    - Hoxb5
    - Hoxb8
    - Skor1
    - Tfap2b
---

# Mouse Whole-Brain MY GABA (Allen WMB 27 MY GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `27 MY GABA` (`CS20230722_CLAS_27`), covering 25 subclasses and 353 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Slc6a5[r1], +Dmbx1[r1], +Gbx2[r1], +Pax8[r1], +Skor1[r1], +Hoxb8[r1]; neurotransmitter class `GABA-Glyc, GABA, Dopa`; encompasses 25 subclasses and 353 clusters (~33,296 10X cells) in neighborhood `MB-HB-CB-GABA`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Pax2[r1], motif:Hoxb5[r1], motif:Gbx2[r1], motif:Lhx1[r1], motif:Dmbx1[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Pax8[r2], +Slc6a5[r2], +Hoxb5[r2], +Hoxb8[r2], +Skor1[r2], +Tfap2b[r2]; enriched CCFv3 regions: MY, P, CB, MB[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 283 PRP Otp Gly-Gaba | 31 | Otp, Hoxd3, Mab21l2 | Otp, Hoxd3, Pax8 |
| 284 GRN-IRN-MDRNd Ikzf1 Gly-Gaba | 3 | Ikzf1, Slc6a5 | Ikzf1, Hoxb5 |
| 285 MY Lhx1 Gly-Gaba | 84 | Hoxb3, Slc6a5, Lhx1, Sv2b, G630016G05Rik | Hoxb3, Pax2, Lhx1, Meis2 |
| 286 PPY-PGRNl Vip Glyc-Gaba | 3 | Vip, Tfap2b | Gbx2, Tfap2b, Lhx1 |
| 287 MV-SPIV-PRP Dmbx1 Gly-Gaba | 15 | Dmbx1, Ebf3, Slc6a5 | Dmbx1, Ebf3, Meis2, Nhlh2 |
| 288 MDRN Hoxb5 Ebf2 Gly-Gaba | 6 | Hoxb6, Irx3, Pax2 | Hoxb6, Irx3, Pax2 |
| 289 MDRNd Prox1 Pax6 Gly-Gaba | 3 | Sp8, Slc6a5 | Sp8, Hoxb5, Pax6 |
| 290 MY Prox1 Lmo7 Gly-Gaba | 6 | Cyp26b1, Skor1, Gad2, Thrsp | Neurod2, Tfap2a, Prox1, Esr1 |
| 291 NTS-MDRNd Prox1 Zic1 Gly-Gaba | 6 | Zic5, Hoxa5, Gpr101 | Zic5, Hoxa5, Prox1, Tfap2a |
| 292 MV Nkx6-1 Gly-Gaba | 8 | Serpina9, Pvalb, Slc32a1 | Nkx6-1, Neurod2 |
| 293 PAS-MV Ebf2 Gly-Gaba | 15 | Ebf2, Slc6a5, Zic1, Bhlhe22, Sema3a | Ebf2, Pax2, Zic1, Ebf3 |
| 294 MV Pax6 Gly-Gaba | 6 | Pax6, Slc6a5, Neurod2 | Pax6, Pax2, Irx2 |
| 295 CBN Dmbx1 Gaba | 2 | Ramp3, Dmbx1 | Dmbx1, Ebf3, Irx2 |
| 296 RPA Pax6 Hoxb5 Gly-Gaba | 7 | Dlk1, Slc6a5, Sox1ot | Hoxb5, Tal1, Irx2 |
| 297 CU-ECU Pax2 Gly-Gaba | 1 | Pax2, Egfr | Bnc2, Pax2 |
| 298 PRP Gata3 Slc6a5 Gly-Gaba | 6 | Ntf3, Slc6a5 | Foxp2, Hoxb3, Gata3 |
| 299 MARN-PPY Ngfr Gly-Gaba | 2 | Ngfr, Slc6a5 | Sall1, Gata3 |
| 300 PARN-MDRNd-NTS Gbx2 Gly-Gaba | 48 | Gbx2, Pax2, Zic4, Arhgap6, Adra1a | Gbx2, Pax2, Zic4, Zfp536 |
| 301 MV Nr4a2 Gly-Gaba | 1 | Slc18a2, Gbx2 | Gbx2, Nr4a2, Zbtb7c |
| 302 MV Xdh Gly-Gaba | 1 | Xdh, Slc6a5 | Sox9, Gbx2 |
| 303 IRN Dmbx1 Pax2 Gly-Gaba | 4 | Gbx1, Dmbx1, Hoxb5 | Gbx1, Dmbx1, Hoxb5 |
| 304 NTS-PARN Neurod2 Gly-Gaba | 48 | Arhgap15, Slc6a5, Bcl11a, Slc4a4 | Hoxa5, Neurod2, Tfap2a, Bcl11a |
| 305 SPVI-SPVC Sall3 Nfib Gly-Gaba | 24 | Hoxb8, Pax2, Sall3, Nfib | Hoxb8, Pax2, Sall3, Nfib |
| 306 SPVI-SPVC Sall3 Lhx1 Gly-Gaba | 20 | Kank1, Hoxa5, Ryr2 | Gbx1, Ebf1, Lhx1 |
| 307 RO-RPA Pkd2l1 Gaba | 3 | Pkd2l1 | Nkx6-1, Tal1 |

## Distinguishing

- Distinguished within Allen WMB neighborhood `MB-HB-CB-GABA` (`GABA-Glyc, GABA, Dopa`) by class combinatorial signature (Slc6a5, Dmbx1, Gbx2, Pax8) and transcription factor code (Pax2, Hoxb5, Gbx2, Lhx1)[r1].
- Spatially localized via whole-brain MERFISH to MY, P, CB, MB[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_27`, 25 subclasses / 353 clusters).
