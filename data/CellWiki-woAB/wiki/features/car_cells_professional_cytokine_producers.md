---
id: car_cells_professional_cytokine_producers
type: feature
feature_kind: program
title: CAR Cells as Professional Cytokine-Producing Cells
aliases: [CAR cytokine program, Professional cytokine-producing cells, CAR cells cytokine diversity, Cxcl12-abundant reticular cytokine program]
modalities: [rna, spatial, protein]
key_cells: [adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl]
---

# CAR Cells as Professional Cytokine-Producing Cells

> 骨髓 **CXCL12-abundant reticular (CAR)** 细胞被作者定义为 **"professional cytokine-producing cells"**：在全部骨髓群体中具有**最高的细胞因子/生长因子多样性**与**最高的细胞因子 mRNA 占比**，是 `Cxcl12`、`Kitl (Scf)`、`Il7`、`Csf1 (m-CSF)` 的主要来源，且**各生态位显示不同的细胞因子 / 趋化因子 / 生长因子产出pattern**[r1]。

## Composition / Mapping

- **两个 CAR 亚群共同承载该程序**：[[adipo_car_cell_perisinusoidal_cxcl12]]（`Cxcl12+ Alpl− Lepr-hi`，窦周）与 [[osteo_car_cell_arteriolar_cxcl12_alpl]]（`Cxcl12+ Alpl+ Sp7-hi Lepr-lo`，小动脉旁 + 非血管）[r1]
- **核心输出**: `Cxcl12`、`Kitl (Scf)`、`Il7`、`Csf1 (m-CSF)` [r1]
- **定量口径**: 细胞因子基因家族的**检出多样性**（distinct cytokines per cluster）与**细胞因子 mRNA 占簇内总 mRNA 的比例**，二者均为全数据集最高 [r1]
- **生态位依赖性**: 四个生态位（endosteal / arteriolar / sinusoidal / non-vascular）各有**不同的**细胞因子–趋化因子–生长因子组合；细胞因子池在 **arteriolar + sinusoidal** 相对 **non-vascular**（仅 Osteo-CAR）显著富集（limma/voom + Wilcoxon，p<0.001）→ [[vascular_vs_nonvascular_niche_cytokine_output]] [r1]
- **配体侧角色**: signaling enrichment 分析把 CAR 细胞判为 **myeloid / lymphoid progenitor 的主要配体来源** → [[rna_magnet_niche_attraction_prediction]] [r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA-seq`)**: 细胞因子多样性/占比在该模态上计算；`Cxcl12` 在 scRNA 中广泛检出（**不能以 `Cxcl12` 单独分型**）[r1]
- **Protein (`IF`)**: CAR 细胞是 **Cxcl12 蛋白**的主要来源（`Cxcl12` 转录本在 Adipo-CAR/Osteo-CAR 均高，蛋白层读出与其一致）[r1]
- **Spatial (`LCM-seq` + `CIBERSORT`)**: 细胞因子产出**按生态位加权**（生态位 = 细胞组成 × 每细胞输出），故"细胞因子池富集于血管生态位"是**组成驱动**的读法，不能直接读作"CAR 细胞本身在血管侧更高表达"[r1]
- **RNA-Magnet**: 由 CAR 细胞配体–受体评分预测 HSPC 目的地，与 LCM-seq 富集方向一致 [r1]

## Specificity & Pitfalls

- **CAR ≠ 唯一细胞因子来源**: arteriolar EC 亦表达 `Cxcl12`/`Kitl`，但**低数个数量级**（orders of magnitude below CAR）[r1]。
- **osteoblast 感知信号不来自 CAR**: `Bmp` / `PTHrP` / `FGF` 的生态位来源主要是 [[endosteal_fibroblast_pdpn_pdgfra_col1a1_low]]，而非 CAR 细胞 → [[osteoblast_sensed_signals_from_endosteal_fibroblasts]] [r1]。
- **`Alpl` 二分不可丢**: 两支 CAR 都 `Cxcl12+`；必须在每一处引用里写清是 **Adipo-CAR（Alpl−，窦周）** 还是 **Osteo-CAR（Alpl+，小动脉旁/非血管）**[r1]。
- **非定量频率**: 本数据集的簇频率不做定量（混合解离 + 压碎样本），"最高占比"是**簇内 mRNA 分数**，不是群体丰度 [r1]。
- **未回收**: osteoclast / neuron / 成熟 megakaryocyte 缺失；CAR 之外的髓系来源细胞因子（如 megakaryocyte 的 `Cxcl4`/`Tgfb1`）在本图谱中无代表性 [r1]。

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schläfli, K., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- 上下文页：[[baccin2020_bone_marrow_niche_sc_lcm]]；生态位图：[[bone_marrow_niche_four_compartment_spatial_map]]。
- **与 HSPC 侧的连接**：HSPC 广泛分布于各生态位（无富集），但其所**接收**的间充质信号随分化承诺向"免疫生态位"偏移 → [[hspc_continuum_broadly_distributed_no_niche_enrichment]] [r1]。
- 方法：[[scrna_10x_3p]]、[[lcm_seq_laser_capture_microdissection_rnaseq]]、[[cibersort_deconvolution_of_lcmseq_niches]]、[[rna_magnet_niche_attraction_prediction]] [r1]。