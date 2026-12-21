---
id: allen_whb_amygdala_excitatory
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Amygdala excitatory (Allen WHB Siletti 2023)
aliases:
- Amygdala excitatory
- WHB Amygdala excitatory
- Siletti 2023 Amygdala excitatory
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - TG
    - DCSTAMP
    - AC116345.1
    - AC018742.1
    - AC005909.2
    - AL445207.1
---

# Human Whole-Brain Amygdala excitatory (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Amygdala excitatory`, spanning 20 transcriptomic clusters (~109,452 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +TG[r1], +DCSTAMP[r1], +AC116345.1[r1], +AC018742.1[r1], +AC005909.2[r1], +AL445207.1[r1]; neurotransmitter profile `VGLUT1 VGLUT2, VGLUT2 VGLUT3`; enriched brain regions: Amygdala, Cerebral cortex, Hippocampus, Hypothalamus, Thalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Amex_153 | LINC02770, DCSTAMP, AC005909.2, AC068112.1, LINC01903 | Amygdala: 93.4%, Hippocampus: 5.3%, Cerebral cortex: 1.3% |
| Amex_154 | DCSTAMP, AL445207.1, PTGER3, AC005909.2, LINC01821 | Amygdala: 87.5%, Cerebral cortex: 6.8%, Hippocampus: 5.7% |
| Amex_155 | AC005909.2, LINC02770, AL445207.1, LINC01903, AC099517.1 | Amygdala: 99.6%, Cerebral cortex: 0.2%, Hippocampus: 0.2% |
| Amex_156 | CAPN8, TACR3, TG, AC099565.1, CERS3-AS1 | Amygdala: 78.4%, Hippocampus: 19.2%, Cerebral cortex: 2.3% |
| Amex_157 | TG, CERS3-AS1, AC099565.1, CAPN8, AL136441.1 | Amygdala: 65.8%, Cerebral cortex: 28.7%, Hippocampus: 5.5% |
| Amex_158 | TACR3, TG, AC002480.2, SEMA3D, ALKAL2 | Amygdala: 68.1%, Cerebral cortex: 25.8%, Hippocampus: 6.0% |
| Amex_159 | POSTN, AC018742.1, LINC02653, AL583785.1, DCSTAMP | Amygdala: 80.8%, Cerebral cortex: 17.6%, Hippocampus: 1.3% |
| Amex_160 | TFAP2D, DCSTAMP, PTGER3, LINC00334, TG | Amygdala: 90.3%, Cerebral cortex: 8.9%, Hippocampus: 0.8% |
| Amex_161 | MEPE, P2RX2, OTOF, MOXD1, CARM1P1 | Amygdala: 66.2%, Cerebral cortex: 31.6%, Hippocampus: 1.3% |
| Amex_162 | AC018742.1, POSTN, MEPE, MCOLN3, P2RX2 | Amygdala: 84.9%, Hippocampus: 8.9%, Cerebral cortex: 6.2% |
| Amex_171 | SERPINB13, TGFBI, AOX1, AC116345.1, ABCA12 | Hippocampus: 93.7%, Amygdala: 5.7%, Cerebral cortex: 0.3% |
| Amex_172 | TGFBI, AC116345.1, AL391117.1, S100Z, AOX1 | Cerebral cortex: 90.6%, Hippocampus: 8.8%, Amygdala: 0.6% |
| Amex_173 | AC116345.1, AC016766.1, MCOLN2, AC018742.1, S100Z | Hippocampus: 55.8%, Amygdala: 36.5%, Cerebral cortex: 7.7% |
| Amex_174 | AC116345.1, P2RX2, AL031073.2, MS4A8, TMEM108-AS1 | Cerebral cortex: 84.3%, Amygdala: 10.2%, Hippocampus: 5.2% |
| Amex_175 | AL035446.2, LINC00383, AC009081.2, AL138694.1, AC116345.1 | Cerebral cortex: 91.3%, Hippocampus: 7.3%, Amygdala: 1.2% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (TG, DCSTAMP, AC116345.1, AC018742.1, AC005909.2) and regional enrichment in Amygdala, Cerebral cortex, Hippocampus, Hypothalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
