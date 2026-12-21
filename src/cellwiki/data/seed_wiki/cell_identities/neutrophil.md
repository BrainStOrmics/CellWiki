---
id: neutrophil
type: cell_identity
granularity: cell_type
title: Neutrophil
aliases: [Polymorphonuclear leukocyte, PMN, TAN, Granulocyte]
cl_id: CL:0000775
parent: myeloid_cell
confused_with: [monocyte, macrophage]
core_signature:
  rna:
    pos: [CSF3R, FCGR3B, CXCR2, S100A8, S100A9, PROK2]
    neg: [CD3E, HLA-DRA, C1QA]
  protein:
    pos: [CD66B, CD16B]
    neg: [CD3]
  chromatin:
    motifs: [CEBPE, CEBPB]
---

# Neutrophil

> Short-lived innate granulocyte with low total RNA content and high RNase activity, often under-captured in standard droplet scRNA-seq unless gentle workflows and relaxed UMI cutoffs are used.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +CSF3R[r1], +FCGR3B[r1], +CXCR2[r1], +S100A8[r1], +S100A9[r1], +PROK2[r1], +NAMPT[r1], -CD3E[r1], -HLA-DRA[r1], -C1QA[r1]
- **Protein** (`CITE-seq/mIHC`): +CD66B[r2], +CD16B[r2], -CD3[r2]
- **Chromatin** (`scATAC`): motif:CEBPE[r1], motif:CEBPB[r1]

## Distinguishing

- vs [[monocyte]]: `+FCGR3B(CD16B)/+CSF3R/+CXCR2/+CEACAM8(CD66B)` and low/absent `HLA-DRA` MHC-II expression[r1,r2].
- QC note: frequently exhibits lower gene/UMI counts than macrophages; overly aggressive `min_genes` filtering deletes neutrophils[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000775`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: neutrophil`.
