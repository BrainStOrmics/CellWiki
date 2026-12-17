---
id: melanoma_nfatc1_driver_activation_independent_exhaustion
type: feature
feature_kind: program
title: NFATC1-Associated Activation-Independent Exhaustion Program (Mel75 PCA module; 28-gene core exhaustion signature)
aliases: [activation-independent exhaustion program, Mel75 exhaustion module, NFATC1 exhaustion program, 28-gene core exhaustion signature]
modalities: [rna, protein]
key_cells: [cd8_t_cell]
---

# NFATC1-Associated Activation-Independent Exhaustion Program

> A CD8+ T-cell exhaustion module that is **separable from cytotoxicity**: isolated by PCA of **Mel75** tumor-infiltrating CD8+ T cells (314 cells), where a single module contains **all five co-inhibitory receptors** (`PDCD1`, `TIGIT`, `HAVCR2`, `LAG3`, `CTLA4`) **without** the cytotoxicity genes. It is the reference example of exhaustion that does **not** merely track activation, and **NFATC1** preferentially marks it.

## Composition / Mapping

- **PCA-derived module, not a marker list**: the program is a principal component of Mel75 CD8+ T cells, i.e. a coordinated module; single-gene gating is not equivalent[r1]
- **All five co-inhibitory receptors in one module**: `PDCD1` (PD-1), `TIGIT`, `HAVCR2` (TIM-3), `LAG3`, `CTLA4` — co-expressed in individual cells (PD-1/TIM-3 confirmed by immunofluorescence)[r1]
- **Cytotoxicity excluded from the module**: cytotoxicity genes load on a separate axis — this decoupling is the defining property that distinguishes it from the activation-dependent program ([[activation_dependent_vs_independent_exhaustion_programs]])[r1]
- **Core exhaustion signature = 28 genes**, including `TIGIT`, `TNFRSF9` (4-1BB), `CD27` [r1]
- **Tumor-variable exhaustion genes**: 272/300 exhaustion genes were significant in ≥1 tumor (P<0.001 by permutation), i.e. the *set* is recurrent but the individual weights vary by tumor[r1]
- **`CTLA4` is the conspicuous variable**: strong in Mel75, weak in 3 tumors, and **decoupled** in **Mel58** — a patient who responded to, then resisted, ipilimumab[r1]
- **NFATC1**: preferentially marks the activation-independent module in Mel75 and is the candidate **driver** of inter-patient exhaustion variability[r1]
- **Operational exhaustion readout**: ratio of an **exhaustion score to a cytotoxicity score**, assessed relative to a **LOWESS fit** — computed in Mel75 plus 4 CD8-rich tumors (68–214 cells each)[r1]

## Cross-modal Behavior

- **RNA (`10x droplet scRNA-seq`)**: the program is defined transcriptionally; a per-cell score (module score / exhaustion-to-cytotoxicity ratio) is the intended readout, not any single receptor[r1]
- **Protein (`immunofluorescence`)**: co-expression of PD-1 and TIM-3 was confirmed in individual cells in situ, validating that multiplexed receptor positivity is real (and hence that receptor positivity *alone* cannot mean exhaustion)[r1]
- **RNA vs protein on the same marker**: `PDCD1`/`HAVCR2` transcripts are dropout-prone in droplet data while the protein is detectable — absence of transcript is not absence of the checkpoint[r1]

## Specificity & Pitfalls

- **Do not equate checkpoint positivity with exhaustion.** In 2,068 T cells from 15 melanomas the five co-inhibitory receptors co-varied with cytotoxicity/activation (the activation-dependent program), so `PDCD1+ TIGIT+ …` alone is **not** this feature[r1].
- **This program is a single-tumor isolation.** The activation-independent module was deconvolved in **Mel75**; whether every tumor has an equivalent module is exactly what the tumor-variable genes leave open (272/300 significant in ≥1 tumor)[r1].
- **No causality claim for NFATC1.** NFATC1 is *associated* with and proposed as a driver of the activation-independent module; no perturbation was performed[r1].
- **`CTLA4` is not a portable member.** It is decoupled in Mel58 (ipilimumab response → resistance), so it must not be used as a required gene for this program[r1].
- **Exhaustion is a ratio, not a threshold.** The score depends on the LOWESS fit of exhaustion-vs-cytotoxicity, so absolute exhaustion scores are not comparable across tumors without the same reference[r1].
- **Not the same object as "exhausted CD8+ T cell" in other cohorts**: this page is the Mel75-derived transcriptional module; states defined by `LAYN`/`ENTPD1`/`CXCL13` gating elsewhere are different operational definitions[L1: cross-cohort mapping unestablished].

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- The dichotomous framing lives on [[activation_dependent_vs_independent_exhaustion_programs]]; the clonal-expansion counterpart of this state is on [[melanoma_tcr_clonal_expansion_exhausted_enrichment]].
- Both the module and the exhaustion/cytotoxicity ratio were computed on [[cd8_t_cell]] populations within the CD45+ FACS fraction of the cohort's 10x droplet libraries ([[scrna_10x_3p]]).