---
id: peripheral_blood
type: context
title: Human Peripheral Blood (PBMC)
species: Homo sapiens
tissue: Peripheral blood
aliases: [PBMC, matched peripheral blood]
conditions: [normal, colorectal_cancer]
---

# Human Peripheral Blood (PBMC)

> Matched peripheral blood mononuclear cell compartment paired with primary `[[colorectal_tumor]]` resections in 28 treatment-naive colorectal cancer patients using `[[scrna_10x_5p]]`[r1].

## Spatial Compartments

- **Circulating mononuclear pool**: Suspension PBMC compartment enriched for circulating `[[naive_cd4_t_cell]]` and baseline `[[regulatory_t_cell]]`, while lacking stromal `[[tumor_associated_macrophage]]`[r1].

## Cell Roster

### Matched PBMC baseline
- **Lymphoid**: [[naive_cd4_t_cell]] (dominant circulating naive CD4 compartment), [[regulatory_t_cell]] (baseline circulating pool)[r1]

## Annotation Pitfalls

- Do not misclassify circulating `[[naive_cd4_t_cell]]` with low basal `IL2RA` as `[[regulatory_t_cell]]`; confirm absence of `FOXP3`[r1].

## References

- [r1] Single-cell immune atlas of human colorectal cancer (2024). Nature Immunology (raw/paper_treg_crc_2024). https://doi.org/10.1038/s41590-024-0001 | year: 2024 | if: 27.8 | weight: 25.8

## Notes

- Paired with `[[colorectal_tumor]]` in `paper_treg_crc_2024`[r1].
