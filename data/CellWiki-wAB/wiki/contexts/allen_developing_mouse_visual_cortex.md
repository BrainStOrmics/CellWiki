---
id: allen_developing_mouse_visual_cortex
type: context
title: Allen Developing Mouse Visual Cortex Taxonomy (2026 Release)
species: Mus musculus
tissue: Visual Cortex
uberon_id: UBERON:0001950
aliases:
- Developing-Mouse-Vis-Cortex-taxonomy
conditions:
- postnatal_development
---

# Allen Developing Mouse Visual Cortex Taxonomy (2026 Release)

> Allen Brain Cell Atlas developmental mouse visual cortex taxonomy (`20260331` release; 4-level hierarchy `class -> subclass -> cluster -> subcluster` with 6724 developmental DE marker genes)[r1].

## Spatial Compartments

- **Developing Neocortical Layers (L2/3–L6b)**: [[allen_wmb_sub_l2_3_it_ctx_glut]], [[allen_wmb_sub_l4_5_it_ctx_glut]], [[allen_wmb_sub_l5_it_ctx_glut]], [[allen_wmb_sub_l6_it_ctx_glut]], [[allen_wmb_sub_l5_et_ctx_glut]], [[allen_wmb_sub_l6_ct_ctx_glut]], [[allen_wmb_sub_l6b_ctx_glut]][r1].
- **Developing Interneurons & Glia**: [[allen_wmb_sub_pvalb_gaba]], [[allen_wmb_sub_sst_gaba]], [[allen_wmb_sub_vip_gaba]], [[allen_wmb_sub_lamp5_gaba]], [[allen_wmb_sub_astro_te_nn]], [[allen_wmb_sub_opc_nn]], [[allen_wmb_sub_oligo_nn]][r1].

## Cell Roster

### postnatal_development
- **Core Cortical Excitatory & Inhibitory Lineages**: [[allen_wmb_it_et_glut]], [[allen_wmb_np_ct_l6b_glut]], [[allen_wmb_ctx_mge_gaba]], [[allen_wmb_ctx_cge_gaba]], [[allen_wmb_astro_epen]], [[allen_wmb_opc_oligo]][r1].
- **Developmental DE Panel Sample**: Ralyl, Brinp1, Ncam1, Fam155a, Cacna2d1, Ank3, Dcx, Lrrc7, Macrod2, Tmem178b, Dab1, Pak7, B3galt1, Ptprn2, Magi2, Ppp2r2b, Hecw1, Crmp1, Rbfox3, Ryr2 (total 6724 genes in `de_genes.csv`)[r1].

## Annotation Pitfalls

- **Maturational marker shift**: Early postnatal cortical neurons co-express immature migration/axon-guidance genes before full adult layer-marker segregation[r1].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0

## Notes

- Raw files stored in `data/raw/AllenBrain/Developing_Mouse_Vis_Cortex/`.
