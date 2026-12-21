---
id: allen_whb_fibroblast
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Fibroblast (Allen WHB Siletti 2023)
aliases:
- Fibroblast
- WHB Fibroblast
- Siletti 2023 Fibroblast
cl_id: CL:0000057
parent: fibroblast
core_signature:
  rna:
    pos:
    - COL1A2
    - IGF2
    - TBX18
    - CFH
    - COL3A1
    - ITIH5
---

# Human Whole-Brain Fibroblast (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Fibroblast`, spanning 8 transcriptomic clusters (~9,156 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +COL1A2[r1], +IGF2[r1], +TBX18[r1], +CFH[r1], +COL3A1[r1], +ITIH5[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Thalamus, Basal forebrain, Medulla, Cerebral cortex, Pons, Hippocampus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Fbl_24 | C7, CFH, IGF2, COL1A2, LINC02126 | Basal forebrain: 38.0%, Medulla: 32.3%, Hippocampus: 25.1% |
| Fbl_25 | COL1A2, TBX18, CFH, IGF2, COL3A1 | Thalamus: 22.3%, Cerebral cortex: 20.0%, Pons: 15.0% |
| Fbl_26 | COL1A2, TBX18, FMO2, IGF2, ITIH5 | Thalamus: 20.7%, Basal forebrain: 15.4%, Pons: 13.1% |
| Fbl_27 | TBX18, COL1A2, FMO2, ITIH5, LINC02147 | Thalamus: 34.3%, Cerebral cortex: 15.0%, Pons: 13.3% |
| Fbl_28 | COL1A2, TBX18, C7, ITIH5, IGF2 | Thalamus: 36.4%, Cerebral cortex: 12.1%, Pons: 11.0% |
| Fbl_29 | IGFBP6, VIM, BNC2, FLVCR2, IGF2 | Medulla: 41.3%, Spinal cord: 39.7%, Thalamus: 4.8% |
| Fbl_30 | CFH, SLC6A20, COL1A2, KDR, VIM | Cerebral cortex: 35.3%, Basal forebrain: 29.7%, Medulla: 10.6% |
| Fbl_31 | PTGDR, BNC2, BMP5, FOXC1, COL3A1 | Basal forebrain: 47.3%, Medulla: 20.3%, Hypothalamus: 12.4% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (COL1A2, IGF2, TBX18, CFH, COL3A1) and regional enrichment in Thalamus, Basal forebrain, Medulla, Cerebral cortex[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
