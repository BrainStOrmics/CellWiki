---
id: allen_whb_thalamic_excitatory
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Thalamic excitatory (Allen WHB Siletti 2023)
aliases:
- Thalamic excitatory
- WHB Thalamic excitatory
- Siletti 2023 Thalamic excitatory
cl_id: CL:0000679
parent: neuron
core_signature:
  rna:
    pos:
    - SHOX2
    - CASQ2
    - RGS16
    - ST8SIA6-AS1
    - AL355612.1
    - DCDC2C
---

# Human Whole-Brain Thalamic excitatory (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Thalamic excitatory`, spanning 17 transcriptomic clusters (~85,546 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +SHOX2[r1], +CASQ2[r1], +RGS16[r1], +ST8SIA6-AS1[r1], +AL355612.1[r1], +DCDC2C[r1]; neurotransmitter profile `VGLUT2`; enriched brain regions: Thalamus, Midbrain, Cerebral cortex, Amygdala, Hippocampus, Basal forebrain[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Thex_372 | PTH2, FAM9B, CALCA, CALCB, GBX2 | Midbrain: 53.2%, Thalamus: 44.2%, Cerebral cortex: 2.5% |
| Thex_445 | LINC01491, AL355612.1, DCDC2C, AC092078.3, LCP1 | Thalamus: 99.3%, Hippocampus: 0.7%, Cerebral cortex: 0.0% |
| Thex_446 | DCDC2C, AL355612.1, LINC01491, AC092078.3, SHOX2 | Thalamus: 99.9%, Hippocampus: 0.0%, Midbrain: 0.0% |
| Thex_447 | SHOX2, PVALB, CHRNA2, AL355612.1, DEFB1 | Thalamus: 100.0%, Cerebral cortex: 0.0%, Amygdala: 0.0% |
| Thex_448 | CASQ2, AC093298.2, GDNF, CHRNA2, AL033530.1 | Thalamus: 99.7%, Amygdala: 0.3%, Basal forebrain: 0.0% |
| Thex_449 | CASQ2, RGS16, AC105213.1, MATN3, FAM20A | Thalamus: 98.7%, Amygdala: 1.0%, Midbrain: 0.3% |
| Thex_450 | CASQ2, RGS16, AC016766.1, SHOX2, GDNF | Thalamus: 99.9%, Basal forebrain: 0.0%, Hypothalamus: 0.0% |
| Thex_451 | CASQ2, AC016766.1, LINC00868, RGS16, C2orf83 | Thalamus: 99.9%, Midbrain: 0.1%, Hypothalamus: 0.0% |
| Thex_452 | PVALB, ST8SIA6-AS1, PPP1R17, RGS16, SHOX2 | Thalamus: 98.9%, Midbrain: 1.1%, Amygdala: 0.0% |
| Thex_453 | CARTPT, CASQ2, ST8SIA6-AS1, PLEKHG4B, RGS16 | Thalamus: 82.7%, Midbrain: 17.3%, Cerebral cortex: 0.0% |
| Thex_454 | RGS16, ST8SIA6-AS1, AP000331.1, AL162718.1, ST8SIA6 | Thalamus: 99.5%, Midbrain: 0.5%, Cerebral cortex: 0.0% |
| Thex_455 | AC037486.1, LINC01151, SMILR, MATN3, FSHR | Thalamus: 97.9%, Midbrain: 2.1%, Cerebral cortex: 0.0% |
| Thex_456 | ST8SIA6, AC012535.1, AC093334.1, ST8SIA6-AS1, AP000331.1 | Thalamus: 99.8%, Hippocampus: 0.2%, Cerebral cortex: 0.0% |
| Thex_457 | LINC01036, SPTLC3, AC105213.1, SHOX2, LINC00922 | Thalamus: 98.3%, Amygdala: 1.4%, Cerebral cortex: 0.3% |
| Thex_458 | SPTLC3, NTS, COL6A5, AC105213.1, AL033530.1 | Thalamus: 93.6%, Midbrain: 6.4%, Amygdala: 0.0% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (SHOX2, CASQ2, RGS16, ST8SIA6-AS1, AL355612.1) and regional enrichment in Thalamus, Midbrain, Cerebral cortex, Amygdala[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
