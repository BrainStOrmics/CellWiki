---
id: pf_epithelial_trajectory_at2_scgb3a2_to_krt17
type: feature
feature_kind: program
title: 'PF Epithelial Remodeling Trajectory: AT2 / SCGB3A2+ → Transitional AT2 (SFTPC+/AGER+) → KRT5−/KRT17+'
aliases: [PF epithelial trajectory, AT2 to KRT17+ trajectory, Slingshot PF epithelium, aberrant basaloid trajectory, PF 上皮重塑轨迹]
modalities: [rna, spatial]
key_cells: [transitional_at2_ager_cav1_krt8_fibrotic, pathologic_krt5neg_krt17pos_aberrant_basaloid_pf, at2_quiescent_wif1_hhip, scgb3a2_secretory_cell, at1_cell_ager_cav1_human_lung]
---

# PF Epithelial Remodeling Trajectory: AT2 / SCGB3A2+ → Transitional AT2 → KRT5−/KRT17+

> **肺纤维化上皮重塑的伪时序轴**：`AT2` 与 `SCGB3A2+` 分泌细胞**汇合**于 [[transitional_at2_ager_cav1_krt8_fibrotic]]（`SFTPC+/AGER+`、`CAV1+`、`SOX4+`），再由其走向 **PF 独占**的 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]（`SOX9hi MMP7hi ITGB6+ CDKN2Ahi`）[r1]。该轴由 **Slingshot 伪时序（限定 PF-only cells）+ TooManyCells 递归聚类**双法互证[r1]。

## Composition / Mapping

- **起点（分歧）**：[[at2_quiescent_wif1_hhip]]（`SFTPC+ NKX2-1+`）**或** [[scgb3a2_secretory_cell]]（`SCGB3A2`-only、带肺泡转录输入 `NKX2-1/HOPX/CAV1` + surfactant + MHC-II）[r1]。
- **汇合点**：[[transitional_at2_ager_cav1_krt8_fibrotic]] —— **残留 AT2 程序 + AT1 标记 `AGER`/`CAV1`**，`KRT8+`  aberrant-basaloid-like；**SFTPC+/AGER+ 共表达在对照与 PF 中均由 ISH 确认**（即该态并非 PF 独有，但 PF 中受推移）[r1]。
  - **分支到 AT1**：Slingshot 同时给出 `AT2 → AT1` 与 `SCGB3A2+ → transitional AT2 → AT1` 两支（在 UMAP / PCA / 线性嵌入下**均稳健**）[r1]
  - **子集**：一部分 transitional AT2 表达 `SCGB3A2`[r1]
- **终点**：[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]（**PF 近乎独有**；见该页 marker 全表）。其**推断来源**即 Slingshot（PF-only cells）给出的 `AT2 或 SCGB3A2+ → transitional AT2 → KRT5−/KRT17+`[r1]。
  - **Spatial 支持**：`KRT5−/KRT17+` 细胞**紧贴高胶原灶表层**，并与 `SFTPC+`、`SCGB3A2+` 上皮细胞**相邻**（PF 中成立、对照中不成立）[r1]
  - **In situ 支持**：RNA-ISH 确认 PF 组织中 `KRT17`/`SOX9` 共定位[r1]
- **TFBS / 调控层**：两条臂共同富集 **SOX family** 转录因子结合；同时 **NR1D1 抑制因子（repressor）程序**在 PF 中**近乎不可检出**（提示该抑制轴在 PF 被解除）[r1]。
- **衰老耦合**：`SOX4`/`SOX9` 与 `CDKN1A`（p21，senescence）**相关**；`KRT5−/KRT17+` 细胞同时 `CDKN2A`/p16-hi[r1]。

## Cross-modal Behavior

- **RNA（10x 3′ scRNA-seq, SCTransform）**：**伪时序仅用 PF 来源细胞**构建，对照细胞不参与排序；因此该轴描述的是「**PF 内部的重塑方向**」，不是「正常分化路径」[r1]。
- **Spatial（ISH / 组织原位）**：`SFTPC+/AGER+` 双阳（transitional AT2）、`KRT17+/SOX9+` 共定位、`SCGB3A2+` 细胞内 `SFTPC` 共表达比例（对照 **5.4%** → PF **13.7%**）均由 ISH 独立定量[r1]。
- **伪时序 vs 丰度**：伪时序给出的是**方向性假设**，不提供单细胞层面分级（见 Pitfalls）；比例变化则另有 ISH 定量支持[r1]。

## Specificity & Pitfalls

- **分辨率不足以逐细胞定阶段**：作者明确声明伪时序**分辨率不足以把单个细胞分配到阶段**；该轴应作为**群体级**叙述使用，禁止在单细胞层面写「此细胞处于第 X 步」[r1]。
- **不与小鼠 LNEP 等同**：本轨迹终点的 `KRT5−/KRT17+` 人群与小鼠标注的 **lineage-negative epithelial progenitor（LNEP）** 是**不同实体**（`-KRT5` 而 LNEP 含 `Krt5+` 亚群；起源、物种语境不同）→ 禁止跨物种互推[r1]。
- **`SOX4`/`SOX9`–`CDKN1A` 为相关性**：衰老耦合是**表达相关**证据，非谱系瘢痕/衰老示踪实验[r1]。
- **对照侧细胞不足**：[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 因对照细胞数不足被排除在**差异表达富集**之外 → 该轴的「PF 特异上调」部分来自**簇身份**而非对照组 DE 统计[r1]。
- **起点二选一的语境差异**：`SCGB3A2+` 通路在 PF 中比例↑且携带肺泡转录输入（`HOPX`/`CAV1`），但其 `SFTPC` 共表达仅为**小比例**（13.7%）→ 不要把 `SCGB3A2+` 直接读作 AT2 样细胞[r1]。
- **`HOPX` 不能作为该轴上的判别标记**：在病肺中特异性差（见 [[diseased_lung_marker_specificity_caveat]]）[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **队列页**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；**assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **方法**：Slingshot（PF-only cells）+ **TooManyCells** 递归聚类复现同向分支[r1]。
- **对称轴**：本轴与基质侧的空间分区（[[pf_fibroblast_subtype_spatial_zoning]]）与基质–整合素互作（[[pf_matrix_epithelial_integrin_axis_itgb6]]，上皮侧 `ITGB6`/αVβ6 主要由 `KRT5−/KRT17+` 提供）配套阅读[r1]。
- 待补：本轴的蛋白层（KRT17/SOX9/AGER/SFTPC 多重 IF）原位定量；跨队列（Reyfman/Morse）同轴复算。