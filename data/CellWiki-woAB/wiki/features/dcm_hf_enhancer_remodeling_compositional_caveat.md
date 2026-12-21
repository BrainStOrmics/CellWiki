---
id: dcm_hf_enhancer_remodeling_compositional_caveat
type: feature
feature_kind: program
title: DCM/Failing-LV Enhancer Remodeling + the Compositional-Shift Caveat
aliases: [DCM enhancer remodeling, failing LV H3K27ac, HF enhancer compositional caveat, bulk-vs-single-cell composition confound]
modalities: [chromatin]
key_cells: [fibroblast, ventricular_cardiomyocyte, macrophage]
---

# DCM/Failing-LV Enhancer Remodeling + the Compositional-Shift Caveat

> Bulk H3K27ac profiling of 18 idiopathic DCM vs 18 healthy left ventricles, intersected with the single-cell chromatin atlas — and the explicit caveat that the resulting "cell-type-specific remodeling" may be a **cell-composition artifact** rather than a true per-cell enhancer change[r1].

## Composition / Mapping

- **Design**: bulk **H3K27ac ChIP-seq** from **18 idiopathic DCM** vs **18 healthy LV** donors; candidate enhancers = peaks **≥1 kbp from a TSS in ≥2 donors**[r1].
- **Remodeling counts**: **4,406 increased-activity** and **3,101 decreased-activity** enhancers in failing LV[r1].
- **Intersection with the single-cell atlas**:
  - **45% of increased-activity enhancers** are accessible primarily in **cardiac fibroblasts** (K2–4up) → enriched for **ECM organization / connective tissue development**; coaccessible with **LUM** and **DCN** promoters[r1].
  - **67% of decreased-activity enhancers** are accessible primarily in **cardiomyocytes** (K1–3down) → enriched for **heart contraction** and **cation transport**; coaccessible with the **IRX4** promoter[r1].
- **Motif shifts**: increased-activity motifs = **AP4** (bHLH, fibroblast), **TEAD3**, **MYF6** (CM, K1up); decreased-activity motifs = **glucocorticoid response element** (nuclear receptor, CM) and **CEBPA** (bZIP, fibroblast K4down)[r1].

## Cross-modal Behavior

- **Bulk chromatin × single-cell accessibility**: the *only* way to attribute a bulk H3K27ac change to a cell type here is to intersect it with cell-type-specific accessibility — hence the pipeline is inherently a composition-sensitive inference[r1].
- **Coaccessibility link sets the gene**: `LUM`/`DCN` (fibroblast ECM) for increased and `IRX4` (ventricular CM) for decreased are the paper's own candidate target genes, derived from Cicero promoter coaccessibility, not from expression in DCM tissue[r1].
- **Direction is interpretable both ways**: an increase in fibroblast-accessible enhancer signal is consistent with *per-cell* enhancer activation **or** with *more fibroblasts / more fibroblast chromatin* in the failing LV — the assay cannot separate the two.

## Specificity & Pitfalls

- **THE BOUNDING CAVEAT (author-stated)**: the cell-type bias in the remodeling sets **may partially reflect altered cell composition in failing hearts rather than pure enhancer remodeling**[r1]. Fibrosis and cardiomyocyte loss in DCM are well documented, and both push the ratio in exactly this direction — so "45% increased = fibroblast" and "67% decreased = CM" are *not* cell-autonomous conclusions.
- **Transferable analytic pitfall**: any **bulk-against-single-cell intersection** design (bulk ChIP/ATAC + scATAC annotation) inherits this confound. To claim cell-type-specific remodeling you need per-cell-type chromatin from the disease tissue (single-nucleus ATAC of DCM hearts), or deconvolution with measured composition.
- **Peak-level, not per-cell**: bulk H3K27ac quantifies total signal across all nuclei; a 2× increase with 2× more fibroblasts is no change per cell.
- **Healthy-LV comparator is not the same donors**: disease and control cohorts are independent, so composition differences are between-cohort, not paired.
- **Motif shifts are uncorrected-hypergeometric-grade evidence** (consistent with the paper's stated caveat for motif P-values elsewhere) — treat AP4/TEAD3/MYF6/GcRE/CEBPA as candidates.
- **No HF heritability enrichment backs this up**: HF GWAS heritability was not enriched in any cardiac cell type (power-limited), so the genetic support for these remodeling axes is absent in this study (see [[cell_type_stratified_ldsc_gwas_enrichment]])[r1].

## References

- [r1] Hocker, J. D., Mok, T., Sridhar, A., Moreno, A., Yu, C., Chung, B., ... & Ren, B. (2021). Cardiac cell type-specific gene regulatory programs and disease risk association. Science Advances, 7(20), eabf1444. | year: 2021 | if: 11.7 | weight: 9.2

## Notes

- Companion context: [[human_heart_sci_atac_snrna_hocker2021]] (see its `### dcm` roster row, which states the same caveat).
- Companion feature: [[chamber_da_ccre_asymmetry_atrial_ventricular]] (healthy-reference chamber contrast), [[cardiac_cell_type_tf_motif_dictionary_231]].
- **Practical rule for this library**: when citing the 45%/67% numbers, always state the caveat inline; the numbers describe *bulk signal attributable to a cell-type's accessible set*, not confirmed per-cell enhancer activation[r1].