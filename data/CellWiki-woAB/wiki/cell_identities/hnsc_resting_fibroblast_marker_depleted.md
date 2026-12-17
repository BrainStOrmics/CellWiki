---
id: hnsc_resting_fibroblast_marker_depleted
type: cell_identity
granularity: cell_state
title: HNSCC Resting Fibroblast (Depleted of Myofibroblast and CAF Marker Sets)
aliases: [HNSCC resting fibroblast, resting fibroblasts, quiescent fibroblast, Fibroblast_resting, marker-negative fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hnsc_caf_fap_pdpn_il1r1_mmp11_activated, hnsc_myofibroblast_acta2_mylk_myl9, fibroblast]
core_signature:
  rna:
    neg: [ACTA2, MYLK, MYL9, FAP, PDPN, CCN2]
---

# HNSCC Resting Fibroblast (Depleted of Myofibroblast and CAF Marker Sets)

> Quiescent stromal baseline of the head and neck squamous cell carcinoma ecosystem: a fibroblast subset **depleted of both the myofibroblast contractile set (`ACTA2`/`MYLK`/`MYL9`) and the CAF activation set (`FAP`/`PDPN`/`CTGF(CCN2)`)**. Its definitional role is to supply the **marker-negative pole** against which stromal activation is scored in the HNSCC TME.

## Contexts

### Homo sapiens · Head and Neck (HNSCC / treatment-naïve primary)
- **RNA** (`full-length plate-based scRNA-seq`): **depleted of the myofibroblast marker set** (`ACTA2`, `MYLK`, `MYL9`) **and of the CAF marker set** (`FAP`, `PDPN`, `CTGF(CCN2)`)[r1]
- **Compartment architecture**: the ~1,500-cell fibroblast compartment of this cohort resolves into **three** subsets — myofibroblasts, CAFs, and this resting population; the resting subset is the third pole, defined by **absence** rather than by a positive marker[r1]
- **Baseline role**: the two activation states are read as **departures from this baseline**; the resting subset is therefore the reference against which `CAF`-score and `myofibroblast`-score are computed, not an intermediate between them[r1]
- **Pan-TME context**: 8 reproducible non-malignant clusters were recovered across patients (T cells, B/plasma cells, macrophages, dendritic cells, mast cells, endothelial cells, fibroblasts, myocytes); the resting fibroblast is an intra-fibroblast subset of the fibroblast cluster[r1]

### Homo sapiens · Lymph Node (HNSCC / nodal metastasis)
- **RNA** (`full-length scRNA-seq`, 5 matched primary/LN pairs): the LN fibroblast pool shifts **toward myofibroblasts and CAF1** (p<0.05), i.e. **away from this resting baseline** — the metastatic stroma is the more activated, more myofibroblastic pole of the same compartment (see [[hnsc_site_of_biopsy_tme_compartment_differences]])[r1]
- **Caveat**: the composition comparison rests on **5 matched primary/LN pairs** out of 18 patients, of whom 10 tumors were deeply characterized[r1]

## Distinguishing

- **vs [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]**: the CAF is `FAP+/PDPN+/CTGF(CCN2)+` (with the CAF1 sub-state `JUN/FOS+ FGF7+ TGFBR2/3+ MMP11+ CAV1+ IL1R1+ SPARC+`) and apposes p-EMT malignant cells at the leading edge; this page is the **`FAP-/PDPN-/CTGF-`** pole[r1].
- **vs [[hnsc_myofibroblast_acta2_mylk_myl9]]**: the myofibroblast is `ACTA2+/MYLK+/MYL9+`; this page is the **`ACTA2-/MYLK-/MYL9-`** pole[r1].
- **vs [[fibroblast]] (generic lineage)**: still a fibroblast by lineage — it retains the pan-fibroblast identity and is negative for `EPCAM`/`PECAM1`/`PTPRC`; what it lacks is the **activation** program, not the fibroblast program[r1].
- **vs myocytes**: myocytes form a **separate** non-malignant cluster in this cohort (primary-tumor-only), not a resting-fibroblast variant[r1].
- **"Resting" here means marker-depleted, not proven quiescent**: the label is a transcriptome-level absence statement. The study contains no proliferation, ECM-turnover or lineage-tracing readout that would establish quiescence functionally[r1].

## Annotation Pitfalls

- **This identity is a negative definition — the weakest possible gate**: because the page is defined by the *absence* of `ACTA2/MYLK/MYL9` and `FAP/PDPN/CTGF`, any technical dropout of those genes pushes a cell toward it. In plate-based full-length scRNA-seq with modest per-cell depth, require that the activation genes be **confidently assayed** (detectable housekeeping/stromal genes present) before calling a cell "resting"[r1].
- **Do not treat "resting" as a distinct lineage**: it is one of three states of the same [[fibroblast]] compartment; no separate developmental origin is claimed[r1].
- **Do not use it as the negative control for other tumor types**: the marker sets are the ones this HNSCC cohort used for its myofibroblast/CAF split; other TMEs define the myCAF/iCAF split on different genes (cf. PDAC `mycaf_mmp11_tgfb_source`)[r1].
- **`PDPN`-negative must not be read as "not a CAF" outside this cohort**: `PDPN` is used here purely as one of the two CAF marker genes; in other contexts it marks p-EMT malignant cells and lymphatic endothelium[r1].
- **Small-n site comparison**: primary-vs-LN stromal composition is from 5 matched pairs, p<0.05; do not over-read effect size[r1].
- **No prognostic claim attaches to this subset**: fibroblast abundance (all three subsets combined) is **not** independently predictive of nodal metastasis; only the cooperative high-CAF + high-p-EMT state is (see [[pemt_score_nodal_metastasis_prognostic_axis]])[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`[r2]. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Three-pole fibroblast diagram of the HNSCC TME**: [[hnsc_myofibroblast_acta2_mylk_myl9]] (contractile, `ACTA2/MYLK/MYL9`) · [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]] (`FAP/PDPN/CTGF`, ligand-supplying) · **this page** (marker-depleted baseline)[r1].
- **Why the baseline matters for the "mesenchymal" reassignment**: the whole fibroblast compartment — including this resting subset — contributes to the bulk TCGA mesenchymal signal, which is driven by fibroblasts generally (~2.7-fold more fibroblasts in mesenchymal vs basal, p<0.0001) rather than by a malignant mesenchymal state ([[tcga_mesenchymal_subtype_caf_content_reassignment]])[r1].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]]; assay: [[scrna_full_length_hnscc_with_infercnv_malignant_calling]]; site-of-biopsy composition shift: [[hnsc_site_of_biopsy_tme_compartment_differences]].