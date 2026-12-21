---
id: t_cell_meta_program_16_mpt_taxonomy
type: feature
feature_kind: program
title: 16 T-Cell Meta-Programs (MPTs) from 1,454 Robust NMF T-Cell Programs
aliases: [MPT, T-cell meta-programs, 16 MPTs, T-cell programs, MPT taxonomy]
modalities: [rna]
key_cells: []
---

# 16 T-Cell Meta-Programs (MPTs)

> Applying the same within-tumour NMF → top-50 Jaccard pipeline to the immune arm gives **1,454 robust NMF programs → 16 T-cell meta-programs (MPTs)** from **195,881 T cells, 34 studies, 20 cancer types**[r1]. **Four abundant MPTs — cell cycle, cytotoxic, naïve, regulatory T cell — account for ~76% of programs**[r1].

## Composition / Mapping

- **Four abundant MPTs (~76% of programs)**: **cell cycle**, **cytotoxic**, **naïve**, **regulatory T cell**[r1].
- **"Dark-subset" MPTs** (the remaining, low-abundance states): **MPT5** glycolysis/MYC-targets, **MPT6** dysfunction/exhaustion ([[mpt6_dysfunction_exhaustion_program_pdcd1_tox_cxcl13]]), **MPT7** chromatin, **MPT8** interferon, **MPT9** MHC-II, **MPT10** heat shock, **MPT11** stress/apoptosis, **MPT12** respiration/proteasome[r1].
- **MPT1** = cytotoxicity — the partner of malignant MP8 proteasomal degradation in the tumour-level coupling analysis ([[malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome]])[r1].
- **Pipeline parity**: identical treatment (per-tumour NMF, K-range, top-50 gene Jaccard clustering) as the malignant arm, which is what makes MP↔MPT correlations procedurally meaningful ([[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].
- **Compendium context**: 3CA's T-cell arm sits on 1,199,312 non-malignant cells across 7 common + 31 other cell types ([[gavish2023_3ca_pan_cancer_ith_compendium]])[r1].

## Cross-modal Behavior

- **Opposite frequency structure to malignant MPs.** **Low-abundance MPTs are mostly shared across cancer types**, whereas low-abundance malignant MPs are **context-specific** (13 of 41 MPs variable in only 1–2 cancer types) — a genuine biological asymmetry between immune and malignant ITH[r1] ([[eleven_hallmarks_transcriptional_ith_mp_families]]).
- **Tumour-level coupling** with malignant MPs reaches FDR < 0.05 for **6 pairs**: 4 same-process (cell cycle, stress, respiration, MYC-targets) plus **MP8 ↔ MPT1 cytotoxicity (+)** and **MP8 ↔ MPT6 dysfunction (−, significant in individual studies only)**[r1].
- **Gene-level discordance across compartments**: interferon and MHC-II are **coupled in malignant MPs but split across T-cell MPTs**, so identical functional enrichment is carried by different genes in the two arms ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- MPT scores are defined on **T cells only** (195,881 cells); they are not measured in the malignant arm[r1].

## Specificity & Pitfalls

- **Four MPTs ≈ 76% of programs** — the taxonomy is dominated by homeostatic/exhaustion-adjacent states; "16 MPTs" should not be read as 16 equally represented T-cell states[r1].
- **Abundance of programs ≠ abundance of cells**: MPT composition is reported over **programs**, not over cells[r1].
- **Do not transfer malignant MP names onto MPTs** (or vice versa): the interferon / MHC-II split is the documented counterexample[r1].
- **MPT6 is the canonical dysfunction/exhaustion state** (PDCD1, TIGIT, KLRB1, BTLA + TOX, TOX2 + CXCL13) — the remaining dark-subset MPTs must not be folded into it ([[mpt6_dysfunction_exhaustion_program_pdcd1_tox_cxcl13]])[r1].
- **The coupling analysis is correlational**: MHC-I antigen-presentation as the mechanism behind MP8 ↔ MPT6 is an explicit hypothesis, not a demonstrated mechanism[r1].
- **Rare programs are out of reach**: rare/low-abundance programs and few-gene programs are named limits of the compendium[r1].
- **MPTs are continuous scores, not cluster labels** — the same caveat as the malignant arm[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Headline numbers: **1,454 robust T-cell NMF programs → 16 MPTs; 4 abundant MPTs ≈ 76% of programs; T-cell arm = 195,881 cells / 34 studies / 20 cancer types**[r1].
- Dark-subset MPTs: **MPT5 glycolysis-MYC · MPT6 dysfunction/exhaustion · MPT7 chromatin · MPT8 interferon · MPT9 MHC-II · MPT10 heat shock · MPT11 stress/apoptosis · MPT12 respiration/proteasome**[r1].
- Asymmetry to quote: **low-abundance MPTs are mostly shared across cancer types; low-abundance malignant MPs are context-specific**[r1].