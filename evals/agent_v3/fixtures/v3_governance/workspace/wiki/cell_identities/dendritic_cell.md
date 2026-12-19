---
id: dendritic_cell
type: cell_identity
granularity: lineage
title: Dendritic Cell
aliases: [DC, myeloid dendritic cell]
cl_id: CL:0000451
parent: immune_cell
confused_with: [monocyte]
core_signature:
  rna:
    pos: [ITGAX, HLA-DRA, FCER1A]
    neg: [CD3D, MS4A1]
---

# Dendritic Cell

> Professional antigen-presenting myeloid cell[r1].

## Contexts

### Human · PBMC (normal)
- **RNA** (`scRNA`): +ITGAX[r1], +HLA-DRA[r1], +FCER1A[r1], -CD3D[r1], -MS4A1[r1]

## Distinguishing

- vs [[monocyte]]: `+FCER1A` and higher `HLA-DRA` separate cDCs from classical monocytes[r1].

## References

- [r1] Fixture Atlas Consortium. (2025). Human PBMC reference atlas. Fixture Journal, 1(1), 1-10. 10.1000/fixture.atlas.2025 | year: 2025 | if: 10.0 | weight: 30.0
