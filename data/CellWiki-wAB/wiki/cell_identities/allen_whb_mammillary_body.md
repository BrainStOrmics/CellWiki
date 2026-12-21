---
id: allen_whb_mammillary_body
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Mammillary body (Allen WHB Siletti 2023)
aliases:
- Mammillary body
- WHB Mammillary body
- Siletti 2023 Mammillary body
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - FOXB1
    - PITX2
    - LHX1-DT
    - AC244258.1
    - AL691420.1
    - SIM1
---

# Human Whole-Brain Mammillary body (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Mammillary body`, spanning 11 transcriptomic clusters (~16,602 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +FOXB1[r1], +PITX2[r1], +LHX1-DT[r1], +AC244258.1[r1], +AL691420.1[r1], +SIM1[r1]; neurotransmitter profile `VGLUT2, HDC VGLUT2`; enriched brain regions: Hypothalamus, Cerebral cortex, Amygdala, Thalamus, Midbrain[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Mmb_323 | AC244258.1, FOXB1, AL691420.1, PITX2, LHX1-DT | Hypothalamus: 99.7%, Thalamus: 0.2%, Midbrain: 0.2% |
| Mmb_324 | LINC00410, AC244258.1, PITX2, FOXB1, TNFRSF11B | Hypothalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Mmb_325 | LINC00410, AC244258.1, FSHR, PITX2, FOXB1 | Hypothalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Mmb_326 | AC244258.1, SIM1, LINC00410, PITX2, FOXB1 | Hypothalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Mmb_327 | LINC00410, PITX2, AC244258.1, AL691420.1, FOXB1 | Hypothalamus: 99.9%, Midbrain: 0.1%, Cerebral cortex: 0.0% |
| Mmb_328 | LINC00410, PITX2, AL691420.1, SIM1, LHX1-DT | Hypothalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Mmb_329 | SIM1, AL691420.1, FOXB1, PITX2, AC244258.1 | Hypothalamus: 99.7%, Midbrain: 0.3%, Thalamus: 0.1% |
| Mmb_330 | AC244258.1, AL691420.1, PITX2, FOXB1, SIM1 | Hypothalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Mmb_331 | PITX2, SIM1, PANCR, AC083837.1, FOXB1 | Hypothalamus: 96.6%, Midbrain: 2.3%, Cerebral cortex: 1.1% |
| Mmb_332 | SIM1, FOXB1, PITX2, LHX1-DT, FRMPD2 | Hypothalamus: 99.9%, Thalamus: 0.1%, Cerebral cortex: 0.0% |
| Mmb_333 | SIM1, AC244258.1, LHX1-DT, LTBP1, FOXB1 | Hypothalamus: 97.7%, Cerebral cortex: 1.0%, Thalamus: 0.8% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (FOXB1, PITX2, LHX1-DT, AC244258.1, AL691420.1) and regional enrichment in Hypothalamus, Cerebral cortex, Amygdala, Thalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
