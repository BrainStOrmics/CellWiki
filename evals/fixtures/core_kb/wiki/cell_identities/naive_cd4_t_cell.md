---
id: naive_cd4_t_cell
type: cell_identity
granularity: cell_type
title: Naive CD4 T Cell
aliases: [Circulating naive CD4 T cell]
cl_id: CL:0000895
parent: null
confused_with: [regulatory_t_cell]
core_signature:
  rna: { pos: [IL2RA], neg: [FOXP3] }
---

# Naive CD4 T Cell

> Circulating antigen-inexperienced CD4+ T cell in peripheral blood characterized by low basal `IL2RA` transcript detection and absence of `FOXP3` by both scRNA-seq and intracellular flow cytometry[r1].

## Contexts

### Homo sapiens · Peripheral blood (normal)
- **RNA** (`[[scrna_10x_5p]]`): lo:IL2RA[r1], -FOXP3[r1] (dominant circulating naive CD4 compartment in paired PBMCs from colorectal cancer patients)[r1]

## Distinguishing

- **vs [[regulatory_t_cell]]**: Strictly `FOXP3`-negative with low basal `IL2RA`, whereas `[[regulatory_t_cell]]` co-expresses high `FOXP3` and `IL2RA`[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Profiled in `[[peripheral_blood]]` context[r1].
