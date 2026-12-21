---
id: t_cell_exhaustion_program
type: feature
feature_kind: program
title: T Cell Exhaustion Checkpoint Program (PDCD1 / HAVCR2)
modalities: [rna, protein]
aliases: [PD-1/TIM-3 checkpoint program, Tex program]
key_cells: [cd8_exhausted_t_cell]
---

# T Cell Exhaustion Checkpoint Program (PDCD1 / HAVCR2)

> Co-inhibitory immune checkpoint program defined by `PDCD1` (`PD-1`) and `HAVCR2` (`TIM-3`) co-expression marking terminally exhausted `[[cd8_exhausted_t_cell]]` clones inside `[[colorectal_tumor]]`[r1].

## Composition / Mapping

- **RNA**: `+PDCD1` (`PD-1`) and `+HAVCR2` (co-inhibitory checkpoint receptor) co-expressed in clonally expanded `[[cd8_exhausted_t_cell]]`[r1].
- **Protein**: Surface PD-1 and co-inhibitory receptor co-expression validated with reduced IFN-gamma secretion and impaired granzyme cytolytic activity[r1].

## Cross-modal Behavior

- Concordant mRNA (`[[scrna_10x_5p]]`) and functional protein dysfunction upon anti-CD3/CD28 stimulation in intratumoral `[[cd8_exhausted_t_cell]]`[r1].

## Specificity & Pitfalls

- Single-marker `PDCD1` expression can appear on acutely activated T cells; co-expression with `HAVCR2` distinguishes terminal `[[cd8_exhausted_t_cell]]` exhaustion from transient activation[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Primary anchor program for distinguishing exhausted TIL states in `[[colorectal_tumor]]`[r1].
