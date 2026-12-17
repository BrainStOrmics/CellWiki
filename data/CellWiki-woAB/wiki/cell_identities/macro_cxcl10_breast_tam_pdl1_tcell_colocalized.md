---
id: macro_cxcl10_breast_tam_pdl1_tcell_colocalized
type: cell_identity
granularity: cell_state
title: CXCL10+ M1-Like Tumor-Associated Macrophage (breast; PD-L1/PD-L2 RNA+, spatially correlated with CD8 T cells in invasive cancer/stroma/TIL niches)
aliases: [Macrophage_CXCL10 (Wu 2021), myeloid cluster Mac CXCL10/c9, CXCL10+ TAM (breast), CXCL10hi M1-like TAM]
cl_id: CL:0000235
parent: macro_cxcl10_tumor_restricted
confused_with: [lam1_fabp5_lipid_associated_macrophage, lam2_apoe_lipid_associated_macrophage, dc_lamp3_mregdc_breast_pdl1_pdl2, macro_cxcl3_cxcl2_cxcl8_inflammatory]
core_signature:
  rna:
    pos: [CXCL10, CD274, PDCD1LG2, CD68]
    neg: [TREM2, FABP5, APOE]
  protein:
    pos: [CD68]
---

# CXCL10+ M1-Like Tumor-Associated Macrophage (breast)

> Chemokine-high, interferon-polarized TAM state of primary breast cancer, defined in the Wu 2021 atlas as myeloid cluster **Mac: CXCL10/c9**[r1]. Its distinguishing feature is **co-expression of the PD-L1/PD-L2 checkpoint ligands at the RNA level** together with a **positive spatial correlation with CD8+ T cells** in invasive-cancer, stromal and TIL-rich niches — i.e. the state is positioned at the T-cell–macrophage interface rather than in the lipid-loaded LAM compartment[r1].

## Contexts

### Homo sapiens · Breast (Breast cancer / treatment-naïve primary)
- **RNA** (`10x Genomics Chromium 3' and 5' v2 scRNA-seq`; 26 treatment-naïve primary breast cancers — 11 ER+, 5 HER2+, 10 TNBC — plus 3 normal breast tissues; 130,246 cells): +CXCL10[r1], hi:CD274 (PD-L1)[r1], hi:PDCD1LG2 (PD-L2)[r1], +CD68[r1]
- **Cluster identity**: one of 13 myeloid clusters; the `Mac` branch resolves into CXCL10/c9 ("M1-like"), EGR1/c10, and SIGLEC1/c5 ("M2-like")[r1]
- **Polarization proxy**: labelled **"M1-like"** on an IFN/chemokine program, in contrast to the `SIGLEC1+` "M2-like" macrophage cluster — the M1/M2 split here is a **transcriptomic proxy only**, not a functional assay[r1]
- **Checkpoint ligands**: `CD274` (PD-L1) and `PDCD1LG2` (PD-L2) are **RNA-high** in this cluster[r1]; the CITE-seq arm (TotalSeq-A, 157 antibodies on 4 tumors, anchor-transferred to the full cohort) provides protein-level PD-L1/PD-L2 support at the myeloid-compartment level rather than per-subcluster[r1]
- **Spatial** (`Visium ST`, 55 µm spots, 6 tumors + 2 independent TNBC samples, Stereoscope deconvolution against subtype-matched references): **positive spatial correlation with CD8+ T cells** in invasive cancer, stroma and TIL niches[r1]
- **Program**: `prog:interferon-response chemokine (CXCL10)`, `prog:antigen presentation / MHC-II`, `prog:T-cell chemoattraction`[r1]
- **Subtype distribution**: present across clinical subtypes; the IFN/chemokine-rich myeloid axis is not exclusive to one PAM50 group, while the immune-rich composition class (ecotype E4) is where exhausted CD8 LAG3/c8 and CXCR3-ligand–producing myeloid states co-occur (see [[metabric_ecotype_cellular_composition_classes_e1_e9]])[r1]

### Homo sapiens · Breast (normal)
- **RNA** (`scRNA-seq`, 3 normal breast tissues): the normal breast myeloid compartment contains resident macrophage states, but the **CXCL10-high / PD-L1-high TAM program is a tumor-associated readout**; resident cells nonetheless show TME-like remodeling programs, so a `CXCL10+` gate alone does not prove malignancy[r1]

## Distinguishing

