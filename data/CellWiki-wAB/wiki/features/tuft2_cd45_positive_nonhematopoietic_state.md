---
id: tuft2_cd45_positive_nonhematopoietic_state
type: feature
feature_kind: program
title: Non-Haematopoietic CD45 (Ptprc)+ Tuft-2 Cell State
aliases: [CD45+ tuft cell, Ptprc+ epithelial cell, immune-like tuft-2 state, CD45+ non-immune cell]
modalities: [rna, protein, spatial]
key_cells: [intestinal_tuft_cell, intestinal_tuft2_tslp_cd45_hybrid]
---

# Non-Haematopoietic CD45 (Ptprc)+ Tuft-2 Cell State

> An immune-like intestinal tuft subtype that expresses `Ptprc` (CD45) despite being epithelial — reported as the first CD45+ non-haematopoietic cell — validated across smFISH, immunofluorescence and flow cytometry, and marked by TSLP output.

## Composition / Mapping

- **Gene program**: `Tslp` (FDR < 0.1; smFISH and qPCR validated) with lower `Il25` than the neuronal Tuft-1 subtype, alongside the pan-tuft chemosensory module [r1].
- **CD45 positivity**: `Ptprc` transcript and CD45 protein detected in the Tuft-2 fraction of [[intestinal_tuft_cell]]; the reporter `Gfi1b-eGFP` co-stains with DCLK1 and CD45 [r1].
- **Identity anchor**: cells remain epithelial (`EpCAM+`), so the `Ptprc+` state is a hybrid immune-like program rather than a haematopoietic identity: [[intestinal_tuft2_tslp_cd45_hybrid]] [r1].
- **Context enrichment**: EpCAM+/CD45+ sorted droplet data show skewed tuft subset proportions (hypergeometric p < 0.05 to 0.0005); the subset fraction within tuft cells rises from 17.2% to 43.0% at day 10 helminth infection (FDR < 0.05) [r1].
- **Functional frame**: TSLP plus IL-25 output with autocrine `Il4ra`/`Il13ra1`/`Il17rb` expression positions the state as a type-2 signalling hub from an epithelial cell [r1].

## Cross-modal Behavior

- **RNA (`10x 3' droplet`)**: Tuft-2 signature FDR < 0.01 in both droplet and full-length data; `Tslp` is low-abundance and near the FDR < 0.1 threshold [r1].
- **Spatial (`smFISH`)**: `Ptprc`/`Dclk1` dual smFISH resolves a CD45-transcript-positive tuft cell in situ [r1].
- **Protein (`IFA`)**: DCLK1 + `Gfi1b-eGFP` + CD45 triple staining confirms the hybrid state at protein level [r1].
- **Protein (`FACS`)**: Gfi1b-eGFP+ sorted cells (n = 3 mice, 332 cells) contain the CD45+ tuft population [r1].

## Specificity & Pitfalls

- **`Ptprc` is not an immune-cell proof**: in intestinal epithelium a `Ptprc+` read must be paired with an epithelial anchor (`EpCAM`, `Dclk1`, `Trpm5`) before calling a leukocyte [r1].
- **Contamination risk**: the lenient CD45 gate used to enrich this state pulled in T cells, which were removed post hoc; published proportions are post-filtering [r1].
- **Not comparable to airway tuft-2**: the airway `Alox5ap/Gfi1b/Spib` subtype ([[airway_tuft2_alox5ap_gfi1b_spib]]) shares the Gfi1b reporter logic but is a different organ and program [r1].
- **`Gfi1b` reporter is a proxy**: reporter positivity was used for enrichment, so its specificity for the CD45+ state should not be assumed in other tissues [r1].
- **Small sample**: the FACS arm is 3 mice / 332 sorted cells and the infection skew rests on n = 2 mice per timepoint [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- The state is defined by three orthogonal readouts (smFISH, IFA, FACS) rather than by a single transcript, which is why it survives scrutiny as a genuine epithelial state rather than a doublet artifact [r1].
- Downstream immune consequence (TSLP-driven Th2 signalling) is inferred from the expression program plus the day-10 enrichment, not from a perturbation experiment in this study [r1].
- Related pages: [[intestinal_tuft_cell]] (parent lineage), [[intestinal_tuft2_tslp_cd45_hybrid]] (identity page), [[negative_binomial_sampling_power_model_iec]] (why such rare states need enrichment) [r1].