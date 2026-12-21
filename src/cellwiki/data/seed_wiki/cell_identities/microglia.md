---
id: microglia
type: cell_identity
granularity: cell_type
title: Microglial Cell
aliases: [Microglia, CNS resident macrophage]
cl_id: CL:0000129
parent: myeloid_cell
confused_with: [macrophage, monocyte]
core_signature:
  rna:
    pos: [P2RY12, TMEM119, CX3CR1, AIF1, CSF1R, TREM2]
    neg: [CD3E, GFAP]
  protein:
    pos: [CD11B]
    neg: [CD3]
  chromatin:
    motifs: [SALL1, SPI1]
---

# Microglial Cell

> Yolk-sac-derived central nervous system resident myeloid cell responsible for synaptic pruning, immune surveillance, and neuroinflammation.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +P2RY12[r1], +TMEM119[r1], +CX3CR1[r1], +AIF1[r1], +CSF1R[r1], +TREM2[r1], -CD3E[r1], -GFAP[r1]
- **Protein** (`CITE-seq/mIHC`): +CD11B[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:SALL1[r1], motif:SPI1[r1]

## Distinguishing

- vs border-associated or infiltrating [[macrophage]]: homeostatic microglia express `+P2RY12/+TMEM119/+SALL1` and lack peripheral monocyte/BAM markers `CD163/LYVE1/VCAN` (note `P2RY12/TMEM119` downregulate in disease-associated microglia)[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000129`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: microglia`.
