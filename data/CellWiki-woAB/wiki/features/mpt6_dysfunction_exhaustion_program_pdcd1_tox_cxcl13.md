---
id: mpt6_dysfunction_exhaustion_program_pdcd1_tox_cxcl13
type: feature
feature_kind: program
title: MPT6 Dysfunction/Exhaustion Program — PDCD1 (PD-1), TIGIT, KLRB1 (CD161), BTLA + TOX, TOX2 + CXCL13
aliases: [MPT6, T-cell dysfunction program, T-cell exhaustion MP, PDCD1 TIGIT KLRB1 BTLA program, TOX CXCL13 program]
modalities: [rna]
key_cells: []
---

# MPT6 — T-Cell Dysfunction / Exhaustion Meta-Program

> The pan-cancer **dysfunctional/exhausted T-cell** meta-program of the 3CA T-cell arm: co-inhibitory receptors **`PDCD1` (PD-1), `TIGIT`, `KLRB1` (CD161), `BTLA`**, exhaustion transcription factors **`TOX`, `TOX2`**, and the chemokine **`CXCL13`**[r1]. One of the "dark-subset" MPTs outside the four abundant states ([[t_cell_meta_program_16_mpt_taxonomy]])[r1].

## Composition / Mapping

- **Co-inhibitory receptors**: `PDCD1` (PD-1), `TIGIT`, `KLRB1` (CD161), `BTLA`[r1].
- **Transcription factors**: `TOX`, `TOX2`[r1].
- **Secreted chemokine**: `CXCL13`[r1].
- **Taxonomy position**: MPT6 sits among the low-abundance "dark-subset" MPTs — MPT5 glycolysis-MYC, **MPT6**, MPT7 chromatin, MPT8 interferon, MPT9 MHC-II, MPT10 heat shock, MPT11 stress/apoptosis, MPT12 respiration/proteasome[r1].
- **Abundance context**: the four abundant MPTs (cell cycle, cytotoxic, naïve, regulatory T cell) account for **~76% of the 1,454 T-cell programs**, so MPT6 is a minority program by construction[r1].
- **Cross-compartment partner**: MPT6 is the negative partner of malignant **MP8 proteasomal degradation** in the tumour-level coupling analysis ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].

## Cross-modal Behavior

- **Tumour-level coupling**: malignant MP8 ↔ MPT6 is **negative**, but the association reaches significance **only in individual studies**, not pan-study — unlike the four same-process pairs and the MP8 ↔ MPT1 cytotoxicity positive pair[r1].
- **Proposed mechanism is a hypothesis**: the interpretation that proteasome-lowered **MHC-I antigen presentation** blunts T-cell activation and dysfunction is **explicitly framed as a hypothesis, not a demonstrated mechanism**[r1].
- Defined purely on **transcriptome (within-tumour NMF, top-50 gene sets)**: MPT6 has **no protein-level (surface PD-1/TIGIT/BTLA) or chromatin validation** in this compendium ([[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].
- **Immune-arm frequency structure**: low-abundance MPTs such as MPT6 are **mostly shared across cancer types** — in contrast to low-abundance malignant MPs, which are context-specific ([[eleven_hallmarks_transcriptional_ith_mp_families]])[r1].

## Specificity & Pitfalls

- **Do not read MPT6 as a cell identity.** MPT6 is a continuous per-cell program score within the T-cell arm (195,881 T cells / 34 studies / 20 cancer types), not a cluster label[r1].
- **Do not transfer malignant MP labels onto MPT6 or vice versa**: identical functional enrichment is carried by **different genes** across compartments — interferon and MHC-II are coupled in malignant MPs but split across MPTs ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- **`KLRB1` (CD161) is not an exhaustion-exclusive marker in general use** — here it is a *member of the MPT6 gene set*, so citing `KLRB1` alone as evidence of dysfunction is unsupported by this page[r1].
- **`CXCL13` is a program member, not a state definition**: a `CXCL13+` T cell is not automatically MPT6-high[r1].
- **No therapeutic inference**: the compendium reports program structure and tumour-level association only; it contains no checkpoint-blockade response data, so MPT6 must not be cited as a predictive biomarker[r1].
- **Small-program statistics**: rare/low-abundance and few-gene programs are named methodological limits — MPT6's low abundance places it near that boundary[r1].
- **The MP8–MPT6 negative coupling is study-specific**, so it must be quoted with that qualifier rather than as a pan-cancer relationship[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Gene set to quote verbatim: **`PDCD1` (PD-1), `TIGIT`, `KLRB1` (CD161), `BTLA` + `TOX`, `TOX2` + `CXCL13`**[r1].
- MPT6 is the canonical tumour T-cell dysfunction state in this compendium, but only among the low-abundance MPTs (~24% of programs shared with 7 other dark-subset programs)[r1].