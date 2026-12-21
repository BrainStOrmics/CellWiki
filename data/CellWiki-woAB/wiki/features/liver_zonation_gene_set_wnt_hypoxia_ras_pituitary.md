---
id: liver_zonation_gene_set_wnt_hypoxia_ras_pituitary
type: feature
feature_kind: program
title: Hepatic Zonation Regulatory Axes — Pericentral Wnt (EC-derived) vs Hypoxia, Ras, Pituitary Hormones; ~2/3 Unexplained
aliases: [zonation regulatory axes, Wnt-hypoxia-Ras-pituitary zonation cues, liver zonation upstream signals, unexplained zonated gene fraction]
modalities: [rna, spatial]
key_cells: [hepatocyte, endothelial_cell]
---

# Hepatic Zonation Regulatory Axes (Wnt / Hypoxia / Ras / Pituitary)

> 用**外源扰动基因集 + 空间坐标**检验「什么信号定义了小叶位置」的回归式分析：把 APC-KO、慢性缺氧、Ha-ras 过活、垂体功能低下四类小鼠的差异表达基因投到 [[halpern2017_mouse_liver_zonation_spatial_reconstruction]] 的 **9 层坐标轴** 上，看它们落在哪一层 [r1]。结论是**pericentral Wnt（内皮来源）是主极**，其余三条为次级偏置，而 **3,496 个 zonated 基因中 2,314 个（~2/3）仍无法被这四轴解释** [r1]。

## Composition / Mapping

- **Pericentral Wnt（主导轴）** [r1]：
  - **APC-KO 上调基因**：810/3,496 命中 zonated 基因集，**中位层 = 1（pericentral）** [r1]
  - **APC-KO 下调基因**：193/3,496，**中位层 = 6（periportal）**，方向检验 **p < 10⁻³¹** [r1]
  - 低表达 pericentral `Axin2`（经典 Wnt 靶）本身 zonated，说明 Wnt 靶基因谱带可延伸到低丰度基因 [r1]
- **Chronic hypoxia（慢性缺氧）**：上调基因偏 **pericentral**，**p = 0.022** [r1]
- **Ha-ras（Ras 通路过活）**：上调基因偏 **periportal**，**p = 0.0001** [r1]
- **Pituitary / hypophysectomy（垂体功能低下小鼠）**：上调基因呈 **pericentral** 型表达谱，**p = 0.0054** [r1]
- **未解释残差**：**2,314 / 3,496** 个 zonated 基因不属于上述任一轴 [r1]
- **坐标定义**：层 1 = pericentral（`Glul`, `Cyp2e1` 极）；层 6/门管端 = periportal（`Ass1`, `Asl`, `Alb`, `Cyp2f2` 极）[r1]

## Cross-modal Behavior

- **读出于空间坐标**：本轴不是表达矩阵分析，而是「**基因集在 9 层坐标上的中位层**」检验 —— 需要 smFISH 地标推断的层坐标（[[smfish_single_molecule_rna_fish_landmarks]]）与 MARS-seq 转录组融合（[[mfphosphor_landmark_positional_registration_scrnaseq_smfish]]）[r1]
- **四个扰动臂均来自外部小鼠数据**：APC-KO / 慢性缺氧 / Ha-ras / 垂体切除的基因集是**先验基因集**，被投影到本图谱的坐标上，而非在本图谱内做实验 [r1]
- **pericentral Wnt 与氧梯度方向相反**：血流带来 O₂ 的是 periportal 端，而 Wnt 由 **pericentral 内皮**分泌 —— 二者构成小叶的**反向极性轴**，见 [[liver_pericentral_wnt_morphogen_field_ec_source]] [r1]
- **蛋白/空间层**：本页结论全部为 RNA 层 + 推断坐标；除 `Cyp8b1` IHC 外无蛋白验证 [r1]

## Specificity & Pitfalls

- **「Wnt 决定一切」是过度解读**：Wnt 只解释 810 个（上调侧）zonated 基因，剩余 2,314 个无已知归属 [r1]；任何把 zonation 简化为「Wnt 梯度」的表述都丢弃了 ~2/3 的观测。
- **p 值不可跨轴比较**：四条轴的检验统计（p<10⁻³¹ vs 0.022 / 0.0001 / 0.0054）对应不同基因集大小与不同检验，仅说明**方向偏置的显著性**，不构成「轴相对强弱」的排序 [r1]。
- **方向 ≠ 因果**：缺氧/Ras/垂体激素的偏置与 Wnt 的层极一致，但本分析不区分「直接调控」与「zonated 基因恰好富集在该通路」[r1]
- **禁食态 + 单时间点**：全部基因集投影基于禁食小鼠的一次空间重建 [r1]
- **不适用于人肝直接套用**：人肝一侧的 zonation 定量口径为 BH-ANOVA + SOM/dpt（[[aizarani2019_human_liver_atlas]]），无 9 层坐标、无这四条扰动臂的投影 [r1]

## References

- [r1] Halpern, K. B., Shenhav, R., Matcovitch-Natan, O., Toth, B., Lemze, D., Golan, M., Massasa, E. E., Bayd, R., Landen, S., Moor, A. E., Brand, L., Itzkovitz, S., & Amit, I. (2017). Single-cell spatial reconstruction reveals global division of labour in the mammalian liver. Nature, 542(7641), 352-356. 10.1038/nature21065 | year: 2017 | if: 50.5 | weight: 46

## Notes

- 相关：[[liver_pericentral_wnt_morphogen_field_ec_source]]（Wnt 场本体）、[[liver_metabolic_division_of_labour_multilayer_grading]]（分级框架）、[[liver_pathway_level_zonation_kegg]]（通路层落点）
- context：[[halpern2017_mouse_liver_zonation_spatial_reconstruction]]
- **核心数字**：810 / 193 / 2,314 / 3,496；p < 10⁻³¹、0.022、0.0001、0.0054 [r1]
- **待补**：2,314 个未解释基因是否由未鉴定形态发生素（例如 pericentral/periportal 的其他分泌因子）或形态发生素**组合**决定 —— 作者提出但未验证 [r1]