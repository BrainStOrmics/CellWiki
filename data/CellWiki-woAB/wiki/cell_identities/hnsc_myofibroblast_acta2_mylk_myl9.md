---
id: hnsc_myofibroblast_acta2_mylk_myl9
type: cell_identity
granularity: cell_state
title: HNSCC Myofibroblast (ACTA2+ MYLK+ MYL9+)
aliases: [HNSCC myofibroblast, myofibroblasts, Myofibroblast_subpopul1, ACTA2+ myofibroblast, alpha-SMA+ myofibroblast]
cl_id: CL:0000186
parent: fibroblast
confused_with: [hnsc_caf_fap_pdpn_il1r1_mmp11_activated, hnsc_resting_fibroblast_marker_depleted, smooth_muscle_cell, pericyte, fibroblast]
core_signature:
  rna:
    pos: [ACTA2, MYLK, MYL9]
    neg: [FAP, PDPN, CCN2, EPCAM, PECAM1, PTPRC]
---

# HNSCC Myofibroblast (ACTA2+ MYLK+ MYL9+)

> Contractile stromal subset of the head and neck squamous cell carcinoma ecosystem: `ACTA2 (αSMA)+ MYLK+ MYL9+`. One of **three** distinct fibroblast subsets in the HNSCC TME (myofibroblast · CAF · resting fibroblast), expanded in lymph-node metastases together with the CAF1 state.

## Contexts

### Homo sapiens · Head and Neck (HNSCC / treatment-naïve primary)
- **RNA** (`full-length plate-based scRNA-seq`): +ACTA2[r1], +MYLK[r1], +MYL9[r1] — the **contractile** marker set defining this subset inside the ~1,500-cell fibroblast compartment (which resolves into myofibroblasts, CAFs and resting fibroblasts)[r1]
- **Marker polarity**: **depleted of the CAF set** (`FAP`, `PDPN`, `CTGF(CCN2)`) — the two activation poles are scored against the [[hnsc_resting_fibroblast_marker_depleted]] baseline rather than being nested[r1]
- **Compartment architecture**: 8 reproducible non-malignant clusters were recovered across patients (T cells, B/plasma cells, macrophages, dendritic cells, mast cells, endothelial cells, fibroblasts, myocytes); the myofibroblast is an intra-fibroblast subset, not a separate cluster at the 8-cluster level[r1]
- **Site-of-biopsy restriction of the related contractile compartment**: **myocytes are present only in primary tumors** (never in LN metastases) — a separate cluster from the myofibroblast; do not conflate the two `contractile`-labelled entities[r1]

### Homo sapiens · Lymph Node (HNSCC / nodal metastasis)
- **RNA** (`full-length scRNA-seq`, 5 matched primary/LN pairs): LN fibroblasts are **enriched for myofibroblasts and CAF1** (p<0.05), i.e. the metastatic stroma is **more myofibroblastic and more activated** than the matched primary stroma (see [[hnsc_site_of_biopsy_tme_compartment_differences]])[r1]
- **Caveat**: this enrichment is from **5 matched pairs** out of 18 patients, only 10 of which were deeply characterized[r1]

## Distinguishing

- **vs [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]]**: the CAF is `FAP+/PDPN+/CTGF(CCN2)+` with receptor/ligand/ECM loading and leading-edge apposition to p-EMT malignant cells; the myofibroblast is the `ACTA2/MYLK/MYL9` contractile arm. In this dataset they are **separate subsets**, so `ACTA2+` and `FAP+` should not be merged into a single "activated CAF" label[r1].
- **vs [[hnsc_resting_fibroblast_marker_depleted]]**: the resting fibroblast is defined as **depleted of both** the myofibroblast and CAF marker sets; it is the quiescent baseline, and `ACTA2/MYLK/MYL9` positivity is what lifts a fibroblast out of it[r1].
- **vs [[smooth_muscle_cell]]**: the myofibroblast carries the contractile module (`ACTA2/MYLK/MYL9`) but sits within the **fibroblast** compartment of this TME; the classical `MYH11`/`CNN1`-high mature SMC program and mural-cell markers are not the basis of this cluster's definition here, and the dataset does not report a separate VSMC cluster[r1]. Because `ACTA2` is shared by myofibroblast, myCAF and mural cells, a myofibroblast call in HNSCC must be `+MYLK/+MYL9` **and** within the fibroblast compartment (see [[smooth_muscle_cell]] for the three-way `ACTA2+` hazard in liver mesenchyme)[r1].
- **vs [[pericyte]]**: pericytes are `RGS5+/PDGFRB+/MCAM+` microvascular mural cells; this is a stromal (interstitial) contractile cell, and the pericytes are not part of the fibroblast compartment[r1].
- **vs [[mycaf_mmp11_tgfb_source]] (PDAC)**: the PDAC myCAF is an `MMP11+/COL1A1+/TGFB1+` matrix-remodelling state with `CD138+ FAP^hi` protein readout; the HNSCC myofibroblast is defined purely on the contractile triad in a **CAF-separate** cluster. **Do not merge**[r1].
- **vs "myocyte" (HNSCC, separate cluster)**: myocytes are a **primary-tumor-only** cluster in this dataset, distinct from the LN-enriched myofibroblast[r1].

## Annotation Pitfalls

- **`ACTA2` is not CAF-specific and not myofibroblast-specific**: it is shared with mural/smooth-muscle cells and with myCAF-like states in other tumor types. Score the **triad** (`ACTA2` + `MYLK` + `MYL9`) inside a fibroblast-gated compartment[r1].
- **Do not fold this cluster into the CAF label**: the three-subset fibroblast taxonomy (myofibroblast · CAF · resting) is the paper's own resolution; collapsing it back to "CAF" destroys the LN-enrichment contrast, which is reported for myofibroblasts *and* CAF1 jointly[r1].
- **`MYLK`/`MYL9` are not exclusively contractile-stromal**: both are broadly smooth-muscle/pericyte-adjacent genes; the informative contrast here is **relative to the resting fibroblast pole**, not absolute positivity[r1].
- **Enrichment direction is site-of-biopsy, not stage**: the LN enrichment is a comparison of matched primary vs LN samples (n=5 pairs), not a stage or outcome association — do not convert it into a prognostic claim. Prognostic claims in this study belong to the p-EMT score ([[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **No independent prognostic value claimed**: fibroblast abundance (of which this cluster is a component) is **not** independently predictive of nodal metastasis; only the cooperative high-CAF + high-p-EMT state is[r1].
- **Plate-based full-length scRNA-seq**: the study's platform is full-length plate-based, ~5,902 retained cells total (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]]); marker detection depth differs from droplet atlases[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000186`[r2]. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Three-pole fibroblast diagram of the HNSCC TME**: [[hnsc_myofibroblast_acta2_mylk_myl9]] (contractile) · [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]] (`FAP/PDPN/CTGF`, ligand-supplying) · [[hnsc_resting_fibroblast_marker_depleted]] (marker-depleted quiescent baseline)[r1].
- **Contributes to the TCGA "mesenchymal" signal** together with CAFs and myocytes: mesenchymal-subtype tumors have ~2.7-fold more fibroblasts (p<0.0001), and no malignant cell was assigned a mesenchymal TCGA identity — see [[tcga_mesenchymal_subtype_caf_content_reassignment]][r1].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]]; site-of-biopsy composition shift: [[hnsc_site_of_biopsy_tme_compartment_differences]].