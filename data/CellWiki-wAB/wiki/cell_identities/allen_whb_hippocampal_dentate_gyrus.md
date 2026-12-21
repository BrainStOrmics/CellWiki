---
id: allen_whb_hippocampal_dentate_gyrus
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Hippocampal dentate gyrus (Allen WHB Siletti 2023)
aliases:
- Hippocampal dentate gyrus
- WHB Hippocampal dentate gyrus
- Siletti 2023 Hippocampal dentate gyrus
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - LINC01697
    - AC097487.1
    - AC097528.1
    - AJ006995.1
    - CHRNA1
    - NTF3
---

# Human Whole-Brain Hippocampal dentate gyrus (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Hippocampal dentate gyrus`, spanning 7 transcriptomic clusters (~67,533 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +LINC01697[r1], +AC097487.1[r1], +AC097528.1[r1], +AJ006995.1[r1], +CHRNA1[r1], +NTF3[r1]; neurotransmitter profile `VGLUT1`; enriched brain regions: Hippocampus, Thalamus, Cerebral cortex, Midbrain, Amygdala[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| DG_199 | AJ006995.1, LINC01697, AC112721.2, CR382285.1, POSTN | Hippocampus: 96.8%, Thalamus: 3.2%, Cerebral cortex: 0.0% |
| DG_200 | LINC01697, AC097487.1, AJ006995.1, CHRNA1, TARID | Hippocampus: 99.4%, Thalamus: 0.5%, Midbrain: 0.1% |
| DG_201 | AC097487.1, AC097528.1, COL6A3, NTF3, LINC01697 | Hippocampus: 99.9%, Midbrain: 0.1%, Thalamus: 0.0% |
| DG_202 | TTR, FOLR1, LINC01697, AC097528.1, AC097487.1 | Hippocampus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| DG_203 | AC097528.1, LINC02248, AC097487.1, AC092110.1, AC079772.1 | Hippocampus: 98.3%, Midbrain: 1.4%, Cerebral cortex: 0.2% |
| DG_204 | TTR, LINC02030, LINC01697, LINC02237, AJ006995.1 | Hippocampus: 98.3%, Thalamus: 1.7%, Cerebral cortex: 0.0% |
| DG_205 | AC097528.1, AC097487.1, LINC01697, AJ006995.1, AC079772.1 | Hippocampus: 96.5%, Midbrain: 3.4%, Thalamus: 0.0% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (LINC01697, AC097487.1, AC097528.1, AJ006995.1, CHRNA1) and regional enrichment in Hippocampus, Thalamus, Cerebral cortex, Midbrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
