---
id: allen_wmb_ob_imn_gaba
type: cell_identity
granularity: cell_type
title: Mouse Whole-Brain OB-IMN GABA (Allen WMB 05 OB-IMN GABA)
aliases:
- 05 OB-IMN GABA
- OB-IMN GABA
- CS20230722_CLAS_05
- Allen WMB OB-IMN GABA
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - Frmd7
    - Trdn
    - Lgr6
    - Igfbpl1
    - Scgn
    - Apold1
  chromatin:
    motifs:
    - Zeb2
    - Meis2
    - Bcl11b
    - Dlx1
    - Nfix
  spatial:
    pos:
    - Lgr6
    - Igfbpl1
    - Sp8
    - Scgn
    - Adamts19
    - Pax6
---

# Mouse Whole-Brain OB-IMN GABA (Allen WMB 05 OB-IMN GABA)

> Allen Brain Cell Atlas (ABC Atlas, `CCN20230722`) Mouse Whole-Brain class `05 OB-IMN GABA` (`CS20230722_CLAS_05`), covering 7 subclasses and 105 transcriptomic/spatial clusters[r1][r2].

## Contexts

### Mus musculus · Brain (Adult Whole-Brain Homeostasis, Allen WMB)

- **RNA** (`10x Genomics scRNA-seq`): +Frmd7[r1], +Trdn[r1], +Lgr6[r1], +Igfbpl1[r1], +Scgn[r1], +Apold1[r1]; neurotransmitter class `GABA`; encompasses 7 subclasses and 105 clusters (~107,502 10X cells) in neighborhood `Subpallium-GABA; NN-IMN-GC`[r1].
- **TF Regulatory Program** (`Allen WMB taxonomy`): motif:Zeb2[r1], motif:Meis2[r1], motif:Bcl11b[r1], motif:Dlx1[r1], motif:Nfix[r1][r1].
- **Spatial** (`MERFISH whole-brain`): +Lgr6[r2], +Igfbpl1[r2], +Sp8[r2], +Scgn[r2], +Adamts19[r2], +Pax6[r2]; enriched CCFv3 regions: OLF, STRd, CTXsp, Isocortex, STRv, HIP[r2].

#### Constituent WMB Subclasses

| Subclass | Clusters | Combinatorial Markers | TF Markers |
| --- | ---: | --- | --- |
| 039 OB Meis2 Thsd7b Gaba | 11 | Gm5087, Foxp2, Gabra3 | Foxp2, Arx, Nfix, Meis1 |
| 040 OB Trdn Gaba | 3 | Ctxn3, Ndnf | Zeb2, Sp9, Meis2, Bcl6 |
| 041 OB-in Frmd7 Gaba | 36 | Vipr2, Frmd7, Tenm4 | Pparg, Sp8, Bcl11b, Zeb2 |
| 042 OB-out Frmd7 Gaba | 11 | Apold1, Kcnmb2 | Zic2, Sp8, Etv1, Zeb2 |
| 043 OB-mi Frmd7 Gaba | 3 | Frmd7, Vip, Tcap | Sall3, St18, Dlx1 |
| 044 OB Dopa-Gaba | 11 | Lpar1, Lgr5, Zeb2 | Nfatc1, Dlx1 |
| 045 OB-STR-CTX Inh IMN | 30 | 2610307P16Rik, Dlx1, Zeb2 | Pax6, Dlx2, Zeb2, Bcl11b |

### Mus musculus · Brain (Healthy Aging, Allen Aging WMB)

- `045 OB-STR-CTX Inh IMN` aging DEGs: Uba52, Zfp536, Hist3h2ba, Gm42047, Egfr, Eomes[r3]

## Distinguishing

- Distinguished within Allen WMB neighborhood `Subpallium-GABA; NN-IMN-GC` (`GABA`) by class combinatorial signature (Frmd7, Trdn, Lgr6, Igfbpl1) and transcription factor code (Zeb2, Meis2, Bcl11b, Dlx1)[r1].
- Spatially localized via whole-brain MERFISH to OLF, STRd, CTXsp, Isocortex, STRv, HIP[r2].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Compiled deterministically from official Allen Brain S3 taxonomy `cl.df_CCN202307220.xlsx` (`CS20230722_CLAS_05`, 7 subclasses / 105 clusters).
