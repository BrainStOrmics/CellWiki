---
id: allen_whb_hippocampal_ca1_3
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Hippocampal CA1-3 (Allen WHB Siletti 2023)
aliases:
- Hippocampal CA1-3
- WHB Hippocampal CA1-3
- Siletti 2023 Hippocampal CA1-3
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - FNDC1
    - CTXND1
    - AL356417.2
    - AC004160.1
    - AC116345.1
    - ABCA13
---

# Human Whole-Brain Hippocampal CA1-3 (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Hippocampal CA1-3`, spanning 15 transcriptomic clusters (~74,979 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +FNDC1[r1], +CTXND1[r1], +AL356417.2[r1], +AC004160.1[r1], +AC116345.1[r1], +ABCA13[r1]; neurotransmitter profile `VGLUT1, VGLUT1 VGLUT2`; enriched brain regions: Amygdala, Hippocampus, Cerebral cortex, Hypothalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| L5ET_115 | CSN1S1, XIST, C22orf34, AC110614.1, LINC02424 | Cerebral cortex: 100.0%, Amygdala: 0.0%, Hippocampus: 0.0% |
| CA13_119 | LINC00607, ADAM2, AC012668.3, ATP6V1C2, AL138694.1 | Hippocampus: 97.3%, Amygdala: 1.5%, Cerebral cortex: 1.3% |
| CA13_163 | POSTN, DCN, GPC3, TACR3, LINC02163 | Amygdala: 93.5%, Hippocampus: 5.9%, Hypothalamus: 0.4% |
| CA13_169 | LINC02752, DUXAP9, TNFRSF4, ITGA4, DUXAP10 | Hippocampus: 98.4%, Cerebral cortex: 1.1%, Amygdala: 0.2% |
| CA13_179 | AP001636.3, FNDC1, AC004160.1, CTXND1, FIBCD1 | Hippocampus: 97.2%, Cerebral cortex: 2.8%, Amygdala: 0.0% |
| CA13_180 | AP001636.3, FNDC1, RUFY4, FIBCD1, CTXND1 | Hippocampus: 99.6%, Cerebral cortex: 0.4%, Amygdala: 0.0% |
| CA13_181 | FNDC1, AL356417.2, AP001636.3, CTXND1, FIBCD1 | Hippocampus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| CA13_182 | FNDC1, AL356417.2, AC116345.1, FIBCD1, AC117386.2 | Hippocampus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| CA13_183 | ABCA13, FNDC1, AC116345.1, AL356417.2, CASC6 | Hippocampus: 99.9%, Amygdala: 0.0%, Cerebral cortex: 0.0% |
| CA13_184 | ESRRAP2, FNDC1, ABCA13, AL356417.2, AC116345.1 | Hippocampus: 100.0%, Amygdala: 0.0%, Cerebral cortex: 0.0% |
| CA13_185 | NTS, FNDC1, AC116345.1, LINC02153, AC023781.1 | Hippocampus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| CA13_186 | AC092661.1, NTS, AC023781.1, ABCA13, AC116345.1 | Hippocampus: 98.7%, Cerebral cortex: 1.1%, Amygdala: 0.2% |
| CA13_187 | FNDC1, LINC00589, GABRQ, AC023781.1, AL356417.2 | Hippocampus: 92.4%, Amygdala: 6.4%, Cerebral cortex: 1.1% |
| CA13_188 | NTS, AC023781.1, CTXND1, AC004160.1, LINC02153 | Hippocampus: 98.4%, Cerebral cortex: 1.2%, Amygdala: 0.3% |
| CA13_189 | ERG, AQP3, FZD7, AC068985.1, PTGFR | Hippocampus: 73.4%, Amygdala: 24.4%, Hypothalamus: 0.9% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (FNDC1, CTXND1, AL356417.2, AC004160.1, AC116345.1) and regional enrichment in Amygdala, Hippocampus, Cerebral cortex, Hypothalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
