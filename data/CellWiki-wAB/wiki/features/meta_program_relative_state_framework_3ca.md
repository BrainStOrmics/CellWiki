---
id: meta_program_relative_state_framework_3ca
type: feature
feature_kind: program
title: Meta-Program (MP) Framework — Relative Cellular State Defined by Within-Tumour NMF Program Jaccard Clustering
aliases: [MP framework, meta-program, meta-program concept, 41 meta-programs, relative cellular state]
modalities: [rna]
key_cells: []
---

# Meta-Program (MP) Framework

> **Core definition**: a meta-program is a coordinated gene set upregulated in a **subpopulation of a given tumour** — i.e. a *relative cellular state* superimposed on that tumour's own, tumour-specific baseline[r1]. MPs are **not** cell types and **not** absolute expression levels.

## Composition / Mapping

- **Derivation**: per-tumour NMF (K = 4–9) on malignant cells → **5,547 robust NMF programs** (each represented by its **top-50 genes**) → **Jaccard clustering** of gene sets → **41 MPs** → **11 families**[r1] ([[within_tumour_nmf_meta_program_jaccard_clustering]]).
- **Coverage**: the 41 MPs explain **66% of robust NMF programs**, are enriched in **54% of malignant cells**, and in **59% of Louvain clusters**[r1].
- **Three frequency classes**: **7 "general"** MPs (G1/S, G2/M, stress, hypoxia, interferon, EMT-III, MYC-targets), **21 "shared"** (variable in 3–12 cancer types), **13 "context-specific"** (1–2 cancer types)[r1] ([[eleven_hallmarks_transcriptional_ith_mp_families]]).
- **11 families** span cell cycle, stress/hypoxia, EMT/mesenchymal, proteasomal degradation, EpiSen, MYC-targets, respiration, interferon/MHC-II, protein maturation, translation initiation, UPR, cilia, secreted, metal-response/glutathione, unassigned, and lineage programs[r1].
- **Analogue in T cells**: the same pipeline on 195,881 T cells / 34 studies / 20 cancer types gives 1,454 programs → **16 T-cell meta-programs (MPTs)**[r1] ([[t_cell_meta_program_16_mpt_taxonomy]]).
- **Representative members**: cell cycle ([[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]]), EMT/mesenchymal ([[emt_mesenchymal_mp_family_hybrid_epithelial_mesenchymal]]), MYC-targets ([[myc_target_mp20_leukemia_high_activity_low_variability]]), lineage programs ([[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]], [[pdac_classical_mp30_luad_kras_ima_convergence]])[r1].

## Cross-modal Behavior

- **RNA-only construct.** No protein, chromatin or spatial modality entered MP definition; MP scores are NMF activity values on a per-tumour basis[r1].
- **No cross-study integration**: the framework deliberately avoids a shared embedding, so MP scores are comparable in *identity* (which gene set) but not in *magnitude* (which activity level) across tumours[r1].
- **Tumour-level coupling with the immune arm** is measurable because both arms use the identical pipeline: per-study Pearson, averaged, FDR < 0.05 ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].
- **MP frequency in the cell-line arm differs qualitatively**: hypoxia, MYC-targets, respiration, cilia and secreted programs are **absent in cancer cell lines**, while protein-regulation programs are line-enriched — so MP composition is not assay-transferable to cell lines[r1].

## Specificity & Pitfalls

- **Relative state, not absolute level.** A zero MP score = that tumour's baseline, not absence of the program; conversely a high score in a tumour with low absolute expression is still an MP hit[r1].
- **Variability ≠ activity.** Proteasomal degradation and translation initiation are most *variable* in prostate despite low activity; interferon variability peaks in breast; hypoxia in sarcoma/glioma; respiration in glioma/medulloblastoma; MYC-targets are highest-activity but least-variable in cell lines[r1] ([[myc_target_mp20_leukemia_high_activity_low_variability]]).
- **Process-level identity is NOT gene-level identity.** Interferon and MHC-II are **coupled within malignant MPs but split across T-cell MPTs** — the same functional enrichment is carried by different genes in the two compartments, so MP and MPT labels are not interchangeable[r1] ([[functional_enrichment_gene_level_discordance_across_compartments]]).
- **Absence claims need a power check.** Lineage MPs are absent in ovarian and breast despite extended data; a lenient re-analysis recovered an Androgen Receptor program in a small breast subset; low-data tumours (osteosarcoma) may be detection-limited[r1].
- **Do not use an MP as a cell identity.** MPs are continuous per-cell scores, not discrete cluster labels — MPs cover 59% of Louvain clusters, meaning clustering and programs are not the same partition[r1].
- **Deliberate omissions**: rare/low-abundance programs, few-gene programs, protein-level and metabolite-level variation, and the minority mouse/cell-line datasets[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- One-line summary: **5,547 programs → 41 MPs → 11 families; 66% of programs / 54% of malignant cells / 59% of Louvain clusters**[r1].
- The framework's unit is the *program*, which is why 3CA supports statements about recurrent **states** across 24 cancer types without ever integrating cells across studies[r1].
- Companion arms: malignant (686,690 cells) and T-cell (195,881 cells) — see [[gavish2023_3ca_pan_cancer_ith_compendium]] and [[inferred_cna_malignant_cell_classification_tirosh]][r1].