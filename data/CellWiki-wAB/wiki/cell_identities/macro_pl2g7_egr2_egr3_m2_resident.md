---
id: macro_pl2g7_egr2_egr3_m2_resident
type: cell_identity
granularity: cell_state
title: PLA2G7+ / EGR2+EGR3+ M2-Like Nerve Macrophage (Slow-Growth-Associated)
aliases: [Macrophage_PLA2G7, Macrophage_EGR2_EGR3, PLA2G7+ macrophage, EGR2+EGR3+ macrophage, M2-like nerve macrophage (vestibular schwannoma), M2_proxy CD163-high macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_lyve1_resident, macro_cxcl3_cxcl2_cxcl8_inflammatory, macro_cxcl10_tumor_restricted, macro_c1qc_phagocytic]
core_signature:
  rna:
    pos: [CD163, PLA2G7, EGR2, EGR3, CD68]
    neg: [CXCL2, CXCL3, CXCL8, MKI67]
  protein:
    pos: [CD68, CD163]
---

# PLA2G7+ / EGR2+EGR3+ M2-Like Nerve Macrophage (Slow-Growth-Associated)

> Two related **M2-like (CD163-high)** macrophage subgroups of the nerve/vestibular-schwannoma (VS) microenvironment[r1]: `Macrophage_PLA2G7`, which is the **pseudotime trajectory root** of VS macrophages, and `Macrophage_EGR2_EGR3`, which supplies **50% of slow-growing** versus **0% of fast-growing** VS macrophage cells[r1]. With [[macro_lyve1_resident]] (`Macrophage_LYVE1`; 60% of N1 and 70% of N2 nerve macrophages) they form the CD163-high homeostatic/slow-growth compartment[r1].

## Contexts

### Homo sapiens · Nerve / Cerebellopontine Angle (Vestibular Schwannoma / slow-growing)
- **RNA** (`10x Genomics Chromium 3' scRNA-seq`, 7 sporadic VS T1–T7 + 2 normal great auricular nerves N1/N2; 83,611 cells): +CD163[r1], +CD68[r1], +PLA2G7[r1], +EGR2[r1], +EGR3[r1], -MKI67[r1]
- **Subgroup structure** (18,396 macrophages, 16 clusters → 6 subgroups): `Macrophage_PLA2G7` and `Macrophage_EGR2_EGR3`, both assigned **M2-like** by a `CD163`-high proxy[r1]
- **Pseudotime trajectory** (`Monocle2`, root = normal nerve): `Macrophage_PLA2G7` is the **trajectory root** of the VS macrophage tree[r1]
- **Growth association**: `Macrophage_EGR2_EGR3` = **50% of slow-growing vs 0% of fast-growing** VS macrophage cells (fast growth defined as >2 mm/yr; 19 fast, 25 slow of 44 bulk-annotated cases; scRNA growth labels from clinical follow-up 16.8 ± 4.04 months)[r1]
- **Normal nerve reference**: `Macrophage_LYVE1` — the third CD163-high/M2-proxy member — accounts for **N1 60% / N2 70%** of nerve macrophage cells[r1]
- **Program / GO**: the M2-proxy subgroups carry the homeostatic/alternative-activation programme; no M1-like defence/inflammatory GO enrichment (contrast `Macrophage_CXCL3_CXCL2_CXCL8`)[r1]
- **Protein**: no protein-level validation for these subgroups — the mIF arm targeted VEGFA/HIF-1α/S100B/SOX9/DPT (see [[mihc_codex]])[r1]

### Homo sapiens · Nerve (Vestibular Schwannoma / fast-growing substate)
- **RNA** (`scRNA`, fast-growth tumors): *inherits Vestibular Schwannoma (slow-growing)* — `Macrophage_EGR2_EGR3` drops to **0%** of macrophage cells[r1]; the M2-proxy compartment is instead represented by `Macrophage_PLA2G7`, `Macrophage_LYVE1` and proliferating macrophages (T3/T7)[r1]
- **Null result**: **no significant M1/M2 macrophage proportion difference between slow- and fast-growing VS**, and **no correlation between growth rate and classic macrophage markers (`CD68`, `CD163`, GM-CSF)**[r1]

## Distinguishing