- **vs [[lam1_fabp5_lipid_associated_macrophage]] / [[lam2_apoe_lipid_associated_macrophage]]**: LAM1/LAM2 are **lipid/fatty-acid-metabolism** macrophages (`TREM2+ FABP5+ APOE+ CCL18+`) carrying **PD-L1/PD-L2 protein**, and together comprise 30–40% of breast myeloid cells; the CXCL10+ state is the **IFN/chemokine pole** and is `TREM2-negative`-leaning. Do **not** merge them on shared `CD274/PDCD1LG2` expression — the ligands are shared, the programs are not[r1].
- **vs [[dc_lamp3_mregdc_breast_pdl1_pdl2]]**: `LAMP3+` mregDC (myeloid cluster DC: LAMP3/c0) is also `CD274/PDCD1LG2`-high, so **PD-L1/PD-L2 cannot separate myeloid lineages**; use `LAMP3`/`CCR7` (DC) versus `CD68`/`C1QA` (macrophage)[r1].
- **vs [[macro_cxcl3_cxcl2_cxcl8_inflammatory]]**: both are M1-like by an inflammatory-chemokine proxy, but they are different chemokine axes (`CXCL10/CXCR3` here versus `CXCL2/CXCL3/CXCL8`), and the CXCL3/2/8 state is the reproducible growth-linked one in its own cohort[r1].
- **vs [[spp1_macrophage]]**: `SPP1+` TAMs are an angiogenesis/TGFβ/immune-suppression pole; the CXCL10+ state is the IFN-axis chemokine pole. In the pan-cancer 6-state TAM taxonomy the two are **separate** states that are both tumor-enriched, so tissue preference does not distinguish them[r1].
- **vs the vestibular-schwannoma cluster** on the parent page: [[macro_cxcl10_tumor_restricted]] is a **single-patient (T2-restricted)** VS cluster; this breast entity is **cohort-wide across 26 tumors** and was resolved with a deconvolution-validated spatial arm. `CXCL10` marker sharing does **not** make them the same evidentiary object[r1].

## Annotation Pitfalls

- **`CXCL10` is IFN-inducible, not lineage-defining**: `CXCL10` also marks interferon-response programmes in macrophages of other tissues and in antigen-presenting cells; a `CXCL10`-only gate over-calls this state[r1].
- **PD-L1/PD-L2 RNA ≠ protein per subcluster**: the CITE-seq arm covered **4 of 26** tumors with anchor transfer; per-subcluster protein claims must be read as compartment-level[r1].
- **Spatial correlation is not interaction**: the Visium readout is a **spot-level (55 µm) co-localization/correlation** between deconvolved CXCL10+ macrophage and CD8 T-cell proportions. It cannot discriminate contact-dependent PD-1–PD-L1 engagement from shared niche occupancy[r1].
- **"M1-like" is a proxy label**: the M1/M2 dichotomy is applied to cluster naming, not validated functionally; in vivo M1/M2 signatures co-express (see [[m1_m2_coexpression_caveat]])[r1].
- **Deconvolution reference matching**: Stereoscope ran against **subtype-matched** references, so macrophage-state proportions are only comparable within the matched clinical subtype[r1].
- **Do not export this gate to snRNA-seq/blood**: `CXCL10` is a short-lived, low-count transcript; dropout is high in nuclear data, and the state is a tissue TAM state, not a circulating monocyte subset[r1].
- **Colocalization direction**: this state is described as correlated with **CD8** T cells; the LAM2 state is the one positively correlated with **CD4/CD8 co-localization and PD-L1–PD-1/PD-L2–PD-1 interaction potential** — keep the two attributions separate[r1].

## References

- [r1] Wu, S. Z., Al-Eryani, G., Roden, D. L., Junankar, S., Harvey, K., Andersson, A., ... & Swarbrick, A. (2021). A single-cell and spatially resolved atlas of human breast cancers. Nature Genetics, 53(9), 1334-1347. 10.1038/s41588-021-00911-1 | year: 2021 | if: 31.7 | weight: 29.2

## Notes

- Canonical Cell Ontology anchor: `CL:0000235`. Modelled as a `cell_state` of [[macrophage]]; `parent` points to the CXCL10+ macrophage identity node [[macro_cxcl10_tumor_restricted]] per the manifest lineage wiring.
- **Evidence stack**: 10x scRNA-seq (26 tumors, 130,246 cells) + CITE-seq (157-antibody TotalSeq-A, 4 tumors, anchor transfer) + Visium ST (6 tumors + 2 TNBC, Stereoscope deconvolution) + METABRIC validation via CIBERSORTx/DWLS[r1].
- Cohort context: [[wu2021_human_breast_cancer_sc_spatial_atlas]]. Compartment-level composition classes: [[metabric_ecotype_cellular_composition_classes_e1_e9]].
- **Cross-page caveat**: this entity and the VS cluster on [[macro_cxcl10_tumor_restricted]] share a marker but differ in evidentiary status (cohort-wide vs single-patient) — log any future merge attempt against that distinction.