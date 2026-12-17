---
id: allen_mouse_whole_brain_wmb2023
type: context
title: Allen Mouse Whole-Brain Cell Atlas (WMB 2023 + MERFISH + Aging)
species: Mus musculus
tissue: Whole Brain
uberon_id: UBERON:0000955
aliases:
- ABC Atlas WMB
- CCN20230722
- Zhuang-ABCA
- Consensus-WMB-2025
conditions:
- normal
- healthy_aging
---

# Allen Mouse Whole-Brain Cell Atlas (WMB 2023 + MERFISH + Aging)

> Comprehensive 4-level mouse whole-brain taxonomy (`CCN20230722`: 34 classes, 338 subclasses, 1,201 supertypes, 5,322 clusters across ~4.06M 10X cells and >8M MERFISH spatial cells), augmented by Consensus WMB (2025) and Aging Mouse WMB (2025)[r1][r2][r3].

## Spatial Compartments

- **Isocortex / Hippocampus / Pallium**: [[allen_wmb_it_et_glut]], [[allen_wmb_np_ct_l6b_glut]], [[allen_wmb_dg_imn_glut]], [[allen_wmb_ctx_mge_gaba]], [[allen_wmb_ctx_cge_gaba]][r1][r2].
- **Striatum / Pallidum / Subpallium**: [[allen_wmb_cnu_lge_gaba]], [[allen_wmb_cnu_mge_gaba]], [[allen_wmb_lsx_gaba]][r1][r2].
- **Thalamus / Hypothalamus / Midbrain / Hindbrain / Cerebellum**: [[allen_wmb_th_glut]], [[allen_wmb_hy_glut]], [[allen_wmb_hy_gaba]], [[allen_wmb_mb_dopa]], [[allen_wmb_cb_glut]], [[allen_wmb_cb_gaba]][r1][r2].
- **Brain-Wide Non-Neuronal & Vascular Compartments**: [[allen_wmb_astro_epen]], [[allen_wmb_opc_oligo]], [[allen_wmb_vascular]], [[allen_wmb_immune]], [[allen_wmb_oec]][r1][r2].

## Cell Roster

### normal
- **All 34 WMB Classes**: [[allen_wmb_astro_epen]], [[allen_wmb_cb_gaba]], [[allen_wmb_cb_glut]], [[allen_wmb_cnu_hya_gaba]], [[allen_wmb_cnu_hya_glut]], [[allen_wmb_cnu_lge_gaba]], [[allen_wmb_cnu_mge_gaba]], [[allen_wmb_ctx_cge_gaba]], [[allen_wmb_ctx_mge_gaba]], [[allen_wmb_dg_imn_glut]], [[allen_wmb_hy_gaba]], [[allen_wmb_hy_glut]], [[allen_wmb_hy_gnrh1_glut]], [[allen_wmb_hy_mm_glut]], [[allen_wmb_immune]], [[allen_wmb_it_et_glut]], [[allen_wmb_lsx_gaba]], [[allen_wmb_mb_dopa]], [[allen_wmb_mb_gaba]], [[allen_wmb_mb_glut]], [[allen_wmb_mb_hb_sero]], [[allen_wmb_mh_lh_glut]], [[allen_wmb_my_gaba]], [[allen_wmb_my_glut]], [[allen_wmb_np_ct_l6b_glut]], [[allen_wmb_ob_cr_glut]], [[allen_wmb_ob_imn_gaba]], [[allen_wmb_oec]], [[allen_wmb_opc_oligo]], [[allen_wmb_p_gaba]], [[allen_wmb_p_glut]], [[allen_wmb_pineal_glut]], [[allen_wmb_th_glut]], [[allen_wmb_vascular]][r1][r2].
- **Canonical Highlighted Subclasses (36)**: [[allen_wmb_sub_astro_nt_nn]], [[allen_wmb_sub_astro_olf_nn]], [[allen_wmb_sub_astro_te_nn]], [[allen_wmb_sub_bam_nn]], [[allen_wmb_sub_ca1_pros_glut]], [[allen_wmb_sub_ca3_glut]], [[allen_wmb_sub_cb_granule_glut]], [[allen_wmb_sub_cbx_purkinje_gaba]], [[allen_wmb_sub_chor_nn]], [[allen_wmb_sub_dg_glut]], [[allen_wmb_sub_endo_nn]], [[allen_wmb_sub_ependymal_nn]], [[allen_wmb_sub_l2_3_it_ctx_glut]], [[allen_wmb_sub_l4_5_it_ctx_glut]], [[allen_wmb_sub_l5_et_ctx_glut]], [[allen_wmb_sub_l5_it_ctx_glut]], [[allen_wmb_sub_l5_np_ctx_glut]], [[allen_wmb_sub_l6_ct_ctx_glut]], [[allen_wmb_sub_l6_it_ctx_glut]], [[allen_wmb_sub_l6b_ctx_glut]], [[allen_wmb_sub_lamp5_gaba]], [[allen_wmb_sub_lamp5_lhx6_gaba]], [[allen_wmb_sub_microglia_nn]], [[allen_wmb_sub_oligo_nn]], [[allen_wmb_sub_opc_nn]], [[allen_wmb_sub_peri_nn]], [[allen_wmb_sub_pvalb_chandelier_gaba]], [[allen_wmb_sub_pvalb_gaba]], [[allen_wmb_sub_snc_vta_ramb_foxa1_dopa]], [[allen_wmb_sub_sncg_gaba]], [[allen_wmb_sub_sst_gaba]], [[allen_wmb_sub_str_d1_gaba]], [[allen_wmb_sub_str_d2_gaba]], [[allen_wmb_sub_th_prkcd_grin2c_glut]], [[allen_wmb_sub_vip_gaba]], [[allen_wmb_sub_vlmc_nn]][r1][r2].

