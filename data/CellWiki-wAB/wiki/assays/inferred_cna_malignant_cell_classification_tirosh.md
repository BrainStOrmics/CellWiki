---
id: inferred_cna_malignant_cell_classification_tirosh
type: assay
title: Malignant-Cell Classification by Expression-Inferred Copy-Number Alterations
modality: rna
aliases: [inferCNV classification, CNA-based malignant calling, Tirosh 2016a CNA inference, expression-inferred CNV]
---

# Malignant-Cell Classification by Expression-Inferred Copy-Number Alterations

> Reference single-cell CNV inference (Tirosh 2016a) — calling malignant cells from transcriptome, applied uniformly across the **77 studies** of the 3CA compendium to yield **686,690 high-quality malignant cells**[r1].

## Detection Biases

- **Epithelial identity does not imply malignancy.** **67% of carcinoma samples contain non-malignant (normal) epithelial cells**[r1]. Any pipeline that defines malignant cells by epithelial markers (`EPCAM`, keratins) will mis-assign roughly two-thirds of carcinoma samples' epithelial compartment[r1]. CNA inference is what breaks the tie.
- **Requires a diploid reference.** Expression-inferred CNV works by contrast against presumed-normal cells in the same tumour; tumours with few non-malignant cells have a weaker reference and noisier calls[r1].
- **Low-aneuploidy / quiet genomes are the failure mode.** Tumours without large copy-number events (and non-carcinoma lineages that are commonly near-diploid) give uninformative profiles; such cells land in the **borderline** band[r1].
- **Tumour-purity sensitivity**: performance degrades as malignant fraction drops, so CNA-based calling is least reliable exactly where normal-epithelial contamination is highest[r1].
- **Normal-cell arm excluded by construction**: the 1,199,312 non-malignant cells are defined as the complement of the malignant call[r1] — classification errors propagate into both arms symmetrically.

## QC & Artifact Signals

- **Borderline-CNA cells are excluded, not assigned.** Cells whose CNA profile is ambiguous were removed as **probable doublets / low-quality cells** rather than being given a malignant or normal label[r1]. This is the single most important QC decision of the classification and it is *directional*: it trades recall for purity.
- **Asymmetric loss**: excluding borderline cells preferentially removes tumours/cells with weak aneuploidy signal, so pan-cancer *frequency* statistics (including MP frequency classes derived from these cells) are not corrected for this differential exclusion[r1].
- **Doublet mechanism**: a malignant–normal doublet produces an *apparent* partial CNV profile — hence the borderline band is treated as artefact, not as a genuine intermediate[r1].
- **Consistent implementation across 77 studies** is the compendium's methodological strength: the same rule is applied to every study, so a cross-study comparison of malignant-cell numbers reflects biology plus one shared rule, not 77 different rules[r1].

## Cross-modal Alignment

- The classification is **RNA-only**; there is no matched DNA-based ground truth in the compendium, and no spatial or protein modality was used to verify malignancy[r1].
- Cannot be transferred across platforms without re-inference: SNP-based CNV, DNA sequencing, or pathology labels are **not** interchangeable with expression-inferred CNA, and mixing them silently changes the malignant fraction[r1].
- Downstream consequences are documented in [[within_tumour_nmf_meta_program_jaccard_clustering]] (all MPs are defined on this cell set) and [[gavish2023_3ca_pan_cancer_ith_compendium]] (arm sizes 686,690 malignant vs 1,199,312 non-malignant)[r1].
- **Not a cell-identity call**: this assay separates malignant from non-malignant *lineage-agnostic* cells only; it does **not** assign tumour type, subtype, or differentiation state — those require the MP/MPT layer[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Headline numbers: **686,690** malignant cells called across 77 studies; **67%** of carcinoma samples contain non-malignant epithelial cells[r1].
- The method traces to Tirosh 2016a (reference single-cell CNV inference), re-implemented here as a uniform rule[r1].
- Practical rule: treat CNA-called malignant cells as a **conservative, purity-biased** set; report the proportion of excluded borderline cells alongside any malignant-fraction statistic[r1].