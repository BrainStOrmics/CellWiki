---
standard_name: cd8_exhausted_t_cell
display_name: CD8 Exhausted T Cell
aliases: ["Tex", "PDCD1+HAVCR2+ CD8 T cell"]
cl_id: CL:0011025
parent_type: null
references:
  - paper_id: paper_treg_crc_2024
evidence_tier: 2
source_count: 1
positive_markers: [PDCD1, HAVCR2]
negative_markers: []
tissues: [colorectal_tumor]
species: [Homo sapiens]
conflicts: []
---

# CD8 Exhausted T Cell

> Chronically stimulated cytotoxic T cell state characterized by co-expression of inhibitory receptors PDCD1 and HAVCR2 within colorectal tumors.

## Markers

| Marker | Type | Evidence | Source |
| --- | --- | --- | --- |
| [[PDCD1]] | positive | Tier 2 | [paper_treg_crc_2024](#references) |
| [[HAVCR2]] | positive | Tier 2 | [paper_treg_crc_2024](#references) |

## Functional Characteristics

- **Exhibits reduced IFN-gamma secretion and impaired cytotoxic effector activity** (T cell exhaustion)
  - Evidence: Tier 2
  - Source: [paper_treg_crc_2024](#references)

## Contexts

### Homo sapiens

**Tissues:** [[colorectal_tumor]]

**Diseases:** [[colorectal_cancer]]

**Evidence:** Tier 2

**Source:** [paper_treg_crc_2024](#references)

## Related Cell Types

- [[regulatory_t_cell]]

## References

- Single-cell immune atlas of human colorectal cancer (2024) [10.1038/s41590-024-0001](https://doi.org/10.1038/s41590-024-0001)
