---
id: tme_program_tumor_enriched_nmf4
type: feature
feature_kind: program
title: "TME Cellular Program: Tumor-Enriched Program (NMF4)"
aliases: [NMF4, Tumor-enriched program, NMF4 tumor-enriched module]
modalities: [rna]
key_cells: [cd8_t_exhausted_layn, cd4_treg_tnfrsf9, lamp3_dendritic_cell, spp1_macrophage]
---

# TME Cellular Program: Tumor-Enriched Program (NMF4)

> Non-negative matrix factorization module whose cluster loadings concentrate in **tumor-enriched, immunosuppressive** cell states; the dynamic mirror image of the tissue-reconstruction program [[tme_program_tissue_reconstruction_nmf5]].

## Composition / Mapping

Top-loading fine clusters (CRC TME, 91-cluster atlas)[r1]:

| Cluster | Cell state |
|---|---|
| `c23_CD8_Tex_LAYN` | [[cd8_t_exhausted_layn]] |
| `c13_CD4_Treg_TNFRSF9` | [[cd4_treg_tnfrsf9]] |
| `c60_cDC_LAMP3` | [[lamp3_dendritic_cell]] |
| `c64_Mph_SPP1` | [[spp1_macrophage]] |
| `c47_PlasmaB_IGHG1` | IgG plasma cell |
| `c07_CD4_Th17_CTSH` | Th17 |
| `c70_Endo_COL4A1`, `c71_Endo_MKI67` | tumor / proliferating endothelium |
| `c63_Neu_CCL20` | CCL20+ neutrophil |

- Enrichment direction: **tumor > adjacent normal**[r1].

## Cross-modal Behavior

- **RNA** (`10x 3' scRNA-seq`): program score is computed per sample/region from NMF cell-cluster loadings; no single marker defines the module[r1].
- **Spatial / cell–cell**: CellChat shows enrichment of **direct cell–cell contacts** in NMF4 (contrast with NMF5's ECM–receptor dominance)[r1].
- **Response dynamics**: NMF4 **decreases in CR** and **increases/persists in PR** (CR vs PR P=0.036; PR vs SD P=0.025; ANOVA P=0.013)[r1].

## Specificity & Pitfalls

- **Opposing-axis caution**: NMF4 vs [[tme_program_tissue_reconstruction_nmf5]] are near-anti-correlated; do not interpret a single jointly moving cell state as independent evidence for both.
- **Correlative by construction**: NMF modules are co-variation structures; intra-program crosstalk and external drivers are unresolved[r1].
- **Cohort caveats**: small cohort with only n=3 SD, and one second-line metastatic patient (P02)[r1].
- **Not a marker panel**: NMF4 summarizes a *composition pattern* (terminal Tex + activated Treg + LAMP3 DC + SPP1 Mph + IgG plasma) and should not be used to gate individual cells.

## Notes

- Interpretable as the residual **immunosuppressive tumor core** whose clearance distinguishes CR from PR.
- Member cell states individually carry negative therapeutic index (Ti): `c23_CD8_Tex_LAYN`, `c13_CD4_Treg_TNFRSF9`, `c70_Endo_COL4A1` (strong negative Ti), `c64_Mph_SPP1` (trend)[r1].

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8