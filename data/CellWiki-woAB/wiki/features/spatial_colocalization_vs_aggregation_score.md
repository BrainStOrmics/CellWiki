---
id: spatial_colocalization_vs_aggregation_score
type: feature
feature_kind: spatial_niche
title: Visium Colocalization Score vs Aggregation Score (Same-Spot Co-Occurrence vs Broader Spatial Adjacency)
modalities: [spatial, rna]
aliases: [colocalization score, aggregation score, Visium co-occurrence score, CM spatial aggregation]
key_cells: [cd8_t_tem_tnf_responsive_cm_restricted, iga_plasma_cell, cd4_tfh_il6st]
---

# Visium Colocalization Score vs Aggregation Score

> Shi 2025 引入的一对空间读数：**colocalization score** 度量两个 subset 是否落在**同一个 Visium spot** 内，**aggregation score** 度量更宽的空间**邻接/聚集**（包含 colocalization 的情形）。二者用于把「同一微环境（same niche）」与「相邻微环境（neighbouring niche）」的断言分开 [r1]。

## Composition / Mapping

- **Colocalization score**：两个细胞 subset 在同一 Visium spot 内共现的程度（spot 级稀疏共现）[r1]
- **Aggregation score**：更广范围内的空间邻接/聚集程度，**colocalization 是其特例** — 因此 aggregation 通常 ≥ colocalization [r1]
- **解卷积基底**：Visium spot 为多细胞读数，先经 [[cell2location_deconvolution]] 得到 subset 比例，再计算上述评分[r1]
- **CM 排名**：各 CM 按**跨样本中位 aggregation score** 排序；**lymphocyte-rich CM 的 colocalization 最高** [r1]
- **配套 niche 调用**：与 CellCharter niche 一起使用，把 CM 的空间落位从「共现」翻译为「组织学分区」[r1]

## Cross-modal Behavior

- **Spatial（10x Visium）**：同一 spot 内的共现给出 colocalization；邻接 spot 层的富集给出 aggregation [r1]
- **Xenium / CODEX**：肠道 Xenium 与 Peyer's patch CODEX 提供**单细胞分辨率**的原位验证（CM05 的 inductive niche 落位）[r1]
- **scRNA（CoVarNet）**：模块成员关系来自样本级**共现网络**而非空间坐标（见 [[covarnet_multicellular_module_cooccurrence]]）；因此「同 CM」不蕴含「同 spot」[r1]
- **bulk**：aggregation/colocalization 仅存在于空间模态；bulk 上只能用模块活性分（见 [[gt_ex_gtex_bulk_module_classification_cmt]]）[r1]

## Specificity & Pitfalls

- **同 CM ≠ 同 spot**：一个 CM 的成员可以在不同 spot 各自共现（distal co-occurrence）；把 CM 成员直接画成「共定位」是最常见的误读[r1]
- **lymphocyte-rich CM 偏差**：共现评分在淋巴细胞富集模块天然更高（细胞密度大、spot 内细胞多），不可据此断言这些模块空间上更「紧密组织化」[r1]
- **spot 分辨率上限**：Visium 一个 spot 约含多个细胞，colocalization 是比例意义上的共现，不是细胞–细胞接触证据；需要 Xenium/CODEX 或成像验证[r1]
- **跨样本中位数的稳健性**：CM 排名基于跨样本中位 aggregation score，组织构成差异会影响该统计量；比较不同组织构成的数据集前须对齐构成[r1]
- **与邻近性方法的差别**：CoVarNet 是共现（local + distal），不是 proximity-only；CellCharter 式 niche 调用的分区结果与 CM 成员关系不可互证[r1]

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- 主要出处：Shi 2025 Ext. Data Fig. 6。
- 相关：[[covarnet_multicellular_module_cooccurrence]]、[[cm05_inductive_module_ltalb_tfh_niche]]、[[cm12_breast_menopausal_fibroblast_trajectory]]。