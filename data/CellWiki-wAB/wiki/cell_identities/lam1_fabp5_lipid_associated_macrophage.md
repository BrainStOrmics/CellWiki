---
id: lam1_fabp5_lipid_associated_macrophage
type: cell_identity
granularity: cell_state
title: Lipid-Associated Macrophage LAM1 (FABP5+ TREM2+ APOE+ CCL18+; 30–40% of breast myeloid cells; lipid/fatty-acid metabolism; PD-L1/PD-L2 protein+)
aliases: [LAM1, LAM FABP5 (Wu 2021), myeloid cluster Mac FABP5/c1, FABP5+ lipid-associated macrophage]
cl_id: CL:0000235
parent: macrophage
confused_with: [lam2_apoe_lipid_associated_macrophage, macro_cxcl10_breast_tam_pdl1_tcell_colocalized, macro_pl2g7_egr2_egr3_m2_resident, macro_lyve1_resident]
core_signature:
  rna:
    pos: [FABP5, TREM2, APOE, CCL18]
    neg: [CXCL10, LAMP3]
  protein:
    pos: [CD274, PDCD1LG2]
---

# Lipid-Associated Macrophage LAM1 (FABP5+)

> A **newly described lipid-associated macrophage (LAM) state** of human breast cancer, resolved as myeloid cluster **Mac: FABP5/c1** in the Wu 2021 atlas[r1]. LAM1 and its sibling state LAM2 jointly account for **30–40% of all myeloid cells** in breast tumors and are defined by a `TREM2+ CCL18+` lipid/fatty-acid-metabolism program with **CITE-seq-confirmed PD-L1/PD-L2 protein**[r1]. LAM1 is the `FABP5`-anchored pole; it is **reduced in HER2+ tumors**, its signature **associates with worse survival in METABRIC**, and it is **spatially mutually exclusive with LAM2**[r1].

## Contexts

### Homo sapiens · Breast (Breast cancer / treatment-naïve primary)
- **RNA** (`10x Genomics Chromium 3' and 5' v2 scRNA-seq`; 26 treatment-naïve primary breast cancers — 11 ER+, 5 HER2+, 10 TNBC — plus 3 normal breast; 130,246 cells): +FABP5[r1], +TREM2[r1], +APOE[r1], +CCL18[r1]
- **Cluster identity**: myeloid cluster `Mac: FABP5/c1`; LAM1 + LAM2 together = **30–40% of the myeloid compartment**[r1]
- **Program**: `prog:lipid metabolism`, `prog:fatty-acid metabolism`, `prog:lipid-transport (APOE)`, `prog:TREM2 signaling`[r1]
- **Protein** (`CITE-seq`, TotalSeq-A, 157 antibodies on 4 tumors + anchor transfer to the full cohort): **PD-L1 (CD274)+ / PD-L2 (PDCD1LG2)+** on LAM cells[r1]
- **Subtype distribution**: **lower in HER2+ tumors**[r1]
- **Survival** (`METABRIC` deconvolution, CIBERSORTx/DWLS): the **LAM1 signature associates with worse survival**[r1]
- **Spatial** (`Visium ST`, 55 µm, 6 tumors + 2 TNBC, Stereoscope against subtype-matched references): LAM1 is localized to **invasive cancer regions**; it is **spatially mutually exclusive with LAM2** (modest **negative** correlation)[r1]
- **Composition class**: LAM-high composition is not a PAM50 surrogate; the ecotype framework driven by stromal/immune composition places LAM-rich tumors outside the simple luminal/basal dichotomy (see [[metabric_ecotype_cellular_composition_classes_e1_e9]])[r1]

### Homo sapiens · Breast (normal)
- **RNA** (`scRNA-seq`, 3 normal breast tissues): resident breast macrophages do not carry the full `TREM2/FABP5/CCL18` LAM program, but normal resident cells do display TME-like remodeling programs, so LAM polarity must be scored quantitatively, not by single-gene presence[r1]

## Distinguishing

