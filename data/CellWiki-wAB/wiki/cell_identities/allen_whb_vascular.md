---
id: allen_whb_vascular
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Vascular (Allen WHB Siletti 2023)
aliases:
- Vascular
- WHB Vascular
- Siletti 2023 Vascular
cl_id: CL:0000115
parent: endothelial_cell
core_signature:
  rna:
    pos:
    - CLDN5
    - FLT1
    - MECOM
    - CARMN
    - IFITM2
    - VWF
---

# Human Whole-Brain Vascular (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Vascular`, spanning 11 transcriptomic clusters (~9,932 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +CLDN5[r1], +FLT1[r1], +MECOM[r1], +CARMN[r1], +IFITM2[r1], +VWF[r1]; neurotransmitter profile `non-neuronal / mixed`; enriched brain regions: Thalamus, Cerebral cortex, Medulla, Basal forebrain, Hippocampus, Midbrain[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| VendPLVAP_13 | FLT1, VWF, PLVAP, KDR, CFH | Basal forebrain: 74.0%, Medulla: 23.3%, Hippocampus: 1.4% |
| VendAC_14 | CLDN5, FLT1, ABCG2, MECOM, CD34 | Hippocampus: 23.8%, Cerebral cortex: 23.3%, Thalamus: 10.3% |
| VendC_15 | CLDN5, ABCG2, FLT1, MECOM, IFI27 | Cerebral cortex: 23.2%, Hippocampus: 15.7%, Thalamus: 15.3% |
| VendVC_16 | CLDN5, MECOM, VWF, FLT1, ABCG2 | Cerebral cortex: 25.5%, Hippocampus: 17.8%, Midbrain: 8.4% |
| VendV_17 | IL1R1, VCAM1, CLDN5, VWF, CLEC2B | Hypothalamus: 26.7%, Medulla: 21.8%, Pons: 15.8% |
| VendA_18 | MECOM, CLDN5, MGP, FLT1, HLA-E | Cerebral cortex: 23.3%, Medulla: 16.4%, Thalamus: 14.6% |
| Vsmc_19 | MYL9, CARMN, CCL19, IFITM2, FHL5 | Thalamus: 28.4%, Midbrain: 12.2%, Medulla: 11.8% |
| Vsmc_20 | MYL9, CARMN, ADIRF, FHL5, ACTA2 | Thalamus: 21.8%, Cerebral cortex: 13.7%, Medulla: 12.4% |
| Per_21 | IFITM2, CARMN, MUSTN1, NOTCH3, GGT5 | Thalamus: 28.3%, Pons: 17.9%, Basal forebrain: 9.8% |
| Per_22 | CARMN, NOTCH3, SLC6A12, ITIH5, GGT5 | Thalamus: 34.2%, Cerebral cortex: 15.9%, Basal forebrain: 10.2% |
| Per_23 | ITIH5, SLC6A12, SLC6A13, ATP1A2, DCN | Thalamus: 48.8%, Cerebral cortex: 25.0%, Basal forebrain: 10.7% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (CLDN5, FLT1, MECOM, CARMN, IFITM2) and regional enrichment in Thalamus, Cerebral cortex, Medulla, Basal forebrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
