---
id: pemt_partial_emt_litvinukova_lamc2_vim
type: feature
feature_kind: program
title: pEMT (Partial Epithelial-Mesenchymal Transition) Module — LAMC2+ VIM+ Lacking Collagens; Redeployed Higher in Cancer vs Normal Epithelia
aliases: [pEMT module, partial EMT module, LAMC2+ VIM+ pEMT, Barkley pEMT, pEMT (consensus module)]
modalities: [rna, spatial]
key_cells: [hnsc_malignant_basal_subtype_pemt_high]
---

# pEMT (Partial EMT) Module — `LAMC2+ VIM+ COL1A1- FN1-`

> One of the 16 consensus cancer cell state modules: a **partial EMT program** marked by `LAMC2` and `VIM` **without the collagen/`FN1` output of complete EMT**; **re-deployed higher in cancer than in matched normal epithelia** and spatially restricted to the **tumor interface**[r1]. See the canonical p-EMT page [[partial_emt_program_tgfbi_lamc2_mmp10]] for the HNSCC-derived program definition — this page records the **Barkley 2022 pan-cancer module definition** as a candidate refinement of it.

## Composition / Mapping

- **Positive markers**: `LAMC2` (laminin-332 β3 chain) and `VIM` (vimentin)[r1].
- **Negative (definitional)**: **lacks collagens** — i.e. the cEMT output is absent by construction[r1].
- **Contrast with cEMT**: the **complete EMT (cEMT)** module is `COL1A1+ FN1+` and is a **minority** program (recovered in only some PDAC, CHCA, LUAD and GBM samples)[r1]. Use collagen/`FN1` to separate cEMT from pEMT, not `LAMC2` alone.
- **Where pEMT is found**: **HNSC, SKSC, GBM** cohorts, and **elevated in all 4 paired cancer-vs-normal epithelial comparisons**[r1].
- **Co-expression partners**: pEMT is **not mutually exclusive** — it co-expresses with the **stress response** and **interferon response** modules; the only mutually-exclusive pair in the framework is cycling vs cilium[r1] ([[cancer_cell_state_module_framework]]).
- **Tissue-of-origin axis**: pEMT is the clearest example of a module **induced in cancer** rather than merely retained from normal epithelium ([[tissue_of_origin_module_redeployment_vs_induction]])[r1].
- **Malignant-identification note**: `LAMC2`/`TM4SF1` is also used as a **tumor-type-specific malignant identification marker set for PDAC** in this study[r1] — see pitfall below.

## Cross-modal Behavior

- **RNA (`inDrop scRNA-seq`)** — pEMT is scored as a module on malignant cells gated by Seurat markers + SingleR + inferCNV ([[indrop_unsorted_pancancer_malignant_scrna_barkley2022]])[r1].
- **Spatial (`Visium ST`)** — pEMT/EMT score localizes to the **tumor interface / leading edge**: positively co-localized with **fibroblasts and endothelial cells**, **negatively correlated with other malignant cells**[r1] ([[cancer_cell_state_spatial_niche_coupling_visium]]).
- **Niche coupling caveat** — the EMT ↔ fibroblast/endothelium co-localization is reported as **positive and interface-restricted**, i.e. it is a positional statement about spots, not a ligand–receptor claim (no 3CA-style MP↔MPT correlation here)[r1].
- **Protein/chromatin layer** — no protein or chromatin readout in this study; pEMT here is an RNA-defined module projected onto spots[r1].

## Specificity & Pitfalls

- **pEMT ≠ cEMT, and ≠ full mesenchymal transition.** pEMT is defined **by the absence of collagens**; if a program scores on `COL1A1`/`FN1` it is the cEMT module, not this one[r1].
- **Do not equate with Puram 2017's `TGFBI`-top p-EMT.** The HNSCC p-EMT program ([[partial_emt_program_tgfbi_lamc2_mmp10]]) is `TGFBI`-top with `LAMC2`/`LAMB3`/`MMP10`/`ITGA5`/`PDPN`/`VIM` and *no* canonical EMT transcription factors; Barkley's pan-cancer module is a **cross-tumor consensus of `LAMC2` + `VIM`** without a reported `TGFBI` anchor. The overlap is partial (`LAMC2`, `VIM`, `LAMB3`-family) — treat them as **the same biology under two non-identical definitions**, never as interchangeable marker panels (logged in `contradictions.md`).
- **`LAMC2` is dual-use** — it is both a pEMT module marker *and* a PDAC **malignant-vs-normal identification marker** in this study, so `LAMC2+` alone cannot distinguish "malignant" from "malignant with pEMT"[r1].
- **Interface-restricted, so sampling-dependent**: because pEMT concentrates at the TME interface and is negatively correlated with other malignant cells, its apparent frequency depends on how much tumor border a section captures[r1].
- **Co-expression is expected** — pEMT-high cells are also stress- and interferon-high; a pEMT score cannot be interpreted as a clean isolated axis[r1].
- **Only 4 paired cancer-vs-normal comparisons** support the "elevated in cancer" claim; do not generalize the induction statement to cancer types without a matched normal comparator[r1].

## References

- [r1] Barkley, D., Moncada, R., Pour, M., Baron, M., Metzl-Raz, E., Maldonado, L., ... & Yanai, I. (2022). Cancer cell states recur across tumor types and form specific interactions with the tumor microenvironment. Nature Genetics, 54(8), 1192-1201. 10.1038/s41588-022-01141-9 | year: 2022 | if: 31.7 | weight: 29.7

## Notes

- **Canonical KB page for p-EMT is [[partial_emt_program_tgfbi_lamc2_mmp10]]**; this entry is the pan-cancer module refinement (`LAMC2+ VIM+`, collagens absent) and should not be cited as an independent, competing p-EMT definition.
- **Related state pages**: [[cancer_cell_state_module_framework]], [[tissue_of_origin_module_redeployment_vs_induction]], [[cancer_cell_state_spatial_niche_coupling_visium]].
- **Slug caveat**: the id carries the `pemt_` prefix from the source manifest; the canonical KB convention for this biology uses the `partial_emt_` form.
- Context: [[barkley2022_pancancer_cancer_cell_states]].