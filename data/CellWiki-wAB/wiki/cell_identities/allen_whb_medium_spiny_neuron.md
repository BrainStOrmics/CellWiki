---
id: allen_whb_medium_spiny_neuron
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Medium spiny neuron (Allen WHB Siletti 2023)
aliases:
- Medium spiny neuron
- WHB Medium spiny neuron
- Siletti 2023 Medium spiny neuron
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - LINC02137
    - PENK
    - GPR6
    - DRD2
    - LINC02462
    - DRD3
---

# Human Whole-Brain Medium spiny neuron (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Medium spiny neuron`, spanning 18 transcriptomic clusters (~152,189 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +LINC02137[r1], +PENK[r1], +GPR6[r1], +DRD2[r1], +LINC02462[r1], +DRD3[r1]; neurotransmitter profile `GABA`; enriched brain regions: Amygdala, Basal forebrain, Cerebral cortex, Thalamus, Hypothalamus, Hippocampus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| MSN_206 | LINC02137, AC015631.1, GLI3, PLEK, AP003121.1 | Hippocampus: 97.1%, Thalamus: 2.3%, Cerebral cortex: 0.6% |
| MSN_207 | GPR6, AL139379.1, DRD2, AC073325.1, ADORA2A | Basal forebrain: 92.9%, Thalamus: 4.1%, Amygdala: 1.9% |
| MSN_208 | PENK, GPR6, ADORA2A, DRD2, LINC02137 | Basal forebrain: 89.6%, Amygdala: 5.6%, Cerebral cortex: 3.5% |
| MSN_209 | AL450332.1, AL139379.1, LINC02137, AC004551.1, AC015631.1 | Basal forebrain: 96.3%, Thalamus: 2.9%, Amygdala: 0.6% |
| MSN_210 | LINC02137, AL445584.2, AL450332.1, DDIT4L, PTPN7 | Basal forebrain: 97.9%, Thalamus: 1.9%, Hippocampus: 0.2% |
| MSN_211 | AL445584.2, AL450332.1, LINC02137, TH, CA12 | Basal forebrain: 85.7%, Amygdala: 6.3%, Cerebral cortex: 4.2% |
| MSN_212 | PENK, AL139379.1, GPR6, DRD2, AL450332.1 | Basal forebrain: 90.4%, Cerebral cortex: 3.6%, Amygdala: 3.6% |
| MSN_213 | PENK, AC008786.1, GPR6, DRD3, DRD2 | Basal forebrain: 75.5%, Cerebral cortex: 12.2%, Amygdala: 9.4% |
| MSN_214 | DRD3, AC010478.1, PDYN, AL020994.2, GPR101 | Basal forebrain: 61.9%, Amygdala: 15.7%, Cerebral cortex: 13.3% |
| MSN_215 | LINC02137, AC090124.1, AC068875.1, DRD3, AC092604.1 | Basal forebrain: 85.0%, Amygdala: 9.2%, Cerebral cortex: 3.6% |
| MSN_216 | DRD2, MYO3A, PENK, ADORA2A, LINC01833 | Basal forebrain: 40.9%, Amygdala: 26.3%, Hypothalamus: 18.3% |
| MSN_217 | DCDC2C, PENK, AC015631.1, SIX3, P2RY1 | Amygdala: 69.5%, Basal forebrain: 15.7%, Hypothalamus: 7.4% |
| MSN_218 | AC093515.1, AC079052.1, AC022433.1, ISL1, AC010478.1 | Basal forebrain: 50.9%, Amygdala: 22.3%, Hypothalamus: 18.5% |
| MSN_219 | ISL1, NPNT, AC010478.1, LINC02462, PROK2 | Amygdala: 33.2%, Basal forebrain: 32.8%, Hypothalamus: 18.6% |
| MSN_220 | FAM9B, ISL1, AC010478.1, PTGDR, NPNT | Amygdala: 91.6%, Thalamus: 8.4%, Cerebral cortex: 0.0% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (LINC02137, PENK, GPR6, DRD2, LINC02462) and regional enrichment in Amygdala, Basal forebrain, Cerebral cortex, Thalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
