---
id: melanoma_tcr_clonal_expansion_exhausted_enrichment
type: feature
feature_kind: program
title: TCR Clonal Expansion Enrichment of Exhausted CD8+ T Cells (Mel75; 7 enriched TCR combinations FDR=0.005; P<10^-5)
aliases: [TCR clonal expansion exhaustion enrichment, expanded-clone exhaustion enrichment, Mel75 TCR clone exhaustion axis]
modalities: [rna]
key_cells: [cd8_t_cell]
---

# TCR Clonal Expansion Enrichment of Exhausted CD8+ T Cells

> In **Mel75**, TCR V/J usage reconstructed from scRNA-seq reads places roughly **half** of the CD8+ T cells into **7 enriched TCR combinations** (FDR=0.005), interpreted as **expanded clones**. These expanded clones (>6 cells) are **enriched for exhausted cells** (P<10⁻⁵), while low-exhaustion cells and non-expanded cytotoxic cells stay in small TCR clusters of **1–4 cells**.

## Composition / Mapping

- **Input**: CD8+ T cells of one melanoma (Mel75), with no paired V(D)J library — clonality inferred from scRNA-seq reads (see [[tcr_vj_isoform_usage_from_scrna_reads]])[r1]
- **Enriched combinations**: 7 TCR V/J combinations, **FDR=0.005**, covering ~half of Mel75 CD8+ T cells[r1]
- **Clone-size stratification**: expanded clones defined as **>6 cells**; non-expanded cells remain in 1–4-cell TCR clusters[r1]
- **Enrichment statistic**: expanded clones are enriched for exhausted cells at **P<10⁻⁵**[r1]
- **Exhaustion readout**: the exhaustion score used here is the exhaustion-to-cytotoxicity ratio relative to a LOWESS fit (see [[melanoma_nfatc1_driver_activation_independent_exhaustion]])[r1]
- **Counterpart population**: low-exhaustion CD8+ T cells and non-expanded cytotoxic cells — small TCR clusters, no expansion signal[r1]

## Cross-modal Behavior

- **RNA (`10x droplet scRNA-seq`)**: both the clonality call and the exhaustion score come from the **same** transcriptome library — the two variables are not independent measurements[r1]
- **Protein (`immunofluorescence`)**: checkpoint co-expression (PD-1/TIM-3) was confirmed in situ, supporting the existence of the exhausted subset, but clone identity has no protein-level orthogonal validation here[r1]
- **No paired scTCR-seq**: without a V(D)J library, no CDR3-level clonotype resolution; combinations are V/J-usage-level[r1]

## Specificity & Pitfalls

- **V/J sharing ≠ identical clonotype.** Two cells sharing a V/J combination can carry different CDR3 sequences; the "expanded clone" call is an **inference** from over-representation of a V/J pair, not sequence-level clonotype identity[r1]
- **Expansion is confounded with exhaustion by construction** if both are computed from the same library; the enrichment is an association within one tumor[r1]
- **Single tumor (Mel75)** — no replication across the other 14 tumors with T-cell data; the enrichment P<10⁻⁵ is within-tumor[r1]
- **"Enriched for exhausted cells" ≠ "exhaustion caused by expansion"** (or vice versa): directionality is not resolvable from this design[r1]
- **Absence of an enriched combination is not evidence of a non-expanded clone** — V/J inference from scRNA-seq reads has limited sensitivity[r1]
- **Exhaustion here is a ratio-based score**, not a single marker; a receptor-positive clone is not automatically an exhausted clone (see [[activation_dependent_vs_independent_exhaustion_programs]])[r1]

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- Method card: [[tcr_vj_isoform_usage_from_scrna_reads]].
- The exhaustion program being enriched is [[melanoma_nfatc1_driver_activation_independent_exhaustion]]; the activation-dependent/independent dichotomy is [[activation_dependent_vs_independent_exhaustion_programs]].