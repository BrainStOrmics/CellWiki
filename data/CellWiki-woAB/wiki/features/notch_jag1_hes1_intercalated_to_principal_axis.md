---
id: notch_jag1_hes1_intercalated_to_principal_axis
type: feature
feature_kind: program
title: "Collecting-Duct Notch Axis: IC JAG1 (sender) → PC Notch2/Hes1 (receiver); NICD gain-of-function converts IC→PC"
aliases: [collecting duct Notch axis, JAG1-NOTCH2-HES1 axis, IC-to-PC Notch signaling, Notch2/Hes1 PC program]
modalities: [rna, protein, genetic_lineage_tracing]
key_cells: [kidney_intercalated_cell_atp6v1b1, kidney_principal_cell_aqp2, kidney_collecting_duct_transitional_cell]
---

# Collecting-Duct Notch Axis: IC JAG1 → PC Notch2/Hes1

> 集合管内一条**单向**旁分泌轴：**IC 是发送方**（`Jag1` 高、Notch 通路自身关闭），**PC 是接收方**（`Notch2` + 靶 TF `Hes1` 高）。成人期**获得性激活**（`Pax8rtTA/TRE-NICD`）足以把集合管细胞推向 PC 命运，因此该轴是「IC→PC 位移」的**充分性证据**，也是慢性肾病中被提出的治疗靶点[r1]。

## Composition / Mapping

- **Ligand（sender）**：`Jag1` 在**间插细胞（簇 7）**高表达；PC（簇 6）低。免疫荧光确认集合管中 **JAG1 蛋白为 IC 独占**（mRNA 与蛋白同向）[r1]。
- **Receptor（receiver）**：`Notch2`（非 `Notch1` 主导）与靶转录因子 `Hes1` 在**主细胞（簇 6）**高；IC 内 Notch 通路处于关闭状态[r1]。
- **方向性读法**：由「配体 ← 受体 → 靶基因」的分割表达推得方向 IC → PC，非双向[r1]。
- **中间态**：[[kidney_collecting_duct_transitional_cell]]（簇 8，`Aqp2+ Atp6v1b1+` 双阳性）位于该轴的过渡位置，见 [[collecting_duct_ic_pc_interconversion_plasticity]] [r1]。

## Cross-modal Behavior

- **RNA（droplet scRNA，全肾）**：`Jag1`/`Notch2`/`Hes1` 在同一 log-normalized 矩阵内互补表达，是轴发现的唯一依据[r1]。
- **Protein（免疫荧光）**：`JAG1` 在集合管呈 **IC 特异**，与 mRNA 一致；这是本轴唯一蛋白层正交证据[r1]。
- **遗传 gain-of-function（`Pax8rtTA/TRE-NICD`，成人肾小管可诱导）**：NICD 表达后 → `AQP2+` 细胞数↑、`ATP6V1B1+` 细胞数↓、`ADGRF5+`（A-IC）细胞数↓；新出现的 PC 样细胞共表达 `Aqp3`/`Hsd11b2`；结论经 **in-silico bulk 去卷积**复核[r1]。
- **缺失**：本图谱**没有** `Notch2` 条件敲除或 JAG1 阻断的 loss-of-function 数据，故「轴为必需」尚未被直接检验——只有充分性方向[r1]。

## Specificity & Pitfalls

- **不要反用方向**：PC 是接收方而非发送方；把 `Hes1+` 当作 IC marker、或把 `Jag1+` 当作 PC marker 都与本轴相反[r1]。
- **`Hes1` 多义**：`Hes1` 是 Notch 通用靶基因，非集合管专属；在人 CKD 活检中 `HES1` 升高被读作「活跃 Notch」需同时报告 PC/IC 比值（见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]）[r1]。
- **gain-of-function 的效应量不等于稳态比例**：NICD 过表达是强制造模，不能直接换算成生理转换速率；速率类结论应引用 Cre 谱系追踪数字（见 [[collecting_duct_ic_pc_interconversion_plasticity]]）[r1]。
- **人-鼠未对齐**：91 例人 CKD 活检仅提供 `HES1` 与 PC/IC 比值的**相关性**，没有人源 NICD/JAG1 扰动实验[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- 归属 context：[[park2018_mouse_kidney_scrna_atlas]]。
- 本轴把「可塑性」机制化：JAG1→NOTCH2→HES1 是 IC↔PC 转换的候选驱动，而细胞周期不参与（见 [[collecting_duct_ic_pc_interconversion_plasticity]]）。
- 疾病关联：纤维化评分与 `HES1` 正相关，作者据此提出 Notch 作为 **CKD 治疗靶点**（假说层，未做干预实验）[r1]。