---
id: allen_whb_choroid_plexus
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Choroid plexus (Allen WHB Siletti 2023)
aliases:
- Choroid plexus
- WHB Choroid plexus
- Siletti 2023 Choroid plexus
cl_id: CL:0000706
parent: epithelial_cell
core_signature:
  rna:
    pos:
    - CLIC6
    - TRPV4
    - AC004052.1
    - AC016152.1
    - LINC00880
    - NWD1
---

# Human Whole-Brain Choroid plexus (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Choroid plexus`, spanning 7 transcriptomic clusters (~7,689 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +CLIC6[r1], +TRPV4[r1], +AC004052.1[r1], +AC016152.1[r1], +LINC00880[r1], +NWD1[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Basal forebrain, Medulla, Hippocampus, Thalamus, Pons[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Chrp_76 | TTR, AC004052.1, CLIC6, AC016152.1, LINC00880 | Basal forebrain: 55.4%, Medulla: 31.7%, Thalamus: 8.9% |
| Chrp_77 | TTR, CLIC6, TRPV4, AC016152.1, AC004052.1 | Basal forebrain: 49.7%, Medulla: 46.2%, Hippocampus: 3.0% |
| Chrp_78 | AC004052.1, TRPV4, AC016152.1, LINC00880, CLIC6 | Basal forebrain: 92.5%, Medulla: 6.3%, Thalamus: 0.6% |
| Chrp_79 | AC004052.1, TRPV4, AC016152.1, LINC00880, CLIC6 | Basal forebrain: 94.0%, Medulla: 5.0%, Hippocampus: 0.5% |
| Chrp_80 | AC016152.1, TRPV4, AC004052.1, CLIC6, SLC5A5 | Basal forebrain: 94.8%, Medulla: 4.5%, Hippocampus: 0.4% |
| Chrp_81 | AC004052.1, TRPV4, AC016152.1, SLC5A5, CLIC6 | Basal forebrain: 73.7%, Medulla: 25.6%, Pons: 0.6% |
| Chrp_82 | TRPV4, CLIC6, AC012078.2, LINC00113, LMX1A | Basal forebrain: 76.6%, Medulla: 22.2%, Pons: 1.2% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (CLIC6, TRPV4, AC004052.1, AC016152.1, LINC00880) and regional enrichment in Basal forebrain, Medulla, Hippocampus, Thalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
