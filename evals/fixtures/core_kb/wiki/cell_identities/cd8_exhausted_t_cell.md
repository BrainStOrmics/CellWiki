---
id: cd8_exhausted_t_cell
type: cell_identity
granularity: cell_state
title: CD8 Exhausted T Cell
aliases: [CD8+ Tex, Exhausted CD8 TIL, PDCD1+HAVCR2+ CD8 T cell]
cl_id: CL:0011025
parent: null
confused_with: [regulatory_t_cell]
core_signature:
  rna: { pos: [PDCD1, HAVCR2] }
  protein: { pos: [PD-1, TIM-3] }
---

# CD8 Exhausted T Cell

> Clonally expanded terminally exhausted CD8+ tumor-infiltrating lymphocyte defined by co-expression of `PDCD1` (`PD-1`) and `HAVCR2` (`TIM-3`) with impaired IFN-gamma secretion and cytolytic activity[r1].

## Contexts

### Homo sapiens · Colorectal tumor (Colorectal cancer)
- **RNA** (`[[scrna_10x_5p]]`): +PDCD1[r1], +HAVCR2[r1], prog:[[t_cell_exhaustion_program]][r1] (markedly reduced IFN-gamma secretion and impaired granzyme-mediated cytolytic activity upon anti-CD3/CD28 stimulation)[r1]
- **Protein** (`Flow cytometry`): +PD-1[r1], +TIM-3[r1]

## Distinguishing

- **vs [[regulatory_t_cell]]**: `cd8_exhausted_t_cell` is a clonally expanded CD8+ effector-derived state expressing `PDCD1` and `HAVCR2`, rather than a `FOXP3`+ suppressor population[r1].
- **vs [[naive_cd4_t_cell]]**: Restricted to `[[colorectal_tumor]]` rather than `[[peripheral_blood]]` circulating naive pools[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Core checkpoint signature is cataloged in `[[t_cell_exhaustion_program]]`[r1].
