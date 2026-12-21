---
id: myofibroblast_acta2_subepithelial_pf_lung
type: cell_identity
granularity: cell_state
title: Subepithelial ACTA2+ Myofibroblast (αSMA+/LUM+/COL1A1+; airway-adjacent and cystic remodeling)
aliases: [ACTA2+ myofibroblast (PF), αSMA+ myofibroblast, PF myofibroblast, Subepithelial myofibroblast, ACTA2+ LUM+ myofibroblast]
cl_id: CL:0000186
parent: fibroblast
confused_with: [has1_high_subpleural_fibroblast_ipf, lipofibroblast_human_lung, smooth_muscle_cell, fibroblast, fibromyocyte_human]
core_signature:
  rna:
    pos: [ACTA2, LUM, COL1A1]
    neg: [EPCAM, PTPRC, PECAM1, MYH11]
---

# Subepithelial ACTA2+ Myofibroblast (αSMA+/LUM+/COL1A1+)

> 肺纤维化中**扩张的肌成纤维细胞状态**：核心门控 `ACTA2+`（αSMA）`LUM+` `COL1A1+`，**空间上位于大气道周围的 subepithelial 区与囊性重塑（cystic remodeling）区** —— 与胸膜下的 [[has1_high_subpleural_fibroblast_ipf]]、弥散的 [[lipofibroblast_human_lung]] 三分 PF 基质空间[r1]。也是**基质驱动整合素轴中成纤维侧的主要伙伴**（iTALK）[r1]。

## Contexts

### Homo sapiens · Lung (PF / IPF)  <!-- 纤维化肺；本状态在 PF 扩张 -->
- **RNA** (`10x Chromium 3′ scRNA-seq`, 114,396 cells / 5,232 间充质细胞, 20 PF + 10 control): +ACTA2[r1], +LUM[r1], +COL1A1[r1]
- **丰度方向**：**在 PF 中扩张**（成纤维细胞总体 ↑；本亚型为其中之一）[r1]
- **Spatial** (`spatial assignment`): **subepithelial —— 大气道（large airways）周围** 与 **囊性重塑区（cystic remodeling）**；与 [[has1_high_subpleural_fibroblast_ipf]] 的胸膜下定位**互斥**、与 [[lipofibroblast_human_lung]] 的弥散间质/肺泡周定位**不同**[r1]
- **互作组** (`iTALK ligand–receptor`): **基质驱动的整合素轴**的成纤维侧主伙伴 —— 基质（胶原）信号经整合素受体指向**上皮侧 `ITGB6`/αVβ6**（主要来源为 `KRT5−/KRT17+` 病理上皮）；该轴向为**由 PF 差异表达基因富集**得出 —— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]] [r1]
- **与上皮的接触**：`KRT5−/KRT17+` 上皮细胞**紧贴高胶原灶**（intimately overlies foci of high collagen），与本页的 ECM 输出在空间上对应[r1]

### Homo sapiens · Lung (nonfibrotic control)  <!-- 对照侧 -->
- **RNA** (`10x 3′ scRNA-seq`): 成纤维细胞及其亚型在对照肺中亦存在但**丰度低于 PF**；本页判读为**比例扩张**而非「PF 独有」（与 IPF 专属的 [[has1_high_subpleural_fibroblast_ipf]] 不同）[r1]

## Distinguishing

- **vs [[has1_high_subpleural_fibroblast_ipf]]**: `HAS1hi`、**紧邻胸膜下**且**仅自 IPF 回收**；本页 `ACTA2+`、**上皮下/大气道旁**、PF 中扩张但非 IPF 独有。空间轴上二者互斥 —— 见 [[pf_fibroblast_subtype_spatial_zoning]] [r1]。
- **vs [[lipofibroblast_human_lung]]**: 后者 `PLIN2+ APOE+`、**弥散间质/肺泡周**、非收缩；本页 `ACTA2+`、subepithelial[r1]。
- **vs [[smooth_muscle_cell]]**: 成熟 SMC 保留**收缩机器（`MYH11`、`CNN1`、`MYL9`、`TAGLN`）**且**无高 ECM 胶原程序**；本型是 `ACTA2+ LUM+ COL1A1+` 的**基质产出型**。⚠ `ACTA2` 在肌成纤维、肌纤维母、SMC、周细胞间**共享**，不可单基因定身份 —— 须并看 `LUM/COL1A1` + `-MYH11/-CNN1` 之组合[r1]。
- **vs [[fibromyocyte_human]]**: 后者 `ACTA2+ MYH11+ CNN1+ TAGLN+` 高度收缩（平滑肌样）；本页为 ECM 产出型肌成纤维[r1]。
- **vs [[fibroblast]]（`LUM+` pan-fibroblast）**: 本页 `LUM+` 与 pan-fibroblast 共享（`LUM+` 为**共享内核**，不足以拆分亚型）；区分须靠 `ACTA2`(+ 收缩/ECM 组合) 与空间定位[r1]。

## Annotation Pitfalls

- **`ACTA2` 四向混淆**：肌成纤维（本页）、平滑肌、周细胞、肌纤维母细胞均 `ACTA2+`。本文只以 `ACTA2+ LUM+ COL1A1+` + subepithelial 定位界定本簇；跨图谱搬运单基因门控会系统性误判[r1]。
- **「subepithelial」是空间指派而非 marker**：本文的空间定位来自取样区带/深度分析，**不是**一个可迁移的分子门控；把它写成 marker 组合会失真[r1]。
- **囊性重塑区的判读**：囊性/蜂窝样重塑上皮在重塑区呈现**斑片状、近乎单一分泌表型**的区域；本页的「cystic remodeling」定位须与该上皮重塑一起读，不可据 `ACTA2+` 单独推断重塑程度[r1]。
- **终末期 explant 语境**：队列为**终末期** explant 肺，且采样限**胸膜下 ~2 cm 内**；不得据此外推为早期病变或全肺深部的分布[r1]。
- **`MYH11` 的阴性门控强度**：本页以 `MYH11−`（相对平滑肌）作辅助判别，但 scRNA-seq 3′ 对高表达收缩基因的检测与 cluster 大小有关，**浅测序样本中的阴性不可作为绝对排除**[r1]。
- **`cl_id: CL:0000186`**（myofibroblast）为本型提供的本体锚；`parent: fibroblast` 表示其在本文中由成纤维谱系亚型划分得到[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shih, A. R., Miller, R., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **主图谱 context**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]（GEO GSE135893）。
- **空间三分**：见 [[pf_fibroblast_subtype_spatial_zoning]]（上皮下 ACTA2+ / 胸膜下 HAS1hi / 弥散 PLIN2+ / 共享 LUM+）[r1]。
- **互作伙伴**：[[pf_matrix_epithelial_integrin_axis_itgb6]]（iTALK；上皮 `ITGB6` ↔ 成纤维 ECM 胶原）[r1]。
- **同队列的旁支**：间充质区室另含**平滑肌细胞**与**间皮细胞（mesothelial cells）**[r1]。
- **assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]（外周 explant 解离 + 10x 3′ + SCTransform）。
- **待补**：αSMA 蛋白层（IF/IHC）与 subepithelial 定位的共标；与囊性重塑区上皮的空间共定位定量；`MYH11`/`CNN1` 蛋白层以判「真 SMC vs 肌成纤维」；外部队列（GSE122960 / GSE128033）中的重现性。