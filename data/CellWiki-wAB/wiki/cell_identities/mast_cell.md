---
id: mast_cell
type: cell_identity
granularity: cell_type
title: Mast Cell
aliases: [Tissue mast cell, TPSAB1+ mast cell]
cl_id: CL:0000097
parent: myeloid_cell
confused_with: [macrophage, neutrophil]
core_signature:
  rna:
    pos: [TPSAB1, TPSB2, CPA3, KIT, MS4A2, HDC]
    neg: [CD3E, CD68]
  protein:
    pos: [CD117, TRYPTASE]
    neg: [CD3]
  chromatin:
    motifs: [GATA2, MITF]
---

# Mast Cell

> Granule-rich tissue-resident myeloid effector cell mediating IgE/allergic responses and vascular/neural microenvironment remodeling.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +TPSAB1[r1], +TPSB2[r1], +CPA3[r1], +KIT[r1], +MS4A2[r1], +HDC[r1], -CD3E[r1], -CD68[r1]
- **Protein** (`CITE-seq/mIHC`): +CD117[r2], +TRYPTASE[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:GATA2[r1], motif:MITF[r1]

## Distinguishing

- vs other [[myeloid_cell]] populations: unmistakable `+TPSAB1/+TPSB2/+CPA3/+KIT(CD117)/+MS4A2` signature with low `CD68/C1QA`[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000097`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: mast_cell`.
