---
standard_name: regulatory_t_cell
display_name: Regulatory T Cell
aliases: ["Treg", "CD4+FOXP3+ T cell"]
cl_id: CL:0000815
parent_type: null
references:
  - paper_id: paper_treg_crc_2024
evidence_tier: 2
source_count: 1
positive_markers: [FOXP3, IL2RA]
negative_markers: []
tissues: [colorectal_tumor, peripheral_blood]
species: [Homo sapiens]
conflicts: []
---

# Regulatory T Cell

> Immunosuppressive CD4+ T cell subset defined by FOXP3 and IL2RA expression that dampens anti-tumor effector immunity in colorectal tumors.

## Markers

| Marker | Type | Evidence | Source |
| --- | --- | --- | --- |
| [[FOXP3]] | positive | Tier 2 | [paper_treg_crc_2024](#references) |
| [[IL2RA]] | positive | Tier 2 | [paper_treg_crc_2024](#references) |

## Functional Characteristics

- **Suppresses CD8+ effector T cell proliferation via IL-10 and TGF-beta signaling** (Immunosuppression)
  - Evidence: Tier 2
  - Source: [paper_treg_crc_2024](#references)

## Contexts

### Homo sapiens

**Tissues:** [[colorectal_tumor]], [[peripheral_blood]]

**Diseases:** [[colorectal_cancer]]

**Evidence:** Tier 2

**Source:** [paper_treg_crc_2024](#references)

## Related Cell Types

- [[cd8_exhausted_t_cell]]
- [[naive_cd4_t_cell]]

## References

- Single-cell immune atlas of human colorectal cancer (2024) [10.1038/s41590-024-0001](https://doi.org/10.1038/s41590-024-0001)
