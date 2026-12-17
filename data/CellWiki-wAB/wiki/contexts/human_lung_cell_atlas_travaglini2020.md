---
id: human_lung_cell_atlas_travaglini2020
type: context
title: Human Lung Molecular Cell Atlas (Travaglini 2020)
species: Homo sapiens
tissue: Lung
uberon_id: UBERON:0002048
aliases: [Human Lung Cell Atlas, Travaglini 2020 lung atlas, HLCA 2020, LungMAP human lung atlas]
conditions: [normal, matched peripheral blood]
---

# Human Lung Molecular Cell Atlas (Travaglini 2020)

> 成人人类肺的分子细胞图谱基线（3 名供体，10x Chromium 3′ + Smart-seq2，75,066 cells），采样覆盖**近端支气管 → 细支气管 → 远端肺泡**三区带，并配对两个个体的**外周血**。FACS 前瞻分选：`EPCAM+`（上皮）、`CD31+CD45+`（内皮/免疫）、`EPCAM−CD31−CD45−`（基质），血液侧另按免疫谱系均衡分选。共 **58 个转录组学上可分的群体**（15 上皮 / 9 内皮 / 9 基质 / 25 免疫），回收 **41/45 经典类型（91%）**、其中 **11 个此前缺乏高质量 scRNA 谱的类型**、**14 个新类型** [r1]。

## Spatial Compartments

- **Proximal large airway（大肠/支气管，假复层）**: [[basal_cell_proximal_airway]]（Bas-px）、[[serous_cell_airway]]、粘液纤毛系统（ciliated / club / goblet / neuroendocrine）[r1]
- **Small airway（细支气管，简单柱状）**: [[basal_cell_proximal_airway]]（Bas-d 远端型）、club / ciliated / [[ionocyte_pulmonary]] [r1]
- **Alveolar parenchyma**: [[at2_quiescent_wif1_hhip]]、[[at2_signaling_wnt_wnt5a]]、AT1、[[alveolar_capillary_endothelial_cap_a]]、[[alveolar_fibroblast_spint2_gpc3]]、[[alveolar_macrophage_cd69_resident]] [r1]
- **Perivascular / adventitial**: [[bronchial_vessel_endothelial]]（Bro1/Bro2，环绕支气管）、adventitial fibroblast、[[pericyte_tbx5_human_lung]]、[[fibromyocyte_human]] [r1]
- **Matched peripheral blood（配对外周血，2 例）**: [[nonclassical_monocyte_cx3cr1_homing]]、经典单核、T/B/NK 血侧对照 [r1]

## Cell Roster

### normal （组织，肺实质）
- **Epithelial（15 型）**: [[basal_cell_proximal_airway]]、[[at2_quiescent_wif1_hhip]]、[[at2_signaling_wnt_wnt5a]]、[[ionocyte_pulmonary]]、[[serous_cell_airway]]、AT1、ciliated、club、goblet、neuroendocrine、Bas-p（增殖）、Bas-d（分化中）[r1]
- **Endothelial（9 型）**: [[alveolar_capillary_endothelial_cap_a]]、[[bronchial_vessel_endothelial]]、arterial / venous / lymphatic / systemic venule 内皮 [r1]
- **Stromal（9 型）**: [[alveolar_fibroblast_spint2_gpc3]]、[[lipofibroblast_human_lung]]、[[fibromyocyte_human]]、[[pericyte_tbx5_human_lung]]、adventitial fibroblast（`SERPINF1+ SFRP2+ PI16+`）、myofibroblast（`ACTA2+ ASPN+ FGF18+ WIF1+`）、airway/vascular smooth muscle [r1]
- **Immune（25 型）**: [[alveolar_macrophage_cd69_resident]]、[[dc_igsf21_ccr1_asthma]]、EREG+ DC（`EREG VEGFA AREG`）、TREM2+ DC（`APOC1 APOE CYP27A1`）、MP-p 与 NK/T-p 增殖态、mast / NK / T / B / plasma cell [r1]

### matched peripheral blood （配对血，2 例）
- **Immune 对照**: [[nonclassical_monocyte_cx3cr1_homing]]、经典单核细胞、血侧 T/B/NK [r1]
- **用途**: 以 21-class bulk RNA-seq 参考（约 5,000 血 scRNA cells）判读**血 vs 组织**身份，11 个「仅/几乎仅自肺回收」的肺驻留簇由此定义 [r1]

## Annotation Pitfalls

- **无批次校正（有意为之）**：研究**不做 batch correction**，改以**逐个体、逐区室**独立 Seurat 聚类 + 个体内直接比较；跨供体簇编号不可直接对齐，跨供体比较前须确认同一区室/同一 marker 面板 [r1]。
- **区室富集分选偏置**：上皮/内皮免疫/基质三路为**前瞻 FACS 分选**（`EPCAM`、`CD31`、`CD45`）；比例不等于组织真实占比（例：毛细血管内皮 ~23% 为「全肺细胞中的最丰」，>细支气管上皮仅适用于该分选口径）[r1]。
- **稀有类型取样极限**：[[ionocyte_pulmonary]] 仅 **0.01%**；**未回收**神经元/胶质、tuft cell、嗜酸性粒细胞（作者归因于极其稀少或需专门分离），**属采样限制而非不存在**（参见台账鸟类/人类稀有上皮条目同类措辞）[r1]。
- **技术伪差的主动屏蔽**：解离诱导基因、核糖体/线粒体基因、环境 RNA（如 RBC 来源）在定簇分辨率时被 mask；CD69 在肺内细胞的上调**可能是外流诱导而非真实驻留**（作者自陈），故 [[alveolar_macrophage_cd69_resident]] 的 CD69 高信号不得单独作为驻留判据 [r1]。
- **供体健康**：Patient 1 为 75 岁男性吸烟者（轻度肺气肿），故与吸烟/肺气肿相关基因（`SERPINA1`、`HHIP`）的**细胞类型定位**结论须与**疾病关联**结论分开读 [r1]。
- **血小板/双体**：双体被剔除；组织 vs 血的 DEG 部分为技术性（胶原酶处理、循环 RNA 污染）[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **平台互补**：10x Chromium 3′（65,662 cells，偏稀有类型发现）+ Smart-seq2 全长板法（9,404 cells，偏深覆盖）；两平台捕获差异见对应 assay 页（候选 `10x_chromium_3p`、`smartseq2_fulllength`）。
- **产出工具包**：~200 个最优 marker（可 multiplexed smFISH / 膜蛋白纯化 panel）、~400 个细胞类型富集转录因子（候选 master regulator，如 AT1 的 `MYRF`、周细胞 `TBX5`）、全套激素受体映射与局部 ligand–receptor 互作表 [r1]。
- **下游引用页**：[[human_lung_types_mouse_evolution_divergence]]（人–鼠物种差异）、[[lung_respiratory_virus_receptor_mapping]]（病毒受体细胞定位）[r1]。
- 关联既有肺图谱页面（如 [[cd4_treg]]、[[alveolar_macrophage]]、[[at2_cell]] 等）待建页以本 context 作为先验池锚点。