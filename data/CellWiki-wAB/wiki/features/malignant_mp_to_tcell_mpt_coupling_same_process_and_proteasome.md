---
id: malignant_mp_to_tcell_mpt_coupling_same_process_and_proteasome
type: feature
feature_kind: program
title: Malignant MP ↔ T-Cell MPT Tumour-Level Coupling — 4 Same-Process Pairs + MP8 Proteasomal Degradation Coupling
aliases: [MP-MPT coupling, tumour-level coupling, malignant-immune program coupling, same-process pairs, MP8 MPT1 MPT6]
modalities: [rna]
key_cells: []
---

# Malignant MP ↔ T-Cell MPT Tumour-Level Coupling

> Tumour-level MP and MPT activity scores were correlated **per study**, then **averaged**; **6 pairs reach significance (FDR < 0.05)**[r1]. Four are **same-process pairs** — malignant cells and T cells independently transcribing the same functional module in the same tumour — and two involve **MP8 proteasomal degradation**[r1].

## Composition / Mapping

- **4 same-process significant pairs**: **cell cycle**, **stress**, **respiration**, **MYC-targets** — each a malignant MP matched to a T-cell MPT of the same process[r1].
- **2 cross-process pairs**: **MP8 proteasomal degradation ↔ MPT1 cytotoxicity (positive)**; **MP8 ↔ MPT6 dysfunction/exhaustion (negative)**[r1].
- **Statistics**: **per-study Pearson correlation, averaged across studies, FDR < 0.05**; the MP8 ↔ MPT6 negative is significant **in individual studies only**, not pan-study[r1].
- **Input entities**: 41 malignant MPs (from 5,547 programs; [[meta_program_relative_state_framework_3ca]]) and 16 MPTs (from 1,454 programs; [[t_cell_meta_program_16_mpt_taxonomy]])[r1].
- **Why the comparison is procedurally fair**: both arms used the identical within-tumour NMF → top-50-gene Jaccard pipeline ([[within_tumour_nmf_meta_program_jaccard_clustering]])[r1].
- **Compendium arms involved**: 686,690 malignant cells and 195,881 T cells / 34 studies / 20 cancer types ([[gavish2023_3ca_pan_cancer_ith_compendium]])[r1].

## Cross-modal Behavior

- **Coupling is tumour-level, not cell-level**: the analysis correlates per-tumour program scores, so it cannot tell whether a given T cell contacts a given malignant subpopulation — the compendium is dissociation-based with **no spatial axis**[r1].
- **The proposed mechanism is explicitly a hypothesis**: the interpretation that proteasomal degradation lowers **MHC-I antigen presentation**, thereby blunting T-cell activation (MPT1 ↓) and exhaustion (MPT6 ↓), is framed by the authors as a hypothesis and is **not demonstrated**[r1].
- **Gene-level identity does not transfer with the coupling**: the same functional enrichment is carried by different genes in malignant vs T cells — interferon and MHC-II are coupled in malignant MPs but split across T-cell MPTs ([[functional_enrichment_gene_level_discordance_across_compartments]])[r1].
- **Frequency asymmetry behind the pairs**: low-abundance malignant MPs are context-specific, while low-abundance MPTs are mostly shared across cancer types — so the two sides of a pair have different evidential breadth ([[eleven_hallmarks_transcriptional_ith_mp_families]])[r1].

## Specificity & Pitfalls

- **"Same-process" ≠ shared genes and ≠ shared regulation**: it means the *functional module* is independently scored as variable in both compartments of the same tumour[r1].
- **Do not quote the MP8 ↔ MPT6 negative as pan-cancer**: it reaches significance only within individual studies[r1].
- **Do not cite MHC-I as the mechanism**: the antigen-presentation explanation is an explicit, untested hypothesis; the compendium contains no MHC-I protein, HLA-I flow or antigen-presentation assay[r1].
- **Only 6 of a much larger pair space is significant** — 41 MPs × 16 MPTs; the null result (the remaining ~650 pairs) is equally a finding and should not be reported as "coupling is pervasive"[r1].
- **Averaging per-study correlations** handles between-study scale differences but makes the effect a mean of heterogeneous study-level effects; the pan-study claim is an average claim[r1].
- **Correlation is not causation and not therapy response**: no perturbation, no survival data, no checkpoint-blockade response is included[r1].
- **MPT1 cytotoxicity is a program score**, not a measured killing assay[r1].
- Rare/low-abundance programs and few-gene programs are outside the compendium's reach, which limits power for minority pairs[r1].

## References

- [r1] Gavish, A., Tyler, M., Greenwald, A. C., Hoefflin, R., Simkin, D., Tschernichovsky, R., ... & Tirosh, I. (2023). Hallmarks of transcriptional intratumour heterogeneity across a thousand tumours. Nature, 618(7965), 598-606. 10.1038/s41586-023-06130-4 | year: 2023 | if: 50.5 | weight: 49

## Notes

- Quote verbatim: **6 significant pairs (FDR < 0.05): 4 same-process (cell cycle, stress, respiration, MYC-targets) + MP8 ↔ MPT1 (+) + MP8 ↔ MPT6 (−, individual studies only)**[r1].
- Statistical recipe: **per-study Pearson → average → FDR < 0.05**[r1].
- The MHC-I antigen-presentation explanation is **explicitly a hypothesis, not a demonstrated mechanism**[r1].