---
id: caf_to_malignant_pemt_tgfb3_fgf7_cxcl12_paracrine_axis
type: feature
feature_kind: spatial_niche
title: CAF → Malignant p-EMT Paracrine Axis (TGFB3–TGFBR2, FGF7–FGFR2, CXCL12–CXCR7) — TGFβ-TGFBI-Dependent Leading-Edge Invasion Circuit
aliases: [CAF to p-EMT axis, CAF–p-EMT paracrine circuit, TGFB3-FGF7-CXCL12 axis, CAF-derived p-EMT induction]
modalities: [rna, protein, spatial]
key_cells: [hnsc_caf_fap_pdpn_il1r1_mmp11_activated, hnsc_malignant_basal_subtype_pemt_high]
---

# CAF → Malignant p-EMT Paracrine Axis

> Leading-edge circuit in which **activated CAFs supply the ligands** and **malignant cells receive them to acquire p-EMT**: CellPhoneDB-predicted incoming pairs **TGFB3–TGFBR2, FGF7–FGFR2, CXCL12–CXCR7**, functionally gated on **TGFβ → TGFBI** in the malignant cell.

## Composition / Mapping

- **CAF → malignant ligand–receptor pairs (predicted incoming to malignant cells)**: `TGFB3–TGFBR2`, `FGF7–FGFR2`, `CXCL12–CXCR7`[r1].
- **CAF ligand side**: CAFs carry **significantly more matched ligands than any other TME compartment** (receptors, ligands, ECM genes)[r1]; the CAF1 state additionally carries `FGF7`, `TGFBR2`, `TGFBR3` (see [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]])[r1].
- **Malignant receiver side**: p-EMT program (`TGFBI`, `LAMC2`, `LAMB3`, `MMP10`, `ITGA5`, `PDPN`, `VIM`) — see [[partial_emt_program_tgfbi_lamc2_mmp10]][r1].
- **Core mediator**: `TGFBI` — the top p-EMT gene and a TGFβ target; required for the TGFβ response[r1].
- **Spatial niche**: p-EMT-high malignant cells lie **in direct apposition to FAP+/PDPN+ CAFs** at the tumor leading edge; in LN metastases the same pairing appears at the **nest periphery** (see [[hnsc_malignant_pemt_leading_edge_iih_localization]])[r1].

## Cross-modal Behavior

- **RNA (`full-length plate-based scRNA-seq`)**: ligand/receptor pairing inferred by CellPhoneDB on malignant vs non-malignant clusters; CAFs top-ranked as ligand carriers (see [[scrna_full_length_hnscc_with_infercnv_malignant_calling]])[r1].
- **Protein / in situ (`IHC`)**: p-EMT marker proteins (PDPN, LAMC2, LAMB3, MMP10, TGFBI, ITGA5) in p63+ nests at the leading edge, adjacent to CAFs[r1].
- **Functional (SCC9 in vitro)**: **TGFβ induces a p-EMT-like program within 4 h**, **increasing invasion and reducing proliferation**[r1].
  - **TGFBI overexpression mimics** the TGFβ-induced p-EMT[r1].
  - **TGFBI inactivation abrogates** the TGFβ response[r1].
- **CAF activation state is required**: **cultured primary CAFs lose activation markers/ligands and fail to induce p-EMT** → the ligand-releasing activation state, not mere fibroblast presence, is necessary[r1].

## Specificity & Pitfalls

- **Not a mere "fibroblast abundance" effect**: CAF **activation state** is required; cultured primary CAFs (de-activated) fail to induce p-EMT[r1]. This is consistent with CAF abundance alone not being independently predictive of nodal metastasis ([[pemt_score_nodal_metastasis_prognostic_axis]])[r1].
- **Ligand–receptor pairs are computational predictions** (CellPhoneDB) — the functional evidence supports the **TGFβ/TGFBI** arm specifically; the `FGF7–FGFR2` and `CXCL12–CXCR7` arms remain **untested** in this study[r1].
- **Causality is in-vitro only**: TGFBI sufficiency/necessity was shown in SCC9 cells; no in-vivo lineage tracing or CAF-specific ligand knockout was performed[r1].
- **Do not read the axis as bidirectional**: the reported direction is CAF → malignant (incoming predictions to malignant cells); malignant-to-CAF feedback was not established[r1].
- **`PDPN` is shared** between p-EMT malignant cells and CAFs at the same niche — compartment assignment requires p63/epithelial vs FAP/`COL1A1` markers[r1].
- **TME-restricted**: the circuit is defined for the primary leading edge; the LN metastasis counterpart is spatial (periphery-only p-EMT markers surrounded by CAFs) rather than functionally tested[r1].

## References

- [r1] Puram, S. V., Tirosh, I., Parikh, A. S., Patel, A. P., Yizhak, K., Gillespie, S., ... & Bernstein, B. E. (2017). Single-cell transcriptomic analysis of primary and metastatic tumor ecosystems in head and neck cancer. Cell, 171(7), 1611-1624. 10.1016/j.cell.2017.10.044 | year: 2017 | if: 45.5 | weight: 41

## Notes

- The axis is the mechanistic link between [[hnsc_caf_fap_pdpn_il1r1_mmp11_activated]] (ligand source) and [[hnsc_malignant_basal_subtype_pemt_high]] / [[partial_emt_program_tgfbi_lamc2_mmp10]] (receiver program)[r1].
- CXCL12–CXCR7 is a notable pairing here: CXCL12 is the canonical CAF chemokine and CXCR7 (ACKR3) is a scavenging/atypical receptor on malignant cells[r1].
- Cohort context: [[hnsc_head_and_neck_squamous_carcinoma_puram2017]].