### healthy_aging
- **Aging-sensitive glia & hypothalamic/ependymal subclasses**: `aging_degenes.csv` identifies widespread aging shifts across [[allen_wmb_sub_microglia_nn]], [[allen_wmb_sub_oligo_nn]], [[allen_wmb_sub_ependymal_nn]], and [[allen_wmb_hy_gaba]][r3].

## Annotation Pitfalls

- **MERFISH panel sparsity**: 500-gene (AIBS) and 1,122-gene (Zhuang) MERFISH panels omit many 10X-derived markers; always rely on `merfish.markers.combo` and [[merfish_allen_wmb_spatial]] caveats when annotating spatial slices[r2].
- **Taxonomy granularity alignment**: Benchmark labels may report `class`, `subclass`, `supertype`, or `cluster` levels; verify target granularity before penalizing sibling subtypes[r1].

## References

- [r1] Yao, Z., van Velthoven, C. T. J., Kunst, M., Zhang, M., McMillen, D., Lee, C., ... & Zeng, H. (2023). A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain. Nature, 624(7991), 317-332. https://doi.org/10.1038/s41586-023-06812-z | year: 2023 | if: 50.5 | weight: 49.0
- [r2] Zhang, M., Pan, X., Jung, W., Halpern, A. R., Eichhorn, S. W., Lei, Z., ... & Zhuang, X. (2023). Molecularly defined and spatially resolved cell atlas of the whole mouse brain. Nature, 624(7991), 343-354. https://doi.org/10.1038/s41586-023-06808-9 | year: 2023 | if: 50.5 | weight: 49.0
- [r3] Jin, K., Yao, Z., van Velthoven, C. T. J., Kaplan, E. S., Glattfelder, K., Barlow, S. T., ... & Zeng, H. (2025). Brain-wide cell-type-specific transcriptomic signatures of healthy ageing in mice. Nature, 638(8049), 182-196. https://doi.org/10.1038/s41586-024-08350-8 | year: 2025 | if: 50.5 | weight: 50.0

## Notes

- Raw official taxonomy and marker tables are archived in `data/raw/AllenBrain/WMB_2023_Mouse_Whole_Brain/`, `Consensus_WMB_Integrated/`, and `Zeng_Aging_Mouse_WMB/`.
