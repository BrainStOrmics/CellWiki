---
id: within_tumour_nmf_meta_program_jaccard_clustering
type: assay
title: Within-Tumour NMF (K=4-9) + Top-50-Gene Jaccard Clustering into Meta-Programs
modality: rna
aliases: [within-tumour NMF, MP calling, Jaccard clustering of NMF programs, meta-program pipeline, 3CA pipeline]
---

# Within-Tumour NMF + Top-50-Gene Jaccard Clustering into Meta-Programs

> Two-stage program-discovery pipeline: **NMF run inside each tumour** (K = 4–9) on malignant cells → 5,547 robust programs → **Jaccard clustering of top-50 gene sets** → 41 meta-programs (MPs) in 11 families[r1]. The identical pipeline applied to T cells yields 1,454 programs → 16 MPTs[r1].

## Detection Biases

- **No cross-study integration — by design.** NMF is fit **per tumour** rather than on a study-wide or pan-cancer integrated matrix, explicitly to avoid batch-effect-confounded "heterogeneity"[r1]. Consequence: no shared embedding and no cluster-level correspondence across studies; comparability is recovered **only** at the gene-set level, *post hoc*, by Jaccard clustering[r1].
- **Relative, not absolute, quantity.** An MP is a set of genes upregulated in a subpopulation **relative to that tumour's own baseline**[r1]. Scores are therefore not comparable as expression levels across tumours, and a score of zero means baseline, not absence[r1].
- **K is bounded (4–9) per tumour.** Programs finer than the K ceiling — rare/low-abundance states — are structurally unreachable; the authors list rare and low-abundance programs among the compendium's explicit limits[r1].
- **Top-50 genes only.** Programs are compared through their **top-50 genes**, so two programs with near-identical top-50 sets but divergent tails (genes 51–200) merge, and few-gene programs are unstable[r1] (few-gene programs named as a limitation).
- **Shared protocol for both arms.** Malignant and T-cell arms are processed identically, which makes MP↔MPT comparisons procedurally fair — but see [[functional_enrichment_gene_level_discordance_across_compartments]] for why procedural fairness does not license gene-level transfer[r1].
- **MPs are not a complete cover.** 41 MPs cover 66% of robust NMF programs, 54% of malignant cells and 59% of Louvain clusters; the remaining 34% of programs fall into the "unassigned" family[r1].

## QC & Artifact Signals

- **Robustness filtering**: only *robust* programs are retained (5,547 of the programs generated across tumours); non-robust programs are excluded before clustering[r1].
- **Borderline-CNA cells removed first**: malignant cells enter only after CNA-based classification, with borderline-CNA cells excluded as probable doublets/low-quality ([[inferred_cna_malignant_cell_classification_tirosh]]) — an asymmetric exclusion that affects low-aneuploidy tumours[r1].
- **Cell-line artifacts propagate upstream**: because the cell-line arm lacks hypoxia, MYC-targets, respiration, cilia and secreted programs, any pipeline-parameter tuning validated on cell lines will be blind to those five families[r1].
- **Do not treat "MP absent in cancer X" as biology without a power check**: lineage MPs are absent in ovarian/breast despite extended data, and a lenient re-run recovered an Androgen Receptor program in a small breast subset; low-data tumours such as osteosarcoma may be detection-limited[r1].

## Cross-modal Alignment

- **Program-level, not cell-level, alignment**: to compare a *new* dataset against 3CA you must re-run the same within-tumour NMF → top-50 Jaccard → nearest-MP assignment; there is no reference embedding to project into[r1].
- **No protein, chromatin or spatial modality** was used for MP definition; all MPs are RNA-defined[r1].
- **Cross-compartment transfer is forbidden at gene level**: interferon and MHC-II are coupled in malignant MPs but split across T-cell MPTs, so an MPT label must not be copied onto a malignant MP of the same name[r1] ([[functional_enrichment_gene_level_discordance_across_compartments]]).
- Tumour-level MP↔MPT correlation used **per-study Pearson, then averaged, FDR < 0.05** — a statistic that is only meaningful when both arms are scored with this same pipeline ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Pipeline summary: **per-tumour NMF (K = 4–9) → 5,547 robust programs (top-50 genes) → Jaccard clustering → 41 MPs → 11 families**[r1]; T-cell arm: 1,454 programs → 16 MPTs[r1].
- Coverage: **66% of programs · 54% of malignant cells · 59% of Louvain clusters** carry ≥1 MP[r1].
- Because integration is deliberately absent, 3CA's MP catalog is a **gene-set dictionary**, not an annotation transfer tool; never cite it as a reference atlas for cluster labelling[r1].