- **vs [[macro_lyve1_resident]]**: `Macrophage_LYVE1` is `LYVE1/FOLR2`-high and is the **normal-nerve-dominant** homeostatic resident (N1 60%, N2 70%)[r1]; the `EGR2/EGR3` and `PLA2G7` subgroups are the **tumor-expanded** M2-proxy states on the same CD163-high axis[r1]. Their relative weights differ by compartment, not their polarization label.
- **vs [[macro_cxcl3_cxcl2_cxcl8_inflammatory]]**: the M1-like growth-associated counterpart (`S100A8/A9`, `HMOX1`, `CXCL2/3/8`) is **fast ≈90% vs slow 10%**[r1] — the exact mirror image of `Macrophage_EGR2_EGR3` (slow 50% vs fast 0%)[r1].
- **vs [[macro_cxcl10_tumor_restricted]]**: `Macrophage_CXCL10` is `IL1A`-high/`CD163`-low and is a **single-patient (T2)**, cystic-associated cluster[r1]; the states here are CD163-high and cohort-wide.
- **vs [[macro_c1qc_phagocytic]]**: `C1QC+` phagocytic TAMs are the pan-cancer phagocytosis pole and score **low** on canonical M2 genes despite carrying `CD163`/`MRC1` — see [[m1_m2_coexpression_caveat]]; do not equate `CD163-high` with an M2 programme[r1].
- **vs [[monocyte]]**: monocytes (`S100A8/A9/VCAN/FCN1`-high) are a separate cluster family in this cohort and are not part of the CD163-high compartment[r1].

## Annotation Pitfalls

- **`CD163` is not an M2 readout**: the M1/M2 assignment is an `IL1A` (M1) vs `CD163` (M2) proxy only, with no functional polarization assay[r1]; in vivo M1 and M2 signatures co-express within the same TAM clusters — see [[m1_m2_coexpression_caveat]].
- **A "slow-growth marker" is not a validated biomarker**: `Macrophage_EGR2_EGR3` at 50% vs 0% comes from a **7-tumor** scRNA cohort with per-patient proportion heterogeneity; the bulk growth model was built without it (see [[vs_growth_rate_bulk_deconvolution_signature]])[r1].
- **No global M1/M2 shift**: despite the reciprocal EGR2/EGR3 vs CXCL2/3/8 numbers, **no significant difference in overall M1/M2 proportion** was found between slow- and fast-growing VS[r1] — subgroup-level states, not an M1/M2 ratio, carry the association.
- **Contradiction with prior VS literature**: no correlation was found between growth rate and **`CD68`, `CD163`, GM-CSF**, contradicting earlier VS reports — logged in `contradictions.md`[r1].
- **Pseudotime root ≠ origin**: `Macrophage_PLA2G7` being the Monocle2 root places it at the start of the inferred VS macrophage ordering; it is an ordering statement, not lineage tracing (the root was set from normal nerve)[r1].
- **Small normal-nerve arm**: N1/N2 are 2 isolated great auricular nerves, vulnerable to differential dissociation survivability, so the "normal-nerve-dominant" claim for [[macro_lyve1_resident]] has a weak denominator[r1].

## References

- [r1] Huo, Z., et al. (2024). Single-cell transcriptomes reveal the heterogeneity and microenvironment of vestibular schwannoma. Neuro-Oncology, 26(3), 444-457. 10.1093/neuonc/noad201 | year: 2024 | if: 16.4 | weight: 15.4

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`); two VS subgroups (`PLA2G7`, `EGR2_EGR3`) are merged here because they occupy the same CD163-high/M2-proxy, slow-growth-associated position, with `Macrophage_PLA2G7` being the trajectory root.
- **Synthesis position**: the CD163-high compartment across the nerve→VS axis is `[[macro_lyve1_resident]]` (normal nerve) → `Macrophage_PLA2G7` (root) → `Macrophage_EGR2_EGR3` (slow-growth pole); the opposing pole is [[macro_cxcl3_cxcl2_cxcl8_inflammatory]].
- **Cohort context**: [[vestibular_schwannoma_sporadic_cohort_huo2024]]; the M2-pole contrast is used in [[m1_m2_coexpression_caveat]].
- If a later source resolves `PLA2G7` and `EGR2/EGR3` functionally (e.g. distinct lipid-metabolism vs axon-guidance programmes), split this page into two `cell_state` entries.