---
id: lipofibroblast_human_lung
type: cell_identity
granularity: cell_type
title: Human Lung Lipofibroblast (PLIN2+ APOE+; diffuse interstitial/perialveolar fibrosis-expanded stromal state)
aliases: [Lipofibroblast, LIF, Human lipofibroblast, PLIN2+ lipofibroblast, 脂成纤维细胞, PLIN2+ lipofibroblast-like cell, PF PLIN2+ fibroblast]
cl_id: null
parent: fibroblast
confused_with: [alveolar_fibroblast_spint2_gpc3, myofibroblast_alveolar_duct_human, adventitial_fibroblast_serpinf1_sfrp2]
core_signature:
  rna:
    pos: [PLIN2, APOE]
    neg: [MYH11, EPCAM, PTPRC, PECAM1]
---

# Human Lung Lipofibroblast (PLIN2+ APOE+)

> **人特异**的肺泡区室基质型：`PLIN2+ APOE+` 的**脂质处理（lipid-handling）**节目。作者指出该类节目的基因在**人**被**整合**进单一类型，而在**小鼠**分散在肺泡成纤维细胞/肌成纤维细胞中——因此本型被判定为**人特有**（human-specific）[r1]。

## Contexts

### Homo sapiens · Lung (normal, alveolar)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): +PLIN2[r1], +APOE[r1]；脂质处理节目为本型核心判别[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证[r1]
- **Spatial** (`multiplexed smFISH`): 肺泡区室定位；≥2 名与测序不同供体、≥10 视野[r1]
- **分选区室**: `EPCAM− CD31− CD45−` 三阴基质组分；属 9 个基质类型之一[r1]

### Homo sapiens · Lung (PF / peripheral fibrotic)  <!-- 增量：Habermann 2020 -->
- **RNA** (`10x Chromium 3' scRNA-seq`, 20 PF vs 10 control, 外周 ≤2 cm 胸膜): **+PLIN2** 的 lipofibroblast-like 亚型在 PF 中**比例升高（expanded）**[r2]；本亚型与 [[myofibroblast_acta2_subepithelial_pf_lung]]、[[has1_high_subpleural_fibroblast_ipf]] 同属 5,232 个基质细胞的成纤维亚型体系（**成纤维细胞整体在 PF 中上升**）[r2]
- **Spatial** (`Spatial transcriptomics` / 组织定位): **弥散分布于间质/肺泡周（diffuse interstitial / perialveolar）** —— 与 **subepithelial**（气道/囊性重塑周围）的 `ACTA2+` 肌成纤维细胞、以及**紧贴胸膜下（immediate subpleural）** 的 `HAS1-hi` 成纤维细胞**三者空间分离**[r2] —— 见 [[pf_fibroblast_subtype_spatial_zoning]]
- **分选区室**: 基质组分 `EPCAM− CD31− CD45−`；本文中基质区室显著小于上皮区室（37,325 EPCAM+ 上皮 vs 5,232 基质）[r2]
- **相互作用组学（iTALK）**: 本亚型**被排除**在差异表达富集分析之外 —— 原因是**对照侧细胞数不足**，属统计功效限制[r2] —— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]]

### Mus musculus · Lung (normal)  <!-- 缺失对照 -->
- **RNA** (`cross-species comparison`): 小鼠**无**本型对应簇；脂质处理基因在小鼠侧分布于**肺泡成纤维细胞与肌成纤维细胞**，形成「**表达模式切换（Type 3 expression switch）**」格局的一部分 → 见 [[human_lung_types_mouse_evolution_divergence]] [r1]

## Distinguishing

