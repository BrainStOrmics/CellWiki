---
id: plasma_cell
type: cell_identity
granularity: cell_type
title: Plasma Cell
aliases: [Effector B cell, Antibody-secreting cell, ASC, Plasmablast]
cl_id: CL:0000786
parent: b_cell
confused_with: [b_cell]
core_signature:
  rna:
    pos: [MZB1, SDC1, JCHAIN, XBP1, PRDM1, TNFRSF17]
    neg: [MS4A1, PAX5]
  protein:
    pos: [CD138, CD38]
    neg: [CD20]
  chromatin:
    motifs: [IRF4, XBP1]
---

# Plasma Cell

> Terminally differentiated antibody-secreting B lineage cell characterized by massive immunoglobulin transcription and ER secretory machinery.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +MZB1[r1], +SDC1[r1], +JCHAIN[r1], +XBP1[r1], +PRDM1[r1], +TNFRSF17[r1], -MS4A1[r1], -PAX5[r1]
- **Protein** (`CITE-seq/mIHC`): +CD138[r2], +CD38[r2], -CD20[r2]
- **Chromatin** (`scATAC`): motif:IRF4[r1], motif:XBP1[r1]

## Distinguishing

- vs [[b_cell]]: downregulates `MS4A1(CD20)` and `PAX5`, strongly upregulating `MZB1`, `SDC1(CD138)`, `XBP1`, `PRDM1`, `TNFRSF17(BCMA)`, and Ig heavy/light chains[r1,r2].
- Artifact warning: high Ig transcripts (`IGKC`, `IGHG1`, `JCHAIN`) commonly cause [[ambient_rna_contamination]] in other droplets[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000786`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: plasma_cell`.
