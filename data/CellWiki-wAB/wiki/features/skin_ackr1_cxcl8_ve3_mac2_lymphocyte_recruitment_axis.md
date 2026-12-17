---
id: skin_ackr1_cxcl8_ve3_mac2_lymphocyte_recruitment_axis
type: feature
feature_kind: spatial_niche
title: VE3–Mac2–Lymphocyte Recruitment Axis (ACKR1 on VE3 ↔ CXCL8/IL-8 on Mac2; CellPhoneDB-predicted, confirmed in situ by F13A+/ACKR1+/CD31+ apposition)
aliases: [VE3–Mac2 axis, ACKR1–CXCL8 axis, ACKR1–IL8 axis, perivascular macrophage–venule niche, dermal lymphocyte recruitment niche]
modalities: [rna, spatial, protein]
key_cells: [endothelial_ackr1_hev_like, skin_macrophage_f13a1_nr4a1_mac2_lesional, skin_fetal_ve_developmental_endothelium]
---

# VE3–Mac2–Lymphocyte Recruitment Axis

> A predicted-then-visualised paracrine niche in inflamed human skin: **VE3** (ACKR1-hi post-capillary venular / HEV-like EC) and **Mac2** (`F13A1+`) sit in close apposition and jointly predict **lymphocyte recruitment**, with `ACKR1` (VE3) paired to `CXCL8`/IL-8 (Mac2) in CellPhoneDB inference[r1].

## Composition / Mapping

- **Ligand–receptor call**: **`ACKR1` (VE3) ↔ `CXCL8`/IL-8 (Mac2)** is the lead predicted pairing[r1]; ACKR1 is a promiscuous chemokine sink/receptor for inflammatory CC/CXC chemokines (including IL-8), and CXCL8 is the canonical neutrophil/lymphocyte-attracting output of the Mac2 module[r1]
- **Directional claim**: CellPhoneDB predicts **enhanced VE3–Mac2–lymphocyte interactions in AD and psoriasis** versus healthy skin, i.e. the niche is disease-amplified[r1]
- **Partner states**: [[endothelial_ackr1_hev_like]] (the VE3 program: `ACKR1-hi SNCG+ IL6+ IL33+ SELE+ ICAM1+`, ~2% of skin ECs) + [[skin_macrophage_f13a1_nr4a1_mac2_lesional]] (Mac2: `F13A1+ NR4A1+ NR4A2+ KLF4+`)[r1]
- **Upstream of the axis**: both partners carry the co-opted developmental module (stress / chemotaxis / angiogenesis / leukocyte adhesion) — see [[skin_coopted_developmental_program_mac2_ve3_leukocyte_migration]][r1]

## Cross-modal Behavior

- **In-silico (`CellPhoneDB`)**: ligand–receptor inference over the 34-state atlas predicts the enhanced VE3–Mac2–lymphocyte interactome in AD and psoriasis[r1]
- **In situ (`IHC` / whole-mount immunofluorescence)**: **close apposition of `F13A+` (Mac2), `ACKR1+` (VE3) and `CD31+` (endothelium)** is directly observed in AD and psoriasis lesional tissue[r1] — the key validation that the two predicted partners are physically adjacent rather than merely co-present in the same biopsy
- **Protein validation of each partner separately**: `F13A` IHC for Mac2; `ACKR1` IHC for VE3 (AD p=3.0e-5; psoriasis p=2.4e-13 vs healthy)[r1]
- **Developmental counterpart**: fetal skin vascular endothelium aligns with adult VE3 and expresses leukocyte adhesion/trafficking genes (see [[skin_fetal_ve_developmental_endothelium]]), so the same niche architecture has a first-trimester antecedent[r1]

## Specificity & Pitfalls

- **Ligand–receptor inference is a prediction, not a demonstration**: no blocking antibody, no `ACKR1`/`CXCL8` perturbation, and no functional lymphocyte-adhesion assay in human skin is reported; the evidence chain is CellPhoneDB → spatial apposition[r1]
- **Apposition is necessary but not sufficient**: `<µm` proximity of F13A+ / ACKR1+ / CD31+ cells does not by itself prove that a lymphocyte is being recruited *by that pair*; the recruited lymphocyte population was inferred from predicted interactions, not counted in a targeted manner at the apposition site[r1]
- **`ACKR1` is also `DARC`**: antibody and gene labels describe the same molecule; do not treat them as two markers[r1]
- **`ACKR1` dropout is appreciable in 10x 3' scRNA-seq** — gate on the broader VE3 panel (`SNCG`, `IL6`, `IL33`, `SELE`, `ICAM1`) rather than `ACKR1` alone, and confirm with `ACKR1`/`DARC` IHC[r1]
- **The axis does not carry the whole disease signal**: Mac2 and VE3 are the only states enriched for these migration programs in this atlas, but their CellPhoneDB interactome includes many additional partners; `ACKR1–CXCL8` is the lead pairing, not the only one[r1]
- **Sampling caveat**: interfollicular mammoplasty skin to the top reticular dermis only — deeper dermal venular beds were not profiled (see [[skin_mammoplasty_top_reticular_dermis_sampling_caveat]])[r1]

## References

- [r1] Reynolds, G., Vegh, P., Fletcher, J., Poyner, E. F. M., Stephenson, E., Goh, I., ... & Haniffa, M. (2021). Developmental cell programs are co-opted in inflammatory skin disease. Science, 371(6527), eaba6500. 10.1126/science.aba6500 | year: 2021 | if: 44.7 | weight: 42.2

## Notes

- Registered context: [[reynolds2021_adult_fetal_human_skin_inflammatory_disease_atlas]].
- Clinical coupling of the same two states: [[skin_disease_resolution_mac2_ve3_methotrexate_tracking]].
- Conceptually parallel to [[endothelial_ackr1_hev_like]] (ACKR1+ venule) but a distinct tissue/mechanism claim — the skin niche is defined by its **myeloid partner**, not by the EC subset alone.