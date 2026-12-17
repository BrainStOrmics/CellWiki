---
id: endothelial_artery_col1a1_activated
type: cell_identity
granularity: cell_state
title: COL1A1+ Collagen-High Artery EC (E16-arteries-COL1A1)
aliases: [E16-arteries-COL1A1, E16_arteries_COL1A1, art-COL1A1, COL1A1+ arterial EC, collagen-high artery EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_artery_clu_low_collagen, endothelial_capillary_tmem100_scavenging, endothelial_tip_cxcr4_angiogenic]
core_signature:
  rna:
    pos: [COL1A1, JAG1, EFNB2, HEY1, HES1, PECAM1, CDH5]
    neg: [CLU, CXCR4, SELE, PROX1, PTPRC, EPCAM]
---

# COL1A1+ Collagen-High Artery EC (E16-arteries-COL1A1)

> A **collagen-high arterial EC state** defined by `+COL1A1` on an arterial program (`+JAG1/+EFNB2/+HEY1/+HES1`) and a pan-endothelial backbone. It is the **tumor-enriched** member of the arterial pair and carries the **opposite collagen polarity** to `E15-arteries-CLU`, which is collagen-low and NT-enriched[r1].

## Contexts

### Homo sapiens · Pan-cancer solid tumors (pan-cancer TEC atlas)
- **RNA** (`scRNA-seq`, 10x, unsorted public compendium; 149,854 ECs / 723 T-NT samples / 19 cancers / 575 patients): +COL1A1[r1], +PECAM1[r1], +CDH5[r1], +CLDN5[r1], -CLU[r1], -CXCR4[r1], -SELE[r1], -PROX1[r1], -PTPRC[r1], -EPCAM[r1]
- **Conserved arterial morphogenesis program**: `JAG1`, `EFNB2`, `HEY1`, `HES1` — shared with the other arterial subsets, i.e. the arterial *lineage* program is retained in tumor whereas the collagen state is what differs between `E15`/`E16`[r1]
- **Cluster identity**: `E16-arteries-COL1A1` — the collagen-high member of the arterial pair with `E15-arteries-CLU` (collagen-low) and the stress arterial state `E14-arteries-DNAJB1`[r1]
- **T/NT composition**: **tumor-enriched** — one of the subsets (with the tip subsets, `E12-cap-FABP4`, and `E09`/`E10` veins) that gain in tumor, even though the **arterial compartment as a whole is depleted NT→T**[r1]
- **Axis relation**: arterial states sit at the **low** end of the angiogenesis AUCell axis (E15 is reported as lowest among arteries); collagen formation, by contrast, is broadly heightened in tumor across all four blood vascular compartments — see [[angiogenesis_collagen_formation_coupling]][r1]
- **Conserved tumor-up signature**: the pan-cancer TEC signature (7-gene conserved core `COL18A1, LAMA4, LAMB1, MARCKSL1, MMP2, NID1, RAB13`; top mean-rank gene `COL4A1`) is upregulated in **all four** blood vascular compartments including arteries — see [[pan_cancer_tec_signature]][r1]

## Distinguishing

- **vs [[endothelial_artery_clu_low_collagen]]**: the defining contrast — `E15` is **CLU-high / collagen-low / NT-enriched**, `E16` is **COL1A1-high / tumor-enriched**. Same arterial lineage program, opposite collagen polarity and opposite T/NT direction[r1].
- **vs [[endothelial_capillary_tmem100_scavenging]]**: E11 is capillary, `+TMEM100/+HPGD`, `-COL1A1`, NT-enriched; E16 is arterial, `COL1A1`-positive, tumor-enriched[r1].
- **vs [[endothelial_tip_cxcr4_angiogenic]]**: E02 is the angiogenesis pole with **basement-membrane `COL4A1`** and a `CXCR4/ACKR3/KDR` tip program; E16's collagen is **fibrillar `COL1A1`** on an arterial program (`JAG1/EFNB2/HEY1/HES1`)[r1].
- **vs the venous collagen states (`E09-veins-COL4A1`, `E10-veins-IGFBP5`)**: those are `COL4A1/COL4A2`-high venous subsets; E16 is arterial and `COL1A1`-driven[r1].
- **vs [[endothelial_vein_sele_proinflammatory]]**: E06 is the adhesion/ICB pole (`SELE/ICAM1/VCAM1`, MHC-II high); E16 has neither the adhesion module nor the MHC-II program[r1].

## Annotation Pitfalls

- **`COL1A1` is the signature transcript of fibroblasts**: a `COL1A1`-high cluster in tumor scRNA-seq is much more likely to be a fibroblast or myofibroblast; the EC call needs `+PECAM1/+CDH5/+CLDN5` and `-DCN/-LUM/-PDGFRB` before `COL1A1` can be read as an EC state (cf. [[mycaf_lrrc15_terminal]], [[fibroblast_col15a1_progenitor]])[r1].
- **EC-intrinsic fibrillar collagen is unusual**: `COL1A1` in an EC may reflect ambient/stromal contamination, doublets with fibroblasts, or genuine EC collagen synthesis — the atlas reports it as a *state* label, with no in-situ protein validation in this study[r1].
- **"Activated" is a state name, not a mechanism**: E16's activation program is defined by collagen + arterial morphogenesis genes; no activation/perturbation experiment was performed[r1].
- **Compartment-level claims contradict subset-level ones**: arteries fall NT→T overall while E16 rises — never substitute one for the other in a compositional statement[r1].
- **Arterial markers are shared across subsets**: `JAG1/EFNB2/HEY1/HES1` do **not** discriminate E15 from E16 — the `COL1A1` vs `CLU` axis does[r1].
- **Residual integration bias**: imbalanced per-cancer sample sizes and platform variability in rare-cell capture are acknowledged caveats; arterial ECs are rare (median EC abundance ~2.8% of TME, and arteries are a minority compartment), so residual effect sizes are rank-order evidence[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); collagen-high arterial state of the pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Paired contrast page**: [[endothelial_artery_clu_low_collagen]] (`E15`), the collagen-low/CLU-high counterpart.
- **Coupling context**: heightened collagen formation is conserved in tumor across all blood vascular compartments — [[angiogenesis_collagen_formation_coupling]]; the tumor-up ECM program is [[pan_cancer_tec_signature]].
- **Not a clinical pole**: no survival or therapy-response association claimed for E16 in this study.