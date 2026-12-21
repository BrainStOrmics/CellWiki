---
id: hnsc_caf_fap_pdpn_il1r1_mmp11_activated
type: cell_identity
granularity: cell_state
title: HNSCC Activated Cancer-Associated Fibroblast (FAP+ PDPN+ CTGF+ / CAF1)
aliases: [HNSCC CAF, CAF1, CAF2, CAF-1, CAF-2, pseudopodial cell, pseudopodial CAF, HNSCC FAP+ CAF, CAF_subpopul1, CAF_subpopul2, Cancer-associated fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [hnsc_myofibroblast_acta2_mylk_myl9, hnsc_resting_fibroblast_marker_depleted, mycaf_mmp11_tgfb_source, fibroblast]
core_signature:
  rna:
    pos: [FAP, PDPN, CCN2, MMP11, IL1R1, SPARC, FGF7, CAV1, VIM, THY1, TGFBR2, TGFBR3, JUN, FOS]
    neg: [EPCAM, PECAM1, PTPRC, CDH1]
  protein:
    pos: [FAP, PDPN]
    neg: [CD45, CD31, CD326]
---

# HNSCC Activated Cancer-Associated Fibroblast (FAP+ PDPN+ CTGF+ / CAF1)

> Tumor-activated fibroblast state of the head and neck squamous cell carcinoma ecosystem; core gate `FAP+ PDPN+ CTGF(CCN2)+`, with an intra-CAF **CAF1** sub-state (`JUN/FOS+ VIM+ THY1+ FGF7+ TGFBR2/3+ MMP11+ CAV1+ IL1R1+ SPARC+`). Sits in direct apposition to p-EMT-high malignant cells at the **invasive leading edge** and is the source of the ligand set driving the CAF → malignant p-EMT axis.

## Contexts

### Homo sapiens · Head and Neck (HNSCC / treatment-naïve primary)
- **RNA** (`full-length plate-based scRNA-seq`): +FAP[r1], +PDPN[r1], +CTGF(CCN2)[r1] — the CAF cluster's defining marker set within the ~1,500-cell fibroblast compartment; also enriched for **receptors, ligands and ECM genes**[r1]
- **RNA** (`CAF1 vs CAF2 intra-CAF split`): CAF1 = +JUN[r1], +FOS[r1], +VIM[r1], +THY1[r1], +FGF7[r1], +TGFBR2[r1], +TGFBR3[r1], +MMP11[r1], +CAV1[r1], +IL1R1[r1], +SPARC[r1] — the immediate-early (`JUN`/`FOS`) loading distinguishes CAF1 from CAF2[r1]
- **Ligand enrichment**: CAFs carry **significantly more CellPhoneDB-matched ligands** toward malignant cells than any other non-malignant compartment — incoming pairs `TGFB3–TGFBR2`, `FGF7–FGFR2`, `CXCL12–CXCR7` (see [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]])[r1]
- **Niche** (`IHC` on primary tumor nests): FAP+/PDPN+ CAFs sit **in direct apposition to p-EMT-high (PDPN/LAMC2/LAMB3/MMP10/TGFBI/ITGA5+) malignant cells at the tumor leading edge**; the p-EMT–CAF apposition is absent in tumors lacking the scRNA p-EMT program (see [[hnsc_malignant_pemt_leading_edge_iih_localization]])[r1]
- **Activation-state dependence** (`ex vivo`): **cultured primary HNSCC CAFs lose their activation markers and ligands and fail to induce p-EMT** in SCC9 cells — the activation state, not merely CAF presence, is required for the paracrine circuit[r1]
- **TCGA deconvolution**: the fibroblast compartment is the **direct source of the TCGA "mesenchymal" subtype signal** — mesenchymal-subtype tumors carry **~2.7-fold more fibroblasts** than basal (p<0.0001), and per-malignant-cell TCGA scoring assigns **zero malignant cells** to mesenchymal (see [[tcga_mesenchymal_subtype_caf_content_reassignment]])[r1]

### Homo sapiens · Lymph Node (HNSCC / nodal metastasis)
- **RNA** (`full-length scRNA-seq`, 5 matched primary/LN pairs): metastasized CAFs are **enriched for the CAF1 state** within the LN fibroblast pool (p<0.05 vs matched primary), together with [[hnsc_myofibroblast_acta2_mylk_myl9]] (see [[hnsc_site_of_biopsy_tme_compartment_differences]])[r1]
- **LN-elevated markers**: higher `IL1R1`, `MMP11`, `SPARC` in lymph-node metastasis CAFs than in primary-tumor CAFs[r1]
- **Spatial** (`IHC` on LN metastatic nests): p-EMT marker positivity is **periphery-restricted** and **ringed by CAFs**, mirroring the primary leading-edge architecture[r1]

## Distinguishing

