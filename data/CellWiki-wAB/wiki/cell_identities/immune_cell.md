---
id: immune_cell
type: cell_identity
granularity: lineage
title: Immune Cell (Leukocyte)
aliases: [Leukocyte, White blood cell, WBC, CD45+ immune cell]
cl_id: CL:0000738
parent: null
confused_with: [epithelial_cell, endothelial_cell, fibroblast]
core_signature:
  rna:
    pos: [PTPRC]
    neg: [EPCAM, PECAM1, COL1A1]
  protein:
    pos: [CD45]
    neg: [CD326]
---

# Immune Cell (Leukocyte)

> Top-level hematopoietic immune lineage encompassing lymphoid (`t_cell`, `nk_cell`, `b_cell`, `plasma_cell`) and myeloid (`myeloid_cell`) compartments.

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +PTPRC[r1], -EPCAM[r1], -PECAM1[r1], -COL1A1[r1]
- **Protein** (`CITE-seq/mIHC`): +CD45[r2], -CD326[r2]

## Distinguishing

- vs non-immune stroma/parenchyma: `+PTPRC` (`CD45`) positive and negative for `EPCAM`, `PECAM1`, `COL1A1`[r1,r2].
- Caution: `PTPRC` transcripts can drop out in [[plasma_cell]] and some [[snrna_seq]] nuclei; verify lineage-specific markers before excluding immune identity[r1].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000738`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: immune_cell`.
