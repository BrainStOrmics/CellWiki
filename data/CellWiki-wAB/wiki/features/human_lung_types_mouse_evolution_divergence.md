---
id: human_lung_types_mouse_evolution_divergence
type: feature
feature_kind: program
title: Human vs Mouse Lung Cell-Type Divergence (Atavistic Types & 4 Expression Pattern Classes)
aliases: [human–mouse lung divergence, lung atavistic types, 4 expression pattern classes, human-specific lung cell types]
modalities: [rna, spatial]
key_cells: [at2_quiescent_wif1_hhip, lipofibroblast_human_lung, fibromyocyte_human, ionocyte_pulmonary, serous_cell_airway, dc_igsf21_ccr1_asthma, pericyte_tbx5_human_lung]
---

# Human vs Mouse Lung Cell-Type Divergence (Atavistic Types & 4 Expression Pattern Classes)

> 把 Travaglini 2020 人类肺图谱（58 型）与小鼠肺图谱逐类型对齐后得到的**物种演化分化程序**：**17/58 人类型在小鼠中缺席（29%）**，其中 **14 个新类型里有 12 个（86%）无法在小鼠中对上**；反向只有 **5 个小鼠群体在人类中缺席（全为免疫）** [r1]。

## Composition / Mapping

- **① 类型（type）层面缺失**：17 个人类型在小鼠无对应；其中含 [[lipofibroblast_human_lung]]（人特异的脂质处理程序，在小鼠由 alveolar fibroblast/myofibroblast 承载）、[[fibromyocyte_human]]、以及若干仅人回收的上皮/免疫类型 [r1]
- **② 表达程序层面（4 类表达模式）**：对**保守类型**比较时，数百个基因出现 **≥20 倍表达差异（p<0.05）**
  - **Type 0（保守）** ~6%：两物种一致的基因对
  - **Type 1（gain/loss）** ~29%：一物种表达、另一物种关闭
  - **Type 2（expansion/contraction）** ~55%：双向表达但幅度差 ≥20 倍
  - **Type 3（expression switch）** ~10%：**换细胞类型表达** — 代表例 `SERPINA1`/`HHIP` 在人类于 [[at2_quiescent_wif1_hhip]] 选择性强表达，在小鼠则落在**肺泡基质** [r1]
- **③ 典型差异基因（AT2 例）**：`SERPINA1`、`PGC`、`WIF1`、`LYZ` 等在人 AT2 呈人特异/人高表达 [r1]
- **④ 谱系身份偏移**：人 **goblet cell 与小鼠 club cell 的相似度略高于与小鼠 goblet（R=0.68 vs 0.63）**，尽管 `SPDEF` 门控在两物种保守 — 提示「goblet/club」标签需按物种校正 [r1]
- **⑤ 血管信号差异**：`RAMP3` 表达**扩张**（人侧），改变对 CGRP / adrenomedullin 的血管响应解读 [r1]
- **⑥ 数目不对称**：仅 **5 个小鼠群体无人类对应，全部为免疫**；其余方向为大段人侧类型扩张（17 型），故整体指向**人类肺类型多样性的新增**而非共同扩增 [r1]

## Cross-modal Behavior

- **RNA（10x 3′ + Smart-seq2）**：全部 4 类表达模式与 17 型缺失均由此层面得出；两物种各用各自图谱的 Seurat 簇，**未做跨物种批次校正/整合**，且原论文**不做 batch correction**（仅个体内比较）[r1]
- **Spatial（smFISH）**：新类型（如 Bro1/Bro2 支气管血管内皮、周细胞）以 ≥2 名独立于测序供体的样本、每定量 ≥10 视野验证，用于确认「新类型」不是解离伪影 [r1]
- **跨物种对齐的鲁棒性**：以同源基因（1:1 orthologue）映射、簇间相关性评分判定「对应 vs 缺失」；小鼠侧取样**缺 tuft cell / neuron**，故此类人类缺席**不得**读作物种差异 [r1]

## Specificity & Pitfalls

- **「小鼠无对应 ≠ 该类型不存在」**：17 型缺失含采样/深度/分离方案差异的贡献（小鼠图谱**未回收 tuft cell、神经元/胶质、嗜酸性粒细胞**，与人侧相同地受捕获限制）；缺失只应写为「在当前图谱未回收」[r1]
- **禁止把小鼠 marker 迁移到人**：Type 3 表达 switch 意味着同一基因（`SERPINA1`、`HHIP`、`RAMP3`）的**细胞类型归属**可跨物种改变；把 `Seg`/`Hhip` 在鼠 AT2 的门控套用到人 AT2 会系统性误判 [r1]
- **goblet/club 标签**：人 goblet 更接近鼠 club（R=0.68 vs 0.63），故「goblet 缺失/萎缩」的跨物种结论必须同源基因同一定义下重算 [r1]
- **人特异性 = 候选功能**：如 [[lipofibroblast_human_lung]] 为人特异，**不可**用小鼠 lipofibroblast 文献（肺泡纤维/肌纤维）当作该人类型的等价证据 [r1]
- **供体健康干扰**：Patient 1 有轻度肺气肿（吸烟者），差异基因中的 `SERPINA1`/`HHIP` 恰好也是该病相关基因，需将**分类学差异**与**个体病理**分开 [r1]

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 本页为 context [[human_lung_cell_atlas_travaglini2020]] 的下游 feature；「58 型、41/45 经典类型、14 新类型」的计数口径见该 context 页。
- 与 [[lung_respiratory_virus_receptor_mapping]] 互补：本页看「类型是否存在」，病毒受体页看「同类型内受体的表达极性」。