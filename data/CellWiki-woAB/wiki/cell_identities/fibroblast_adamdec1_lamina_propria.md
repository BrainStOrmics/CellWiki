---
id: fibroblast_adamdec1_lamina_propria
type: cell_identity
granularity: cell_state
title: ADAMDEC1+ Lamina Propria Fibroblast (c02-ADAMDEC1)
aliases: [c02-ADAMDEC1, c02, ADAMDEC1+ fibroblast, Lamina propria fibroblast, Gut cytokine-rich fibroblast]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_cd74_antigen_presenting, icaf_mmp1_inflammatory_myof]
core_signature:
  rna:
    pos: [ADAMDEC1, CCL19, CCL21, CXCL13, IL6, CXCL1]
    neg: [EPCAM, PECAM1, PTPRC]
  protein:
    pos: [PDPN, PDGFRA]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [FOXL1, NFKB1]
---

# ADAMDEC1+ Lamina Propria Fibroblast (c02-ADAMDEC1)

> Tissue-restricted gut fibroblast — **high in colon, medium in stomach** — defined by `ADAMDEC1` plus a cytokine/chemokine program that mediates lamina-propria leukocyte recruitment; one of the tissue-specific FCs that dominate homeostatic tissue and is largely displaced in malignancy[r1].

## Contexts

### Homo sapiens · Colon (normal)
- **RNA** (`10x scRNA`, 517 samples, 11 tissues, 269,899 cells): +ADAMDEC1[r1], +IL6[r1], +CXCL1[r1], +CCL19[r1], +CCL21[r1], +CXCL13[r1], -EPCAM[r1], -PECAM1[r1], -PTPRC[r1]
- **Tissue preference** (`Ro/e`): **colon-high**, medium in stomach; largely absent/rare across the other nine tissues[r1]
- **Protein** (`mIHC`): +PDPN[r1], +PDGFRA[r1], gated `-CD45/-CD31/-CD326`[r1]
- **Chromatin** (`SCENIC regulon`): motif:FOXL1[r1] — the tissue-specific colon crypt regulon (GREM1/WNT) that distinguishes gut-restricted FCs, also used by c15-SOX6[r1]; motif:NFKB1[r1] consistent with an inflammatory-primed cytokine program

### Homo sapiens · Colon / Stomach (Tumor)
- **RNA** (`10x scRNA`): *inherits Colon (normal)* — tissue-specific FCs decline in tumor while universal myofibroblasts expand (c05-PI16 25% normal → 5% tumor; c04-LRRC15 2% → 15%, both ****)[r1]
- **Reprogramming (inflammation → tumor)**: disease-state c19/c20 equivalent of this lineage loses `CXCL1/CCL2` and gains `GREM1/SFRP2` (WNT) and `INHBA/LTBP1` (TGFβR)[r1]

## Distinguishing

- **vs [[fibroblast_cd74_antigen_presenting]]**: c20 is also `motif:NFKB1` and cytokine-rich, but is defined by `+CD74`, expands in *inflamed* synovium/colon and lung/pancreas *tumor*, and is TLS-associated; c02 is gut-restricted (`ADAMDEC1+`) and is a **homeostatic** lamina-propria population[r1].
- **vs [[icaf_mmp1_inflammatory_myof]]**: c19 is a *universal* myofibroblast-signature–high hybrid (`+MMP1, +ISG15`); c02 has no myofibroblast matrix program and does not form CM7[r1].
- **vs c15-SOX6**: both are colon/stomach-restricted with a `FOXL1`-linked crypt context, but c15 is `SOX6+ POSTN+` and is assigned to crypt–villus epithelial differentiation rather than leukocyte recruitment[r1].

## Annotation Pitfalls

- **Tissue-restricted ≠ absent.** Absence from a tissue's fibroblast atlas is a sampling/composition statement; c02 has not been shown to be actively excluded from other organs — it is simply not recovered there[r1].
- **Under-sampled in tumor.** Because tissue-specific FCs dominate *healthy/homeostatic* but not malignant states, c02 will be systematically lost in tumor-only cohorts; do not read its absence as biological disappearance without matched adjacent-normal tissue[r1].
- **Cytokine panels are shared with iCAF.** `IL6/CXCL1/CCL2` positivity cannot be used alone to call a fibroblast c02 — `ADAMDEC1` plus the gut tissue context is required, otherwise any iCAF will be mislabeled[r1].
- **Public-dataset composition is heterogeneous.** In-house contribution to the atlas varied by tissue, so per-tissue proportions (including c02's colon dominance) carry a batch/source component[r1].

## References

- [r1] Gao, Y., et al. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- Part of the [[cross_tissue_human_fibroblast_atlas_gao2024]] context.
- Thin evidence base (single source): only `ADAMDEC1` and the cytokine-rich phenotype are directly reported; the specific chemokine subset listed above should be validated before reuse.
- Related axis: [[fibroblast_activation_score_gradient]] (tissue-specific FCs = low-activation homeostatic end) and [[fibroblast_tnf_rto_ifng_cytokine_switch]] (inflammatory cytokine program).