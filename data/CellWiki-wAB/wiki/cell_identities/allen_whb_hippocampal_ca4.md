---
id: allen_whb_hippocampal_ca4
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Hippocampal CA4 (Allen WHB Siletti 2023)
aliases:
- Hippocampal CA4
- WHB Hippocampal CA4
- Siletti 2023 Hippocampal CA4
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - MORC1
    - LINC02237
    - ITGA4
    - AL450311.1
    - LATS2
    - SCGN
---

# Human Whole-Brain Hippocampal CA4 (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Hippocampal CA4`, spanning 9 transcriptomic clusters (~10,654 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +MORC1[r1], +LINC02237[r1], +ITGA4[r1], +AL450311.1[r1], +LATS2[r1], +SCGN[r1]; neurotransmitter profile `VGLUT1, VGLUT1 VGLUT2`; enriched brain regions: Hippocampus, Cerebral cortex, Amygdala, Midbrain, Thalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| CA4_190 | AC019127.1, USH1C, LINC02720, AP006295.1, LATS2 | Hippocampus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| CA4_191 | AC021594.2, LINC02237, ITGA4, OR7E14P, LATS2 | Hippocampus: 98.1%, Cerebral cortex: 1.6%, Midbrain: 0.2% |
| CA4_192 | MORC1, HLX-AS1, AL450311.1, GHSR, C16orf74 | Hippocampus: 99.6%, Cerebral cortex: 0.4%, Amygdala: 0.0% |
| CA4_193 | SCGN, MORC1, LINC02237, AL450311.1, ITGA4 | Hippocampus: 98.3%, Amygdala: 0.9%, Cerebral cortex: 0.5% |
| CA4_194 | SCGN, MORC1, AL450311.1, LINC02237, ITGA4 | Hippocampus: 99.8%, Cerebral cortex: 0.2%, Amygdala: 0.0% |
| CA4_195 | SCGN, MORC1, ITGA4, AC127526.2, ABCA13 | Hippocampus: 99.4%, Thalamus: 0.5%, Cerebral cortex: 0.1% |
| CA4_196 | MORC1, ABCA13, LINC02196, GUCA1C, ITGA4 | Hippocampus: 99.9%, Midbrain: 0.1%, Cerebral cortex: 0.0% |
| CA4_197 | MORC1, LINC02196, GUCA1C, ABCA13, LATS2 | Hippocampus: 99.7%, Midbrain: 0.3%, Cerebral cortex: 0.0% |
| CA4_198 | MORC1, IGF2BP2, KREMEN2, ARL6IP1P3, AC006487.1 | Hippocampus: 89.9%, Midbrain: 10.1%, Cerebral cortex: 0.0% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (MORC1, LINC02237, ITGA4, AL450311.1, LATS2) and regional enrichment in Hippocampus, Cerebral cortex, Amygdala, Midbrain[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
