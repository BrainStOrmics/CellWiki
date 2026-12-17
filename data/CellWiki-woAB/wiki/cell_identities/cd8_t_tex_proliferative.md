---
id: cd8_t_tex_proliferative
type: cell_identity
granularity: cell_state
title: Proliferative Exhausted CD8+ T Cell (Proliferative Tex)
aliases: [proliferative Tex, proliferating Tex, cycling Tex, Tex proliferative, c13_Tex-MKI67]
cl_id: null
parent: cd8_t_exhausted_layn
confused_with: [cd8_t_exhausted_layn, cd8_t_precursor_exhausted_texp, cd8_t_texp2_gzmk_nr4a2_pos]
core_signature:
  rna:
    pos: [MKI67, PDCD1, CTLA4, HAVCR2]
    lo: [CCR7, TCF7]
---

# Proliferative Exhausted CD8+ T Cell (Proliferative Tex)

> Cyclically active pole of the tumor-reactive CD8+ exhaustion axis: cells on the [[cd8_t_precursor_exhausted_texp]] → [[cd8_t_exhausted_layn]] trajectory that load a **proliferation gene program**, captured in the study's proliferative CD8+ broad group alongside Texp.

## Contexts

### Homo sapiens · Lung (NSCLC / anti-PD-1 + chemotherapy)
- **RNA** (`10x 5' scRNA-seq + paired scTCR-seq`, 47 biopsies / 36 patients): +MKI67[r1], +PDCD1[r1], +CTLA4[r1], +HAVCR2[r1], lo:CCR7[r1], lo:TCF7[r1]
- **Compartment placement**: the CD8+ compartment was split into three broad groups — terminal [[cd8_t_exhausted_layn]] (`PDCD1/CTLA4/HAVCR2`-high, `ENTPD1/ITGAE+`), non-exhausted CD8+, and the **proliferative CD8+ group**, which contains Texp (identified within it by **in silico FACS**) plus *proliferative Tex*[r1]
- **Definition**: one of the four transcriptionally distinct states obtained after TCR-based pre-selection of the Tex axis (terminal Tex ± non-exhausted CD8+ cells sharing a TCR with terminal Tex; 20 tumors with Tex >100 cells), alongside [[cd8_t_texp1_gzmk_nr4a2_neg]], [[cd8_t_texp2_gzmk_nr4a2_pos]] and terminal Tex[r1]
- **Two flavours described**: the state **includes proliferative Texp (progenitor-like) within pretreatment tumors**, i.e. cycling cells at the precursor pole, not only cycling terminal Tex[r1]
- **Trajectory**: `RNA velocity` on diffusion maps places the Tex axis as one-directional (`Texp1 → Texp2 → terminal Tex`) with no evidence of terminal Tex reprogramming backwards; the proliferative state is a cycling snapshot of that axis rather than a separate lineage[r1]
- **Clonal context**: Tex cells are significantly more clonally expanded than Tex-irrelevant CD8+ cells (STARTRAC metrics), identifying the Tex compartment as the PD-1-responsive one (see [[tcr_clonotype_tracing_shared_clonotypes]])[r1]
- **Treatment dynamics**: responsive tumors show post-treatment Tex enriched for **Texp** with lower exhaustion signatures, while non-responsive tumors show higher exhaustion signatures; changes in terminal Tex proportion are **bidirectional** (rising where baseline terminal Tex was low, falling where it was high) (see [[texp_to_terminal_tex_blocked_transition_checkpoint]])[r1]

### Homo sapiens · Lung (NSCLC / treatment-naïve baseline)
- **RNA**: proliferation-gene-high Tex present in pretreatment tumors, where the Tex pool is otherwise mostly terminal; the precursor/proliferative fraction is the pool that anti-PD-1 is proposed to expand[r1]

