---
id: allen_whb_ependymal
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Ependymal (Allen WHB Siletti 2023)
aliases:
- Ependymal
- WHB Ependymal
- Siletti 2023 Ependymal
cl_id: CL:0000065
parent: epithelial_cell
core_signature:
  rna:
    pos:
    - DTHD1
    - ADGB
    - CFAP157
    - AC013470.2
    - AC093689.1
    - RASSF9
---

# Human Whole-Brain Ependymal (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Ependymal`, spanning 10 transcriptomic clusters (~5,882 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +DTHD1[r1], +ADGB[r1], +CFAP157[r1], +AC013470.2[r1], +AC093689.1[r1], +RASSF9[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Basal forebrain, Hippocampus, Pons, Medulla, Thalamus, Amygdala[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Epen_65 | DTHD1, ADGB, AC093689.1, CFAP157, AC013470.2 | Midbrain: 28.4%, Hippocampus: 12.5%, Pons: 12.5% |
| Epen_66 | DTHD1, ADGB, RASSF9, AC020718.1, CFAP157 | Medulla: 83.1%, Pons: 16.0%, Midbrain: 0.4% |
| Epen_67 | DTHD1, ADGB, RASSF9, CFAP157, AC013470.2 | Medulla: 52.7%, Spinal cord: 22.3%, Pons: 17.8% |
| Epen_68 | FAM183A, C11orf88, RASSF9, DTHD1, ODF3B | Medulla: 29.8%, Pons: 23.1%, Thalamus: 13.7% |
| Epen_69 | DTHD1, CFAP157, RASSF9, ADGB, FAM183A | Hippocampus: 69.2%, Basal forebrain: 11.2%, Amygdala: 7.6% |
| Epen_70 | DTHD1, ADGB, AC020718.1, AL672167.1, AC013470.2 | Thalamus: 41.0%, Amygdala: 21.3%, Midbrain: 17.1% |
| Epen_71 | DTHD1, ADGB, AC013470.2, AL672167.1, CFAP157 | Basal forebrain: 41.0%, Hypothalamus: 26.7%, Thalamus: 14.5% |
| Epen_72 | DTHD1, ADGB, AC020718.1, CFAP157, AL672167.1 | Hippocampus: 53.2%, Amygdala: 20.2%, Basal forebrain: 7.9% |
| Epen_73 | DTHD1, ADGB, AC020718.1, CFAP157, AL672167.1 | Hippocampus: 85.9%, Amygdala: 8.2%, Basal forebrain: 1.9% |
| Epen_74 | DTHD1, ADGB, AC020718.1, AL672167.1, AC013470.2 | Basal forebrain: 68.3%, Thalamus: 13.3%, Medulla: 7.3% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (DTHD1, ADGB, CFAP157, AC013470.2, AC093689.1) and regional enrichment in Basal forebrain, Hippocampus, Pons, Medulla[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
