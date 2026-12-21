---
id: neuron
type: cell_identity
granularity: lineage
title: Neuron
aliases: [Nerve cell, CNS neuron, Peripheral neuron, Enteric neuron]
cl_id: CL:0000540
parent: null
confused_with: [astrocyte, schwann_cell, microglia]
core_signature:
  rna:
    pos: [SNAP25, SYT1, SYP, RBFOX3, TUBB3, STMN2]
    neg: [PTPRC, PECAM1, AQP4]
  protein:
    pos: [NEUN, SNAP-25, SYNAPTOPHYSIN]
    neg: [CD45]
  chromatin:
    motifs: [NEUROD1, MEF2C]
---

# Neuron

> Electrically excitable neural cell mediating synaptic transmission; large soma size causes severe loss in whole-cell dissociation, making [[snrna_seq]] the preferred profiling assay.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +SNAP25[r1], +SYT1[r1], +SYP[r1], +RBFOX3[r1], +TUBB3[r1], +STMN2[r1], -PTPRC[r1], -PECAM1[r1], -AQP4[r1]
- **Protein** (`CITE-seq/mIHC`): +NEUN[r2], +SNAP-25[r2], +SYNAPTOPHYSIN[r2], -CD45[r2]
- **Chromatin** (`scATAC`): motif:NEUROD1[r1], motif:MEF2C[r1]

## Distinguishing

- vs [[astrocyte]] / [[schwann_cell]]: `+SNAP25/+SYT1/+SYP/+RBFOX3(NeuN)` and negative for glial `AQP4/GFAP` or `SOX10/MPZ`[r1,r2].
- Assay note: strongly enriched in [[snrna_seq]] and under-recovered in standard [[scrna_10x_3p]][r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000540`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: neuron`.
