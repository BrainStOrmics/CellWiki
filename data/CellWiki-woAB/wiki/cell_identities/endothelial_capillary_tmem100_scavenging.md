---
id: endothelial_capillary_tmem100_scavenging
type: cell_identity
granularity: cell_state
title: TMEM100+ Scavenging Capillary EC (E11-capillaries-TMEM100)
aliases: [E11-capillaries-TMEM100, E11_capillaries_TMEM100, cap-TMEM100, TMEM100+ capillary EC, lung scavenging capillary EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_vein_fabp4_mhc2, endothelial_hypoxia_mt1x_stress, endothelial_artery_col1a1_activated, endothelial_cell]
core_signature:
  rna:
    pos: [TMEM100, HPGD, PECAM1, CDH5, CLDN5, HLA-A, HLA-B, HLA-C]
    neg: [COL1A1, CXCR4, SELE, PROX1, PTPRC, EPCAM]
---

# TMEM100+ Scavenging Capillary EC (E11-capillaries-TMEM100)

> A **capillary EC state** defined by `+TMEM100/+HPGD` on a pan-endothelial backbone, carrying **complement genes and high MHC-I** (with only modest MHC-II) and resembling the **lung scavenging/oxygen-sensing capillary** endothelium. It is **normal-tissue–enriched and depleted in tumor (residual −12)**[r1].

## Contexts

### Homo sapiens · Pan-cancer solid tumors (pan-cancer TEC atlas)
- **RNA** (`scRNA-seq`, 10x, unsorted public compendium; 149,854 ECs / 723 T-NT samples / 19 cancers / 575 patients): +TMEM100[r1], +HPGD[r1], +PECAM1[r1], +CDH5[r1], +CLDN5[r1], +HLA-A[r1], +HLA-B[r1], +HLA-C[r1], -COL1A1[r1], -CXCR4[r1], -SELE[r1], -PROX1[r1], -PTPRC[r1], -EPCAM[r1]
- **Cluster identity**: `E11-capillaries-TMEM100` — one of three capillary subsets (`E11-TMEM100`, `E12-FABP4`, `E13-RGCC`) resolved by two-round clustering[r1]
- **Immune-modulatory program**: **complement genes** elevated, **MHC-I high** (`HLA-A/B/C`), **MHC-II only modest** — a contrast with the MHC-II-high venous states `E06`/`E07`/`E08`[r1]
- **Organ identity**: carries the **LUAD organ-specific capillary program (`TMEM100`, `FOXF1`)** — lung scavenging capillary-like; see [[organ_specific_ec_program_retention]][r1]
- **T/NT composition (`residual`)**: **−12**, i.e. **normal-tissue–enriched** and depleted NT→T; the capillary compartment as a whole shows the **largest NT→T drop** and the **sharpest cross-cancer transcriptome divergence** of all EC compartments[r1]
- **Sibling capillary states for contrast**: `E12-capillaries-FABP4` is **tumor-enriched** (BRCA) and `E13-capillaries-RGCC` is **strongly depleted (−17)** — so "capillary" is not a single T/NT behavior; each subset must be scored separately[r1]
- **Functional axes**: no extreme angiogenesis (tip pole) or adhesion (vein pole) score — E11 is a *differentiated capillary* state rather than a pole[r1]

## Distinguishing

- **vs [[endothelial_vein_fabp4_mhc2]]**: `E08-veins-FABP4` is a **venous** MHC-II-high NT-enriched subset; E11 is capillary, **MHC-I-high / MHC-II-modest**, and `+TMEM100/+HPGD`. Note the mirror-image case of `FABP4`: it marks NT-state veins (E08) but the **tumor-enriched** capillary state (E12)[r1].
- **vs [[endothelial_hypoxia_mt1x_stress]]**: E17 is `+MT1X/+MT1E/+MT2A` with the lowest angiogenesis (~0.058); E11's distinction is `TMEM100/HPGD` + complement/MHC-I, not metallothionein stress[r1].
- **vs [[endothelial_artery_col1a1_activated]]**: `COL1A1` marks the collagen-high arterial state; E11 is `-COL1A1` and capillary[r1].
- **vs pan-[[endothelial_cell]]**: shares the `PECAM1/CDH5/CLDN5` backbone; the capillary state definition is the `TMEM100/HPGD` scavenging program plus the complement/MHC-I module[r1].
- **vs lung scavenging capillary EC in normal lung atlases**: the program is *homologous* (TMEM100/HPGD-positive, lung capillary), but in this pan-cancer compendium it also appears outside LUAD — treat the "lung scavenging-capillary-like" label as a **program-level** match, not an organ-of-origin claim[r1].

## Annotation Pitfalls

- **`TMEM100` is not EC-exclusive**: it is expressed in lung capillary endothelium, in vascular smooth muscle in some contexts, and in a subset of epithelial/mesenchymal cells; gate on `+PECAM1/+CDH5/+CLDN5` with `-PTPRC/-EPCAM/-COL1A1`[r1].
- **`HPGD` is a prostaglandin-degrading enzyme** broadly expressed (lung, kidney, placenta); it is a *scavenging/catabolic* program marker, not a lineage marker[r1].
- **"MHC-I high" is common and not discriminating**: high MHC-I is shared with many EC states and with the post-TNT MHC-I/II induction reported in other atlases; the distinguishing combination is `TMEM100/HPGD` + complement + modest MHC-II[r1].
- **Capillaries are the most variable compartment**: the largest NT→T drop and the sharpest cross-cancer divergence means capillary-subset proportions are the most platform- and dissociation-sensitive readout in this atlas; residual integration bias is an acknowledged caveat[r1].
- **Two sibling capillaries go in opposite directions**: E12 (tumor-enriched) vs E13 (−17, strongly depleted) vs E11 (−12, depleted) — never collapse "capillaries" for a compositional claim[r1].
- **Organ-specific transcript left-overs**: because the capillary compartment retains organ programs (LUAD `TMEM100/FOXF1`), an unweighted pan-cancer capillary cluster can be an organ-proxy rather than a tumor state[r1].

## References

- [r1] Li, J., et al. (2024). Pan-cancer integrative analyses dissect the remodeling of endothelial cells in human cancers. National Science Review, nwae231. 10.1093/nsr/nwae231 | year: 2024 | if: 16.3 | weight: 15.3

## Notes

- `cell_state` child of [[endothelial_cell]] (`CL:0000115`); scavenging capillary state of the pan-cancer TEC taxonomy registered in [[pan_cancer_tec_atlas_li2024]].
- **Organ-program link**: the `TMEM100`/`FOXF1` lung capillary program is retained (but diminished) in tumors — see [[organ_specific_ec_program_retention]].
- **Not a clinical pole**: no survival/therapy-response association claimed; the atlas's clinical payload is carried by [[endothelial_tip_cxcr4_angiogenic]] and [[endothelial_vein_sele_proinflammatory]].
- **Open question**: whether tumor capillaries are lost by regression, by transdifferentiation into tip/vein states, or by dissociation bias — the atlas's compositional design cannot separate these.