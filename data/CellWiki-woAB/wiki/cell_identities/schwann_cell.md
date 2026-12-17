---
id: schwann_cell
type: cell_identity
granularity: cell_type
title: Schwann Cell
aliases: [Peripheral glia, Myelinating Schwann cell, Non-myelinating Schwann cell, Repair Schwann cell]
cl_id: CL:0002573
parent: null
confused_with: [fibroblast, neuron, astrocyte]
core_signature:
  rna:
    pos: [S100B, SOX10, MPZ, PLP1, NGFR, ERBB3]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    pos: [S100, CD271, P0]
    neg: [CD45, CD31]
  chromatin:
    motifs: [SOX10, EGR2]
---

# Schwann Cell

> Neural-crest-derived peripheral nervous system glial cell supporting axons in myelinating (`MPZ/MBP/PRX`), non-myelinating/Remak (`NGFR/NCAM1/L1CAM`), and injury/tumor-associated repair states.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +S100B[r1], +SOX10[r1], +MPZ[r1], +PLP1[r1], +NGFR[r1], +ERBB3[r1], +CDH19[r1], -EPCAM[r1], -PTPRC[r1], -PECAM1[r1]
- **Protein** (`CITE-seq/mIHC`): +S100[r2], +CD271[r2], +P0[r2], -CD45[r2], -CD31[r2]
- **Chromatin** (`scATAC`): motif:SOX10[r1], motif:EGR2[r1]

## Distinguishing

- vs [[fibroblast]] (especially endoneurial fibroblast): `+SOX10/+S100B/+PLP1/+MPZ/+CDH19/+ERBB3` and low fibrillar collagens `COL1A1/DCN`[r1,r2].
- vs [[neuron]]: lacks synaptic/neuronal markers `SNAP25`, `SYP`, `RBFOX3(NeuN)`, `SLC17A7`[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0002573`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: schwann_cell`.
