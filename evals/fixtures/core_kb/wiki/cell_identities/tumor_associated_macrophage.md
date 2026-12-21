---
id: tumor_associated_macrophage
type: cell_identity
granularity: cell_state
title: Tumor-Associated Macrophage
aliases: [TAM, TREM2+ macrophage]
cl_id: CL:0000235
parent: null
confused_with: []
core_signature:
  rna: { pos: [TREM2] }
---

# Tumor-Associated Macrophage

> Myeloid population enriched in primary colorectal tumor stroma expressing high `TREM2`, promoting extracellular matrix remodeling and correlating inversely with CD8+ T cell infiltration[r1].

## Contexts

### Homo sapiens · Colorectal tumor (Colorectal cancer)
- **RNA** (`[[scrna_10x_5p]]`): +TREM2[r1] (restricted to colorectal tumor stroma around invasive margin; absent from healthy peripheral blood; correlates inversely with CD8+ T cell infiltration across 28 treatment-naive tumors)[r1]

## Distinguishing

- **vs [[cd8_exhausted_t_cell]]**: Myeloid stromal population marked by `TREM2` forming an immunosuppressive niche around tumor-infiltrating lymphocytes in `[[colorectal_tumor]]`[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Absent in paired `[[peripheral_blood]]` samples[r1].
