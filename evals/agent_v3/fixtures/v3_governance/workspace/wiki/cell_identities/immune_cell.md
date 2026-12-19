---
id: immune_cell
type: cell_identity
granularity: lineage
title: Immune Cell
aliases: [leukocyte]
cl_id: CL:0000738
parent: null
confused_with: []
core_signature:
  rna:
    pos: [PTPRC]
    neg: [EPCAM]
---

# Immune Cell

> Hematopoietic leukocyte lineage defined by pan-immune marker `PTPRC` (CD45)[r1].

## Contexts

### Human · Multi-tissue (normal)
- **RNA** (`scRNA`): +PTPRC[r1], -EPCAM[r1]

## Distinguishing

- vs epithelial cells: `+PTPRC`, `-EPCAM`[r1].

## References

- [r1] Fixture Atlas Consortium. (2025). Human PBMC reference atlas. Fixture Journal, 1(1), 1-10. 10.1000/fixture.atlas.2025 | year: 2025 | if: 10.0 | weight: 30.0
