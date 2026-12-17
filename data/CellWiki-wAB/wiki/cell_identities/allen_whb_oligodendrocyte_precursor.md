---
id: allen_whb_oligodendrocyte_precursor
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Oligodendrocyte precursor (Allen WHB Siletti 2023)
aliases:
- Oligodendrocyte precursor
- WHB Oligodendrocyte precursor
- Siletti 2023 Oligodendrocyte precursor
cl_id: CL:0002453
parent: oligodendrocyte
core_signature:
  rna:
    pos:
    - AL512308.1
    - BX284613.2
    - PDGFRA
    - VCAN
    - OLIG2
    - AC004852.2
---

# Human Whole-Brain Oligodendrocyte precursor (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Oligodendrocyte precursor`, spanning 5 transcriptomic clusters (~105,734 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +AL512308.1[r1], +BX284613.2[r1], +PDGFRA[r1], +VCAN[r1], +OLIG2[r1], +AC004852.2[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Thalamus, Cerebral cortex, Amygdala, Midbrain, Hippocampus, Hypothalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| OPC_32 | MROH9, VCAN-AS1, FMO6P, FMO3, BX284613.2 | Hypothalamus: 54.7%, Thalamus: 16.6%, Amygdala: 8.5% |
| OPC_33 | BX284613.2, MROH9, FMO6P, PDGFRA, VCAN | Pons: 23.8%, Midbrain: 22.9%, Thalamus: 19.2% |
| OPC_34 | AC004852.2, AL512308.1, PDGFRA, BX284613.2, GPR17 | Hippocampus: 33.6%, Cerebral cortex: 30.9%, Amygdala: 16.5% |
| OPC_35 | AC004852.2, PDGFRA, GPNMB, GPR17, AL512308.1 | Cerebral cortex: 62.3%, Hippocampus: 21.4%, Basal forebrain: 6.5% |
| OPC_36 | AC004852.2, BX284613.2, PDGFRA, AL512308.1, VCAN | Cerebral cortex: 33.7%, Thalamus: 12.5%, Midbrain: 11.5% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (AL512308.1, BX284613.2, PDGFRA, VCAN, OLIG2) and regional enrichment in Thalamus, Cerebral cortex, Amygdala, Midbrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
