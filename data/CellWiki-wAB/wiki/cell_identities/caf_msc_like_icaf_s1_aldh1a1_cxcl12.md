---
id: caf_msc_like_icaf_s1_aldh1a1_cxcl12
type: cell_identity
granularity: cell_state
title: MSC-Like Inflammatory CAF (s1) — ALDH1A1+ KLF4+ LEPR+ CXCL12+ C3+ PDGFRA+ COL1A1+; complement/chemoattraction; dispersed
aliases: [CAF s1 (Wu 2021), MSC-like iCAF, iCAF s1, ALDH1A1+ CAF, CAF_s1]
cl_id: CL:0000057
parent: fibroblast
confused_with: [caf_mycaf_s4_s5_acta2_tagln_fap, pvl_perivascular_like_mcam_cd146_pdgfrb, endothelial_ackr1_dll4_stalk_tip_s1_s2_s3]
core_signature:
  rna:
    pos: [ALDH1A1, KLF4, LEPR, CXCL12, C3, PDGFRA, COL1A1]
    neg: [ACTA2, MYH11, PECAM1]
---

# MSC-Like Inflammatory CAF (s1)

> The **mesenchymal-stem-cell-like inflammatory CAF** state of human breast cancer, resolved as CAF state **s1** in the Wu 2021 five-state CAF continuum (s1–s5, pseudotime-ordered)[r1]. Its program is **complement + chemoattraction** (`C3`, `CXCL12`, `CXCL14`) on a `PDGFRA+ COL1A1+` fibroblast backbone with an MSC-like core (`ALDH1A1`, `KLF4`, `LEPR`) and **no myofibroblastic contractile apparatus**[r1]. It is **spatially dispersed** (not invasive-region-restricted, unlike s4/s5) and **co-localizes with naïve/memory B cells and CD4/CD8 T cells**[r1] — i.e. the immune-recruiting, non-fibrotic arm of the CAF compartment.

## Contexts

### Homo sapiens · Breast (Breast cancer / treatment-naïve primary)
- **RNA** (`10x Genomics Chromium 3' and 5' v2 scRNA-seq`; 26 treatment-naïve primary breast cancers — 11 ER+, 5 HER2+, 10 TNBC — plus 3 normal breast; 130,246 cells): +ALDH1A1[r1], +KLF4[r1], +LEPR[r1], +CXCL12[r1], +C3[r1], +PDGFRA[r1], +COL1A1[r1]
- **Cluster identity**: CAF state **s1** of the five-state (`s1`–`s5`) continuum; CAF lineage gating is `PDGFRA+ COL1A1+`[r1]
- **State placement**: **iCAF-like / MSC-like** pole of the CAF pseudotime; **s2** is an intermediate iCAF-like state, **s4/s5** are myCAF-like (see [[caf_mycaf_s4_s5_acta2_tagln_fap]])[r1]
- **Program**: `prog:complement (C3)`, `prog:chemokine/chemoattraction (CXCL12, CXCL14)`, `prog:MSC-like (ALDH1A1, KLF4, LEPR)`; **not** ECM-pathway-enriched[r1]
- **Spatial** (`Visium ST`, 55 µm spots, 6 tumors + 2 TNBC, Stereoscope against subtype-matched references): **dispersed** across tumor regions — the inverse of the invasive-region-enriched myCAF states s4/s5[r1]
- **Colocalization**: co-localizes with **naïve and memory B cells** and with **CD4+ and CD8+ T cells**[r1]
- **Ligand–receptor pairs to lymphocytes** (reported across the CAF–lymphocyte axis): `CXCL12`/`CXCL14`–`CXCR4`, `CXCL10`–`CXCR3`, `TGFB1`/`TGFB3`–`TGFBR2`, `LTB`–`LTBR`, `TNFSF14`–`LTBR`, `LTB`–`CD40`, `VTCN1(B7H4)`–`BTLA`[r1]
- **Conservation**: the resident-like stromal states (CAF s1/s4/s5, PVL, EC states) are **conserved across clinical subtypes** and are also found in **normal breast tissue**[r1]
- **Composition class**: CAF s1 (MSC/iCAF) is one of the mesenchymal states enriched in the **best-prognosis** METABRIC ecotype E2, together with `Endo-CXCL12+` and `Endo-ACKR1+` states and depleted for cycling cells (see [[metabric_ecotype_cellular_composition_classes_e1_e9]])[r1]

