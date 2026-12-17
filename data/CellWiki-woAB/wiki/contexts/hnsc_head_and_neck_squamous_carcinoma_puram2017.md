---
id: hnsc_head_and_neck_squamous_carcinoma_puram2017
type: context
title: Head and Neck Squamous Cell Carcinoma — Primary + Matched Lymph-Node Metastasis Full-Length scRNA-seq Cohort (Puram 2017)
species: Homo sapiens
tissue: Head and neck
uberon_id: null
aliases: [Puram 2017 HNSCC, HNSCC Puram cohort, HNSCC primary + LN metastasis scRNA-seq, MEEI HNSCC cohort]
conditions: [normal, hnsc, hnsc_primary, hnsc_lymph_node_metastasis]
---

# Head and Neck Squamous Cell Carcinoma — Primary + Matched Lymph-Node Metastasis (Puram 2017)

> First tumor-ecosystem-level scRNA-seq atlas of **treatment-naïve HNSCC** covering **primary tumor + matched lymph-node (LN) metastasis**: the origin of the **partial-EMT (p-EMT)** malignant program, its **CAF → malignant paracrine circuit** at the invasive leading edge, and the demonstration that the TCGA **"mesenchymal" subtype is a stromal (CAF/myofibroblast/myocyte) readout** rather than a malignant-cell state.

## Cohort Frame

- **N=18 treatment-naïve HNSCC patients** (oral-cavity subsite predominance), **5 patients with matched primary + LN metastasis**; **10 tumors deeply characterized**[r1].
- **~5,902 cells retained** by full-length, plate-based scRNA-seq → **2,215 malignant + 3,363 non-malignant (TME) cells**[r1].
- **Malignant vs non-malignant calling by three concordant methods**: inferred large-scale CNV (inferCNV, concordant with WES/SNaPshot), epithelial-origin marker expression, and global expression clustering → [[scrna_full_length_hnscc_with_infercnv_malignant_calling]][r1].
- **Orthogonal layers**: WES (CNV ground truth), SNaPshot, and **immunohistochemistry** for p-EMT markers in p63+ tumor nests[r1].

## Spatial Compartments

