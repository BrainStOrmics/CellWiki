---
id: crc_neoadjuvant_pd1_blockade
type: context
title: Colorectal Cancer Neoadjuvant Anti-PD-1 Cohort (Chen 2024)
species: Homo sapiens
tissue: Colon
uberon_id: UBERON:0001155
aliases: [CRC neoadjuvant ICB, Chen 2024 CRC cohort, CRC anti-PD-1 longitudinal]
conditions: [colorectal cancer, neoadjuvant anti-PD-1, complete response, partial response, stable disease]
---

# Colorectal Cancer Neoadjuvant Anti-PD-1 Cohort (Chen 2024)

> Longitudinal, multi-region single-cell atlas of **colorectal cancer under neoadjuvant PD-1 blockade**: cellular dynamics that separate complete from partial response, with an accompanying baseline blood predictor.

## Cohort Frame

- **N=22 patients**: 20 colorectal cancer + 2 duodenal carcinoma (one metastatic, second-line, P02)[r1].
- **Response strata**: CR n=12, PR n=7, SD n=3[r1].
- **Genomic strata**: MSI vs MSS, including **2 exceptional MSS-CR** (P01 POLE-mutant; P09 low TMB 4.75 mut/Mb)[r1].
- **Samples**: **169 matched tumor / adjacent normal / peripheral blood** specimens[r1].
- **Timepoints**: Pre (baseline), On-treatment, Post; 3 patients × 4 timepoints, 8 patients × 3 timepoints[r1].
- **Assays**: paired `10x 3' scRNA-seq` + `scTCR-seq` (975,275 high-quality cells, 91 fine clusters)[r1]; mIF (CD3/CD8/CD20; CD3/CD8/CXCL13); flow cytometry (HLA-DR); mouse MC38-OVA model; external NSCLC and HNSCC re-analysis[r1].

## Spatial Compartments

- **Tumor core / immunosuppressive niche**: terminal-exhausted CD8 [[cd8_t_exhausted_layn]], activated Treg [[cd4_treg_tnfrsf9]], LAMP3+ mature DC [[lamp3_dendritic_cell]], SPP1+ TAM [[spp1_macrophage]], CCL20+ neutrophils, tumor endothelium (`c70_Endo_COL4A1`) — co-loaded on [[tme_program_tumor_enriched_nmf4]][r1]
- **Tertiary lymphoid structure (TLS)**: dense CD20+ B-cell follicle with perifollicular CD8+ T cells and sparse intrafollicular CD4+; contains [[cd4_tfh_il6st]] and [[germinal_center_b_cell]] — the histology behind [[tls_program_nmf2]][r1]
- **Adjacent normal mucosa / reconstruction zone**: tissue-resident and central-memory CD8 (`c21_CD8_Trm_XCL1`, `c18_CD8_Tcm_ANXA1`), normal-type fibroblast/endothelial subsets, [[iga_plasma_cell]] — [[tme_program_tissue_reconstruction_nmf5]][r1]
- **Peripheral blood compartment**: the [[cd8_t_ttr_like_blood_associated]] pool and non-classical monocytes (`c50_Mono_FCGR3A`) — source of [[circulating_cd8_mhc2_predictive_signature]][r1]

## Cell Roster

### Pre / baseline (all responses)
- **CD8 compartment**: [[cd8_t_exhausted_layn]] (tumor-enriched), [[cd8_t_precursor_exhausted_texp]], [[cd8_t_ttr_like_tumor_reactive]] (6 subtypes), [[cd8_t_ttr_like_blood_associated]] (CR > PR, P=0.046)[r1]
- **CD4 compartment**: [[cd4_t_cell]], [[cd4_treg]], [[cd4_treg_tnfrsf9]] (tumor), `c12_CD4_Treg_KLRB1` (resting/normal), [[cd4_tfh_il6st]], Th17 (`c07`), Th1 (`c09`), `c05_CD4_Tcm_GPR183` (normal-enriched, positive Ti)[r1]
- **B / plasma**: `c40_NaiveB_IGHD`, `c42_MemB_GPR183`, [[germinal_center_b_cell]], [[iga_plasma_cell]], `c47_PlasmaB_IGHG1`, `c48_PlasmaB_MKI67`[r1]
- **Myeloid**: [[lamp3_dendritic_cell]], `c57_cDC_CLEC9A` (cDC1), `c59_cDC_IL1B`, `c55_pDC_GZMB`, [[spp1_macrophage]], `c63_Mph_CCL18`, `c65_Mph_APOE`, `c62_Mon_S100A8`, `c63_Neu_CCL20`, `c52_Mast_TPSAB1`[r1]
- **Stromal / endothelial**: `c70_Endo_COL4A1` (strong negative Ti), `c71_Endo_MKI67`, `c66_Endo_LYVE1`, `c67_Endo_ACKR1`, `c68_Endo_FABP5`, `c75_Fibro_CCL19` (TLS-associated), `c74_Fibro_C7`, `c70_Fibro_FAP`, `c77_Fibro_ACTA2`, `c81_Pericyte_RGS5`, `c82_SMC_MYH11`[r1]
- **Epithelial**: colonocyte, goblet, EEC, tuft; malignant cells **not separated** from epithelial compartment[r1]

