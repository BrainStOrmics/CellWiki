---
id: myc_target_mp20_leukemia_high_activity_low_variability
type: feature
feature_kind: program
title: MYC-Targets MP20 — Highest Activity in Leukemia, Lowest Variability in Cell Lines; Strongest Positive Partner of Cell Cycle
aliases: [MP20, MYC-targets MP, MYC targets program, MYC target program, MYC-targets]
modalities: [rna]
key_cells: []
---

# MYC-Targets MP20

> **MP20** is the MYC-target meta-program of the 3CA compendium. It is the highlight example of the **variability-vs-activity dissociation**: **highest activity in leukemia**, yet **lowest variability in cancer cell lines**, and the **strongest positive partner of the cell-cycle MPs (P = 1.8 × 10⁻²³)**[r1].

## Composition / Mapping

- **Identity**: MP20 = the **MYC-targets** program; one of the **7 general** MPs variable across essentially all cancer types ([[eleven_hallmarks_transcriptional_ith_mp_families]])[r1].
- **Lineage context**: MP20 is not a lineage MP — it belongs to the general/growth families of the 41-MP taxonomy ([[meta_program_relative_state_framework_3ca]])[r1].
- **Strongest positive partner of cell cycle**: **P = 1.8 × 10⁻²³**, ahead of **respiration MP21** and **proteasomal degradation MP8** ([[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]])[r1].
- **MYC-targets is one of the 4 same-process MP↔MPT coupling pairs** — malignant MP20 pairs with a T-cell MYC-targets program at tumour level ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].

## Cross-modal Behavior

- **Activity**: **highest in leukemia**[r1].
- **Variability**: **lowest in cancer cell lines** — the most striking dissociation between a program's mean activity and its between-tumour variance in the compendium[r1].
- **Parallel dissociation examples** (same pattern, other programs): **proteasomal degradation / translation initiation** are most variable in **prostate** despite low activity; **interferon** variability peaks in **breast**; **hypoxia** in **sarcoma/glioma**; **respiration** in **glioma/medulloblastoma**[r1].
- **MYC-targets is absent in cancer cell lines** as a variable program — one of the five families (with hypoxia, respiration, cilia, secreted) missing from cell lines ([[eleven_hallmarks_transcriptional_ith_mp_families]])[r1].
- **Cell cycle and MYC sit on the same pole**: MP20 is the mitogenic partner of MP1/MP2, while **EpiSen (MP19)** is the antagonistic pole (P = 9.8 × 10⁻³²)[r1].
- **RNA-only**: MP20 is an NMF activity score from top-50 gene sets; there is no MYC protein, MYC-amplification or MYC-activity reporter measurement in the compendium ([[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].

## Specificity & Pitfalls

- **MP20 ≠ `MYC` expression**: the program is a *MYC-target gene set*, not `MYC` transcript abundance; do not use `MYC` expression as a proxy for MP20[r1].
- **High activity ≠ high variability**: leukemia tops activity, cell lines bottom variability — quoting "MYC is the most active program in leukemia" and "MYC-targets are least variable" are two different statements about two different axes[r1].
- **Cell-line-based MYC inference is doubly unsafe here**: the family is both missing as a *variable* program in lines and lowest-variability there; any cell-line ITH conclusion about MYC-targets must carry that caveat[r1].
- **The P-value is a tumour-level correlation with maximum cell-cycle score**, not per-cell co-expression and not a perturbation experiment[r1].
- **Do not translate MP20 into a MYC-inhibition biomarker**: no drug response or survival data are in the compendium[r1].
- **Do not conflate MP20 with the T-cell MPT5 (glycolysis/MYC) program** — a same-process pairing, but the two arms use different gene sets ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- **Rare/few-gene programs are out of reach**, and MP20 is a continuous score, not a cluster label (MPs cover 59% of Louvain clusters)[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Quote verbatim: **MYC-targets MP20 — highest activity in leukemia; lowest variability in cancer cell lines; strongest positive partner of the cell-cycle MPs, P = 1.8 × 10⁻²³**[r1].
- Variability-vs-activity parallels: **proteasomal degradation / translation initiation → prostate; interferon → breast; hypoxia → sarcoma/glioma; respiration → glioma/medulloblastoma**[r1].