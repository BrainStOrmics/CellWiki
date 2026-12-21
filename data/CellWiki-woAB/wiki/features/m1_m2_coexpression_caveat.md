---
id: m1_m2_coexpression_caveat
type: feature
feature_kind: program
title: In Vivo M1/M2 Signature Co-Expression Caveat (TAM Polarization Limit)
aliases: [M1/M2 co-expression, M1/M2 caveat, TAM polarization limit, M1-M2 co-expression pitfall]
modalities: [rna]
key_cells: [macro_c1qc_phagocytic, macro_isg15_interferon, macro_vcan_angiogenic, spp1_macrophage]
---

# In Vivo M1/M2 Signature Co-Expression Caveat (TAM Polarization Limit)

> An **interpretational guardrail**, not a cell state: in the pan-cancer myeloid atlas the canonical **M1** (inflammatory) and **M2** (alternatively activated) gene signatures are **co-expressed within the same macrophage subsets across nearly all 15 cancer types**. In vivo TAM states are therefore **not reducible** to the in vitro M1/M2 polarization frame, and the M1/M2 axis must not be used as an annotation gate.

## Composition / Mapping

- **Observation**: M1 and M2 canonical signature scores, computed per cluster, are **jointly positive within the same TAM clusters** in nearly all 15 cancers — the two signatures do not partition the macrophage compartment[r1].
- **Sharpest counterexample**: the phagocytosis-high [[macro_c1qc_phagocytic]] (like `C1QC+` TAMs generally) is **unexpectedly low** on canonical M2 genes despite carrying `CD163`/`MRC1`/`C1QA/B/C` — the classic "M2 marker" panel fails its expected direction[r1].
- **Only clear M1 pole**: [[macro_isg15_interferon]] scores **M1-high**, driven by an interferon program (`ISG15`, `IFIT1`, `IFITM1`, `CXCL10`, `TNFSF10`, `CASP1/4`) — i.e. M1-ness in vivo tracks **IFN signaling**, not an in vitro LPS/IFN-γ stimulation module[r1].
- **The real axis**: the axis that *does* partition TAMs is the angiogenesis-vs-phagocytosis dichotomy — see [[tam_angiogenesis_vs_phagocytosis_axis]] — together with the interferon and compensatory-angiogenic programs[r1].
- **Additional cancer-restricted clusters** (`NLRP3`, `GPNMB`, `IL1B`, `PPARG`, `CX3CR1`, `VCAN`, `INHBA`, `FN1`) have no M1/M2 counterpart at all; there is **no universal macrophage cluster across cancers** (heatmap 1F)[r1].

## Cross-modal Behavior

- **RNA** (`10x 5′ V3 scRNA-seq`, integrated with two-round Scanorama + bbknn): the caveat is a property of the **cluster-level signature score**, so it applies to any reanalysis that scores M1/M2 modules on integrated myeloid atlases[r1].
- **Spatial / tissue**: the co-expression pattern is seen in **tumor and adjacent non-cancer** macrophages alike, i.e. it is not an artifact of the tumor bed alone[r1].
- **Cross-species/field consequence**: because in vitro polarization modules are borrowed from mouse bone-marrow-derived macrophage experiments, the mismatch is expected — the atlas supplies the in vivo alternative vocabulary (angiogenesis / phagocytosis / IFN / IL1B)[r1].
- **Protein**: where protein validation was done (`CD68`, `SPP1`, `CD52` in KIDNEY by multi-color IHC), the validated state is defined by the **in vivo** program, not by an M1/M2 panel[r1].

## Specificity & Pitfalls

- **Do not annotate "M1 macrophage" or "M2 macrophage" from these data**: the co-expression makes such labels non-discriminative; use the `[[cell_identity]]` pages ([[macro_c1qc_phagocytic]], [[macro_isg15_interferon]], [[macro_vcan_angiogenic]], [[spp1_macrophage]]) instead[r1].
- **`CD163`/`MRC1` are not M2 proxies**: they are part of the phagocytosis pole and are low-M2 by score[r1].
- **`CD68` is pan-macrophage, not M1**: it does not discriminate any pole[r1].
- **Signature overlap is not functional equivalence**: a cluster scoring positive for both modules may reflect **module gene overlap** and ambient RNA as much as true co-activation; no perturbation or pathway-activity measurement was done[r1].
- **Ambient RNA inflates co-expression**: M1/M2 modules contain highly expressed secreted/lysosomal genes (`C1QA/B/C`, `APOE`, `SPP1`, `IL1B`) prone to ambient bleed (see [[ambient_rna_contamination]]) — co-expression should be re-checked after ambient correction[r1].
- **The caveat is not a claim that polarization is meaningless**: the atlas reports clear, reproducible **state** structure (angiogenesis-high, phagocytosis-high, IFN-high); what fails is the **two-bin M1/M2 coordinate system**, not macrophage heterogeneity[r1].
- **Do not invert the caveat**: co-expression does not license calling every TAM "mixed M1/M2"; the correct reading is that the M1/M2 frame is **not applicable in vivo**[r1].
- **Cross-tumor generalization is bounded**: the statement covers 15 cancer types with unequal cohort sizes (PAAD 40 patients vs OV-FTC 2) — rare-cancer macrophage states are under-sampled, so absence of a polarized subset in a small stratum is not evidence of absence[r1].

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., Qin, S., Zhang, L., Ouyang, H., Du, P., Jiang, L., Li, B., Yang, Y., Wang, J., Sun, X., Ren, Z., Yang, J., Zhang, Z., & Zhang, L. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. 10.1016/j.cell.2021.01.010 | year: 2021 | if: 45.5 | weight: 43.0

## Notes

- Parent context: [[pan_cancer_myeloid_atlas_cheng2021]].
- **Applied to**: all macrophage annotations in this atlas — see the paired program page [[tam_angiogenesis_vs_phagocytosis_axis]], which is the recommended replacement vocabulary.
- **Contradiction handling**: this page records an internal **interpretational** limit of the M1/M2 frame, not a conflict between two papers; if a later source reports a clean in vivo M1/M2 partition, log it in `contradictions.md` rather than editing this page's claim.
- **Scope note**: the caveat concerns **transcriptional signature scores**; surface-protein-defined M1/M2 phenotypes (e.g. HLA-DR^hi vs CD206^hi sorting) were not tested here.[r1]