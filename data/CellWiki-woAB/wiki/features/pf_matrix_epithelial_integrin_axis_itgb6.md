---
id: pf_matrix_epithelial_integrin_axis_itgb6
type: feature
feature_kind: program
title: Fibroblast–Epithelial Matrix-Driven Integrin Axis (iTALK; epithelial ITGB6/αVβ6 ↔ fibroblast ECM collagen)
aliases: [iTALK PF interactome, ITGB6 integrin axis, 基质–整合素轴, fibroblast-to-epithelial matrix axis]
modalities: [rna]
key_cells: [pathologic_krt5neg_krt17pos_aberrant_basaloid_pf, myofibroblast_acta2_subepithelial_pf_lung, fibroblast]
---

# Fibroblast–Epithelial Matrix-Driven Integrin Axis (iTALK)

> PF 肺中 **成纤维细胞 → 上皮** 的配体–受体网络以**基质驱动（matrix-driven）信号、经整合素受体**为核心，且该轴富集 PF **差异表达基因**；上皮侧的供体**以 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 为主**（`ITGB6`/αVβ6 的**主要来源**）[r1]。反向（上皮 → 间充质）网络**更宽**，含生长因子、细胞因子、趋化因子及 Wnt 共受体[r1]。

## Composition / Mapping

- **成纤维 → 上皮（基质–整合素轴）**
  - 配体侧：**成纤维细胞 ECM 胶原**（`COL1A1` 等）[r1]
  - 受体侧：**整合素**；上皮侧以 **`ITGB6`（integrin αVβ6）** 为代表，`KRT5−/KRT17+` 细胞为其**主要来源**[r1]
  - **网络属性**：该方向**富集 PF 差异表达基因** → 判为疾病相关轴，而非稳态通用互作[r1]
- **上皮 → 间充质（宽网络）**：生长因子、细胞因子、趋化因子，经整合素、**Wnt 共受体**及其他通路[r1]
- **配套的上皮侧通路证据**：`KRT5−/KRT17+` 细胞富集**细胞黏附/运动、p53 信号、整合素信号**，及 MAPK/GSK3β/PKC-α 下游靶[r1]；其**空间位置紧贴高胶原灶**，与「胶原–整合素」配受体方向一致[r1]；**RNA-ISH** 确认 `KRT17`/`SOX9` 共定位[r1]
- **方法**：**iTALK**（配体–受体互作组推断）+ 结合差异表达富集[r1]

## Cross-modal Behavior

- **RNA（10x 3′ scRNA-seq）**：互作组为**计算推断**，为配体–受体对的**表达层**证据；不提供蛋白–蛋白结合或空间接触的直接证据[r1]。
- **Spatial（组织原位）**：`KRT5−/KRT17+` 与**高胶原灶**的紧贴关系 + 与 `SFTPC+`/`SCGB3A2+` 上皮的相邻关系，是该轴唯一的结构层支持[r1]。
- **方向性**：iTALK 给出的是**方向化网络（成纤维→上皮 / 上皮→间充质）**，而非因果；作者措辞为「matrix-driven signaling」「predominant source」，不得读作已验证的机制通路[r1]。

## Specificity & Pitfalls

- **排除项必须写明（否则会误读网络覆盖）**
  - **[[has1_high_subpleural_fibroblast_ipf]] 被排除**：位于**胸膜下、与上皮空间分离**，故不进入成纤维→上皮轴的计算[r1]
  - **[[lipofibroblast_human_lung]]（PLIN2+）与 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 被排除于 DE 富集**：**对照侧细胞数不足** → 该轴的「PF 富集」结论是**非对称口径**（一侧被排除）[r1]
- **`ITGB6` 的归属陷阱**：上皮侧 `ITGB6`/αVβ6 的**主要来源是 `KRT5−/KRT17+` 细胞**，而非 AT2/AT1 主体；把 `ITGB6` 归到「泛上皮」会错判供体[r1]。
- **`KRT5−/KRT17+` 细胞自身也表达 ECM/间充质基因**（`COL1A1`、`FN1`、ECM collagens、`CDH2`）→ 在互作组与共定位判读中它可能同时被读作「配体侧」，须以 **`-ACTA2 -PDGFRA -S100A4`** 与**上皮身份（`EPCAM+ TP63+ NKX2-1+`）**限定[r1]。
- **`VIM`/`S100A4` 不可用于本轴的细胞身份校验**（病肺特异性差）——见 [[diseased_lung_marker_specificity_caveat]] [r1]。
- **互作组 ≠ 功能**：本队列无阻断/敲除实验；αVβ6 的功能性结论需外部实验支撑（本页不作机制断言）[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **队列页**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；**assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **配套阅读**：成纤维细胞侧的空间分区见 [[pf_fibroblast_subtype_spatial_zoning]]（轴上的成纤维伙伴主要是 [[myofibroblast_acta2_subepithelial_pf_lung]]）；上皮侧来源的轨迹见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]。
- 待补：`ITGB6` 蛋白层（IHC/IF）定量与 αVβ6 功能阻断实验；跨队列（GSE122960 / GSE128033）互作组复算。