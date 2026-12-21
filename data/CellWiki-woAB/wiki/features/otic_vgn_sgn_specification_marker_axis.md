---
id: otic_vgn_sgn_specification_marker_axis
type: feature
feature_kind: program
title: VGN vs SGN Identity Axis (Tlx3/Sall3/Pvalb/Onecut vs Epha5/Shh/Meis2/Lypd1)
aliases: [VGN vs SGN axis, vestibular vs spiral ganglion marker axis, Tlx3-Epha5 axis, VGN SGN specification]
modalities: [rna, protein, spatial]
key_cells: [otic_vestibular_ganglion_neuron, otic_spiral_ganglion_neuron, otic_neuroblast_late, otic_geniculate_ganglion_neuron]
---

# VGN vs SGN Identity Axis (Tlx3/Sall3/Pvalb/Onecut vs Epha5/Shh/Meis2/Lypd1)

> 蜗前庭神经节（CVG）内**前庭（VGN） vs 螺旋（SGN）**两条命运的分流标记轴。E11.5 时 CVG 簇已可分辨：**VGN 富集 135 个 DEG**，**SGN 富集 54 个 DEG**；VGN 侧核心为 `Tlx3`、`Onecut1`、`Onecut2`（E13.5 再加 `Sall3`/`Pvalb`），SGN 侧核心为 `Epha5`（E11.5 起）、`Meis2`，E13.5 追加 `Shh`、`Igfbp1`、`Spp1`[r1]。

## Composition / Mapping

**VGN-enriched（前庭侧）**

| 基因 | 出现时点 | 备注 |
|---|---|---|
| `Tlx3` | E11.5 | VGN 特异；**唯一经命运图谱验证**的 VGN 特异性基因（*Tlx3-Cre;Ai9*）[r1] |
| `Onecut1`, `Onecut2` | E11.5 | `Onecut2` 蛋白**异质**：新形成 VGN 高，SGN 与未分化 CVG 低/无[r1] |
| `Sall3` | E13.5 | **VGN-1 特异**、VGN 内特异、SGN 中缺失；经 `Sall3/Tuj1/Tdtomato` 三重标记验证[r1] |
| `Pvalb` | E13.5 | 比 `Sall3` 更宽（存在 `Tdtomato+Pvalb+Sall3−` VGN）[r1] |
| `Gata3` | E13.5 | 仅 **VGN-2** 亚型阳性[r1] |

**SGN-enriched（螺旋侧）**

| 基因 | 出现时点 | 备注 |
|---|---|---|
| `Epha5` | E11.5 | SGN 侧最稳健的门控[r1] |
| `Meis2` | E11.5 | SGN-enriched；同时在 VGN-2 亚型中富集[r1] |
| `Shh` | E13.5 | **一过性**表达；伴随 `Shh+ Epha5+ Insm1`-high 的分化中 SGN[r1] |
| `Igfbp1`, `Spp1` | E13.5 | SGN 分化补充标记[r1] |
| `Lypd1` | E13.5（稀疏） | 成体 SGN 亚型标记，E13.5 仅在**一小部分 SGN** 中开启[r1] |

**其他 SGN 侧分化基因（E13.5，分化中 SGN vs 未分化 CVG 的 DEG）**：`Rgs4`, `Alcam`, `Casp3`, `Chrdl1`, `Thsd7a`, `Ntng1`, `Adarb2`, `Nhlh1`, `Nell2`, `Myo6`, `Sncg`[r1]。

**未分化 CVG 侧（增殖类，反向参照）**：`Mki67`, `Top2a`, `Pclaf`, `Birc5`, `Ube2c`, `Cenpf`, `Cenpa`, `Hmgb2`, `Mdk`, `Ccnd1`[r1]。

**VGN 亚型特异基因（E13.5）**

