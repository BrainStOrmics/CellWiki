---
id: allen_whb_committed_oligodendrocyte_precursor
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Committed oligodendrocyte precursor (Allen WHB Siletti 2023)
aliases:
- Committed oligodendrocyte precursor
- WHB Committed oligodendrocyte precursor
- Siletti 2023 Committed oligodendrocyte precursor
cl_id: CL:0002453
parent: oligodendrocyte
core_signature:
  rna:
    pos:
    - GPR17
    - AC008080.4
    - CD22
    - FA2H
    - MYRF
    - AL512308.1
---

# Human Whole-Brain Committed oligodendrocyte precursor (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Committed oligodendrocyte precursor`, spanning 7 transcriptomic clusters (~4,720 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +GPR17[r1], +AC008080.4[r1], +CD22[r1], +FA2H[r1], +MYRF[r1], +AL512308.1[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Amygdala, Cerebral cortex, Hippocampus, Thalamus, Pons, Hypothalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| COP_37 | GPR17, AL512308.1, TNS3, BCAS1, MIR503HG | Cerebral cortex: 35.6%, Hippocampus: 19.5%, Amygdala: 8.2% |
| COP_38 | GPR17, AC008080.4, FRG2DP, AL512308.1, MDFI | Hippocampus: 29.9%, Cerebral cortex: 29.5%, Pons: 7.8% |
| COP_39 | AC008080.4, GPR17, AC020909.2, APCDD1, ACAN | Cerebral cortex: 28.1%, Hippocampus: 19.7%, Amygdala: 14.6% |
| COP_41 | OPALIN, LINC01608, CD22, CDH1, FA2H | Amygdala: 24.7%, Hypothalamus: 23.3%, Basal forebrain: 20.2% |
| COP_42 | CNDP1, LINC01608, GREM1, OPALIN, FA2H | Thalamus: 92.7%, Midbrain: 2.3%, Pons: 1.5% |
| COP_43 | SLC5A11, FA2H, AL033523.1, CD22, AC012494.1 | Thalamus: 36.2%, Hypothalamus: 18.0%, Amygdala: 10.3% |
| COP_75 | TTR, FOLR1, SOD3, IGFBP7, FBLN1 | Medulla: 38.6%, Basal forebrain: 32.9%, Thalamus: 15.7% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (GPR17, AC008080.4, CD22, FA2H, MYRF) and regional enrichment in Amygdala, Cerebral cortex, Hippocampus, Thalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
