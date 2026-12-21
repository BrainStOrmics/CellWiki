---
id: allen_whb_cerebellar_inhibitory
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Cerebellar inhibitory (Allen WHB Siletti 2023)
aliases:
- Cerebellar inhibitory
- WHB Cerebellar inhibitory
- Siletti 2023 Cerebellar inhibitory
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - TFAP2B
    - TFAP2A
    - LIPG
    - PAX2
    - SCGN
    - SLC6A5
---

# Human Whole-Brain Cerebellar inhibitory (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Cerebellar inhibitory`, spanning 10 transcriptomic clusters (~14,411 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +TFAP2B[r1], +TFAP2A[r1], +LIPG[r1], +PAX2[r1], +SCGN[r1], +SLC6A5[r1]; neurotransmitter profile `GABA, GLY`; enriched brain regions: Pons, Cerebellum, Medulla, Midbrain, Cerebral cortex[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| CBI_298 | SLC6A5, PAX2, TRPM8, AL357507.1, LINC00410 | Pons: 82.7%, Cerebellum: 11.0%, Medulla: 4.1% |
| CBI_299 | SLC6A5, PAX2, TFAP2B, IGF2BP2, TFAP2A | Cerebellum: 71.1%, Pons: 20.4%, Midbrain: 4.5% |
| CBI_300 | PAX2, SLC4A11, TFAP2B, NDNF, TFAP2A | Cerebellum: 61.4%, Pons: 32.9%, Midbrain: 3.2% |
| CBI_301 | SLC6A5, TFAP2B, AC104574.2, PAX2, TFAP2A | Pons: 92.6%, Medulla: 6.6%, Cerebral cortex: 0.7% |
| CBI_302 | CPLX4, AC010476.2, SLC6A5, PAX2, AC008725.1 | Cerebellum: 60.1%, Medulla: 19.0%, Pons: 15.3% |
| CBI_303 | TFAP2B, AC010476.2, SCGN, AL162718.1, LIPG | Cerebellum: 96.8%, Pons: 1.5%, Medulla: 1.0% |
| CBI_304 | SCGN, TFAP2B, LMCD1, LIPG, AL162718.1 | Cerebellum: 95.5%, Pons: 2.4%, Medulla: 1.8% |
| CBI_305 | SCGN, TFAP2B, LIPG, LRRC38, LBX1-AS1 | Cerebellum: 88.0%, Pons: 4.7%, Midbrain: 3.7% |
| CBI_306 | SCGN, TFAP2B, LIPG, LMCD1, LRRC38 | Cerebellum: 91.6%, Pons: 3.4%, Medulla: 3.3% |
| CBI_307 | SCGN, TFAP2B, LINC00492, TFAP2A, TPTE2P4 | Cerebellum: 70.3%, Medulla: 12.1%, Pons: 11.7% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (TFAP2B, TFAP2A, LIPG, PAX2, SCGN) and regional enrichment in Pons, Cerebellum, Medulla, Midbrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