- **vs [[hnsc_myofibroblast_acta2_mylk_myl9]]**: the myofibroblast is the contractile arm (`ACTA2`/`MYLK`/`MYL9`) and is a **separate** cluster in this dataset, not a subset of CAFs; the CAF is `FAP+/PDPN+/CTGF+` with receptor/ligand/ECM rather than sarcomeric loading[r1]. Note both share `PDPN`-family surface positivity in the same TME, so a `PDPN+` gate alone cannot separate them — pair with `-ACTA2/-MYLK/-MYL9`[r1].
- **vs [[hnsc_resting_fibroblast_marker_depleted]]**: the resting fibroblast is defined by **depletion of both the myofibroblast (ACTA2/MYLK/MYL9) and CAF (FAP/PDPN/CTGF) marker sets**; it is the quiescent baseline against which activation is scored[r1].
- **vs [[mycaf_mmp11_tgfb_source]] (PDAC)**: both are MMP11+ myofibroblastic-family CAFs, and both carry `MMP11` + `FAP`; but the PDAC page is defined by `COL1A1/COL1A2/TGFB1` with `CD138+ FAP^hi` mIHC and perineural invasion, whereas this HNSCC CAF1 is defined by `JUN/FOS` immediate-early loading + `FGF7/TGFBR2/TGFBR3/CAV1/IL1R1/SPARC` and leading-edge apposition. **Do not merge**: different KB anchors, different TME, different gates[r1].
- **vs [[fibroblast]] (generic lineage)**: retains the pan-fibroblast lineage markers and stays negative for `EPCAM`, `PECAM1`, `PTPRC`; distinguished by the activation marker set and the leading-edge niche[r1].
- **vs tumor-cell `PDPN`/`FAP` spillover**: p-EMT-high malignant cells are themselves `PDPN+` in this TME — a `PDPN+` cell must be assigned to CAF vs malignant by `-EPCAM/-CDH1/-KRT` + CNV calling, not by `PDPN` alone[r1].

## Annotation Pitfalls

- **`PDPN` is shared three ways in this TME**: p-EMT malignant cells, CAFs, and lymphatic endothelium. Never use `PDPN+` alone as a CAF gate — combine with `FAP+` and `-EPCAM/-CDH1`[r1].
- **CAF1 vs CAF2 is an intra-cluster split, not a second lineage**: the `JUN/FOS` immediate-early component of CAF1 is a **stress/IEG program** also recovered as a shared malignant program — non-malignant `JUN/FOS`-high CAF1 cells must not be read as doublets or as malignant spillover[r1].
- **`IL1R1`/`MMP11`/`SPARC` are site-of-biopsy variables, not cell-type identity genes**: quoting them as CAF markers conflates the **LN-enriched** signal (5 matched pairs) with the CAF identity signature[r1].
- **The CAF contribution to TCGA "mesenchymal" is a bulk-deconvolution inference**: the fibroblast-abundance finding comes from bulk TCGA sample deconvolution plus scRNA proportions, not from a direct cell-level mesenchymal assignment (per-malignant-cell scoring gives **zero** mesenchymal cells)[r1].
- **Only 10 of 18 tumors were deeply characterized**, and the LN-vs-primary comparison rests on **5 matched pairs**; site-of-biopsy claims are p<0.05 but small-n[r1].
- **Cultured CAFs are a negative control, not evidence of a stable CAF state**: losing activation markers in culture is the reason the authors argue activation state is inducible/transient, so do not treat cultured CAF transcriptomes as a reference profile[r1].
- **Plate-based full-length scRNA-seq, not droplet**: the study used full-length plate-based libraries with a retained set of ~5,902 cells (2,215 malignant / 3,363 non-malignant) — do not apply droplet-level detection thresholds (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]])[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`[r2]. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Ligand cache**: this CAF is the **ligand-supplying pole** of [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]] (`TGFB3`, `FGF7`, `CXCL12`); its target is the malignant [[epithelial_cell]] state carrying [[partial_emt_program_tgfbi_lamc2_mmp10]]. CAF abundance alone is **not** independently predictive of nodal metastasis — high-CAF + high-p-EMT is the cooperative high-propensity combination (see [[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **Why it matters at the atlas level**: this cluster is the reason the TCGA HNSCC "mesenchymal" subtype must be **reassigned** to non-malignant stroma rather than treated as a malignant program ([[tcga_mesenchymal_subtype_caf_content_reassignment]])[r1].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]]; site-of-biopsy composition shift: [[hnsc_site_of_biopsy_tme_compartment_differences]].
- **Cross-atlas mapping is a hypothesis, not an identity**: `CAF1` shares `MMP11`/`IL1R1`/`SPARC` with PDAC `mycaf_mmp11_tgfb_source`, but the gene sets do not otherwise overlap and no co-embedding was performed[r1].