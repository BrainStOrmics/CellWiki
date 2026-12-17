---
id: functional_enrichment_gene_level_discordance_across_compartments
type: feature
feature_kind: program
title: Same Functional Enrichment Carried by Different Genes Across Compartments — Interferon/MHC-II Coupled in Malignant MPs but Split Across T-Cell MPTs
aliases: [gene-level discordance, cross-compartment discordance, process-level vs gene-level equivalence, interferon MHC-II split]
modalities: [rna]
key_cells: []
---

# Same Functional Enrichment, Different Genes, Across Compartments

> A **framing caveat with empirical support**: identical functional enrichment is frequently carried by **different genes** in malignant cells versus T cells. The worked example — **interferon and MHC-II are coupled within malignant MPs but split across T-cell MPTs**[r1]. Process-level equivalence ≠ gene-level equivalence.

## Composition / Mapping

- **Malignant side**: interferon and MHC-II enrichments are **coupled** — they travel together inside the malignant MP taxonomy[r1] ([[meta_program_relative_state_framework_3ca]]).
- **T-cell side**: the same two enrichments are **split** — **MPT8 = interferon** and **MPT9 = MHC-II** are *separate* meta-programs[r1] ([[t_cell_meta_program_16_mpt_taxonomy]]).
- **Method origin of the framing**: MPs and MPTs are defined as **top-50-gene sets** from per-tumour NMF, clustered by **Jaccard overlap of genes** ([[within_tumour_nmf_meta_program_jaccard_clustering]]) — so a Jaccard cluster is literally a statement about *shared genes*, which is exactly why the same pathway can cluster together in one arm and apart in the other[r1].
- **Consequence for the coupling analysis**: the 6 significant MP↔MPT coupling pairs are **same-process** pairs (cell cycle, stress, respiration, MYC-targets) rather than gene-matched pairs ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].

## Cross-modal Behavior

- **Functional annotation (GO/pathway) is not the clustering unit.** Enrichment was used to *name* clusters post hoc; the clusters themselves are gene-set-overlap units. Any atlas that reports pathway names must be assumed to hide this gene-level divergence[r1].
- **Both arms are RNA-only and both use the identical pipeline**, so the discordance is a *biological/compositional* difference, not a technical mismatch between pipelines[r1].
- **Direction of the artifact**: transferring a label such as "interferon MP" from the malignant arm onto a T cell would import a gene set that the T-cell arm's own interferon program (MPT8) does not contain — and would conflate MPT8 with MPT9[r1].
- **Not a claim that pathways differ functionally**: both compartments do respond to interferon and do express MHC-II; what differs is *which genes* implement the enrichment, hence how the programs cluster[r1].

## Specificity & Pitfalls

- **Never copy MP labels onto MPTs (or back)** on the basis of matching pathway names — the interferon/MHC-II split is the documented counterexample[r1].
- **Never merge MPT8 and MPT9 into "antigen presentation"**: the T-cell arm deliberately separates interferon from MHC-II into two meta-programs[r1].
- **Never merge malignant interferon and MHC-II MPs into one program either**: their coupling is an observation about malignant programs, not a licence to reinterpret T-cell programs[r1].
- **"Same functional enrichment" is a sufficient-sounding but invalid equivalence criterion** across compartments; use gene-set overlap first, pathway names second[r1].
- **Do not generalise the example to all 11 hallmark families**: the paper's explicit statement is that identical functional enrichment is *frequently* carried by different genes; only interferon/MHC-II is worked out as the example here[r1].
- **Absence of a shared gene set does not license biological non-equivalence either** — it blocks *label transfer*, not the observation of similar processes[r1].
- **Programs are continuous scores**, not clusters, so the discordance affects every downstream score comparison, not only cluster naming[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- One-line rule: **process-level equivalence ≠ gene-level equivalence**; interferon and MHC-II are **coupled in malignant MPs** but **split across T-cell MPTs (MPT8 / MPT9)**[r1].
- This page is a **warning page**: its purpose is to block naive cross-compartment transfer of MP/MPT identity[r1].