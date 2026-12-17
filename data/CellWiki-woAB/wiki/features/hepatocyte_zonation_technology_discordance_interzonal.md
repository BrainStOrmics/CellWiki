---
id: hepatocyte_zonation_technology_discordance_interzonal
type: feature
feature_kind: program
title: Hepatocyte Zonation Technology Discordance — Pericentral Nuclei-Favored vs Interzonal ScRNA-Favored/Dissociation-Damaged; Gene-Length Detection Bias (>37 kb nuclei, <15 kb cells)
aliases: [Zonation technology discordance, Interzonal dissociation damage, CV1 snRNA enrichment, Gene-length detection bias liver, IZ1 IZ2 scRNA enrichment]
modalities: [rna, spatial]
key_cells: [hepatocyte]
---

# Hepatocyte Zonation Technology Discordance (Pericentral vs Interzonal)

> 人肝 zonation 在 scRNA-seq 与 snRNA-seq **两法都可复现，但保真度不对等**：**pericentral（CV）基因偏向核**，**interzonal（IZ）状态偏向细胞且带解离损伤**。差异有两条独立来源 —— ① 基因长度依赖的检测偏置（**核偏好 >37 kb、细胞偏好 <15 kb**）；② 解离应激（snRNA-seq 中上调的 IZ 基因在 scRNA-seq 中**反而下降**）[r1]。

## Composition / Mapping

- **Pericentral / central-vein zone（CV）**: `CYP3A4`, `ADH4`, `GLUL`, `BCHE`；**CV1 簇在 snRNA-seq 中 ~2× 更频繁（17% vs 9%，P<1e-30）**；若干 CV 基因在 scRNA-seq 中**完全检不出**[r1]。
- **Periportal zone（PP）**: `HAL`, `CPS1`, `HMGCS1` —— **两模态一致**，可作 zonation 判读的阳性对照[r1]。
- **Interzonal（IZ1/IZ2）**: `HINT1`, `COX7C`, `APOC1`, `FABP1`, `MT2A`, `MT1G`, `NDUFB1`；IZ 签名与**人类显微切割 interzonal layer 4**（Halpern 型小叶网格）相关[r1]。
- **推定人类特有中间带簇**: `ALB`, `SERPINA1`, `TTR`, `APOA1`, `APOC3`, `HP`, `FTL`, `SAA1`, `STAB1`, `B2M`, `LIFR`；**缺 `HAL/CPS1/HMGCS1`**，且**无小鼠 zonation 相关** → 谱系归属未定、身份未确认[r1]。
- **Pathway 层**：hepatocyte 通路活性在 snRNA-seq 中**整体更高**（代谢/解毒方向）[r1]。

## Cross-modal Behavior

- **方向不对称（核心观测）**：snRNA-seq 中上调的 IZ 基因在 scRNA-seq 中**下调** —— 方向相反而非仅仅"检不出"，指向**解离损伤**（解离应激程序）而非生物学状态差异[r1]。
- **比例侧的模态 Delta**：IZ1/IZ2 在 scRNA-seq 中富集（**15%/9% vs 8%/3%，P<1e-15**）；CV1 反向（sn 17% vs sc 9%）[r1]。
- **检测层面的长度偏置**：snRNA-seq（含 intronic 序列）偏好 **>37 kb** 基因，scRNA-seq 偏好 **<15 kb** 基因 —— 决定"哪一法能看见哪个基因"，与细胞状态无关[r1]。
- **ambient / 组成差异**：snRNA-seq 捕获**更多环境 RNA**（须 **SoupX** 过滤）、但**宿主-线粒体/核糖体 UMI 占比更低**[r1]。
- **Spatial 验证**：CV、PP、IZ 三套签名均在 **Visium** 沿 porto-central 轴成立 → zonation 本身不是技术伪影，**错的是模态间的相对权重**[r1]。

## Specificity & Pitfalls

- **禁止跨模态比较"比例"**：IZ1/IZ2 的 scRNA-seq 富集 与 CV1 的 snRNA-seq 富集是**技术侧偏差 + 组织丰度的混合**，不可任一方直接读作组织占比[r1]。需与 [[snrna_vs_scrna_cell_recovery_modality_stratification]] 一并记账。
- **"仅 snRNA-seq 检出"≠不表达**：判型前先查基因长度；<15 kb 的基因在核数据里系统性丢失，>37 kb 的基因在细胞数据里系统性丢失[r1]。
- **解离应激的定向判据**：若某程序在 snRNA-seq 高、scRNA-seq 低（且为解离/应激类），先判为**解离损伤**，不要写成"核内富集的生物学亚型"[r1]。
- **ALB+ 中间带簇不得外推**：该簇缺 periportal 门控（`HAL/CPS1/HMGCS1`）、无小鼠对应，**只能标为"identity unconfirmed / lineage assignment open"**，禁止直接命名为新的肝细胞亚型[r1]。
- **与既有 zonation 记录的兼容**：Aizarani 2019（[[hepatocyte]]）给出"41% 表达基因 zonated、pod 为梯度而非亚型"；本页的 IZ/CV 簇只是同一连续轴的**离散化采样**，不构成新 cell_type[r1]。
- **与小鼠跨物种时不作一一对应**：人 IZ 簇的候选身份需先排除小鼠 zonation 无对应这一事实[r1]。

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X. Z., Thippard, C., MacParland, S. A., et al. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **实用规则**：报告人肝 zonation 时，pericentral 用 snRNA-seq 优先、interzonal 用 scRNA-seq 优先但须解离应激扣减、periportal 两法皆可；跨模态只比**方向**，不比**幅度**。
- 相关页：[[hepatocyte]]、[[andrews2022_human_liver_paired_sc_sn_rna_atlas]]、[[harmony_batch_integration_paired_sc_sn]]、[[snrna_vs_scrna_cell_recovery_modality_stratification]]。