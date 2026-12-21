---
id: tirosh2016_metastatic_melanoma_scrna
type: context
title: Metastatic Melanoma Multicellular Ecosystem scRNA-seq Cohort (Tirosh 2016; 4,645 cells, 19 tumors, CD45+/CD45− FACS)
species: Homo sapiens
tissue: Skin
uberon_id: UBERON:0002097
aliases: [Tirosh 2016 melanoma cohort, Tirosh metastatic melanoma scRNA-seq, Mel cohort]
conditions: [melanoma, metastatic melanoma, treatment-naive, BRAF-wild-type, NRAS-mutant, relapsed]
---

# Metastatic Melanoma Multicellular Ecosystem scRNA-seq Cohort (Tirosh 2016)

> 4,645 single cells from **19 melanoma tumors** profiled by droplet scRNA-seq after FACS split into **CD45+ (immune)** and **CD45− (malignant/stromal)** fractions; the reference cohort that established (i) malignant cells cluster **per tumor** while non-malignant cells cluster **by cell type across tumors**, and (ii) the MITF-high ↔ AXL-high malignant state axis coexists within every tumor.

## Cohort Frame

- **Cells / tumors**: 4,645 cells, 19 tumors[r1]
- **Sites**: 10 lymphoid metastases (**9 lymph node, 1 spleen**), 8 distant metastases (**5 subcutaneous/intramuscular, 3 gastrointestinal**), 1 **primary acral** melanoma[r1]
- **Genotypes known for 17/19**: 4 *BRAF*-mutant, 5 *NRAS*-mutant, 8 *BRAF*/*NRAS* wild-type[r1]
- **Platform**: 10x droplet 3' scRNA-seq ([[scrna_10x_3p]]) of **CD45+/CD45− FACS-separated** fractions; ~150,000 mapped reads/cell (median 4,659 genes in malignant cells, 3,438 in immune cells)[r1]
- **Dissociation**: kept to ~45 min to limit dissociation-induced stress; the residual immediate-early program is nonetheless a documented artifact axis in this cohort (see [[melanoma_region1_immediate_early_mapk_independent_resistance_program]])[r1]

## Spatial Compartments

- **Tumor parenchyma / malignant compartment**: [[melanoma_malignant_mitf_high_pigmentation_state]], [[melanoma_malignant_axl_high_ngfr_low_mitf]], [[melanoma_malignant_kdm5b_slow_cycling]] — malignant cells cluster **per tumor**, not per cell type; all three states co-occur within a single tumor[r1]
- **Intratumoral regional axis (in situ-resolved)**: a resection-region-restricted program reproducible across 4 regions of one treatment-naive tumor — [[melanoma_region1_immediate_early_mapk_independent_resistance_program]] [r1]
- **Stromal compartment**: [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]] (CAF-exclusive complement program, fresh-isolation-dependent) and the [[melanoma_caf_axl_mitf_bulk_correlation_axis]] (CAF abundance ↔ AXL-high/MITF-low)[r1]
- **T-cell infiltrate**: exhaustion-state architecture within CD8+ T cells — [[activation_dependent_vs_independent_exhaustion_programs]], [[melanoma_nfatc1_driver_activation_independent_exhaustion]], [[melanoma_tcr_clonal_expansion_exhausted_enrichment]] [r1]

## Cell Roster

### melanoma / treatment-naive and relapsed (primary and metastatic)
- **Malignant — pigment-lineage / differentiated**: [[melanoma_malignant_mitf_high_pigmentation_state]] [r1]
- **Malignant — dedifferentiated, invasion- and resistance-linked**: [[melanoma_malignant_axl_high_ngfr_low_mitf]] [r1]
- **Malignant — slow-cycling / stem-like**: [[melanoma_malignant_kdm5b_slow_cycling]] (KDM5B/JARID1B+; mutually exclusive with Ki67 protein)[r1]
- **CD8+ T cell states**: [[cd8_t_cell]] (cytotoxic, low-exhaustion), [[activation_dependent_vs_independent_exhaustion_programs]] (the cohort's operational dichotomy), [[melanoma_nfatc1_driver_activation_independent_exhaustion]] (activation-independent core, 28-gene signature)[r1]
- **CD4+ T cell / Treg**: CD4+ and Treg (`CD25+ FOXP3+`) subsets resolved within 2,068 T cells from 15 melanomas — see [[cd4_t_cell]], [[cd4_treg]] [r1]
- **Myeloid**: macrophages — the reference non-malignant comparator for the CAF complement program (macrophages do **not** express it)[r1]
- **Stromal**: CAFs (fresh-isolation-only complement program) — [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]] [r1]
- **Other non-malignant**: endothelial cells, B cells, NK cells (used as TCGA bulk deconvolution signatures)[r1]

### Delta: treatment-naive → RAF-inhibitor relapsed
- **Expanded**: [[melanoma_malignant_axl_high_ngfr_low_mitf]] — 6/6 paired vemurafenib or dabrafenib+trametinib relapsed biopsies shifted toward the AXL-high program (binomial P<0.05; 4/6 individual pairs significant), with `PDGFRB` co-upregulated and a `MET`-high subset as a separate resistant state[r1]
- **Unchanged in composition**: every tumor — including treatment-naive Mel79/80/81 — already contains **both** MITF-high and AXL-high states at single-cell resolution, even when bulk-classified as one state[r1]
- **Cycling compartment**: mean cycling fraction 13.5% ± 13 SD (G1/S and G2/M signatures), from 1–3% (e.g. Mel79) to 20–30% (e.g. Mel78), concordant with Ki67 IHC; `CCND3` induced in cycling cells only of high-cycling tumors[r1]

## Annotation Pitfalls

- **PC1 is technical**: the dominant axis of variation in this cohort is **gene-detection rate**, not biology — do not read PC1 as a malignant/immune or differentiation axis[r1]
- **Malignant vs non-malignant cannot be called from clustering alone**: classification required **inferred CNV** above the non-malignant baseline plus density-based t-SNE clustering (see [[inferred_cnv_malignant_cell_classification]])[r1]
- **Non-malignant ≠ one cluster**: non-malignant cells cluster **by cell type across tumors**, so a per-tumor-clustering mindset misassigns them; malignant cells cluster **per tumor**, so cross-tumor malignant clustering is not expected to align by state[r1]
- **TCR clonality without a V(D)J library**: clonal structure here is inferred from scRNA-seq reads ([[tcr_vj_isoform_usage_from_scrna_reads]]); absence of an enriched combination is not evidence of non-expansion[r1]
- **Checkpoint gene expression ≠ exhaustion**: co-inhibitory receptors track cytotoxicity/activation in most tumors — see [[activation_dependent_vs_independent_exhaustion_programs]] [r1]
- **Site, genotype, and dissociation time are not matched across tumors**: 19 tumors span 3 anatomical compartments and 3 genotype classes; per-tumor state proportions (e.g. cycling fraction, AXL+ fraction) vary more than any site-level effect[r1]
- **CAF programs are culture-labile**: complement factors are expressed in freshly isolated CAFs and **lost in culture**, so cultured-fibroblast references will not reproduce the program[r1]

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- **Bulk deconvolution bridge**: signatures from T cells, B cells, macrophages, endothelial cells, CAFs and NK cells deconvolved **471 TCGA melanoma bulk tumors**; inferred tumor purity correlated with ABSOLUTE DNA purity at **R ≈ 0.8**; ten TCGA microenvironment clusters were identified and were mostly independent of metastatic site (exceptions: clusters 8 and 9)[r1].
- **Structural conclusion of the cohort**: inter-patient heterogeneity resides in the **malignant** compartment while the non-malignant TME is transcriptionally stereotyped across patients[r1].
- This context page covers one published cohort; for cross-cohort melanoma state vocabulary use the cell_identity pages linked in the roster.