### Homo sapiens · Colorectum (CRLM / treatment-naive, multi-region)
- **RNA** (`10x 5' scRNA + scTCR-seq`, 17 patients / 101 matched samples, Pri.CT / Adj.Col / MLN / Liv.Mets / Adj.Liv / blood): the cognate cluster is `c13_Tex-MKI67` — +MKI67[r2], +BIRC5[r2], +STMN1[r2], +CDC20[r2], on the same `PDCD1/CTLA4/HAVCR2` exhaustion background as [[cd8_t_exhausted_layn]][r2]
- **Seed-vs-soil classification**: **M-type (malignancy-associated)** on [[phenoaligner]] — phenotypically aligned to primary colorectal tumor (Pri.CT), like its non-cycling parent `c11_Tex-LAYN`[r2]
- **Tissue distribution**: enriched in **primary colorectal tumors and liver metastases**, i.e. cycling Tex tracks the malignant compartment and is not a liver-niche (N-type) population[r2]
- **Program coupling**: the proliferation program is coupled to the **malignancy-associated Tex program**, so cell-cycle activity here is read as expansion of a seed-shaped exhausted compartment rather than of a soil-shaped one[r2]
- **Parallel proliferative states in the same cohort**: `c55_Mph-MKI67` ([[spp1_macrophage]]-lineage proliferative TAM) and `c34_cDC-MKI67` — proliferation is a shared M-type feature across CD8, myeloid and DC compartments[r2]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]; see also [[seed_soil_malignant_associated_immune_module]]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]**: shares the terminal-Tex coinhibitory panel but is separated by the **cell-cycle program**; this page is `+MKI67` whereas the terminal page excludes cycling cells[r1]. In practice the label is assigned on a proliferation score, so a cycling terminal Tex and a cycling Texp fall on this page and are not further split[r1].
- **vs [[cd8_t_precursor_exhausted_texp]]**: Texp is `GZMK+ NR4A2+` with minimal exhaustion; proliferative Tex additionally loads `MKI67`/cell-cycle genes. Note the **overlap**: proliferative Texp is explicitly a component of this state[r1].
- **vs [[cd8_t_texp1_gzmk_nr4a2_neg]] / [[cd8_t_texp2_gzmk_nr4a2_pos]]**: those two states are non-cycling by construction (`-MKI67`); here the defining feature is the proliferation program with no `NR4A2`-based substructure reported[r1].
- **vs generic cycling [[cd8_t_cell]]**: membership here requires prior TCR-based restriction to the Tex axis — cycling non-exhausted CD8+ cells belong to the separate proliferative CD8+ group but not to *proliferative Tex*[r1].
- **vs `c13_Tex-MKI67` as clustered by [r2]**: the CRLM atlas defines the proliferative Tex state **by clustering on the full cell-cycle panel** (`MKI67/BIRC5/STMN1/CDC20`) without a TCR pre-restriction step, so `c13_Tex-MKI67` is a broader cell-cycle-gated label than the NSCLC *proliferative Tex* of [r1]; the two are merged onto this page on shared identity, not on identical gating[r1,r2].
- **vs [[cd8_t_exhausted_layn]]**: in [r2] the split is again purely the proliferation program (`c11_Tex-LAYN` `-MKI67` vs `c13_Tex-MKI67` `+MKI67`), with both classes M-type — the cell-cycle axis, not the seed/soil axis, separates them[r2].

## Annotation Pitfalls

- **`MKI67` dropout is asymmetric**: cycling cells captured in G1/low-phase states can lose the proliferation signature and be re-assigned to the non-cycling Tex states, making this state look smaller than it is[r1].
- **The in silico FACS route is not the same as clustering**: Texp within the proliferative broad group was called by metacell-based in silico FACS (see [[metacell_in_silico_facs]]), so "proliferative CD8+ group" ≠ "proliferative Tex" — do not collapse them[r1].
- **No protein-level proliferation validation**: the reported validation was multicolor IHC for `CD8A/CXCL13/TIM3` (which resolves `CXCL13+ TIM3-` Texp vs `CXCL13+ TIM3+` terminal Tex), not `MKI67` staining; the proliferative state remains transcript-level (see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]])[r1].
- **Under-powered response strata**: 33 treatment-naïve, 9 post-treatment responsive and 5 post-treatment nonresponsive biopsies; the bidirectional terminal-Tex dynamics are descriptive and the cohort is small and consecutive[r1].
- **"Tex" is a proxy for tumor-reactive cells**: no direct in vitro specificity validation was performed in this study[r1].
- **Pooling of primary lung and lymph-node metastases** (n=7 primary, n=6 LN of the 14 post-treatment biopsies) can mask site-specific proliferation differences[r1].
- **No dedicated cell-cycle gating rule across cohorts** [r2]: `c13_Tex-MKI67` is a cluster label from Leiden/louvain-style clustering on the full transcriptome; no explicit `MKI67`+ cut-off is reported, so the boundary with `c11_Tex-LAYN` is soft and dataset-dependent[r2]
- **Proliferation scores are sensitive to dissociation and to 10x chemistry** [r2]: cycling cells are over-represented among stressed/dissociating cells, and `MKI67` is a large low-capture transcript in 10x 5′ data; small `c13_Tex-MKI67` clusters should not be dismissed on frequency alone[r2]
- **M-type assignment of the proliferating state is phenotype-based** [r2]: the PhenoAligner alignment ([[phenoaligner]]) is computed against reference tissue transcriptomes and reflects similarity, not clonal origin — no TCR-sharing statistic is reported specifically for `c13_Tex-MKI67`[r2]
- **Cross-cohort merge is by identity, not by gating** [r1,r2]: the NSCLC *proliferative Tex* (TCR-restricted, includes proliferative Texp) and the CRLM `c13_Tex-MKI67` (unrestricted) are not equivalent cluster definitions — do not use one cohort's frequency to validate the other's[r1,r2]

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21
- [r2] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- Child state of [[cd8_t_exhausted_layn]] (terminal pole); overlaps the [[cd8_t_precursor_exhausted_texp]] compartment where cycling cells retain the precursor program.
- Cohort frame: [[nsclc_anti_pd1_temporal_tracing_liu2021]].
- Proposed therapeutic reading: anti-PD-1 blocks the Texp → terminal Tex transition while permitting `CXCL13` expression, so the post-treatment progenitor/proliferative pool is interpreted as the responding compartment ([[texp_to_terminal_tex_blocked_transition_checkpoint]]).
- In the CRLM multi-region atlas [r2] the cognate cluster is `c13_Tex-MKI67`, M-type and enriched in primary colorectal tumors and liver metastases — the cycling arm of the seed-driven malignancy module ([[seed_soil_malignant_associated_immune_module]]); cohort frame [[crc_liver_metastasis_multiregion_liu2022]].