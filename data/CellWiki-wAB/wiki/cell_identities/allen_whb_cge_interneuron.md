---
id: allen_whb_cge_interneuron
type: cell_identity
granularity: cell_type
title: Human Whole-Brain CGE interneuron (Allen WHB Siletti 2023)
aliases:
- CGE interneuron
- WHB CGE interneuron
- Siletti 2023 CGE interneuron
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - CXCL14
    - AL391832.4
    - VIP
    - SP8
    - TAC3
    - AC006305.1
---

# Human Whole-Brain CGE interneuron (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `CGE interneuron`, spanning 21 transcriptomic clusters (~227,671 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +CXCL14[r1], +AL391832.4[r1], +VIP[r1], +SP8[r1], +TAC3[r1], +AC006305.1[r1]; neurotransmitter profile `GABA, GABA VGLUT3`; enriched brain regions: Hippocampus, Amygdala, Cerebral cortex[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| CGE_276 | SHISAL2B, HTR3A, SLC17A8, LINC01997, GAS2L3 | Hippocampus: 73.7%, Amygdala: 13.0%, Cerebral cortex: 10.8% |
| CGE_277 | SCGN, SP8, LINC01497, DDR2, AC005064.1 | Cerebral cortex: 77.4%, Amygdala: 13.3%, Hippocampus: 6.1% |
| CGE_278 | SP8, CXCL14, DDR2, AC006305.1, AC005064.1 | Cerebral cortex: 78.0%, Amygdala: 10.4%, Hippocampus: 8.1% |
| CGE_279 | LINC01162, AC006305.1, HTR3A, HGFAC, SP8 | Cerebral cortex: 54.6%, Hippocampus: 26.0%, Amygdala: 14.6% |
| CGE_280 | AC006305.1, LINC01416, AL391832.4, LINC01905, SP8 | Cerebral cortex: 73.7%, Amygdala: 13.3%, Hippocampus: 7.8% |
| CGE_281 | HTR3A, AC004862.1, AL139090.1, HGFAC, AL391832.4 | Cerebral cortex: 70.5%, Amygdala: 13.0%, Hippocampus: 10.6% |
| CGE_282 | AC004862.1, AC091576.1, ADAM33, CXCL14, NDNF | Cerebral cortex: 82.6%, Hippocampus: 11.9%, Amygdala: 2.2% |
| CGE_283 | CXCL14, AC004862.1, BAGE2, PCDH18, AL139090.1 | Cerebral cortex: 81.0%, Hippocampus: 9.3%, Amygdala: 5.0% |
| CGE_284 | AC011990.1, PCDH18, CXCL14, LINC01931, KMO | Cerebral cortex: 74.7%, Amygdala: 9.9%, Hippocampus: 9.3% |
| CGE_285 | PTGFR, PENK, PCDH18, LINC01497, NR2E1 | Cerebral cortex: 62.9%, Hippocampus: 22.3%, Amygdala: 9.5% |
| CGE_286 | NDNF, CXCL14, AC005064.1, RELN, NMBR | Cerebral cortex: 70.6%, Hippocampus: 13.8%, Amygdala: 10.2% |
| CGE_287 | MYH11, LINC00298, HAPLN1, AC092819.3, AC137770.1 | Cerebral cortex: 53.6%, Amygdala: 17.5%, Hippocampus: 15.0% |
| CGE_288 | HAPLN1, AC137770.1, LINC00298, AC132803.1, KIT | Cerebral cortex: 70.6%, Amygdala: 13.7%, Hippocampus: 6.3% |
| CGE_289 | TAC3, AC011990.1, KMO, AJ006995.1, SCTR | Cerebral cortex: 82.1%, Hippocampus: 7.9%, Amygdala: 5.8% |
| CGE_290 | SHISA8, VIP, SCTR, FLT1, SLC22A3 | Cerebral cortex: 83.0%, Hippocampus: 8.5%, Amygdala: 5.2% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (CXCL14, AL391832.4, VIP, SP8, TAC3) and regional enrichment in Hippocampus, Amygdala, Cerebral cortex[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
