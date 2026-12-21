---
id: cd8_t_trm_crtam_itgad_wide_tissue
type: cell_identity
granularity: cell_state
title: CRTAM+ Trm/Em CD8+ T Cell (Spleen / Bone-Marrow Enriched; CRTAM Protein Induced Only After TCR Stimulation)
aliases: [Trm/em_CD8, CRTAM+ CD8 T cell, CRTAM-high Trm, Tgd_CRTAM+, ITGAD+ CD8 T cell]
cl_id: CL:0000905
parent: cd8_t_trm_znf683
confused_with: [cd8_t_trm_znf683, cd8_t_emra_cx3cr1_blood_restricted, nk_cell]
core_signature:
  rna:
    pos: [CRTAM, ITGAD, CD8A, ITGAE, CD69]
    lo: [CCR7, SELL, IL7R]
    neg: [CD4, ITGA1]
---

# CRTAM+ Trm/Em CD8+ T Cell (Spleen / Bone-Marrow Enriched)

> Tissue-resident/effector-memory CD8+ T cell defined by **`CRTAM`** and **`ITGAD`(CD11d)**, enriched in **spleen and bone marrow** (lower in lymph node and lung) and **absent from jejunum**. The key annotation pitfall is that **CRTAM protein appears only after TCR stimulation** — the transcript is constitutive while the protein is post-translationally masked.

## Contexts

### Homo sapiens · Multi-tissue (normal / deceased organ donors)
- **RNA** (`10x 5'/3' scRNA-seq` + paired `scVDJ-seq`/TCR, 16 tissues, 12 organ donors, 357,211 QC-passed cells): +CRTAM[r1], +ITGAD[r1], +CD8A[r1], +ITGAE[r1], +CD69[r1], lo:CCR7[r1], lo:SELL[r1], -CD4[r1]
- **Cluster label**: `Trm/em_CD8` — one of three CD8+ memory residence geometries, alongside `Trm_gut_CD8` (gut-restricted) and `Tem/emra_CD8` ([[cd8_t_emra_cx3cr1_blood_restricted]])[r1]
- **Tissue geometry**: highest in **spleen and bone marrow**, lower in **lymph node and lung**, **absent from jejunum**[r1]
- **Post-translational CRITAM regulation**: `CRTAM` transcript is detected constitutively, whereas **CRTAM protein is induced only after TCR stimulation** — a protein-level state that cannot be read off the transcriptome (see Annotation Pitfalls)[r1]
- **ITGAD (CD11d) cross-compartment reach**: `ITGAD` also marks the `Tgd_CRTAM+` γδ subset (`CRTAM+ IKZF2(HELIOS)+ ITGAD+`, spleen/BM/liver) and a **`CD52- CD127(IL7R)-` αβ T fraction**, so `ITGAD` splits the αβ compartment as well[r1]
- **Plasticity evidence**: TCR clone sharing with the `CX3CR1+` `Tem/emra_CD8` state indicates **Tem→Trm conversion** and a common naive precursor[r1]
- **γδ chain provenance**: most productive γδ chains in the atlas derive from `ITGAD+` γδ T cells — a separate, non-αβ lineage that shares the `CRTAM`/`ITGAD` markers[r1]
- **Cohort caveat**: 6 donors uniform protocol vs 6 tissue-adapted protocol; critical-illness donors; no healthy-donor baseline for compartment comparisons; the `Trm_Tgd` population could not be TCR-confirmed because of sample availability[r1]

## Distinguishing

- **vs [[cd8_t_trm_znf683]] (parent)**: the parent page carries the pan-Trm residency program (`ZNF683`/`CXCR6`/`ITGAE`/`CD69`, `lo:GZMK/TCF7/IL7R`); this state is the **`CRTAM`+ / `ITGAD`+ spleen–BM-weighted** variant, so gate on `+CRTAM` (transcript) / `+ITGAD` in addition to the residency panel[r1].
- **vs [[cd8_t_emra_cx3cr1_blood_restricted]]**: the `CX3CR1+` Tem/emra state is blood-rich and lung/liver-present, gut-absent; this `CRTAM+` state is spleen/BM-enriched with lower LN/lung — the two share clones (Tem→Trm plasticity) but are distinct clusters[r1].
- **vs gut CD8 Trm (`Trm_gut_CD8`)**: gut residency is `CCR9+ ITGAE+ ITGA1(CD49a)+`; this state is jejunum-absent[r1].
- **vs γδ `Tgd_CRTAM+`**: the γδ subset is `CRTAM+ IKZF2+ ITGAD+` but carries γδ TCR chains; the αβ fraction is `CD52- CD127-` and carries productive αβ pairs. Separate on TCR chain usage where paired VDJ data exist[r1].
- **CRTAM is not a residency marker per se**: it is an activation-induced adhesion molecule (`CADM1` ligand) whose *protein* is state-dependent — do not use `CRTAM` transcript alone to call residency or cytotoxicity.

## Annotation Pitfalls

- **Transcript–protein decoupling (the defining pitfall)**: `CRTAM` mRNA is present in the resting state but **surface protein appears only after TCR stimulation**; a flow/IF `CRTAM-` result therefore does **not** exclude this state, and a `CRTAM+` protein result implies recent TCR engagement rather than lineage[r1].
- **`ITGAD` is not CD8-specific**: it marks the `Tgd_CRTAM+` γδ subset and a `CD52- CD127-` αβ fraction; assigning `ITGAD+` alone to this state will absorb γδ T cells and a `CD52-` αβ fraction[r1].
- **`ITGAE`(CD103) is shared with gut Trm and with tumour-reactive exhausted CD8 states in other cohorts** — the jejunum-absent geography and the `CRTAM`/`ITGAD` pair are what separate this state.
- **Tissue weighting is a proportion statement**: spleen/BM enrichment and LN/lung depletion come from per-donor composition across 16 tissues; the spleen and BM fractions are not equally sampled per donor[r1].
- **Compartment comparisons lack a healthy baseline** and 6/12 donors used a tissue-adapted protocol; BM and spleen were among the tissues most affected by digestion differences[r1].
- **Clone-sharing is correlation-level**: shared clonotypes with `CX3CR1+` Tem support Tem→Trm conversion but do not orient the trajectory experimentally; no lineage tracing or velocity evidence was reported[r1].
- **No in situ protein validation of CRTAM in this atlas**: the tissue-level validation panel (RNAscope smFISH, flow cytometry, immunofluorescence, qPCR) was applied to selected claims only — the CRTAM protein-induction claim comes from the TCR-stimulation experiment, not from a tissue IHC panel[r1].
- **Cluster string must not leak into `id`**: `Trm/em_CD8` and `Tgd_CRTAM+` are cohort labels and belong in `aliases`[r1].
- **Annotation transfer**: this type is one of the 41 curated cross-tissue immune types in the 101-label [[celltypist_logistic_regression_annotation]] reference[r1].

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S. B., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- Child state of [[cd8_t_trm_znf683]]; the CRTAM-high branch of the CD8 tissue-resident memory compartment.
- Tem↔Trm plasticity partner: [[cd8_t_emra_cx3cr1_blood_restricted]][r1].
- Atlas frame: [[dominguezconde2022_cross_tissue_immune_cell_atlas]]; annotation transfer: [[celltypist_logistic_regression_annotation]].