- **vs [[alveolar_fibroblast_spint2_gpc3]]**: 后者以 `SPINT2+ FGFR4+ GPC3+` 与兴奋性/谷氨酸能节目 + 补体/免疫招募节目为特征；本型以 `PLIN2+ APOE+` 脂质节目为判别[r1]。
- **vs [[myofibroblast_alveolar_duct_human]]**: 后者 `ACTA2+ ASPN+ FGF18+ WIF1+`、位于**肺泡管**；本型非收缩、肺泡间质[r1]。
- **vs [[adventitial_fibroblast_serpinf1_sfrp2]]**: 后者 `SERPINF1+ SFRP2+ PI16+`、包绕血管与邻近气道[r1]。
- **vs [[fibromyocyte_human]]**: 后者 `ACTA2+ MYH11+ CNN1+ TAGLN+` 高度收缩[r1]。
- **vs [[myofibroblast_acta2_subepithelial_pf_lung]]（`ACTA2+` 肌成纤维，PF 扩张）**: 后者 `αSMA+/LUM+/COL1A1+`、**subepithelial 围绕大气道与囊性重塑区**；本页为**弥散间质/肺泡周**分布[r2]。两者的分离轴是**空间分区**（见 [[pf_fibroblast_subtype_spatial_zoning]]）[r2]。
- **vs [[has1_high_subpleural_fibroblast_ipf]]（`HAS1-hi`，IPF 独有）**: 后者 `COL1A1+`、**仅取自 IPF 肺**、**几乎只定位在紧邻胸膜下区**，并在 PF 中自胸膜向深部**最大浸润深度增大**；本页为**弥散**分布而非胸膜下限制[r2]。
- **vs [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]**: 后者虽表达 `COL1A1`/`FN1` 等 ECM 基因，但 `EPCAM+ KRT17+ TP63+` 且 `-PDGFRA`/`-ACTA2`，是**上皮**身份；**不得**因 ECM 基因共表达而归入本页[r2]。

## Annotation Pitfalls

- **`APOE` 不是本型独有**：`APOE` 亦见于巨噬/髓系（如 `APOC1+ APOE+` 的 TREM2+ DC 亚群节目）与肝脏星状细胞语境；在肺基质中，`PLIN2 + APOE` **联合**才可读作脂质处理型基质，且必须限定 `-PTPRC`（非免疫）[r1]。
- **"lipofibroblast" 的物种陷阱**：小鼠中存在经典 lipofibroblast 研究文献，但本文的**人**类型划分与小鼠标注不同——脂质节目在小鼠侧**并入肺泡成纤维/肌成纤维**；因此**不得**把小鼠 `Lipofibroblast` 术语与本型一一对应，也不得用小鼠数据否定本型[r1]。
- **功能未定**：本型被描述为「**脂质处理节目**」，本文未提供脂滴形态学、视黄酸/甘油磷脂代谢或肺表面活性物质转运的功能实验；"lipid-handling stromal state" 是**转录层**称谓[r1]。
- **基因整合 ≠ 细胞新发生**：作者的措辞是**基因节目的整合（consolidated）**——不要读作"人长出了新的细胞谱系"[r1]。
- **无批次校正**：跨供体比例不可直接比较[r1]。
- **`cl_id: null`**：本文未给 Lipofibroblast 可用的本体映射；`parent: fibroblast` 仅作谱系归属。
- **「被排除于互作组分析」≠「不参与信号对话」**：Habermann 2020 把本亚型（与 `KRT5−/KRT17+` 上皮）**排除**在 iTALK 差异表达富集之外，理由是**对照侧细胞数不足**[r2]。这是**统计功效**问题，**不得**读作「本亚型在 PF 中无信号互作」——作者反而指出 iTALK 的**纤维化–上皮轴由基质（ECM 胶原）驱动并通过整合素受体**实现[r2]。
- **「PF 扩张」的方向限定**：本亚型在 PF 中比例**升高**，但该结论来自 `10x 3'` scRNA-seq 的**相对比例**，本文**未做批次校正**，且对照供体 8/10 有吸烟史 → 跨供体比例**不可直接比较**[r2]。
- **基质基因的归属陷阱（疾病肺通用）**：在**疾病肺**中 `VIM`、`S100A4` 对间充质/免疫的**特异性差**，作者列为通用 caveat[r2] —— 见 [[diseased_lung_marker_specificity_caveat]]。识别基质身份应优先 `PDGFRA`/`DCN` 类，而非 `VIM`/`S100A4`。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r2] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；跨物种格架：[[human_lung_types_mouse_evolution_divergence]]。
- **配套人特异型**：与 [[alveolar_capillary_endothelial_cap_a]] 的候选 culprit 提名、[[ionocyte_pulmonary]] 的极端稀有性同属本图谱的"人特异/新发现"叙事线[r1]。
- 待补：`PLIN2` 蛋白（脂滴染色 PLIN2/Oil-Red-O/BODIPY）确认脂滴存在；`APOE` 分泌功能；与 AT2 的视黄酸/表面活性物质代谢互作。