### CR (complete response)
- **Post-treatment shift**: terminal exhausted [[cd8_t_exhausted_layn]] depleted and replaced by [[cd8_t_precursor_exhausted_texp]] ("reinforcement" of the precursor pool); Ttr-like clones dominated by **diminished** clones[r1]
- **Programs**: [[tme_program_tumor_enriched_nmf4]] ↓; [[tme_program_tissue_reconstruction_nmf5]] ↑; [[tls_program_nmf2]] ↑[r1]
- **Compartments**: T-cell proportion ↓, B-cell proportion ↑; CXCL13+CD8+ fraction falls (0.62 → 0.12, P=2.8e-05)[r1]

### PR (partial response)
- **Post-treatment shift**: **both** [[cd8_t_precursor_exhausted_texp]] and [[cd8_t_exhausted_layn]] accumulate; Ttr-like clones dominated by **newly emerged / expanded** clones[r1]
- **Programs**: [[tme_program_tumor_enriched_nmf4]] ↑ / persists (CR vs PR P=0.036); [[tme_program_tissue_reconstruction_nmf5]] ↓; [[tls_program_nmf2]] ↑ vs SD (P=0.05)[r1]
- **Blood**: [[circulating_cd8_mhc2_predictive_signature]] rises during therapy (0.03 → 0.12, P=0.04)[r1]

### SD (stable disease)
- **Ttr-like deficiency** throughout; **myeloid compartment uniquely elevated**[r1]
- Responders exceed SD in baseline intratumoral T-cell proportion (including the MSS-CR cases P01/P09)[r1]

## Annotation Pitfalls

- **MSI is not a proxy for response**: MSI and MSS tumors of the same response status share near-identical composition and transcriptional phenotypes, so cell-level annotation must stay independent of MSI/MSS label[r1].
- **Ttr-like is an operational definition**: tumor/tissue CD8+ cells with Tex-like exhaustion + `CXCL13`, projected by CellTypist onto neoantigen-specific references — **no direct tumor-reactivity assay** was performed[r1].
- **Blood-associated underestimates abundance**: defined by TCR matching to a blood-detected clone, capped by scTCR-seq capture; few circulating cells share a tumor TCR per patient[r1].
- **Malignant vs non-malignant epithelium not separated** — do not treat epithelial clusters as tumor-exclusive[r1].
- **No lymph node samples** — two-phase priming models are untestable here[r1].
- **CR/PR labels are post hoc**, and the external NSCLC validation lacked CR/PR labels (only high/low baseline Tex strata)[r1].
- **Cluster-label collisions**: several numeric prefixes (e.g. `c63` appearing as Neu/Glia, `c70`/`c74` across endo/fibro) recur in the source legend; always read along the compartment suffix[r1].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- **Main thesis**: response is organized around the dynamic balance of the tumor-reactive-like CD8 compartment (Texp ↔ Tex) plus five coordinated TME programs (NMF1–5)[r1].
- **Model summary**: CR = "hot" baseline immunity → Tex depleted, Texp reinforced → durable reservoir; PR = limited baseline infiltration → Texp + Text accumulate but exhaust; SD = Ttr-like deficiency[r1].
- **Clonal revival**: post-treatment blood-associated clones originate from **both** pre-existing baseline clones and newly emerged ones[r1].
- **Conserved axis**: MHC-II elevation in response-associated CD8+ populations is conserved in lung, breast, HNSCC (non-blood tissues), though the gene sets are not identical[r1].
- Assay-level methodology notes live in [[scrna_10x_3p]].