- **VGN-1（`Sall3+`）**：`Fam19a2`, `Snhg11`, `Prph`, `Kazald1`, `Rasgrp2`, `Ablim1`, `Adgrb1`, `Meg3`, `Vcan`, `Ubash3b`, `Ndst4`, `Rbms3`, `Synn`[r1]
- **VGN-2（`Gata3+`、`Casz1`-high）**：`Gria2`, `Anxa6`, `Crim5`, `Id4`, `Lrrtm3`, `Fstl1`, `Calb1`, `Susd4`, `Gata3`, `Rbp1`, `Sv2b`, `Dlgap1`, `Runx1`, `Ostf1`, `Cnr1`[r1]

## Cross-modal Behavior

- **RNA（10x scRNA-seq）**：E11.5 与 E13.5 的差异表达分析给出该轴（135 vs 54 DEG）[r1]。
- **Protein（免疫荧光）**：`Tlx3`（*Tlx3-Cre;Ai9*）、`Onecut2`（异质）、`Sall3`/`Pvalb`/`Tuj1` 三重标记验证亚型归属[r1]。
- **Spatial（smFISH）**：用于确认 CVG 早期富集候选（见 [[smfish]]），不直接用于 VGN/SGN 轴[r1]。
- **遗传谱系**：*Tlx3-Cre* 命运图谱是 VGN 侧唯一的谱系级验证；SGN 侧无对等的 Cre 谱系验证[r1]。

## Specificity & Pitfalls

- **`Tlx3` 单独不足以定 VGN（作者自陈的局限）**：E11.5-5-3 为 `Phox2b+ Tlx3+ Myt1+` 的**膝状神经节（GG）**，同样 `Tlx3+`；用 `Tlx3` 单基因会把 GG 误判为 VGN，须联合 `Phox2b−`/`Tlx2−`/`Neurog2−` 排除[r1]。
- **`Tlx3` 并非 VGN 分化所必需（因果未证）**：`Tlx3` 与 `Sall3` 只是作者提出的**候选 VGN 特化基因**，尚待 loss-of-function 验证（预测表型：VGN 减少 / SGN 过剩 + 前庭缺陷）；本领域**仍缺乏已确立的 VGN/SGN 特化决定因子**[r1]。
- **`Sall3` 是 VGN-1 而非全 VGN**：VGN-2 为 `Sall3`-low，故 `Sall3+` 不能作为泛 VGN 门控[r1]。
- **`Pvalb` 不能替代 `Sall3`**：`Pvalb` 更宽，无法区分 VGN-1/VGN-2[r1]。
- **`Lypd1` 在 E13.5 稀疏**：不可据 `Lypd1−` 判为非 SGN；其稀疏开启恰恰是 SGN **尚未亚型化**的证据（见 [[otic_vgn_subtype_emergence_asynchrony]]）[r1]。
- **`Shh` 是一过性**：E13.5 SGN 的 `Shh+` 不能外推到更晚发育期或成体[r1]。
- **`Meis2` 双侧性**：E11.5 属 SGN-enriched，但 E13.5 VGN-2 亦 `Meis2+`——单独使用 `Meis2` 会混淆 SGN 与 VGN-2[r1]。
- **两谱系共享门控**：`Insm1`、`Neurod1`、`Neurog1`、`Sox2`、`Myt1`、`Shox2`、`Casz1`、`Fgf10` 为 **pan-CVG**（见 [[otic_neuroblast_maturation_cascade]]），不能作分流判据[r1]。
- **共享祖细胞池**：*Ngn1-CreER* 命运图谱显示 `Neurog1+` 祖细胞可产生 VGN 或 SGN，即两命运来自同一前体池[r1]。

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **承载细胞页**：[[otic_vestibular_ganglion_neuron]]（VGN）· [[otic_vestibular_ganglion_neuron_1_sall3]]（VGN-1）· [[otic_vestibular_ganglion_neuron_2_gata3]]（VGN-2）· [[otic_spiral_ganglion_neuron]]（SGN）· [[otic_geniculate_ganglion_neuron]]（GG 混淆项）· 共同来源 [[otic_neuroblast_late]]。
- **共享特化门控**：pan-CVG 级联见 [[otic_neuroblast_maturation_cascade]]；亚型出现的时间不对称见 [[otic_vgn_subtype_emergence_asynchrony]]。
- **上下文**：[[mouse_otic_neuronal_lineage_sun2022]]。