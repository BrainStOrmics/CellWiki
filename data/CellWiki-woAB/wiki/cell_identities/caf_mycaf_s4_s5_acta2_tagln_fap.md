---
id: caf_mycaf_s4_s5_acta2_tagln_fap
type: cell_identity
granularity: cell_state
title: Myofibroblastic CAF (s4/s5) — ACTA2 (αSMA)+ TAGLN+ FAP+ COL1A1+; ECM pathways; invasive-region-enriched; s5 carries pancreatic myCAF signature
aliases: [CAF s4, CAF s5, myCAF (Wu 2021), myofibroblastic CAF, αSMA+ CAF, ACTA2+ CAF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [caf_msc_like_icaf_s1_aldh1a1_cxcl12, pvl_perivascular_like_mcam_cd146_pdgfrb, smooth_muscle_cell, pericyte]
core_signature:
  rna:
    pos: [ACTA2, TAGLN, FAP, COL1A1]
    neg: [LEPR, C3, MCAM]
  protein:
    pos: [ACTA2]
---

# Myofibroblastic CAF (s4/s5)

> The **myofibroblastic (myCAF)** arm of the breast-cancer CAF continuum, resolved as states **s4 and s5** of the Wu 2021 five-state CAF taxonomy[r1]. Defined by **`ACTA2 (αSMA)+ TAGLN+ FAP+ COL1A1+`** on the `PDGFRA+ COL1A1+` CAF backbone, it is **ECM-pathway-enriched** and — unlike the dispersed MSC-like iCAF state s1 — **enriched in invasive cancer regions** by spatial deconvolution[r1]. MyCAF abundance **correlates with CD8+ T-cell infiltration**[r1], and the **s5** state additionally **carries the pancreatic myCAF signature**[r1].

## Contexts

### Homo sapiens · Breast (Breast cancer / treatment-naïve primary)
- **RNA** (`10x Genomics Chromium 3' and 5' v2 scRNA-seq`; 26 treatment-naïve primary breast cancers — 11 ER+, 5 HER2+, 10 TNBC — plus 3 normal breast; 130,246 cells): +ACTA2 (αSMA)[r1], +TAGLN[r1], +FAP[r1], +COL1A1[r1]
- **Cluster identity**: CAF states **s4** and **s5** of five (`s1`–`s5`, pseudotime-ordered); CAF lineage gating is `PDGFRA+ COL1A1+`[r1]
- **State placement**: **myCAF-like** pole; `s1` = MSC-like iCAF ([[caf_msc_like_icaf_s1_aldh1a1_cxcl12]]), `s2` = intermediate iCAF-like; **s5 carries the pancreatic myCAF signature**[r1]
- **Program**: `prog:ECM organization / collagen fibril assembly`, `prog:myofibroblast contraction (ACTA2, TAGLN)`, `prog:FAP+ activated-stroma`[r1]
- **Spatial** (`Visium ST`, 55 µm spots, 6 tumors + 2 TNBC, Stereoscope against subtype-matched references): **enriched in invasive cancer regions**; the inverse of s1's dispersed pattern[r1]
- **Immune coupling**: myCAF abundance **correlates with CD8+ T-cell infiltration**[r1]
- **Ligand–receptor pairs reported across the CAF–lymphocyte axis**: `CXCL12`/`CXCL14`–`CXCR4`, `CXCL10`–`CXCR3`, `TGFB1`/`TGFB3`–`TGFBR2`, `LTB`–`LTBR`, `TNFSF14`–`LTBR`, `LTB`–`CD40`, `VTCN1(B7H4)`–`BTLA`[r1]
- **Conservation**: myCAF states (s4/s5) are **conserved across clinical subtypes** and are also found in **normal breast tissue** — a resident-like rather than strictly tumor-emergent program[r1]
- **Absent apCAF**: no distinct **apCAF** signature was found; `CD74`, `CLU` and `CAV1` are **broadly stromal** and do not define a separate antigen-presenting CAF state[r1]
- **Composition class**: the highest-proliferation/poor-prognosis composition classes (E3 basal/cycling) are dominated by neoplastic states rather than stroma; stromal-state composition (including myCAF) instead defines the mesenchymal-enriched E2 class (see [[metabric_ecotype_cellular_composition_classes_e1_e9]])[r1]

### Homo sapiens · Breast (normal)
- **RNA** (`scRNA-seq`, 3 normal breast tissues): myCAF-like states are present in normal breast, and normal resident stromal cells show TME-like remodeling programs — so `αSMA+` alone does not indicate malignancy[r1]

## Distinguishing

- **vs [[caf_msc_like_icaf_s1_aldh1a1_cxcl12]]**: s1 is `ALDH1A1+ KLF4+ LEPR+ CXCL12+ C3+` with complement/chemoattraction and **dispersed** localization; s4/s5 are `ACTA2+ TAGLN+ FAP+` with **ECM** programs and **invasive-region enrichment**[r1]. `ACTA2` is the primary separating axis; `FAP` is **not** (both arms can express it)[r1].
- **vs [[pvl_perivascular_like_mcam_cd146_pdgfrb]]**: PVL are `MCAM(CD146)+ ACTA2+ PDGFRB+`; **PVL state s3 is a contractile `MYH11+ ACTA2+` smooth-muscle state historically mis-assigned as CAF by αSMA IHC**[r1]. Any `ACTA2`-only gate conflates myCAF with PVL s3 — require `-MCAM -MYH11` and `+PDGFRA`.
- **vs [[smooth_muscle_cell]] / [[pericyte]]**: mural cells are `MYH11+ RGS5+ MCAM+`; myCAF are `COL1A1-hi PDGFRA+ FAP+`[r1].
- **vs s2 (intermediate iCAF-like)**: s2 sits between the iCAF and myCAF poles along the same pseudotime; do not treat s2 as a third biology[r1].
- **vs "apCAF"**: there is **no** discrete apCAF state in this atlas — `CD74`/`CLU`/`CAV1` are broad stromal markers, so an "apCAF" call built on them would be a marker artefact[r1].

## Annotation Pitfalls

- **αSMA IHC systematically over-calls myCAF**: because PVL s3 smooth-muscle cells are `ACTA2+`, IHC/in-situ αSMA cannot be used as a myCAF definition; the scRNA-derived states used `PDGFRA/COL1A1` positivity plus `MCAM/MYH11` exclusion[r1].
- **s4 vs s5 are not resolved by `ACTA2`/`TAGLN`/`FAP`**: both are myCAF-like; the published discriminator is that **s5 additionally carries the pancreatic myCAF signature** — a cross-tissue signature transfer, not an independent marker panel[r1].
- **"Correlates with CD8 infiltration" is composition-level**: the myCAF–CD8 relationship is a spot-level/deconvolution correlation; it does not establish whether myCAF recruit or exclude CD8 T cells[r1].
- **Pseudotime direction under-validated (n = 3)**: the s1 → s4/s5 ordering is a trajectory hypothesis, not a demonstrated transition[r1].
- **Stereoscope subtype matching**: deconvolution used subtype-matched references, limiting cross-subtype proportion comparisons[r1].
- **No apCAF: negative result with a scope limit**: the absence is an assertion about **this atlas's resolution and marker sets**, and does not exclude an apCAF population detectable by other means[r1].
- **Ligand–receptor lists are compartment-level**: the seven CAF–lymphocyte pairs are not assigned per-state; do not attribute all of them to s4/s5[r1].

## References

- [r1] Wu, S. Z., Al-Eryani, G., Roden, D. L., Junankar, S., Harvey, K., Andersson, A., ... & Swarbrick, A. (2021). A single-cell and spatially resolved atlas of human breast cancers. Nature Genetics, 53(9), 1334-1347. 10.1038/s41588-021-00911-1 | year: 2021 | if: 31.7 | weight: 29.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Evidence stack**: 10x scRNA-seq (26 tumors) + Visium spatial deconvolution + Monocle pseudotime + cross-tissue myCAF signature projection + ligand–receptor scoring[r1].
- Cohort context: [[wu2021_human_breast_cancer_sc_spatial_atlas]]. Opposite arm: [[caf_msc_like_icaf_s1_aldh1a1_cxcl12]]. Composition classes: [[metabric_ecotype_cellular_composition_classes_e1_e9]].
- **Cross-tissue note**: the s5 pancreatic-myCAF signature transfer means a `myCAF` label here is partly defined by **pancreatic** CAF biology — flag it when comparing across tumor types[r1].