---
id: colorectal_tumor
type: context
title: Human Colorectal Tumor (Colorectal Cancer)
species: Homo sapiens
tissue: Colorectal tumor
aliases: [colorectal_cancer, CRC TME]
conditions: [colorectal_cancer]
---

# Human Colorectal Tumor (Colorectal Cancer)

> Primary colorectal adenocarcinoma tumor microenvironment profiled across 28 treatment-naive patients (148,500 CD45+ immune cells combined with paired blood) using `[[scrna_10x_5p]]`[r1].

## Spatial Compartments

- **Tumor core & immune infiltrate**: Enriched for clonally expanded `[[cd8_exhausted_t_cell]]` and 4.6-fold expanded `[[regulatory_t_cell]]` relative to `[[peripheral_blood]]`[r1].
- **Invasive margin stroma**: Dominated by `[[tumor_associated_macrophage]]` forming an immunosuppressive matrix-remodeling niche[r1].

## Cell Roster

### Colorectal cancer (primary tumor)
- **Lymphoid**: [[regulatory_t_cell]] (4.6x enriched vs blood), [[cd8_exhausted_t_cell]] (clonally expanded, checkpoint-high)[r1]
- **Myeloid**: [[tumor_associated_macrophage]] (invasive margin stroma; absent from healthy blood)[r1]

## Annotation Pitfalls

- Intratumoral activated CD4+ T cells can transiently express `IL2RA`; verify co-expression of `FOXP3` to separate `[[regulatory_t_cell]]` from `[[naive_cd4_t_cell]]` or non-regulatory T cells[r1].
- Check `[[t_cell_exhaustion_program]]` co-expression (`PDCD1` + `HAVCR2`) before calling terminal exhaustion[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Paired blood baseline is documented in `[[peripheral_blood]]`[r1].
