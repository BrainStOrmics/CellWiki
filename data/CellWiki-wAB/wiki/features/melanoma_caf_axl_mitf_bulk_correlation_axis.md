---
id: melanoma_caf_axl_mitf_bulk_correlation_axis
type: feature
feature_kind: program
title: TCGA CAF Abundance ↔ AXL-high/MITF-low Correlation Axis (Distinct Melanoma-Derived vs CAF-Derived AXL Programs)
aliases: [CAF abundance AXL correlation, CAF–AXL/MITF axis, stromal–malignant AXL co-association]
modalities: [rna]
key_cells: [cd8_t_cell]
---

# TCGA CAF Abundance ↔ AXL-high/MITF-low Correlation Axis

> In **471 TCGA bulk melanomas** deconvolved with the cohort's single-cell signatures, inferred **CAF abundance** correlates positively with the **AXL-high / MITF-low** malignant program and **inversely** with the **MITF-high** program. Crucially the **melanoma-derived AXL program** and the **CAF-derived AXL program** are **two distinct gene sets**, yet **both** correlate with CAF abundance — a co-association, not evidence of a shared regulator.

## Composition / Mapping

- **Two separate AXL gene sets**: (i) the melanoma-derived AXL-high program and (ii) the CAF-derived AXL program — they are defined from different cell compartments of the same tumors[r1]
- **Both correlate with inferred CAF abundance** in bulk TCGA melanoma; conversely the **MITF-high** pigmentation program correlates **inversely** with CAF abundance[r1]
- **Direction of the malignant pole**: the AXL-high/MITF-low program is the dedifferentiated, RAF-inhibitor-resistance-associated state; the MITF-high program is the pigmentation/differentiation state[r1]
- **Deconvolution frame**: cell-type signatures from T cells, B cells, macrophages, endothelial cells, CAFs and NK cells deconvolved 471 TCGA melanoma bulk tumors; inferred tumor purity correlated with ABSOLUTE DNA purity at **R≈0.8**[r1]

## Cross-modal Behavior

- **Bulk RNA (`TCGA`, n=471)**: the axis is a bulk correlation between an inferred CAF fraction and a malignant-state signature score — i.e. a **two-inference** composite (deconvolved fraction × signature score)[r1]
- **Single-cell RNA (`10x droplet`, same cohort)**: the malignant AXL-high/MITF-low and MITF-high programs themselves were defined at single-cell resolution — every tumor, including treatment-naive ones, contains both states, so the bulk axis is a shift in **proportion**, not in presence/absence[r1]
- **Functional direction (CCLE, 18 lines)**: the AXL+ fraction correlated **inversely** with RAF-inhibitor sensitivity; drug treatment increased AXL+ fraction in 6/10 lines, associated with rapid pERK decrease[r1]

## Specificity & Pitfalls

- **Co-association ≠ shared regulator.** Both AXL gene sets correlating with CAF abundance is the observation; a common upstream regulator was **not** shown[r1].
- **Do not conflate the two AXL programs.** A CAF-derived `AXL` program scored as "melanoma AXL-high state" (or vice versa) is a compartment error; the gene sets differ by construction[r1].
- **CAF abundance is inferred, not measured** in TCGA — the correlation inherits deconvolution error, and the R≈0.8 purity check validates purity, not the CAF fraction specifically[r1].
- **Bulk correlation can arise from shared site/stroma content** (tumors richer in stroma are also richer in CAFs) rather than from CAF→malignant signalling[r1].
- **n=471 bulk tumors vs 19 single-cell tumors**: the single-cell state definition rests on the 19-tumor cohort ([[tirosh2016_metastatic_melanoma_scrna]]), the bulk association on TCGA — a cross-cohort inference[r1].
- **CAF programs are culture-labile**: complement-family CAF program members are lost in culture; using cultured-CAF signatures to construct the CAF score would displace the axis (see [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]])[r1].

## References

- [r1] Tirosh, I., Izar, B., Prakadan, S. M., Wadsworth, M. H., Treacy, D., Trombetta, J. J., ... & Garraway, L. A. (2016). Dissecting the multicellular ecosystem of metastatic melanoma by single-cell RNA-seq. Science, 352(6282), 189-196. 10.1126/science.aad0501 | year: 2016 | if: 44.7 | weight: 39.7

## Notes

- Cohort frame: [[tirosh2016_metastatic_melanoma_scrna]].
- The stromal–immune counterpart of the same deconvolution is [[caf_complement_c1s_c1r_c3_cfb_serping1_tcell_infiltration_axis]].
- Reading guidance: this page is the *association* record; treat any CAF→AXL-high causal claim as unestablished.