### Homo sapiens · Breast (normal)
- **RNA** (`scRNA-seq`, 3 normal breast tissues): the s1 state is detected in normal breast, and normal resident stromal/vascular cells display TME-like remodeling programs — s1 is therefore a **resident-like** rather than strictly tumor-emergent state[r1]

## Distinguishing

- **vs [[caf_mycaf_s4_s5_acta2_tagln_fap]]**: myCAF states are `ACTA2 (αSMA)+ TAGLN+ FAP+`, ECM-pathway-enriched, and **enriched in invasive cancer regions**; s1 is `ACTA2-negative`-leaning, complement/chemokine-driven, and **spatially dispersed**[r1]. `ACTA2` is the cheapest axis of separation; `FAP` alone is not (both arms can express it)[r1].
- **vs [[pvl_perivascular_like_mcam_cd146_pdgfrb]]**: PVL cells are `MCAM(CD146)+ ACTA2+ PDGFRB+` with CITE-seq `CD90/CD49a/CD49d`; PVL state s3 is a contractile `MYH11+` smooth-muscle state that **has historically been mis-assigned as CAF by αSMA IHC**[r1]. s1 is `MCAM-lo MYH11−`.
- **vs [[endothelial_ackr1_dll4_stalk_tip_s1_s2_s3]]**: endothelial state s1 is also "s1" by numbering and is `PECAM1/CD31+ CD34+ ACKR1+` — the numbering collides across lineages; always write the lineage with the state index[r1].
- **vs the absent apCAF**: the atlas found **no discrete apCAF signature** — `CD74`, `CLU` and `CAV1` are **broadly stromal**, so they cannot define an antigen-presenting CAF separately from s1[r1].
- **vs intermediate s2**: s2 is the intermediate iCAF-like state; the two are separated along the same pseudotime, and s2 should be treated as the transition rather than a distinct biology[r1].

## Annotation Pitfalls

- **"iCAF" is used loosely across tissues**: `CXCL12+`/`C3+` iCAF identity here is breast-derived; `LEPR` and `ALDH1A1` as MSC anchors are not universal CAF markers — transfer to other tissues requires re-derivation[r1].
- **Pseudotime direction is partly under-validated (n = 3)**: Monocle ordering was run with limited tumor numbers, so "s1 → s4/s5" is a **trajectory hypothesis**, not a demonstrated differentiation path[r1].
- **Dispersed ≠ absent spatially**: "dispersed" is a spatial-distribution description from spot deconvolution; it does not mean s1 is depleted in invasive regions[r1].
- **Ligand–receptor lists are aggregate**: the seven CAF–lymphocyte pairs are reported across the CAF compartment; assign them to s1 specifically only where the source data support it — do not attribute every listed pair to s1 alone[r1].
- **CAF vs mural contamination by IHC**: any `αSMA`-based sorting/IF definition will mix myCAF, PVL s3 smooth-muscle cells and pericytes; the `PDGFRA+ COL1A1+` backbone plus `MCAM/MYH11` exclusion is required[r1].
- **Stereoscope reference matching**: deconvolution used subtype-matched references; cross-subtype comparisons of s1 proportion are only valid within the matched subtype[r1].
- **Medium-scale tumor numbers**: 26 tumors across 11 ER+ / 5 HER2+ / 10 TNBC — per-subtype proportion claims (especially HER2+) have small denominators[r1].

## References

- [r1] Wu, S. Z., Al-Eryani, G., Roden, D. L., Junankar, S., Harvey, K., Andersson, A., ... & Swarbrick, A. (2021). A single-cell and spatially resolved atlas of human breast cancers. Nature Genetics, 53(9), 1334-1347. 10.1038/s41588-021-00911-1 | year: 2021 | if: 31.7 | weight: 29.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000057`. Modelled as a `cell_state` of [[fibroblast]] (`parent: fibroblast`).
- **Evidence stack**: 10x scRNA-seq (26 tumors) + Visium spatial deconvolution + Monocle pseudotime + ligand–receptor scoring + METABRIC composition mapping[r1].
- Cohort context: [[wu2021_human_breast_cancer_sc_spatial_atlas]]. Opposite arm: [[caf_mycaf_s4_s5_acta2_tagln_fap]]. Composition classes: [[metabric_ecotype_cellular_composition_classes_e1_e9]].
- **Naming caution**: the `s1` index is **lineage-local** — breast CAF s1 and breast endothelial s1 are unrelated states that share only an index[r1].