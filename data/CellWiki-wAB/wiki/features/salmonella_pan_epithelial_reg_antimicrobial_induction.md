---
id: salmonella_pan_epithelial_reg_antimicrobial_induction
type: feature
feature_kind: program
title: Pan-Epithelial Reg-Family Lectin / AMP Induction under Salmonella
aliases: [Reg3b/Reg3g pan-epithelial induction, Salmonella IEC antimicrobial program, pan-IEC Reg induction]
modalities: [rna]
key_cells: [intestinal_enterocyte, intestinal_paneth_cell, intestinal_stem_cell_lgr5, intestinal_goblet_cell]
---

# Pan-Epithelial Reg-Family Lectin / AMP Induction under Salmonella

> Within 48 h of *Salmonella enterica* SL1344 infection, the C-type lectin antimicrobials `Reg3b`/`Reg3g` are induced across **all** intestinal epithelial cell types rather than in Paneth cells alone, accompanied by a Paneth-side `Mptx2`/AMP response, a distal enterocyte acute-phase program and a large compositional shift toward mature absorptive cells.

## Composition / Mapping

- **Pan-epithelial core**: `Reg3b` and `Reg3g` induced in every IEC type (enterocyte, goblet, Paneth, tuft, EEC) — a tissue-wide rather than niche-restricted antimicrobial response [r1].
- **Enterocyte-intrinsic module**: 40 induced genes, **65% *Salmonella*-specific** (i.e. not shared with helminth infection), including `Nlrp6` [r1].
- **Regional arm**: distal enterocytes induce the acute-phase genes `Saa1`/`Saa2` [r1].
- **Paneth amplification**: antimicrobial peptides plus the mucosal pentraxin `Mptx2` up-regulated in [[intestinal_paneth_cell]] [r1].
- **Compositional shift (1,770 cells, 48 h, n = 2)**: mature [[intestinal_enterocyte]] 13.1% → 21.7%; transit-amplifying compartment 52.9% → 18.3%; [[intestinal_stem_cell_lgr5]] 20.7% → 6.4% (FDR < 10^-10); [[intestinal_paneth_cell]] 1.1% → 2.3% (FDR < 0.01) [r1].
- **Stem-cell stress**: stress modules induced in the residual stem cells accompanying the attrition [r1].
- **Cross-check**: the Paneth expansion was confirmed in a 2,029-cell large-cell-enriched sorted set (n = 4 mice; see [[intestinal_large_cell_enriched_epithelial_sort]]) [r1].

## Cross-modal Behavior

- **RNA (`10x 3' droplet`)**: primary read-out; induction calls at per-cell-type FDR thresholds [r1].
- **Full-length / sorted validation**: Paneth frequency change reproduced in sorted material, guarding against dissociation-driven frequency artifacts [r1].
- **No protein layer**: the induction is transcript-level only in this study; `Reg3g` protein or faecal lectin levels were not quantified [r1].
- **Pathogen contrast**: only a minority of the induced genes overlap the helminth response — see [[pathogen_specific_vs_shared_iec_inflammatory_module]] [r1].

## Specificity & Pitfalls

- **Do not localize Reg induction to Paneth cells**: the defining observation is that `Reg3b`/`Reg3g` rise in *all* IEC types, so Paneth-restricted sampling (standard sorts recover only 3.6% Paneth) would miss the enterocyte/goblet contribution [r1].
- **Composition vs program are separate claims**: mature-enterocyte expansion is a frequency change and should not be read as per-cell transcriptional induction (and vice versa) [r1].
- **Transit-amplifying collapse**: the TA drop (52.9% → 18.3%) inflates relative percentages of every other type, so Paneth expansion must be read alongside the sorted-set confirmation [r1].
- **Small-n infection arm** (n = 2 mice, single 48 h timepoint): direction is robust, absolute effect sizes are not [r1].
- **Pathogen-specificity depends on the comparator**: `Nlrp6` and 65% of the enterocyte module are *Salmonella*-specific only relative to *H. polygyrus*, not relative to other bacteria [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Related pages: [[intestinal_paneth_cell]] (Mptx2 / AMP arm), [[intestinal_enterocyte]] (intrinsic module, distal `Saa1`/`Saa2`), [[haber2017_mouse_small_intestinal_epithelium_atlas]] (context and arm sizes) [r1].
- The finding reframes Reg3-type lectins as a general epithelial antimicrobial output rather than a Paneth-cell-only function [r1].