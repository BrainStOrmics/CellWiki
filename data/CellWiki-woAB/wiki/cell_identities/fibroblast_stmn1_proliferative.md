---
id: fibroblast_stmn1_proliferative
type: cell_identity
granularity: cell_state
title: STMN1+ Proliferative Fibroblast (c17-STMN1)
aliases: [c17-STMN1, c17, STMN1+ fibroblast, Proliferating fibroblast, Cycling fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [mycaf_lrrc15_terminal]
core_signature:
  rna:
    pos: [STMN1, MKI67, TOP2A]
    neg: [EPCAM, PECAM1, PTPRC]
  protein:
    pos: [PDPN, PDGFRB]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [E2F1, MYC]
---

# STMN1+ Proliferative Fibroblast (c17-STMN1)

> Tissue-shared **cycling** fibroblast state, identified in the cross-tissue atlas as a distinct FC rather than an artifact of doublets; tumor-enriched and carrying WNT, glycolysis, hypoxia and tissue-remodeling programs[r1].

## Contexts

### Homo sapiens · Multi-tissue (Tumor)
- **RNA** (`10x scRNA`, 517 samples, 11 tissues, 269,899 cells): +STMN1[r1], +MKI67[r1], +TOP2A[r1], -EPCAM[r1], -PECAM1[r1], -PTPRC[r1]
- **Pathway scoring** (`progeny / AUCell`): `+prog:WNT`[r1], `+prog:glycolysis`[r1], `+prog:hypoxia`[r1], `+prog:tissue_remodeling`[r1]
- **Tissue distribution** (`Ro/e`): tissue-**shared** (not tissue-restricted) and enriched in tumor relative to healthy/adjacent-normal samples[r1]
- **Protein** (`mIHC`): +PDPN[r1], +PDGFRB[r1] with `-CD45/-CD31/-CD326` gating to exclude cycling immune, endothelial and epithelial cells[r1]

### Homo sapiens · Multi-tissue (Tumor / CM6 niche)
- **Spatial / Niche** (`Visium`, `NicheNet`): co-occurs with [[mycaf_lrrc15_terminal]] and SPP1+ tumor-associated macrophages inside [[fibroblast_cellular_module_cm6_immune_excluded]], the immune-excluded, matrix-remodeling module that carries the worst pan-cancer prognosis[r1]
- **Ligand input** (`NicheNet`): shares the c04/c11 environment dominated by **SPP1** as top macrophage-derived ligand and **TGFB1** as top generic myofibroblast stimulator[r1]

## Distinguishing

- **vs [[mycaf_lrrc15_terminal]]**: c04 has the terminal myofibroblast master regulons (SOX4, GLIS2, STAT2, CREB3L1, TEAD1) and `+LRRC15, +FAP, +COL10A1, +ADAM12`; c17 is distinguished by a proliferation program (`+STMN1, +MKI67, +TOP2A`) and can be found adjacent to, but is scored separately from, c04[r1].
- **vs cycling immune/endothelial/epithelial cells**: gate on `+PDPN/+PDGFRB` and `-PTPRC, -PECAM1, -EPCAM`; proliferation markers alone are never sufficient[r1].
- **vs doublets**: the atlas validates 20 FCs against ROGUE, SCCAF and alternative integrators (scVI, Harmony, Seurat), and c17 is a retained stable cluster rather than a doublet-driven artifact[r1].

## Annotation Pitfalls

- **Do not treat c17 as a lineage.** It is a *state* superimposed on other fibroblast identities: a proliferating PI16+ progenitor and a proliferating LRRC15+ myofibroblast will both land here. Removing c17 cells from an analysis (a common "cycling-cell removal" step) selectively depletes the tumor-compartment fibroblast pool and biases the progenitor/myofibroblast ratio[r1].
- **Proliferation scores inflate in tumor.** Because c17 is tumor-enriched, any "high-proliferation stroma" signature will correlate with malignancy; this is a composition effect as much as a per-cell effect[r1].
- **Glycolysis/hypoxia overlap.** c17 shares hypoxia and glycolytic scores with [[icaf_mmp1_inflammatory_myof]] (HIF1A regulon, `hi:HIF1A`), so pathway-level scoring alone cannot separate them — use `+MMP1/+ISG15` versus `+STMN1/+MKI67`[r1].
- **Lineage origin is not resolved.** Velocity/PAGA/CellRank place c17 outside the two canonical precursor streams to c04; it should not be inserted into the myofibroblast differentiation trajectory as an intermediate[r1].

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Part of the [[cross_tissue_human_fibroblast_atlas_gao2024]] context.
- Thin evidence base (single source): the marker set above beyond the paper's own markers (`STMN1`, and the WNT/glycolysis/hypoxia programs) is a generic cycling program and should be confirmed on new data before being treated as canonical.
- Related niche page: [[fibroblast_cellular_module_cm6_immune_excluded]].