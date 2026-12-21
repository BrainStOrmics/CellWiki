---
id: tex_treg_tfh_tumor_cooccurrence_module
type: feature
feature_kind: program
title: TEX + TREG + TFH Co-Occurrence Module (Ro/e-Based, Tumour Compartment)
aliases: [TEX-TREG-TFH co-occurrence module, exhausted-immunosuppressive co-occurrence block, Ro/e T cell co-occurrence module, TEX/TREG/TFH module]
modalities: [rna]
key_cells: [cd8_t_exhausted_layn, cd4_t_treg_activated_tnfrsf4_18_9_tumor, cd4_t_tfh_ifng_th1, cd8_t_tstr_hspa1a_stress_response]
---

# TEX + TREG + TFH Co-Occurrence Module (Ro/e-Based, Tumour Compartment)

> A **compositional module** derived from the Ro/e (observed-over-expected) statistic across samples: in **primary tumours**, the exhausted CD8 state (TEX), the regulatory T cell compartment (TREG) and the follicular helper compartment (TFH) **positively co-occur with one another** and are **negatively correlated with TN, TEFF and CD4 CTL**. In **metastases** the structure sharpens into a **mutual exclusivity between TEX and TN/TEFF**[r1].

## Composition / Mapping

- **Positively associated block**: **TEX** (terminal exhausted CD8) + **TREG** + **TFH**[r1]
- **Negatively associated with**: **TN** (naive), **TEFF** (effector), **CD4 CTL** — in primary tumours[r1]
- **Metastasis restatement**: TEX is **mutually exclusive with TN/TEFF** in metastases[r1]
- **Statistic**: **Ro/e** — observed-over-expected cell-state counts per sample, i.e. a **compositional association across samples**, not a spatial or physical proximity claim[r1]
- **Parallel block (stress/IFN)**: CD4/CD8 TSTR and CD4/CD8 TISG strongly co-occur with each other — a **separate** co-occurrence block from the TEX+TREG+TFH module; see [[tstr_state_immunotherapy_resistance_signature]][r1]
- **Tumour-vs-normal enrichment of the module's members**: TREG and TFH are **enriched in tumours vs uninvolved normal** (TREG U vs P FDR 4.1e-13, U vs M 4.0e-16; TFH U vs P 0.023, U vs M 9.0e-8); **TEX is enriched in metastases** (U vs M p=2.8e-4; P vs M p=8.4e-4)[r1]
- **Cell carriers in this KB**: TEX — [[cd8_t_exhausted_layn]] family (Chu cluster c1: `HAVCR2`/`LAG3`/`TIGIT`/`PDCD1`/`CTLA4`/`LAYN`/`CXCL13`/`ENTPD1`/`TNFRSF9`, `TOX` hi, `TCF7` lo; precursor p-TEX c7 `TCF7`/`CD27`/`CD28`/`EOMES` > TEX); TREG — the CD4 TREG compartment (c1) with its activated tumour-enriched subcluster [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]] (`TNFRSF4`/`TNFRSF18`/`TNFRSF9`, `IL1R1`, `IL1R2`, `IL21R`); TFH — the CD4 TFH compartment (c3), 5 subclusters, mature c1 `PDCD1`/`TIGIT`/`TOX2`/`CXCR5`/`CD40LG`/`ICOS`/`ASCL2`[r1]

## Cross-modal Behavior

- **RNA (`scRNA`)**: the module is defined on the integrated pan-cancer scRNA-seq atlas — 308,048 T cells / 486 samples / 324 individuals / 27 datasets / 16 cancer types + 9 normal tissues; see [[pan_cancer_t_cell_atlas_chu2023]] and [[seurat_v4_rpca_pancancer_t_cell_integration]][r1]
- **No spatial layer for the module**: the atlas's spatial assays (CosMx, Visium/SRT) were used to localise **TSTR**, not to test whether TEX/TREG/TFH sit next to each other — Ro/e is a per-sample composition statistic, so "co-occurrence" here means *co-variation of abundances across samples*, **not** physical proximity[r1]
- **No protein/CITE-seq layer** for this cohort[r1]

## Specificity & Pitfalls

- **Co-occurrence ≠ physical interaction**: Ro/e is an observed-over-expected count ratio across samples; a positive value means two states tend to be abundant in the same tumours, which is compatible with shared upstream drivers (antigen load, TME type) rather than direct crosstalk[r1]
- **Compartment must be specified**: the negative correlations (with TN/TEFF/CD4 CTL) are stated **for primary tumours**; the metastasis statement is a different claim (TEX mutually exclusive with TN/TEFF) — do not merge the two[r1]
- **Denominator sensitivity**: composition statistics depend on the CD4/CD8 partition and on the per-sample cell-yield threshold; small samples inflate apparent exclusion[r1]
- **A parallel, non-identical result exists in another pan-cancer atlas**: [[pan_cancer_t_cell_atlas_zheng2021]] reports a **correlated module** of the four Tex metaclusters + `IFNG+` Tfh/Th1 + `TNFRSF9+` Treg (18-TF/325-gene shared module), and reports TEX/Treg/TFH **negatively correlated with ZNF683+ Trm and GZMK+ Tem** — directionally concordant with this page's module but computed with a different statistic (correlation of module scores, not Ro/e) and a different clustering vocabulary — see [[pan_cancer_t_cell_atlas_zheng2021]], [[cd4_t_tfh_ifng_th1]], [[cd4_t_treg_tnfrsf9_activated_hivep1]] (additional cohort, direction retained, not a contradiction)[r1,r2]
- **Does not imply the module drives resistance**: the module is a compositional structure; the resistance claim belongs to [[tstr_state_immunotherapy_resistance_signature]] (which is a **TSTR** axis, not a TEX module axis)[r1]
- **Tumour vs metastasis is confounded with sampling**: the atlas has **no paired primary–metastatic data**, so "TEX enriched in metastases" is a between-patient comparison, not a within-patient transition[r1]

## References

- [r1] Chu, Y., et al. (2023). Pan-cancer T cell atlas links a cellular stress response state to immunotherapy resistance. Nature Medicine. 10.1038/s41591-023-02371-y | year: 2023 | if: 58.7 | weight: 57.2
- [r2] Zheng, L., et al. (2021). Pan-cancer single-cell landscape of tumor-infiltrating T cells. Science. 10.1126/science.abe6474 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Cohort frame: [[pan_cancer_t_cell_atlas_chu2023]]; integration stack: [[seurat_v4_rpca_pancancer_t_cell_integration]]
- Companion programmes from the same atlas: [[tstr_state_immunotherapy_resistance_signature]] (stress/IFN block), [[cd8_t_tex_tmb_msi_correlation]] (TEX ↔ TMB/MSI)
- Member states and their pages: [[cd8_t_exhausted_layn]] (TEX), [[cd4_t_treg_activated_tnfrsf4_18_9_tumor]] (activated tumour-enriched Treg, Chu Treg subcluster c2), [[cd4_t_tfh_ifng_th1]] (TFH/Th1 funnel terminus in the Zheng atlas)
- Directional concordance with a second pan-cancer atlas (Zheng 2021) is recorded in `Specificity & Pitfalls`; the statistics differ (Ro/e vs module-score correlation)[r1,r2]