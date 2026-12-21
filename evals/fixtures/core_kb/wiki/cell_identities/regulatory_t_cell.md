---
id: regulatory_t_cell
type: cell_identity
granularity: cell_type
title: Regulatory T Cell
aliases: [Treg, CD4+ Treg, FOXP3+IL2RA+ regulatory T cell]
cl_id: CL:0000815
parent: null
confused_with: [naive_cd4_t_cell]
core_signature:
  rna: { pos: [FOXP3, IL2RA] }
  protein: { pos: [FOXP3, CD25] }
---

# Regulatory T Cell

> Immunosuppressive CD4+ T lymphocyte subset defined by `FOXP3` and `IL2RA` (`CD25`), expanded 4.6-fold in primary colorectal tumors compared with matched peripheral blood[r1].

## Contexts

### Homo sapiens · Colorectal tumor (Colorectal cancer)
- **RNA** (`[[scrna_10x_5p]]`): +FOXP3[r1], +IL2RA[r1] (4.6-fold enrichment vs matched peripheral blood; FDR < 1e-6; suppresses autologous CD8+ effector proliferation via IL-10 and TGF-beta)[r1]
- **Protein** (`Flow cytometry`): +FOXP3[r1], +CD25[r1]

### Homo sapiens · Peripheral blood (normal)
- **RNA** (`[[scrna_10x_5p]]`): +FOXP3[r1], +IL2RA[r1] (baseline circulating Treg pool)[r1]

## Distinguishing

- **vs [[naive_cd4_t_cell]]**: `regulatory_t_cell` strongly expresses `FOXP3` and high `IL2RA` (`CD25`), whereas `[[naive_cd4_t_cell]]` lacks `FOXP3` and shows only low basal `IL2RA`[r1].
- **vs [[cd8_exhausted_t_cell]]**: Distinct immunosuppressive CD4 lineage lacking the `[[t_cell_exhaustion_program]]` CD8 cytotoxic/exhaustion profile[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Found in `[[colorectal_tumor]]` and `[[peripheral_blood]]` contexts[r1].