- **Tumor core (differentiated compartment)**: epithelial-differentiation program B (`SPRR1B`, `CLDN4`) and program A (`EPCAM`, `KRT6/16/17/75`, `KLK5–11`) — the differentiation pole anti-correlated with p-EMT[r1]; see [[tumor_intrinsic_seven_shared_malignant_programs_nmf]].
- **Invasive leading edge**: p-EMT-high malignant cells ([[hnsc_malignant_basal_subtype_pemt_high]] program) sitting **in direct apposition to FAP+/PDPN+ CAFs** ([[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]) — the anatomical substrate of [[hnsc_malignant_pemt_leading_edge_iih_localization]] and [[partial_emt_program_tgfbi_lamc2_mmp10]][r1].
- **Lymph-node metastatic nest**: p-EMT-high/low subpopulations retained; **p-EMT markers restricted to the nest periphery**, surrounded by CAFs — consistent with collective migration or single-cell seeding with recapitulated heterogeneity[r1].
- **Stromal compartment (site-divergent)**: primary-only myocytes vs LN-enriched myofibroblasts ([[hnsc_myofibroblast_acta2_mylk_myl9]]) and CAF1 ([[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]) vs marker-depleted resting fibroblasts ([[hnsc_resting_fibroblast_marker_depleted]]) — see [[hnsc_site_of_biopsy_tme_compartment_differences]][r1].

## Cell Roster

### HNSCC / primary tumor

- **Malignant (epithelial-lineage)**: [[hnsc_malignant_basal_subtype_pemt_high]] (malignant-basal; 7/10 scRNA tumors, >70% of oral-cavity TCGA tumors); classical and atypical malignant subtypes present but p-EMT-low[r1]
- **Fibroblast / stromal**: [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]] (CAF, incl. CAF1/CAF2 split), [[hnsc_myofibroblast_acta2_mylk_myl9]], [[hnsc_resting_fibroblast_marker_depleted]] (parent lineage: [[fibroblast]]); **myocytes present only in primary tumors**[r1]
- **T cell (~1,000 cells → 4 subclusters)**: [[cd4_treg]], [[cd4_t_cell]] (conventional), [[cd8_t_cell]], [[cd8_t_exhausted_pdcd1_ctla4_hnsc]] (PDCD1/CTLA4+ co-inhibitory-receptor-high)[r1]
- **Other non-malignant clusters (8 reproducible across patients)**: B cells, plasma cells, macrophages, dendritic cells, mast cells, endothelial cells — i.e. T cells / B-plasma / macrophage / DC / mast / endothelial / fibroblast / myocyte[r1]
- **Patient-level variable**: the **fraction of exhausted CD8+ T cells varies dramatically between patients** — intratumoral exhaustion is a patient-level axis, not a fixed TME feature[r1]

### HNSCC / lymph-node metastasis

- **Malignant**: p-EMT-high and p-EMT-low subpopulations both retained; malignant nests show **periphery-only p-EMT marker localization** ([[hnsc_malignant_pemt_leading_edge_iih_localization]])[r1]
- **Stroma (shifted)**: **LN stroma enriched for [[hnsc_myofibroblast_acta2_mylk_myl9]] and CAF1** with higher `IL1R1`, `MMP11`, `SPARC` (p<0.05)[r1]
- **Immune**: **B cells / plasma cells detected only in LN metastases**; T-cell subclusters as above[r1]
- **Absent**: myocytes (primary-only)[r1]

## Delta / Remodeling Summary

- **Primary → LN**: fibroblast-subtype composition shifts significantly (p<0.05); the metastatic stroma is **more activated and more myofibroblastic**[r1] ([[hnsc_site_of_biopsy_tme_compartment_differences]]).
- **Inter-tumoral ≫ intra-tumoral**: malignant cells cluster **by tumor of origin** (>2,000 genes differing per tumor, enriched in CNV regions), with patient-specific skew (e.g. detoxification genes `GPX2`/`GSTM`/`CYP`/`ABCC1`; stress `JUNB`/`FOSL1`; immune `IDO1`/`STAT1`/`TNF`)[r1].
- **Shared axis across tumors**: p-EMT present in **7/10** tumors, anti-correlated with the epithelial differentiation program[r1] ([[partial_emt_program_tgfbi_lamc2_mmp10]]).
- **Stromal-driven subtype inflation**: the TCGA **mesenchymal** subtype carries **~2.7-fold more fibroblasts** than basal (p<0.0001), with **no malignant cells of mesenchymal identity** → reclassified as malignant-basal after regression of non-malignant signal ([[tcga_mesenchymal_subtype_caf_content_reassignment]])[r1].
- **Clinical axis**: high p-EMT score associates with **number of LN metastases, nodal stage, grade, extracapsular extension, lymphovascular invasion** (p<0.05) but **NOT primary tumor size**; high CAF + high p-EMT is a cooperative high-propensity state ([[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **Paracrine driver**: CAFs carry significantly more matched ligands than any other TME compartment (TGFB3–TGFBR2, FGF7–FGFR2, CXCL12–CXCR7) → [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]][r1].

## Annotation Pitfalls

- **Malignant calls must be triangulated**: expression clustering alone cannot separate malignant epithelium from normal mucosa; require concordant inferCNV (+ WES/SNaPshot) and epithelial-origin markers (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]])[r1].
- **Shallow characterization of 8/18 patients**: only **10 tumors** were deeply analyzed; remaining calls are shallower — do not read absence of a program (e.g. p-EMT) in an under-sequenced tumor as a biological negative[r1].
- **Do not equate p-EMT with EMT**: classical EMT TFs (`ZEB1`, `ZEB2`, `TWIST1`, `TWIST2`, `SNAI1`) are **complex-absent**; `SNAI2` varies **across tumors, not across cells within a tumor**; epithelial identity is retained (see [[partial_emt_program_tgfbi_lamc2_mmp10]])[r1].
- **Conventional EMT / TCGA mesenchymal signatures are confounded by CAF frequency**; use the p-EMT score for malignant-cell-intrinsic stratification ([[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **Site-of-biopsy mixing**: primary and LN compartments differ in immune and stromal composition; pool neither for composition estimates nor for subtype scoring ([[hnsc_site_of_biopsy_tme_compartment_differences]])[r1].
- **`SNAI2`-detected in ~70% of malignant cells** — a per-tumor covariate, not a per-cell gate[r1].
- **Stress/IEG programs are shared across compartments** (`JUN`, `FOS`): in the malignant NMF they form a genuine shared program, but dissociation-induced IEG signal ([[dissociation_stress_signature]]) must be considered when interpreting the same genes in the stromal CAF1 state[r1].
- **Plate-based full-length platform**: unlike droplet assays ([[scrna_10x_3p]]), detection biases differ markedly — see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]] for the platform-specific caveats[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41

## Notes

- **Cohort significance**: the study's central entity is the **tumor-ecosystem axis** (malignant p-EMT ↔ activated CAF at the leading edge), not a single cell type[r1].
- **Cross-atlas anchors**: CAF1 (`IL1R1`/`MMP11`/`SPARC`-high) parallels MMP11+ myCAF programs; exhausted CD8+ T cells here are an early patient-level demonstration of tumor Tex enrichment[r1].
- p-EMT must **not** be merged with melanoma AXL/NGFR or MITF EMT-like malignant states — different program structure (no ZEB/TWIST/SNAIL)[r1].
- Assay-level notes: [[scrna_full_length_hnscc_with_infercnv_malignant_calling]].