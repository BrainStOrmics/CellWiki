---
id: skin_basal_keratinocyte_dual_differentiation_trajectories_irf1_sox9
type: feature
feature_kind: program
title: Basal Keratinocyte Dual Differentiation Trajectories — Lamellar-Body–High (IRF1; ABCA12/CKAP4/CLIP1/NIPAL4/SLC27A4/TGM1) vs LB-Low (SOX9)
aliases: [dual keratinocyte differentiation trajectories, lamellar body high trajectory, LB-high vs LB-low, IRF1 vs SOX9 differentiation axis]
modalities: [rna]
key_cells: [skin_keratinocyte_basal_undifferentiated, skin_fetal_epidermis_simple_keratin]
---

# Basal Keratinocyte Dual Differentiation Trajectories (IRF1 / Lamellar-Body vs SOX9)

> Epidermal basal keratinocytes exit the basal compartment along **two** distinct differentiation trajectories: a **lamellar-body–high** path marked by **`IRF1`** and a **lamellar-body–low** path marked by **`SOX9`**[r1].

## Composition / Mapping

### Trajectory 1 — Lamellar-body–high (IRF1-marked)
- **Axis marker**: `IRF1`[r1]
- **Lamellar-body / lipid-barrier gene set**: `ABCA12`, `CKAP4`, `CLIP1`, `NIPAL4`, `SLC27A4`, `TGM1`[r1]
- **Interpretation**: these are the **congenital-ichthyosis–associated** genes (harlequin ichthyosis `ABCA12`; `NIPAL4`, `SLC27A4`, `TGM1` in ARCI); i.e. the trajectory that builds the lamellar-body lipid envelope and whose failure produces ichthyosis[r1]
- **Trajectory inference**: PAGA / force-directed graph / Monocle ordering from the basal state[r1]

### Trajectory 2 — Lamellar-body–low (SOX9-marked)
- **Axis marker**: `SOX9`[r1]
- Lower/absent lamellar-body gene set, i.e. the barrier-envelope output is de-emphasised along this branch[r1]

### Developmental timing (fetal comparator, 7–10 PCW)
- First-trimester fetal epidermis expresses **simple-epithelium keratins `KRT8/18/19`** and shows little or no `LOR`/`FLG`/`IVL` and no congenital-ichthyosis genes → the lamellar-body / ichthyosis gene program only becomes detectable **after ~10 PCW**[r1]
- Hence the trajectory-1 gene set defines the **post-10-PCW** molecular onset window of the barrier program, which is where ichthyosis-onset genetics is argued to act[r1] (see [[skin_fetal_epidermis_simple_keratin]])

## Cross-modal Behavior

- **RNA (`10x Genomics 3' scRNA`)**: both trajectories resolved from the basal (undifferentiated) state, which is enriched in the **`CD49f-hi`** FACS gate (see [[skin_facs_epidermis_dermis_contiguous_gate_sort]])[r1]
- **Trajectory methods**: PAGA, force-directed graphs and Monocle; also reported as a branching structure from the undifferentiated basal cluster[r1]
- **No proteomic/chromatin validation reported** for this axis in the source study — it is an RNA + trajectory-inference claim[r1]

## Specificity & Pitfalls

- **`IRF1` is an interferon-response factor** — read it as the trajectory-axis marker here, not as evidence of an IFN-high tissue state; the lamellar-body gene set (`ABCA12/CKAP4/CLIP1/NIPAL4/SLC27A4/TGM1`) is the substantive content[r1]
- **Trajectory ≠ lineage proof**: pseudotime ordering shows transcriptional continuity, not clonal or lineage relationship; both branches were inferred from a single timepoint (adult) plus a restricted 7–10 PCW fetal comparator[r1]
- **Do not read `SOX9+` as a stem/progenitor label in this context** — it marks the LB-low differentiated branch in this framework[r1]
- **`NIPAL4` also appears in the inflammatory Differentiated KC\* state** (see [[skin_keratinocyte_differentiated_inflammatory_kc_star]]), so `NIPAL4+` alone does not identify the lamellar-body–high trajectory[r1]
- **Fetal absence ≠ disease irrelevance**: the fetal window is 7–10 PCW only; absence of ichthyosis genes before that time does not exclude earlier expression outside the sampled window[r1]
- **Branch assignment is sensitive to dropout** for a 6-gene set; aggregating a module score is preferable to any single gene (see [[scrna_10x_3p]])[r1]

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Registered context: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- Related states: [[skin_keratinocyte_basal_undifferentiated]] (trajectory origin), [[skin_keratinocyte_differentiated_inflammatory_kc_star]] (disease-expanded differentiated state), [[skin_fetal_epidermis_simple_keratin]] (pre-barrier fetal epidermis).
- Parallels the co-opted developmental-program theme ([[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]]) in the epithelial compartment, but this trajectory claim is independent of the Mac2/VE3 module.