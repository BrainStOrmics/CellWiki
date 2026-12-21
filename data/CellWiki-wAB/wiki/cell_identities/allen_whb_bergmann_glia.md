---
id: allen_whb_bergmann_glia
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Bergmann glia (Allen WHB Siletti 2023)
aliases:
- Bergmann glia
- WHB Bergmann glia
- Siletti 2023 Bergmann glia
cl_id: CL:0000127
parent: astrocyte
core_signature:
  rna:
    pos:
    - LINC01727
    - PAX3
    - AL627316.1
    - LCAT
    - AL355306.2
    - LINC01726
---

# Human Whole-Brain Bergmann glia (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Bergmann glia`, spanning 1 transcriptomic clusters (~8,041 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +LINC01727[r1], +PAX3[r1], +AL627316.1[r1], +LCAT[r1], +AL355306.2[r1], +LINC01726[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Cerebellum, Pons, Medulla[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Bgl_51 | LINC01727, PAX3, AL627316.1, LCAT, AL355306.2 | Cerebellum: 95.8%, Pons: 1.9%, Medulla: 1.9% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (LINC01727, PAX3, AL627316.1, LCAT, AL355306.2) and regional enrichment in Cerebellum, Pons, Medulla[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
