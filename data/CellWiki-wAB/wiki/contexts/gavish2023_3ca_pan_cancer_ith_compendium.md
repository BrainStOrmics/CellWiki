---
id: gavish2023_3ca_pan_cancer_ith_compendium
type: context
title: 3CA — Pan-Cancer Single-Cell Transcriptional Intratumour Heterogeneity Compendium
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases: [3CA, 3CA compendium, Cancer Cell heterogeneity Compendium from single-cell Analyses, Gavish 2023 pan-cancer ITH compendium]
conditions: [pan-cancer, malignant, non-malignant, T-cell]
---

# 3CA — Pan-Cancer Single-Cell Transcriptional Intratumour Heterogeneity Compendium

> Pan-cancer curation of **77 studies, 1,456 tumour samples (1,163 after QC), 24 cancer types, 2,591,545 cells**[r1]. A **multi-arm compendium** whose analytical units are *within-tumour* gene programs rather than a single cross-study integrated embedding — therefore its rows are **programs (MP / MPT)**, not cell clusters[r1].

## Spatial Compartments

> 3CA is a **dissociated scRNA-seq compendium**; it carries **no spatial transcriptomics layer** and no histology-registered niches[r1]. The compartments below are *analytical arms*, not anatomical compartments — they substitute for the spatial axis in this page and must not be cited as tissue geography[r1].

- **Malignant arm** — 686,690 high-quality malignant cells classified by **expression-inferred CNA** (`inferCNV`-class; [[inferred_cna_malignant_cell_classification_tirosh]])[r1]. Borderline-CNA cells were **excluded** rather than assigned, so the arm is a *conservative* estimate of malignant burden[r1]. 67% of carcinoma samples retain non-malignant epithelial cells, so epithelial markers alone cannot define this compartment[r1].
- **Non-malignant arm** — 1,199,312 non-malignant cells spanning **7 common + 31 other cell types**, used to provide immune/stromal context[r1].
- **T-cell arm** — 195,881 T cells from **34 studies across 20 cancer types**, processed with the same within-tumour NMF → Jaccard pipeline to yield 16 T-cell meta-programs (MPTs)[r1] ([[t_cell_meta_program_16_mpt_taxonomy]]).
- **Cancer cell line arm** — included as a comparator and gives the section's sharpest negative result: **hypoxia, MYC-targets, respiration, cilia and secreted programs are absent in cell lines**, while protein-regulation programs are line-enriched[r1] ([[eleven_hallmarks_transcriptional_ith_mp_families]]).

## Cell Roster

> **Roster caveat**: this context page's analytical units are *programs*, not cell identities. The wikilinked entries below are the **program-level entities** the compendium actually defines; the underlying cell types (malignant cells, T cells, the 38 non-malignant types) are pooled across 24 cancer types and are **not** separated by this compendium into annotatable cell states[r1]. Do **not** use 3CA to argue for or against the existence of any particular [[cell_identity]] page.

### pan-cancer / malignant
- **Program-level entities (the compendium's real output)**: [[meta_program_relative_state_framework_3ca]], [[eleven_hallmarks_transcriptional_ith_mp_families]], [[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]], [[emt_mesenchymal_mp_family_hybrid_epithelial_mesenchymal]], [[myc_target_mp20_leukemia_high_activity_low_variability]], [[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]], [[pdac_classical_mp30_luad_kras_ima_convergence]] [r1]

### pan-cancer / T-cell
- **Program-level entities**: [[t_cell_meta_program_16_mpt_taxonomy]], [[mpt6_dysfunction_exhaustion_program_pdcd1_tox_cxcl13]] [r1]

### pan-cancer / cross-compartment
- [[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]], [[functional_enrichment_gene_level_discordance_across_compartments]] [r1]

### Methods
- [[within_tumour_nmf_meta_program_jaccard_clustering]], [[inferred_cna_malignant_cell_classification_tirosh]] [r1]

## Annotation Pitfalls

- **No cross-study integration — by design.** The ITH arm was deliberately **not** integrated across studies; NMF (K = 4–9) was run **within each tumour** so batch effects could not fabricate heterogeneity[r1]. The price: there is **no shared embedding, no shared cluster labels, and no shared cell-level UMAP** to align new data against. Cross-tumour comparability is recovered only *post hoc* at the **gene-set** level via Jaccard clustering of NMF programs ([[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].
- **"Relative state", not identity.** An MP is a coordinated gene set upregulated in a **subpopulation of a given tumour** — a deviation from that tumour's own baseline, **not** a cell type and not an absolute expression level[r1]. An MP score of zero means "this tumour's baseline", not "absent"[r1].
- **Variability ≠ activity.** The most *variable* program and the most *active* program are frequently different: proteasomal degradation / translation initiation are most variable in prostate despite low activity; interferon variability peaks in breast; hypoxia in sarcoma/glioma; respiration in glioma/medulloblastoma; and **MYC-targets are highest-activity yet least-variable in cell lines** ([[myc_target_mp20_leukemia_high_activity_low_variability]])[r1].
- **Detection-vs-biology caveat.** Absence of a lineage-related MP may reflect **data volume**, not biology: lineage MPs are absent in ovarian and breast *despite extensive data*, a lenient re-analysis recovered an **Androgen Receptor** program in a small breast-cancer subset, and low-data tumours (osteosarcoma) may simply lack detection power[r1] ([[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]]).
- **Malignant-only-relative CNA gating.** Excluding borderline-CNA cells as presumed doublets/low quality is conservative but **asymmetric**: it preferentially removes tumours with low aneuploidy or low malignant fraction, so cross-cancer MP frequency classes are not adjusted for this differential exclusion[r1].
- **Cell-line caveat propagates.** Any ITH conclusion drawn from cancer cell lines is bounded by the five absent program families above[r1].
- **Do not transfer MP/MPT identity across compartments.** Identical functional enrichment is carried by **different genes** in malignant vs T cells (interferon and MHC-II are coupled in malignant MPs but split across MPTs) — process-level equivalence ≠ gene-level equivalence ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- **Scope limits**: rare/low-abundance programs, few-gene programs, protein-level and metabolite-level variation, and the minority mouse/cell-line datasets are all outside reach[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **Counts to quote verbatim**: 77 studies · 1,456 tumours / 1,163 post-QC · 24 cancer types · 2,591,545 cells · malignant arm 686,690 cells · non-malignant arm 1,199,312 cells (7 common + 31 other types) · T-cell arm 195,881 cells / 34 studies / 20 cancer types[r1].
- **Program counts**: 5,547 robust malignant NMF programs → 41 MPs → 11 families; 1,454 robust T-cell NMF programs → 16 MPTs[r1].
- **Coverage statistics**: 41 MPs explain **66% of robust NMF programs**, **54% of malignant cells** are enriched for ≥1 MP, and **59% of Louvain clusters** are enriched for ≥1 MP[r1].
- This is a **pan-cancer compendium context**, not a tissue context: it deliberately holds no `{species}_{tissue}` anatomical prior and should not be used as a `parent` for any `cell_identity`[r1].