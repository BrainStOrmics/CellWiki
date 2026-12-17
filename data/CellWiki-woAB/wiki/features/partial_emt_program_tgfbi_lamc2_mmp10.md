---
id: partial_emt_program_tgfbi_lamc2_mmp10
type: feature
feature_kind: program
title: p-EMT (Partial Epithelial-Mesenchymal Transition) Program — TGFBI+/LAMC2+/LAMB3+/MMP10+/ITGA5+/PDPN+/VIM+
aliases: [p-EMT, partial EMT, pEMT program, p-EMT program NMF cluster 3, p-EMThigh state]
modalities: [rna, protein, spatial]
key_cells: [hnsc_malignant_basal_subtype_pemt_high, hnsc_caf_fap_pdpn_il1r1_mmp11_activated]
---

# p-EMT (Partial Epithelial-Mesenchymal Transition) Program

> Malignant-cell-intrinsic **partial** EMT program of HNSCC: `TGFBI` (top gene, a TGFβ target) + laminins `LAMC2`/`LAMB3` + `MMP10` + `ITGA5` + `PDPN` + `VIM`, with the classical EMT transcription factors **complex-absent** and **epithelial identity retained**; the program is transient/metastable, TGFβ–TGFBI-dependent, and localized to the invasive leading edge.

## Composition / Mapping

- **Positive markers**: ECM remodellers — `MMP10` (MMP), `LAMC2`, `LAMB3` (laminins), `ITGA5` (integrin); plus `VIM`, `TGFBI` (**top gene**), `PDPN`[r1].
- **Complex-absent**: `ZEB1`, `ZEB2`, `TWIST1`, `TWIST2`, `SNAI1` — the canonical EMT transcription factors are not the drivers of this program[r1].
- **`SNAI2` caveat**: detected in ~70% of malignant cells but **varies across tumors, not across cells within a tumor** → it does not explain intra-tumoral p-EMT[r1].
- **Epithelial identity retained**: only part of the epithelial marker set is reduced; the program is explicitly *partial* and distinct from full mesenchymal / bulk EMT signatures[r1].
- **NMF origin**: identified as **cluster 3** of the 7 shared intra-tumoral malignant programs, derived by NMF over 60 gene signatures (see [[tumor_intrinsic_seven_shared_malignant_programs_nmf]])[r1].
- **Prevalence**: present in **7/10** deeply characterized tumors; **absent** in classical and atypical malignant subtypes[r1].
- **Anti-correlation**: negatively correlated with the epithelial differentiation program — p-EMT-high cells are differentiation-low[r1].

## Cross-modal Behavior

- **RNA (`full-length plate-based scRNA-seq`)**: defined at single-cell level inside inferred-CNV-malignant cells (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]])[r1].
- **Protein / in situ (`IHC`)**: PDPN, LAMC2, LAMB3, MMP10, TGFBI, ITGA5 confirmed in **p63+ tumor nests** at the tumor leading edge — absent in tumors that lack the scRNA p-EMT program (see [[hnsc_malignant_pemt_leading_edge_iih_localization]])[r1].
- **Spatial context**: p-EMT-high cells sit **in direct apposition to FAP+/PDPN+ CAFs** at the leading edge; in LN metastases, p-EMT markers localize to the **nest periphery**, surrounded by CAFs[r1].
- **Perturbation dynamics (SCC9)**: `p-EMThigh` cells are **more invasive and less proliferative**; high/low p-EMT states are **distinct at 4 h and 24 h but converge by day 4** → the state is **transient/metastable**, not a fixed lineage[r1].
- **Inducibility**: TGFβ induces a p-EMT-like program in SCC9 **within 4 h**, raising invasion and lowering proliferation; **TGFBI overexpression mimics** it and **TGFBI inactivation abrogates** the TGFβ response (see [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]])[r1].

## Specificity & Pitfalls

- **NOT classical EMT**: no ZEB/TWIST/SNAIL complex requirement and retained epithelial identity → do **not** collapse this program onto conventional EMT or mesenchymal signatures (those track CAF frequency; see [[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **Not a lineage**: transient/metastable state (converges by day 4 in vitro) — do not build a stable subtype identity from a single p-EMT-high scoring threshold[r1].
- **Program absence is not a negative for spread**: p-EMT is largely absent in classical and atypical subtypes, which nevertheless metastasize similarly → p-EMT cannot be the sole route to nodal spread[r1].
- **SNAI2 is a per-tumor, not per-cell, variable** — do not gate p-EMT on `SNAI2`[r1].
- **Causality caveat**: p-EMT may be a correlate rather than a cause of TME-mediated invasion; the causal argument rests on SCC9 TGFβ/TGFBI perturbation and ex-vivo CAF activation loss, **not** on in-vivo lineage tracing[r1]; TGFBI inactivation is an **in-vitro** sufficiency/necessity result only[r1].
- **Reporting depth caveat**: only 10/18 patients were deeply characterized, so prevalence estimates (7/10) apply to the deeply analyzed subset[r1].
- **Shared leading-edge marker `PDPN`** is expressed by both p-EMT malignant cells and CAFs — do not use `PDPN` alone to separate the two compartments (use p63+/epithelial markers vs FAP+/`COL1A1` stroma)[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41

## Notes

- Top gene `TGFBI` is both the transcriptional hallmark and the functionally required mediator of the TGFβ response[r1].
- Provisional co-key cell: [[hnsc_malignant_basal_subtype_pemt_high]] (malignant-intrinsic subtype whose top PCs are p-EMT anti-correlated with differentiation)[r1].
- Related pages: [[caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis]], [[hnsc_malignant_pemt_leading_edge_iih_localization]], [[tumor_intrinsic_seven_shared_malignant_programs_nmf]], [[pemt_score_nodal_metastasis_prognostic_axis]].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]].