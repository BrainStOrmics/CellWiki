---
id: tcr_clonotype_tracing_shared_clonotypes
type: assay
title: Paired scTCR-seq Clonotype Tracing (Shared-Clonotype Discovery Across Sites & Timepoints)
modality: repertoire
aliases:
  - TCR clonotype tracing
  - shared-clonotype tracing
  - paired scTCR-seq across timepoints and tissues
  - longitudinal clonotype tracing
---

# Paired scTCR-seq Clonotype Tracing (Shared-Clonotype Discovery Across Sites & Timepoints)

> Analysis mode that uses **paired TCRα/β clonotypes** (from `5′ scRNA-seq + scTCR-seq`) as a *cell-level barcode* to link cells across **tumor sites, timepoints and blood**, defining clonotype classes (re-emerged / pretreatment-specific / post-specific / blood-overlapping) and clonal-expansion metrics such as `STARTRAC`.

## Detection Biases

- **Paired-chain capture is partial and chain-unbalanced**: TCRα pairing is systematically lower than TCRβ; requiring a **paired productive α/β** is the stringent option but shrinks the analyzable pool (Liu 2021: 56.6% of 135,391 T cells carried a productive paired TCR, resolving 43,713 clonotypes)[r1]. Coarser alternatives use β-only clonotypes (higher recall, higher collision risk)[r1].
- **5′ chemistry dependency**: paired V(D)J capture works with `5′` chemistry (`scTCR-seq` enrichment) and **not** with standard `3′` libraries — published capture fractions range from ~56.6% (Liu 2021, `5′`)[r1] to 68.27% of T cells (Gao 2025, `5′`)[r2]. See [[scrna_10x_3p]] for the 3′ contrast.
- **Bulk TCR-seq vs scTCR-seq have different detection floors**: bulk sequencing of matched blood detects clonotypes absent from single-cell libraries (and vice versa); "clonotype absent from blood" must be read relative to the **platform used**, not as biological absence[r1].
- **Absence-of-overlap ≠ no overlap**: the number of circulating cells sharing a tumor TCR is inherently small (e.g. only 14 peripheral CD8⁺ cells shared a TCR with intratumoral Tex in P019 blood)[r1], so clonotype-sharing statistics are strongly **capture-limited and underestimate** true recruitment.
- **Clonotype sharing proves lineage linkage, not antigen specificity**: a shared clone across blood and tumor is evidence of a common precursor, not of the same epitope recognition[r1].

## QC & Artifact Signals

- **"Shared clones" must derive from the same patient only** — cross-patient clonotype matches are almost always sequencing/annotation artefacts; check patient barcoding and unique-molecular identifiers before merging[r1].
- **Clonotype-class counts are sensitive to cell-number floors**: Liu 2021 restricted the Tex/Texp analysis to the **20 tumors with >100 Tex cells** and excluded a responsive tumor with Tex <30 cells, so class proportions (re-emerged n=152 vs pretreatment-specific n=98 vs post-specific n=159) are conditional on these floors[r1].
- **TCR-collision rate rises with β-only calling and short CDR3**; report clone-size distributions (singletons inflate apparent sharing) rather than raw counts.
- **Clonal-expansion metrics conflate readout depth and biology**: `STARTRAC`-based expansion scores (expanded clone size, migration, tissue distribution) scale with the number of cells recovered per sample[r1].
- **Contamination check**: blood-derived ambient TCR transcripts in tumor droplets can *create* apparent blood–tumor sharing — inspect clone size distribution of the shared set (a real shared clone is usually large in both compartments)[r1].
- **Selection-bias trap**: choosing the "Tex analysis set" by **TCR sharing with terminal Tex** is a *functional* definition (used to build the four Tex/Texp states in [r1]); the resulting states are not reproducible with marker-only annotation on the same cells[r1].

## Cross-modal Alignment

- **scTCR-seq links to transcriptome by barcode**: clonotype labels can be carried onto any downstream modality computed on the same cells (velocity, exhaustion score, metacell gating), which is how clonotype-class-specific exhaustion signatures are obtained[r1].
- **Bulk TCR-seq blood is the orthogonal confirmation layer** for single-cell clonotype sets: Liu 2021 used bulk TCR-seq on matched pre/post blood (patients P010/P013/P019/P030) to test whether tumor clonotypes were detectable in circulation, and separately `scRNA + scTCR` on post-treatment blood of P019 (8,433 cells) to attach phenotype to the shared clones[r1].
- **Protein/imaging validation is unavailable** for TCR identity: IHC (`CD8A/CXCL13/TIM3`) confirms the *state comparison* but cannot confirm clonality — see [[cxcl13_tim3_ihc_texp_terminal_tex_readout]][r1].
- **Cross-cohort comparability**: clonotype-sharing statistics are comparable across solid-tumor ICB cohorts only when the same definitions (paired productive α/β, within-patient matching) are applied — see [[10x_5p_scRNA_scTCR]]-type assays in [[larc_total_neoadjuvant_therapy_gao2025]][r2].

## References

- [r1] Liu, B., et al. (2021). Temporal single-cell tracing reveals clonal revival and expansion of precursor exhausted T cells during anti-PD-1 therapy in lung cancer. Nature Cancer. 10.1038/s43018-021-00292-8 | year: 2021 | if: 23.5 | weight: 21
- [r2] Gao, Q., et al. (2025). Remodeling of T and endothelial cells during total neoadjuvant therapy in rectal cancer. Cancer Cell. 10.1016/j.ccell.2025.10.008 | year: 2025 | if: 48.8 | weight: 48.3

## Notes

- **Canonical use case**: define **re-emerged**, **pretreatment-specific** and **post-specific** clonotypes in longitudinal tumor biopsies, then test where those clones are detectable in matched blood — the basis of [[clonal_revival_peripheral_replenishment]][r1].
- Implementation record: [[nsclc_anti_pd1_temporal_tracing_liu2021]] (paired clonotyping across 47 biopsies, 43,713 clonotypes, 56.6% paired-TCR capture)[r1].
- Companion outputs: clonal-expansion comparisons between compartments (Tex vs Tex-irrelevant CD8⁺), and clonotype-class-stratified transcription (e.g. `CXCL13` induction in re-emerged clones)[r1].