- **vs [[lam2_apoe_lipid_associated_macrophage]]**: the two LAM states share `TREM2`, `APOE`, `FABP5` and `CCL18`, and are separated by their **dominant anchor gene** (`FABP5`-high here versus `APOE`-high there). Critically they are **spatially mutually exclusive** (negative correlation) and differ in T-cell association: LAM2 — not LAM1 — correlates with `CD4`/`CD8` co-localization and PD-L1–PD-1/PD-L2–PD-1 interaction potential[r1].
- **vs [[macro_cxcl10_breast_tam_pdl1_tcell_colocalized]]**: the CXCL10+ "M1-like" TAM is `CD274/PDCD1LG2`-high at the **RNA** level and spatially correlated with CD8 T cells; LAM1 is `TREM2/FABP5/CCL18`-high with **protein-level** PD-L1/PD-L2. Shared checkpoint ligands are **not** a merge criterion[r1].
- **vs [[macro_lyve1_resident]] / M2-like `SIGLEC1+` cluster (c5)**: the "M2-like" breast cluster is defined by `SIGLEC1`; LAM states are separated by `TREM2`-anchored lipid metabolism rather than by classic M2 markers. M1/M2 naming here is a **proxy** (see [[m1_m2_coexpression_caveat]])[r1].
- **vs [[dc_lamp3_mregdc_breast_pdl1_pdl2]]**: the `LAMP3`-high mature/mregDC (myeloid cluster DC: LAMP3/c0) is also `CD274/PDCD1LG2`-high, so `LAMP3` is a DC discriminator and a **negative** marker for LAM1 (`neg: LAMP3`); checkpoint-ligand expression cannot separate a LAM from a DC[r1].
- **vs monocyte-derived TAMs**: `S100A9+` (c8), `IL1B+` (c12) and `FCGR3A+` (c7) monocytes sit on a different axis (`S100A8/A9`, `VCAN`, `FCN1`); LAM1 is `CCL18+ TREM2+`[r1].

## Annotation Pitfalls

- **LAM1 vs LAM2 is a graded, not binary, split**: both share `TREM2`/`APOE`/`FABP5`/`CCL18`; the `FABP5`-high vs `APOE`-high anchor is the only discriminator reported. A `TREM2+`-only gate recovers **both** states and cannot separate them[r1].
- **Mutual spatial exclusivity forbids pooling**: LAM1 and LAM2 are negatively correlated in Visium, so summing them into a single "LAM score" destroys the spatial signal that distinguishes them[r1].
- **Survival association is signature-level, not causal**: the worse-survival association comes from **bulk deconvolution of the LAM1 signature in METABRIC**, i.e. a composition-level correlation, not a perturbation or a validated prognostic model[r1].
- **HER2+ depletion may be compositional**: with only 5 HER2+ tumors, "LAM1 lower in HER2+" is a small-group proportion claim; it should not be read as a HER2-specific suppression mechanism[r1].
- **Spatial resolution**: Visium spots are 55 µm and deconvolution (Stereoscope) assigns proportions, not single cells; "invasive-region localization" is a spot-proportion statement[r1].
- **Dissociation bias**: macrophages are retained well, but the atlas explicitly under-samples **adipocytes** — a caveat with direct bearing on a *lipid*-associated state, since adipose-rich regions are poorly captured[r1].
- **Cross-cohort naming**: `LAM` in liver/obesity literature is `TREM2+ CD9+` — cross-tissue equivalence for the breast LAM1 anchor is **not established** by this paper[r1].

## References

- [r1] Wu, S. Z., Al-Eryani, G., Roden, D. L., Junankar, S., Harvey, K., Andersson, A., ... & Swarbrick, A. (2021). A single-cell and spatially resolved atlas of human breast cancers. Nature Genetics, 53(9), 1334-1347. 10.1038/s41588-021-00911-1 | year: 2021 | if: 31.7 | weight: 29.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`. Modelled as a `cell_state` of [[macrophage]] (`parent: macrophage`).
- **Evidence stack**: 10x scRNA-seq (26 tumors) + CITE-seq protein (PD-L1/PD-L2) + Visium spatial deconvolution + METABRIC bulk validation[r1].
- Cohort context: [[wu2021_human_breast_cancer_sc_spatial_atlas]]. Sibling state: [[lam2_apoe_lipid_associated_macrophage]]. Composition classes: [[metabric_ecotype_cellular_composition_classes_e1_e9]].
- **Novelty note**: LAM states as a discrete PD-L1/PD-L2-protein-positive, lipid-metabolism macrophage compartment were **first reported in breast cancer** in this atlas[r1].