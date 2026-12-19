---
id: monocyte
type: cell_identity
granularity: lineage
title: Monocyte
aliases: [Mono]
cl_id: CL:0000576
parent: immune_cell
confused_with: [dendritic_cell]
core_signature:
  rna:
    pos: [CD14, LYZ]
    neg: [CD3D, MS4A1]
---

# Monocyte

> Circulating mononuclear phagocyte lineage[r1].

## Contexts

### Human · PBMC (normal)
- **RNA** (`scRNA`): +CD14[r1], +LYZ[r1], -CD3D[r1], -MS4A1[r1]

## Distinguishing

- vs [[dendritic_cell]]: lacks high `FCER1A`[r1].

## References

- [r1] Fixture Atlas Consortium. (2025). Human PBMC reference atlas. Fixture Journal, 1(1), 1-10. 10.1000/fixture.atlas.2025 | year: 2025 | if: 10.0 | weight: 30.0
