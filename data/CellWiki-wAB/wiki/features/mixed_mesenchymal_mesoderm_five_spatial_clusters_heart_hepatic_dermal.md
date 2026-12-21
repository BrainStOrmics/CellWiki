---
id: mixed_mesenchymal_mesoderm_five_spatial_clusters_heart_hepatic_dermal
type: feature
feature_kind: spatial_niche
title: Mixed Mesenchymal Mesoderm as a State Split into 5 Spatially Distinct Clusters — Cardiac (BMP), Hepatic Mesenchyme, and Proepicardial (Tbx18+ Wt1+)
aliases: [mixed mesenchymal mesoderm, mesenchymal mesoderm 5 clusters, cardiac mesenchyme cluster 1, hepatic mesenchyme clusters 2-3, proepicardium Tbx18 Wt1, somatic mesoderm dermis clusters 4-5]
modalities: [spatial, rna]
key_cells: [mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2, mouse_embryo_endothelial_cdh5_interspersed]
---

# Mixed Mesenchymal Mesoderm：空间坐标拆出的 5 个解剖簇

> 8–12 体节期小鼠胚胎里那块**迁移性、ECM 弥散、被一套压倒性转录签名支配**的间充质中胚层，在**解离图谱中只是一个细胞类型/状态**；加入**空间坐标**后分裂为 **5 个空间上可区分的簇** —— 心脏相关（簇 1）、肝间充质（簇 2–3）、前心外膜（簇 3）、体壁→真皮（簇 4–5）[r1]。作者据此主张：**mixed mesenchymal mesoderm 是解剖「state」而非 cell type**[r1]。

## Composition / Mapping

| 簇 | 空间位置 | 身份读出 |
|---|---|---|
| **簇 1** | 覆于成形心脏之上 | cardiac mesoderm / 心包间充质，**BMP 信号富集**[r1] |
| **簇 2** | 隔膜 transversum / 成形肝板 | **肝间充质**（hepatic mesenchyme）[r1] |
| **簇 3** | 隔膜 / 成形肝板，位于**成形心脏的尾侧** | 共表达前心外膜 `Tbx18` + `Wt1` → **前心外膜（proepicardium）**；亦贡献肝间充质[r1] |
| **簇 4–5** | 向**体壁**方向 | somatic mesoderm → **真皮（dermis）**[r1] |

- **判定依据是坐标，不是表达谱**：5 个簇的**转录签名本身高度相似**（同一 overriding signature），因此**解离数据里无法分离**；空间位置是唯一可用判别轴[r1]。
- **邻接关系（生态位逻辑）**：**心脏来源的 BMP + 隔膜间充质的 FGF** 共同指令**前肠肝化（hepatic fate）**[r1] → 簇 1 的 BMP 富集与簇 2–3 的肝间充质位置在空间上构成一条**旁分泌指令链**。
- **与心肌的空间界定**：心肌群体（[[mouse_embryo_heart_tube_cardiomyocyte_ttn_popdc2]]）与其腹侧的簇 1 在**置换接触图**上分属不同空间结构；心肌 `Ttn`/`Popdc2` 最高，簇 1 则以其**腹侧覆层**的解剖位置被定义[r1]。
- **与内皮的对照**：[[mouse_embryo_endothelial_cdh5_interspersed]] 全胚弥散，**不**产出这种「位置=身份」的划分 → 说明**空间内聚性本身是细胞类型的性质**[r1]。

## Cross-modal Behavior

- **Spatial（seqFISH，单细胞级，靶向面板）**：5 簇划分**只在加入坐标后成立**；面板内的 `Tbx18`/`Wt1` 是簇 3 的可直接观测判别基因（面板内），而 BMP/FGF 通路的整体富集读数是**簇级富集分析层**的结果，不等于逐细胞通路活性测量[r1]。
- **解离 scRNA（E8.5 原肠胚图谱）**：mixed mesenchymal mesoderm 在 [[mouse_gastrulation_early_organogenesis_pijuansala2019]] 中表现为**单一转录状态** → 该图谱**无法**给出本节 5 簇的区分；MNN 映射把这 5 簇细胞投回同一参考簇（见 [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]）[r1]。
- **插补（imputed）通道**：本簇的面板外基因（含大部分 BMP/FGF 通路成员）来自最近邻加权插补（中位归一化得分 0.73），须写成「imputed」[r1]（见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]）。
- **分割风险**：间充质是**ECM 弥散、边界最弱**的区域，cadherin 抗体分割在此处误差最大 → 「簇 1 覆于心脏之上」这类邻接断言须回看成像边界（见 [[seqfish_sequential_fish_hydrogel_organogenesis]]）[r1]。

## Specificity & Pitfalls

- **禁止把 5 簇读作 5 个 cell type**：作者口径为**一个 state 的 5 个解剖位置**；建页/引用须写 `mixed mesenchymal mesoderm (Lohoff 2022 空间簇 1–5)`。
- **簇 3 的双重身份**：它既位于肝板一侧、又共表达前心外膜 `Tbx18`+`Wt1` → **不可**把 `Tbx18+`/`Wt1+` 单独读作「肝间充质」或「心外膜已成形」；判别还需**尾侧位置**证据[r1]。
- **BMP/FGF 的「配体来源」归属是解剖邻接推断**：「心脏 BMP + 隔膜 FGF 指令肝化」是**空间邻接 + 已知通路语义**的组合推论，不是受体–配体扰动实验；不得写成已证因果[r1]。
- **切片几何限制**：矢状切片左右平面可变；**胚胎 2 尾端倾斜**抽稀了中胚层/尾部群体 → 簇 4–5（体壁向）的比例读数受该胚胎偏差影响（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]。
- **真皮结论是推断的终点**：簇 4–5 「somatic mesoderm → dermis」是**空间连续 + 已知胚胎学**的推论，非本时相的谱系追踪证据[r1]。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **上游 context**: [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]；**平台**: [[seqfish_sequential_fish_hydrogel_organogenesis]]；**映射/插补**: [[spatial_mnn_atlas_reference_mapping_and_neighbor_imputation]]
- **更一般的原理页**: [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]
- **时相**: 8–12 体节期（E8.5–E8.75）单时点快照；与 E9.5 起的 [[mosta_mouse_organogenesis_stereoseq_chen2022]]（bin50 域）**不可互作 marker 极性搬运**[r1]
- **Conflict status**: 单篇文献入库，与既有页面 `[rN]` 无 marker 极性/富集方向冲突，未登记 `contradictions.md`