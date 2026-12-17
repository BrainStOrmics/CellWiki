---
id: allen_whb_mge_interneuron
type: cell_identity
granularity: cell_type
title: Human Whole-Brain MGE interneuron (Allen WHB Siletti 2023)
aliases:
- MGE interneuron
- WHB MGE interneuron
- Siletti 2023 MGE interneuron
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - AC022905.1
    - SST
    - MYO5B
    - WNT16
    - TCIM
    - RGS5
---

# Human Whole-Brain MGE interneuron (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `MGE interneuron`, spanning 26 transcriptomic clusters (~222,434 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +AC022905.1[r1], +SST[r1], +MYO5B[r1], +WNT16[r1], +TCIM[r1], +RGS5[r1]; neurotransmitter profile `GABA, GABA VGLUT3`; enriched brain regions: Cerebral cortex, Hippocampus, Amygdala, Basal forebrain[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| MGE_236 | LHX6, MYO5B, CRHBP, PRTG, AC022905.1 | Hippocampus: 61.2%, Cerebral cortex: 21.0%, Amygdala: 16.5% |
| MGE_239 | AC022905.1, NMU, MAFB, SCARA5, PRDM1 | Cerebral cortex: 95.4%, Hippocampus: 1.5%, Basal forebrain: 1.2% |
| MGE_240 | AC011586.2, AC022905.1, MSR1, IL18R1, PRDM1 | Cerebral cortex: 92.3%, Amygdala: 3.0%, Hippocampus: 2.3% |
| MGE_241 | AC011586.2, MSR1, AC022905.1, AC113347.4, MCOLN2 | Cerebral cortex: 90.2%, Basal forebrain: 3.5%, Hippocampus: 2.5% |
| MGE_242 | AC022905.1, AC113347.4, MCUB, ELFN1, DCN | Cerebral cortex: 90.8%, Hippocampus: 4.6%, Basal forebrain: 1.8% |
| MGE_243 | LINC01687, AC011586.2, AC113347.4, MSR1, HPGD | Cerebral cortex: 96.3%, Hippocampus: 1.4%, Basal forebrain: 1.1% |
| MGE_244 | NPY, SST, AC011586.2, LINC01687, ELFN1 | Cerebral cortex: 77.4%, Amygdala: 13.7%, Hippocampus: 6.5% |
| MGE_245 | NPY, LINC02397, ELFN1, SST, MCUB | Amygdala: 50.6%, Cerebral cortex: 31.0%, Hippocampus: 15.3% |
| MGE_246 | AC113347.4, PROM1, ELFN1, SST, LINC02192 | Hippocampus: 72.3%, Cerebral cortex: 16.5%, Amygdala: 8.9% |
| MGE_247 | AC022133.2, AC022126.1, AL450345.2, KCNJ5, TNFSF15 | Hippocampus: 91.0%, Amygdala: 4.8%, Cerebral cortex: 3.4% |
| MGE_248 | HPGD, TAC1, FAM89A, AL450345.2, DCN | Cerebral cortex: 78.8%, Hippocampus: 12.5%, Amygdala: 5.0% |
| MGE_249 | SCARA5, SST, ELFN1, DCN, ITGA1 | Cerebral cortex: 61.8%, Hippocampus: 23.3%, Amygdala: 10.2% |
| MGE_250 | PROM1, NMU, ADGRG6, AC022905.1, KCNJ5 | Cerebral cortex: 92.5%, Hippocampus: 2.4%, Basal forebrain: 2.2% |
| MGE_251 | EDNRA, NMU, MAFB, CYP26A1, PNOC | Cerebral cortex: 94.0%, Hippocampus: 2.5%, Basal forebrain: 2.4% |
| MGE_252 | EDNRA, AL450345.2, NMU, SST, PAWR | Cerebral cortex: 85.8%, Hippocampus: 8.0%, Basal forebrain: 3.6% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (AC022905.1, SST, MYO5B, WNT16, TCIM) and regional enrichment in Cerebral cortex, Hippocampus, Amygdala, Basal forebrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
