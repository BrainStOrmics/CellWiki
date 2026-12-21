---
id: negative_binomial_sampling_power_model_iec
type: feature
feature_kind: program
title: Negative-Binomial Sampling Model for IEC Atlas Detection Power
aliases: [Sampling power model, 0.75% prevalence detection floor, IEC detection limit model]
modalities: [rna]
key_cells: [intestinal_microfold_cell, intestinal_enteroendocrine_cell, intestinal_tuft2_tslp_cd45_hybrid]
---

# Negative-Binomial Sampling Model for IEC Atlas Detection Power

> A negative-binomial sampling model fitted to intestinal epithelial atlas cell counts predicts that any cell type with prevalence above ~0.75% is detectable with 99% confidence at the atlas's sampling depth; types below that floor (microfold cells at 0.38% of FAE, several rare EEC subsets) require targeted enrichment or will be missed.

## Composition / Mapping

- **Model**: cell counts per type modelled as negative binomial over sampling depth; the 99%-confidence detection threshold falls at ~0.75% prevalence [r1].
- **Application 1 — microfold cells**: at 0.38% of FAE, M cells sit below the floor, explaining their absence from the primary survey (1/7,216 M-signature-positive cells) and the need for FAE microdissection plus RANKL organoid induction (see [[fae_follicle_associated_epithelium_isolation]]) [r1].
- **Application 2 — EEC subsets**: rare enteroendocrine clusters near the floor required EEC-specific re-clustering of 533 cells to resolve 12 clusters (see [[intestinal_eec_hormone_agnostic_taxonomy]]) [r1].
- **Application 3 — immune-like tuft state**: the CD45+ Tuft-2 fraction needed EpCAM+/CD45+ FACS enrichment to reach robust subset counts (see [[tuft2_cd45_positive_nonhematopoietic_state]]) [r1].
- **Inference limits**: the model frames the fragility of the n = 2-mouse regional and infection comparisons and of the 18-cell in vivo FAE M cluster [r1].

## Cross-modal Behavior

- **RNA (`10x 3' droplet`)**: the model is calibrated on droplet cell-count distributions, so thresholds apply to droplet atlases at comparable depth [r1].
- **Enrichment arms**: microdissection/FAE, sorted large-cell and sorted immune-epithelial libraries change the effective prevalence and thus the applicable threshold — the model should not be transferred across assays [r1].
- **Full-length (`SMART-Seq2`)**: lower cell numbers but deeper per-cell coverage, so absence arguments must state which modality they rely on [r1].

## Specificity & Pitfalls

- **Absence is not evidence of non-existence**: clustering cannot recover a type below the floor for sampling reasons alone — the correct statement is "not detected at this depth", not "absent" [r1].
- **Do not treat the 0.75% number as universal**: it is depth-dependent and was computed for this atlas design [r1].
- **Frequency claims vs detection**: a type detected in very few cells cannot support frequency comparisons across arms [r1].
- **Enrichment changes denominators**: enriched libraries (FAE, large-cell sort) cannot be pooled with unbiased surveys when estimating prevalence [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Practical decision rule: before claiming a rare intestinal epithelial type is absent from an atlas, estimate its prevalence and compare with the 0.75% floor for that design [r1].
- Related pages: [[haber2017_mouse_small_intestinal_epithelium_atlas]] (arm sizes and depth), [[intestinal_microfold_cell]] (the canonical below-floor type), [[intestinal_large_cell_enriched_epithelial_sort]] (enrichment countermeasure) [r1].