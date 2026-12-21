---
id: allen_whb_splatter
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Splatter (Allen WHB Siletti 2023)
aliases:
- Splatter
- WHB Splatter
- Siletti 2023 Splatter
cl_id: CL:0000540
parent: neuron
core_signature:
  rna:
    pos:
    - EBF3
    - LHX5-AS1
    - EBF2
    - EBF1
    - HOXB3
    - GATA3
---

# Human Whole-Brain Splatter (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Splatter`, spanning 92 transcriptomic clusters (~291,833 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +EBF3[r1], +LHX5-AS1[r1], +EBF2[r1], +EBF1[r1], +HOXB3[r1], +GATA3[r1]; neurotransmitter profile `VGLUT2, GABA, GLY`; enriched brain regions: Midbrain, Pons, Thalamus, Hypothalamus, Amygdala, Medulla[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Splat_235 | NPY, CORT, SST, NOS1, AC005837.1 | Cerebral cortex: 31.8%, Amygdala: 28.5%, Basal forebrain: 25.2% |
| Splat_237 | FBN2, LHX6, PDGFD, SNTG2, SOX6 | Amygdala: 57.4%, Cerebral cortex: 20.2%, Basal forebrain: 8.4% |
| Splat_238 | CRABP1, KLB, AP002989.1, HTR3A, PLSCR5 | Basal forebrain: 57.1%, Amygdala: 27.7%, Cerebral cortex: 6.8% |
| Splat_313 | AL592463.1, AGTR1, NDNF, TP73, AIM2 | Hippocampus: 41.6%, Cerebral cortex: 36.5%, Amygdala: 7.6% |
| Splat_334 | GNG8, GPR151, LINC01307, CHRNB3, POU4F1 | Thalamus: 91.7%, Midbrain: 8.2%, Pons: 0.1% |
| Splat_335 | HSPD1P8, AC092445.1, LINC00331, POU4F1, TES | Medulla: 78.3%, Pons: 15.9%, Midbrain: 4.8% |
| Splat_336 | NKX6-1, FAM83B, ASAH2, LINC00261, EBF3 | Midbrain: 91.5%, Thalamus: 8.1%, Medulla: 0.3% |
| Splat_337 | ONECUT1, ASAH2, AC016044.1, LHX1-DT, KANK4 | Basal forebrain: 81.9%, Midbrain: 17.6%, Hypothalamus: 0.5% |
| Splat_338 | LINC02058, AC004080.1, FSHR, HOXD3, ASAH2 | Medulla: 99.1%, Basal forebrain: 0.6%, Pons: 0.3% |
| Splat_339 | SLC6A5, GLRA1, LINC01956, LGI2, EN1 | Pons: 99.4%, Medulla: 0.4%, Midbrain: 0.2% |
| Splat_340 | PTH2, ONECUT1, LHX9, MAB21L2, PRDM6 | Pons: 88.3%, Midbrain: 9.5%, Thalamus: 1.6% |
| Splat_341 | EBF2, EBF3, AC079160.1, EBF1, DRGX | Pons: 98.8%, Medulla: 1.2%, Cerebral cortex: 0.0% |
| Splat_342 | ASAH2, VENTXP1, AF130359.1, LTBP2, LINC01036 | Cerebellum: 97.0%, Pons: 1.8%, Midbrain: 0.8% |
| Splat_343 | EBF2, DRGX, LMX1B, EBF1, MAFA | Medulla: 57.2%, Spinal cord: 34.1%, Pons: 5.9% |
| Splat_344 | LMX1B, EBF3, EBF1, PHOX2B-AS1, HOXB3 | Medulla: 61.0%, Spinal cord: 21.9%, Pons: 14.9% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (EBF3, LHX5-AS1, EBF2, EBF1, HOXB3) and regional enrichment in Midbrain, Pons, Thalamus, Hypothalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
