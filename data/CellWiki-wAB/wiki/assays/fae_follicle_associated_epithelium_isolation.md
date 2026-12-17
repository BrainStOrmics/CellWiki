---
id: fae_follicle_associated_epithelium_isolation
type: assay
title: Follicle-Associated Epithelium (FAE) Isolation + RANKL Organoid M-Cell Induction
modality: rna
aliases: [FAE isolation, Peyer's patch FAE sort, RANKL organoid M-cell induction]
---

# Follicle-Associated Epithelium (FAE) Isolation + RANKL Organoid M-Cell Induction

> Two-workflow assay for microfold (M) cells: microdissection and scRNA-seq of the follicle-associated epithelium over Peyer's patches in vivo (4,700 cells, n = 5 mice) and RANKL-driven M-cell induction in intestinal organoids (5,434 cells, 384 M cells after 3–6 d).

## Detection Biases

- **In vivo scarcity**: M cells are 0.38% of FAE, resolved as an 18-cell cluster enriched at p < 10^-4 — the population is essentially invisible without FAE-restricted sampling [r1].
- **Primary survey blindness**: whole-epithelium surveys recover at most a single M-signature-positive cell out of 7,216 cells, consistent with the ~0.75% detection-power floor (see [[negative_binomial_sampling_power_model_iec]]) [r1].
- **In vitro induction as amplifier**: RANKL treatment at day 0/3/6 converts organoid epithelium into an M-cell-containing culture (384/5,434 cells), providing enough cells for a signature that in vivo cannot support [r1].
- **Region restriction**: FAE sampling is inherently restricted to the Peyer's patch dome epithelium, so non-FAE epithelium is not represented [r1].

## QC & Artifact Signals

- **n = 18 in vivo cells**: the in vivo M-cell signature cannot be tested at FDR thresholds on its own; the study combines in vitro and in vivo evidence by Fisher's method (markers and TFs at FDR < 0.05 to 0.001) [r1].
- **Organoid vs tissue drift**: culture-induced M cells may differ from tissue M cells; cross-validation is the required guard, not optional [r1].
- **Down-sampling in figures**: FAE visualisation used 50-cell down-sampling, so visual cluster densities are not quantitative [r1].
- **Microdissection accuracy**: mis-dissected villus epithelium dilutes the FAE signal; M-cell marker calls should be checked against villus contamination [r1].
- **Cross-arm comparison**: never compare FAE-derived or RANKL-derived proportions directly with whole-epithelium survey proportions [r1].

## Cross-modal Alignment

- M-cell markers used for both arms: `Tnfaip2` (M-sec) and `Gp2`, with candidate TFs resolved at FDR < 0.001 after Fisher combination [r1].
- The in vitro M signature was validated in vivo and vice versa, so [[intestinal_microfold_cell]] marker panels rest on two independent systems [r1].
- Pairs with [[intestinal_large_cell_enriched_epithelial_sort]] as the two enrichment strategies needed to see rare intestinal epithelial types [r1].

## References

- [r1] Haber, A. L., Biton, M., Rogel, N., Herbst, R. H., Shekhar, K., Smillie, C., ... & Regev, A. (2017). A single-cell survey of the small intestinal epithelium. Nature, 551(7680), 333-339. 10.1038/nature24489 | year: 2017 | if: 50.5 | weight: 46

## Notes

- Workflow summary: 4,700 in vivo FAE cells from n = 5 mice; 5,434 organoid epithelial cells from n = 4 pooled wells with 384 RANKL-induced M cells [r1].
- Illustrates the general rule that rare epithelial states must be recovered by anatomical or in vitro enrichment rather than by deeper sequencing alone [r1].