---
id: vascular_vs_nonvascular_niche_cytokine_output
type: feature
feature_kind: spatial_niche
title: Vascular vs Non-Vascular Niche Cytokine Output Asymmetry
aliases: [Vascular-vs-nonvascular cytokine output, Niche cytokine output asymmetry, Arteriolar+sinusoidal vs non-vascular cytokine pool]
modalities: [rna, spatial]
key_cells: [adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl]
---

# Vascular vs Non-Vascular Niche Cytokine Output Asymmetry

> 以 **LCM-seq 生态位转录组**为单位汇总细胞因子 / 生长因子输出后，**arteriolar 与 sinusoidal（血管）生态位**的细胞因子池显著高于 **non-vascular 生态位**（该生态位**仅含 Osteo-CAR**），**p<0.001**（limma/voom + Wilcoxon）——即"非血管"骨髓区间并非同等强度的细胞因子源[r1]。

## Composition / Mapping

- **比较单位**: 四个 LCM-seq 切取生态位（endosteal, arteriolar, sinusoidal, non-vascular）→ 见 [[bone_marrow_niche_four_compartment_spatial_map]] [r1]
- **被汇总的分子**: 细胞因子 / 趋化因子 / 生长因子基因家族；关键项目为 **`Cxcl12` + `Kitl (Scf)`** 的合计池 [r1]
- **关键对比**: **arteriolar + sinusoidal > non-vascular**；non-vascular 生态位的全部细胞组成为 [[osteo_car_cell_arteriolar_cxcl12_alpl]]（同一群体也出现在 arteriolar 生态位）[r1]
- **统计**: limma/voom（生态位间差异表达）+ Wilcoxon 检验，**p<0.001** [r1]
- **生态位特异性组合**: 每个生态位呈现**不同的**细胞因子–趋化因子–生长因子 pattern（非单一全局程序）[r1]
- **细胞来源归因**: 主要来自 CAR 细胞（[[car_cells_professional_cytokine_producers]]）[r1]

## Cross-modal Behavior

- **LCM-seq + CIBERSORT**: 生态位转录组 = 该生态位细胞组成的加权和；因此"血管生态位细胞因子更高"是**组成效应**（多细胞种类、含 EC+Adipo-CAR+Osteo-CAR）与**每细胞输出**的混合读法 [r1]
- **RNA-Magnet**: 配体–受体评分预测 HSPC 目的地，与 LCM-seq 侧的细胞因子富集方向一致；signaling enrichment 把 CAR 判为 myeloid/lymphoid progenitor 的主要配体源 → [[rna_magnet_niche_attraction_prediction]] [r1]
- **IF**: 验证生态位组成（EC/SMC/fibroblast 层序 + `Emcn+` 窦），但**未**做蛋白层细胞因子定量 [r1]
- **HSPC 分布**: 尽管血管侧细胞因子输出更高，`Lin− Kit+` HSPC **并未**在血管生态位富集 → [[hspc_continuum_broadly_distributed_no_niche_enrichment]]（"输出不对称"与"细胞富集"是两件事）[r1]

## Specificity & Pitfalls

- **不可读作"每细胞表达更高"**: 该对比是**生态位层面**（细胞组成 × 每细胞输出），未做每细胞归一化的生态位间比较 [r1]。
- **不可读作 HSPC 富集**: 细胞因子输出的不对称**不代表** HSPC 空间分布的不对称（后者为"无生态位富集"）[r1]。
- **`Alpl` 反转坑**: non-vascular 的唯一成分 Osteo-CAR 是 `Alpl+`，而 Alpl 在 endosteum 普遍检出，**不能**用 `Alpl+` 反推"非血管"[r1]。
- **未回收细胞**: osteoclast / neuron / 成熟 megakaryocyte 缺失，其细胞因子贡献不在本对比内 [r1]。
- **频率非定量**: 生态位比例由 CIBERSORT 相对估计，样本解离协议混合且含压碎骨样本 [r1]。

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schläfli, K., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- 上下文页：[[baccin2020_bone_marrow_niche_sc_lcm]]。
- 方法：[[lcm_seq_laser_capture_microdissection_rnaseq]]、[[cibersort_deconvolution_of_lcmseq_niches]]、[[rna_magnet_niche_attraction_prediction]] [r1]。
- 统计为**生态位级 n = 4 组**的比较，未报告每生态位生物学重复数；p<0.001 的解读应限于本文口径 [r1]。