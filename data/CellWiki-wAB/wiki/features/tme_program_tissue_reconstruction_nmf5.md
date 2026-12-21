---
id: tme_program_tissue_reconstruction_nmf5
type: feature
feature_kind: program
title: "TME Cellular Program: Tissue-Reconstruction Program (NMF5)"
aliases: [NMF5, Tissue-reconstruction program, NMF5 normal-restoring module]
modalities: [rna]
key_cells: [iga_plasma_cell]
---

# TME Cellular Program: Tissue-Reconstruction Program (NMF5)

> NMF module concentrated in **normal-tissue-resident / homeostatic** cell states; its post-treatment rise marks restoration of a normal-like mucosal milieu.

## Composition / Mapping

Top-loading fine clusters (CRC TME, 91-cluster atlas)[r1]:

| Cluster | Cell state |
|---|---|
| `c21_CD8_Trm_XCL1` (a.k.a. `c21_CD8_Tem_XCL1`) | tissue-resident memory CD8 |
| `c18_CD8_Tcm_ANXA1` | central memory CD8 |
| `c46_PlasmaB_IGHA1` | [[iga_plasma_cell]] |
| fibroblast subsets | normal-type stroma |
| endothelial subsets | normal-type endothelium |
| colonocyte / goblet / mucosal epithelial lineages | normal epithelium |

- Enrichment direction: **adjacent normal > tumor**[r1].
- Overall tumor-enrichment anti-correlates with therapeutic index Ti across clusters (r=−0.64, P=8.6e-08), so NMF5-type states carry **positive Ti**[r1].

## Cross-modal Behavior

- **RNA** (`10x 3' scRNA-seq`): score per sample/region from NMF loadings; no single defining marker[r1].
- **Spatial / cell–cell**: CellChat shows **ECM–receptor interaction** enrichment in NMF5 — the mechanistic signature of matrix re-deposition / tissue rebuilding[r1].
- **Response dynamics**: NMF5 **increases in CR** and **decreases in PR** (ANOVA P=0.0425; CR pairwise P=0.0375)[r1].

## Specificity & Pitfalls

- **Opposes [[tme_program_tumor_enriched_nmf4]]**: CR = NMF4 ↓ + NMF5 ↑ (normal milieu restored); PR = NMF4 persists with NMF5 ↓[r1]. Report them together, not in isolation.
- **Epithelial caveat**: malignant and non-malignant epithelial cells were **not separated** in this atlas, so "normal epithelium" contributions to NMF5 are partly inferred rather than clonally verified[r1].
- **Correlative by construction**: NMF modules describe co-variation only; causal drivers untested[r1].
- **No lymph node sampling**: a two-phase priming model for reconstruction cannot be tested[r1].

## Notes

- Positive-Ti exemplars inside this module: `c05_CD4_Tcm_GPR183`, `c46_PlasmaB_IGHA1`[r1].
- The IgA (mucosal) plasma-cell axis of NMF5 vs the IgG plasma-cell axis of [[tme_program_tumor_enriched_nmf4]] is a useful complementary readout.

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8