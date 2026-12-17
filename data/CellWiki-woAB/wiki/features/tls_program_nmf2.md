---
id: tls_program_nmf2
type: feature
feature_kind: program
title: "TME Cellular Program: TLS-like Program (NMF2)"
aliases: [NMF2, TLS-like program, NMF2 tertiary lymphoid structure module]
modalities: [rna, spatial]
key_cells: [cd4_tfh_il6st, germinal_center_b_cell]
---

# TME Cellular Program: TLS-like Program (NMF2)

> NMF module capturing **tertiary-lymphoid-structure** biology — germinal-center chemistry inside the tumor; the cell-composition counterpart of TLS seen by mIF.

## Composition / Mapping

Core top-loading fine clusters (CRC TME)[r1]:

| Cluster | Cell state |
|---|---|
| `c08_CD4_Tfh_IL6ST` | [[cd4_tfh_il6st]] |
| `c44_GCB_MKI67` | [[germinal_center_b_cell]] |
| `c16_CD8_Tn_SELL` | naive CD8 |
| `c40_NaiveB_IGHD` | naive B |
| moderate loadings | cDC, Treg, fibroblast (e.g. `c75_Fibro_CCL19`) |

- TLS architecture by mIF: dense **CD20+ B-cell follicle**, **perifollicular CD8+ T cells**, **sparse intrafollicular CD4+**[r1].

## Cross-modal Behavior

- **RNA** (`10x 3' scRNA-seq`): NMF2 score per sample/region[r1].
- **Cell–cell**: CellChat shows **stronger direct cell–cell contacts** in NMF2 (and NMF4), contrasted with ECM–receptor dominance in [[tme_program_tissue_reconstruction_nmf5]][r1].
- **Spatial (`mIF`) protein validation**: TLS **area** (mm²) CR Pre→Post P=0.018 (PR P=0.057); TLS/tumor **area ratio** PR P=0.035; TLS **count** CR P=0.016, PR P=0.039[r1].
- **Response dynamics**: NMF2 **increases post-treatment in responders** — CR vs SD P=0.018; PR vs SD P=0.05[r1].

## Specificity & Pitfalls

- **"TLS-like" ≠ TLS**: NMF2 is a transcriptional composition module; TLS itself is scored only by mIF histology — align both when claiming TLS formation.
- **Follicle sampling bias**: intrafollicular CD4+ cells are sparse on mIF, so absence of a CD4 signal is not evidence against a TLS.
- **No lymph node samples** in the cohort, so NMF2 cannot be compared against canonical secondary lymphoid follicle programs[r1].
- **Correlative by construction**: NMF loadings and CellChat interactions are correlational[r1].

## Notes

- Mechanistically complementary to [[tme_program_tumor_enriched_nmf4]]: NMF2 rises in responders while NMF4 falls in CR.
- GCB/Tfh co-loading is what separates NMF2 from a generic "B-cell-rich" region.

## References

- [r1] Chen, Y., et al. (2024). Spatiotemporal single-cell analysis decodes cellular dynamics underlying different responses to immunotherapy in colorectal cancer. Cancer Cell. 10.1016/j.ccell.2024.06.009 | year: 2024 | if: 48.8 | weight: 47.8