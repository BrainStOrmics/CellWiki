---
id: pathogen_specific_vs_shared_iec_inflammatory_module
type: feature
feature_kind: program
title: Pathogen-Specific vs Shared IEC Inflammatory Response Module
aliases: [Shared vs specific IEC infection program, 112-gene shared inflammatory module, conserved IEC infection response]
modalities: [rna]
key_cells: [intestinal_enterocyte, intestinal_goblet_cell, intestinal_tuft_cell, intestinal_stem_cell_lgr5]
---

# Pathogen-Specific vs Shared IEC Inflammatory Response Module

> Comparing the small-intestinal epithelial response to a bacterium (*Salmonella enterica* SL1344, 48 h) and a helminth (*Heligmosomoides polygyrus*, day 3 and day 10) shows that most of the induced transcriptional response is pathogen-specific (62%), while 19% (112 of 571 induced genes) form a shared inflammatory module.

## Composition / Mapping

- **Pathogen-specific majority**: 62% of induced genes respond to only one of the two pathogens [r1].
- **Shared inflammatory core**: 112/571 genes (19%), including tuft-cell markers and generic inflammatory genes, induced under both *Salmonella* and *H. polygyrus* [r1].
- **Opposing compositional strategies**: *Salmonella* drives absorptive and Paneth expansion with stem attrition (see [[salmonella_pan_epithelial_reg_antimicrobial_induction]]), whereas *H. polygyrus* drives secretory (goblet, tuft) expansion with Tuft-2 skewing (see [[tuft2_cd45_positive_nonhematopoietic_state]]) [r1].
- **Shared stem-cell stress**: stress modules appear in [[intestinal_stem_cell_lgr5]] in both infections, at day 10 for the helminth arm [r1].
- **Tuft/goblet host defence arm (helminth-specific)**: goblet-intrinsic anti-parasitic program `Retnlb`/`Wars`/`Pnlipr2` (FDR < 1e-5; RELMβ protein secretion by IFA) with tuft expansion 1.9% → 6.3% (day 3) → 8.5% (day 10) [r1].
- **Arm sizes**: *Salmonella* 1,770 cells (n = 2); *H. polygyrus* 2,121 cells (day 3) and 2,711 cells (day 10), n = 2 each; control n = 4 [r1].

## Cross-modal Behavior

- **RNA (`10x 3' droplet`)**: only modality used for the shared-vs-specific decomposition; both infections processed in the same framework [r1].
- **Protein (`IFA`)**: used for the helminth-specific goblet read-out (RELMβ secretion), not for the shared module [r1].
- **Time structure**: the helminth arm has two timepoints (day 3, day 10) while the bacterial arm has one (48 h), so "shared" is a cross-pathogen rather than cross-kinetics statement [r1].

## Specificity & Pitfalls

- **"Shared" is a two-pathogen statement**: 112 genes are shared between these two infections only; a third pathogen could reclassify them [r1].
- **Compositional confounding**: because the two infections shift IEC composition in opposite directions, part of the "shared" signal can arise from shared stress programs in residual stem cells rather than a common cell-intrinsic module [r1].
- **Different timepoints**: 48 h (bacterium) vs day 3/10 (helminth) — the helminth response may include later, adaptation-phase programs with no bacterial counterpart [r1].
- **n = 2 mice per arm** in both infections; per-mouse frequency tests are underpowered for subtle modules [r1].
- **Contrast with the pan-epithelial Reg arm**: `Reg3b`/`Reg3g` induction is *Salmonella*-biased here and should not be treated as the generic IEC infection response [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Related pages: [[haber2017_mouse_small_intestinal_epithelium_atlas]] (infection arms), [[salmonella_pan_epithelial_reg_antimicrobial_induction]] (bacterial-specific arm), [[intestinal_goblet_cell]] and [[intestinal_tuft_cell]] (helminth-specific arm) [r1].
- The decomposition is the atlas's main conceptual contribution to infection biology: IEC responses are dominated by pathogen-specific modules layered on a small shared inflammatory core [r1].