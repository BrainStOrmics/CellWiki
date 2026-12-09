---
standard_name: naive_cd4_t_cell
display_name: Naive CD4 T Cell
aliases: ["Naive helper T cell"]
cl_id: CL:0000895
parent_type: null
references:
  - paper_id: paper_treg_crc_2024
evidence_tier: 2
source_count: 1
positive_markers: [IL2RA]
negative_markers: [FOXP3]
tissues: [peripheral_blood]
species: [Homo sapiens]
conflicts: []
---

# Naive CD4 T Cell

> Antigen-inexperienced circulating CD4+ T lymphocyte poised for peripheral activation and helper or regulatory differentiation.

## Markers

| Marker | Type | Evidence | Source |
| --- | --- | --- | --- |
| [[IL2RA]] | positive | Tier 2 | [paper_treg_crc_2024](#references) |
| [[FOXP3]] | negative | Tier 2 | [paper_treg_crc_2024](#references) |

## Functional Characteristics

- **Circulates through secondary lymphoid organs awaiting MHC-II antigen priming** (Immune surveillance)
  - Evidence: Tier 2
  - Source: [paper_treg_crc_2024](#references)

## Contexts

### Homo sapiens

**Tissues:** [[peripheral_blood]]

**Diseases:** [[colorectal_cancer]]

**Evidence:** Tier 2

**Source:** [paper_treg_crc_2024](#references)

## Related Cell Types

- [[regulatory_t_cell]]

## References

- Single-cell immune atlas of human colorectal cancer (2024) [10.1038/s41590-024-0001](https://doi.org/10.1038/s41590-024-0001)
