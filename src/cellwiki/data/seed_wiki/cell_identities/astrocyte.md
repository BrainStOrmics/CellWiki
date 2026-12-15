---
id: astrocyte
type: cell_identity
granularity: cell_type
title: Astrocyte
aliases: [Astroglia, CNS astrocyte, Reactive astrocyte]
cl_id: CL:0000127
parent: null
confused_with: [neuron, microglia, schwann_cell]
core_signature:
  rna:
    pos: [AQP4, GFAP, SLC1A2, SLC1A3, ALDH1L1, SOX9]
    neg: [SNAP25, PTPRC, P2RY12]
  protein:
    pos: [GFAP]
    neg: [CD45]
  chromatin:
    motifs: [SOX9, NFIA]
---

# Astrocyte

> Central nervous system macroglial cell maintaining blood-brain barrier homeostasis, neurotransmitter reuptake (`SLC1A2/3`), and reactive gliosis (`GFAP`).

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +AQP4[r1], +GFAP[r1], +SLC1A2[r1], +SLC1A3[r1], +ALDH1L1[r1], +SOX9[r1], -SNAP25[r1], -PTPRC[r1], -P2RY12[r1]
- **Protein** (`CITE-seq/mIHC`): +GFAP[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:SOX9[r1], motif:NFIA[r1]

## Distinguishing

- vs [[microglia]]: `+AQP4/+ALDH1L1/+SLC1A2/+SOX9` and negative for hematopoietic `PTPRC/P2RY12/CSF1R`[r1,r2].
- vs [[neuron]]: lacks synaptic machinery `SNAP25/SYT1/RBFOX3`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000127`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: astrocyte`.
