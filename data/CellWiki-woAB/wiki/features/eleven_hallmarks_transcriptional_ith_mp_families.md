---
id: eleven_hallmarks_transcriptional_ith_mp_families
type: feature
feature_kind: program
title: 11 Hallmarks of Transcriptional Intratumour Heterogeneity (MP Families)
aliases: [11 hallmarks, hallmarks of transcriptional ITH, MP families, ITH hallmark families]
modalities: [rna]
key_cells: []
---

# 11 Hallmarks of Transcriptional Intratumour Heterogeneity

> The 41 meta-programs of the 3CA compendium collapse into **11 families ("hallmarks")** of transcriptional intratumour heterogeneity[r1]. The **two most abundant hallmarks are cell cycle and stress**[r1].

## Composition / Mapping

- **Cell cycle** — G2/M (**MP1**), G1/S (**MP2**), plus HMG-box-enriched **MP3** and chromatin-regulator **MP4**[r1] ([[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]]).
- **Stress / hypoxia** — **MP5–7**[r1].
- **EMT / mesenchymal** — **MP12–16**, including the **MP14 hybrid mesenchymal+epithelial EMT** and **MP15 glioma-specific mesenchymal**; **EMT-III** is the general member[r1] ([[emt_mesenchymal_mp_family_hybrid_epithelial_mesenchymal]]).
- **Proteasomal degradation — MP8**; **EpiSen — MP19**; **MYC-targets — MP20**; **respiration — MP21**[r1].
- **Other families**: interferon/MHC-II, protein maturation, translation initiation, UPR, cilia, secreted, unassigned, metal-response/glutathione[r1].
- **Lineage programs**: PDAC-classical (**MP30**), skin-pigmentation, astrocyte, NPC/OPC, oligodendrocyte, alveolar, glioma NPC, hemato-related, Ig, RBC, platelet[r1] ([[lineage_like_mp_malignant_differentiation_trajectory_recapitulation]], [[pdac_classical_mp30_luad_kras_ima_convergence]]).

### Frequency classes

- **7 general** (variable across essentially all cancer types): **G1/S, G2/M, stress, hypoxia, interferon, EMT-III, MYC-targets**[r1].
- **21 shared**: variable in **3–12 cancer types**[r1].
- **13 context-specific**: variable in only **1–2 cancer types** — glioma, melanoma, hematologic, squamous (HNSCC/skin), renal, lung adenocarcinoma[r1].

### Coverage

- The 41 MPs explain **66% of robust NMF programs**, **54% of malignant cells** are enriched for ≥1 MP, and **59% of Louvain clusters** are enriched for ≥1 MP[r1] ([[meta_program_relative_state_framework_3ca]]).

## Cross-modal Behavior

- **Cancer cell lines are an inadequate proxy for ITH.** **Hypoxia, MYC-targets, respiration, cilia and secreted programs are absent in cancer cell lines**, while protein-regulation programs are line-enriched[r1]. Any ITH claim derived from cell lines is bounded by this asymmetry.
- **Variability ≠ activity across cancers**: proteasomal degradation / translation initiation are most *variable* in prostate despite low activity; interferon variability peaks in breast; hypoxia in sarcoma/glioma; respiration in glioma/medulloblastoma; **MYC-targets are highest-activity yet least-variable in cell lines**[r1].
- **Tissue restriction is literal, not merely quantitative**: glutathione and metal-response MPs are variable **only in renal cancer**, despite higher absolute expression elsewhere[r1].
- **Proliferation antagonizes the rest**: maximum cell-cycle MP score is negatively correlated with all other MPs ([[cell_cycle_g1s_g2m_mp1_mp2_plus_episen_antagonism]])[r1].
- **T-cell counterpart**: the immune arm's 16 MPTs show the **opposite** frequency structure — low-abundance MPTs are mostly **shared** across cancer types, unlike low-abundance malignant MPs which are context-specific ([[t_cell_meta_program_16_mpt_taxonomy]])[r1].

## Specificity & Pitfalls

- **"General" is a frequency statement, not an abundance statement** — the seven general MPs are the ones recurrent across cancer types, while abundance ranks **cell cycle and stress** first[r1].
- **Context-specific ≠ lineage-specific**: MP30 (PDAC-classical) is variable well beyond the pancreas — in LUAD, CRC, liver and HNSCC — and in LUAD tracks **KRAS mutation (p = 0.0032)** and **invasive mucinous adenocarcinoma histology (p = 9.7 × 10⁻¹⁰)**[r1] ([[pdac_classical_mp30_luad_kras_ima_convergence]]).
- **Absent families need a data-volume check**: absence of lineage MPs in ovarian/breast occurs *despite extensive data*, while low-data tumours (osteosarcoma) may be detection-limited; a lenient re-run recovered an Androgen Receptor program in a small breast subset[r1].
- **Hallmark families are process-level, not gene-level**: the same functional enrichment uses different genes in malignant vs T cells ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- **Structural blind spots**: rare/low-abundance programs, few-gene programs, protein- and metabolite-level variation, and the minority mouse/cell-line datasets are outside the compendium[r1].
- **Do not cite a hallmark family as a cell type**: these are 11 recurrent *program families*, not 11 cell identities[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Frequency classes to quote verbatim: **7 general / 21 shared (3–12 types) / 13 context-specific (1–2 types)**[r1].
- **Most abundant hallmarks: cell cycle and stress**[r1].
- Cell-line caveat to quote verbatim: **hypoxia, MYC-targets, respiration, cilia and secreted programs are absent in cancer cell lines**[r1].