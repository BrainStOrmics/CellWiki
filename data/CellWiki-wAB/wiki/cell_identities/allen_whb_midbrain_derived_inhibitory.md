---
id: allen_whb_midbrain_derived_inhibitory
type: cell_identity
granularity: cell_type
title: Human Whole-Brain Midbrain-derived inhibitory (Allen WHB Siletti 2023)
aliases:
- Midbrain-derived inhibitory
- WHB Midbrain-derived inhibitory
- Siletti 2023 Midbrain-derived inhibitory
cl_id: CL:0000617
parent: neuron
core_signature:
  rna:
    pos:
    - OTX2
    - LINC01210
    - OTX2-AS1
    - DMBX1
    - AL161757.4
    - AL137100.3
---

# Human Whole-Brain Midbrain-derived inhibitory (Allen WHB Siletti 2023)

> Adult Human Whole-Brain Atlas (BICCN / Allen WHB, Siletti et al. 2023) supercluster `Midbrain-derived inhibitory`, spanning 12 transcriptomic clusters (~126,782 nuclei)[r1].

## Contexts

### Homo sapiens · Brain (Adult Whole-Brain Homeostasis, Allen WHB)

- **RNA** (`10x Genomics snRNA-seq`): +OTX2[r1], +LINC01210[r1], +OTX2-AS1[r1], +DMBX1[r1], +AL161757.4[r1], +AL137100.3[r1]; neurotransmitter profile `GABA`; enriched brain regions: Midbrain, Thalamus, Pons, Hypothalamus[r1].

#### Representative WHB Clusters

| Cluster | Top Enriched Genes | Top Anatomical Regions |
| --- | --- | --- |
| Midi_433 | OTX2, LINC01210, OTX2-AS1, AL137100.3, AL161757.4 | Midbrain: 89.4%, Thalamus: 8.3%, Hypothalamus: 1.3% |
| Midi_434 | NPSR1, CASR, LINC01210, OTX2, AL161757.4 | Thalamus: 89.3%, Midbrain: 8.9%, Pons: 1.3% |
| Midi_435 | NPSR1, LINC01210, CASR, SOX14, OTX2 | Midbrain: 54.9%, Thalamus: 43.2%, Pons: 0.8% |
| Midi_436 | HMCN1, LINC01210, OTX2, SOX14, DMBX1 | Thalamus: 82.2%, Midbrain: 17.5%, Hypothalamus: 0.1% |
| Midi_437 | AC245123.1, OTX2-AS1, LINC01210, OTX2, AC245187.2 | Thalamus: 85.5%, Midbrain: 13.8%, Pons: 0.5% |
| Midi_438 | AC008163.1, AL161757.4, LINC01210, OTX2, OTX2-AS1 | Midbrain: 44.9%, Thalamus: 38.0%, Hypothalamus: 8.8% |
| Midi_439 | DMBX1, OTX2-AS1, OTX2, LINC01210, GATA3 | Midbrain: 52.8%, Thalamus: 31.3%, Pons: 10.7% |
| Midi_440 | AC008163.1, OTX2-AS1, DMBX1, AL161757.4, OTX2 | Thalamus: 87.1%, Midbrain: 10.2%, Pons: 1.9% |
| Midi_441 | DMBX1, OTX2-AS1, AC008163.1, AL161757.4, OTX2 | Thalamus: 89.9%, Midbrain: 8.8%, Pons: 0.7% |
| Midi_442 | AL137100.3, CASR, AL161757.4, OTX2-AS1, OTX2 | Thalamus: 99.1%, Midbrain: 0.8%, Pons: 0.1% |
| Midi_443 | CASR, LINC01210, OTX2-AS1, OTX2, AL133493.1 | Thalamus: 98.3%, Midbrain: 1.6%, Pons: 0.1% |
| Midi_444 | OTX2-AS1, DMBX1, OTX2, CASR, NPPC | Thalamus: 83.2%, Midbrain: 14.0%, Pons: 1.9% |

## Distinguishing

- Distinguished across 31 adult human whole-brain superclusters by recurrently enriched markers (OTX2, LINC01210, OTX2-AS1, DMBX1, AL161757.4) and regional enrichment in Midbrain, Thalamus, Pons, Hypothalamus[r1].

## References

- [r1] Siletti, K., Hodge, R., Mossi Albiach, A., Lee, K. W., Ding, S.-L., Hu, L., ... & Linnarsson, S. (2023). Transcriptomic diversity of cell types across the adult human brain. Science, 382(6667), eadd7046. https://doi.org/10.1126/science.add7046 | year: 2023 | if: 44.7 | weight: 43.2

## Notes

- Compiled deterministically from Siletti et al. (2023) `siletti2023_cluster_annotation.xlsx` and Allen S3 `WHB-taxonomy/20240330`.
