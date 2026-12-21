---
id: myeloid_cell
type: cell_identity
granularity: lineage
title: Myeloid Leukocyte
aliases: [Myeloid cell, Mononuclear phagocyte and granulocyte lineage]
cl_id: CL:0000766
parent: immune_cell
confused_with: [t_cell, b_cell]
core_signature:
  rna:
    pos: [LYZ, TYROBP, FCER1G, SPI1, ITGAM]
    neg: [CD3E, MS4A1, EPCAM]
  protein:
    pos: [CD11B, CD45]
    neg: [CD3, CD20]
  chromatin:
    motifs: [SPI1, CEBPA]
---

# Myeloid Leukocyte

> Innate hematopoietic myeloid lineage encompassing [[macrophage]], [[monocyte]], [[dendritic_cell]], [[mast_cell]], [[neutrophil]], and CNS [[microglia]].

## Contexts

### Human · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +LYZ[r1], +TYROBP[r1], +FCER1G[r1], +SPI1[r1], +ITGAM[r1], -CD3E[r1], -MS4A1[r1], -EPCAM[r1]
- **Protein** (`CITE-seq/mIHC`): +CD11B[r2], +CD45[r2], -CD3[r2], -CD20[r2]
- **Chromatin** (`scATAC`): motif:SPI1[r1], motif:CEBPA[r1]

## Distinguishing

- vs lymphoid cells (`t_cell`, `nk_cell`, `b_cell`): `+LYZ/+TYROBP/+FCER1G/+SPI1` and negative for `CD3E/MS4A1/TRAC`[r1,r2].

## References

- [r1] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000766`[r3]. Tissue- and disease-specific subtypes (`cell_state`) should inherit this lineage via `parent: myeloid_cell`.
