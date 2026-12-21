---
id: otic_vgn_subtype_emergence_asynchrony
type: feature
feature_kind: program
title: VGN Subtype Emergence Precedes SGN Subtype Diversification (VGN-1/VGN-2 at E13.5; SGNs Unspecialized)
aliases: [VGN subtype asynchrony, VGN-1 VGN-2 emergence, SGN subtype lag, asynchronous ganglion subtype emergence]
modalities: [rna, protein]
key_cells: [otic_vestibular_ganglion_neuron_1_sall3, otic_vestibular_ganglion_neuron_2_gata3, otic_spiral_ganglion_neuron, otic_vestibular_ganglion_neuron]
---

# VGN Subtype Emergence Precedes SGN Subtype Diversification (VGN-1/VGN-2 at E13.5; SGNs Unspecialized)

> 同一 CVG 簇内两条谱系的**亚型出现时间不对称**：E13.5 时**前庭（VGN）已分化为 VGN-1 与 VGN-2 两个亚型**，而**螺旋（SGN）侧无可检出亚型**、仅一小部分细胞稀疏开启 `Lypd1`。作者据此推断 **SGN 亚型分化发生在 E13.5 之后不久**[r1]。

## Composition / Mapping

**（1）E13.5 VGN 的两个亚型（已存在）**

| 亚型 | 簇 | 细胞数 | 关键门控 | 特征基因 |
|---|---|---|---|---|
| **VGN-1** | E13.5-3-3 | 195 | `Tlx3+` **`Sall3+`** `Gata3−` `Pvalb+` | `Fam19a2`, `Snhg11`, `Prph`, `Kazald1`, `Rasgrp2`, `Ablim1`, `Adgrb1`, `Meg3`, `Vcan`, `Ubash3b`, `Ndst4`, `Rbms3`, `Synn`[r1] |
| **VGN-2** | E13.5-3-4 | 174 | `Tlx3+` **`Gata3+`** `Casz1`-high `Lypd1+` `Meis2+` `Sall3`-low | `Gria2`, `Anxa6`, `Crim5`, `Id4`, `Lrrtm3`, `Fstl1`, `Calb1`, `Susd4`, `Gata3`, `Rbp1`, `Sv2b`, `Dlgap1`, `Runx1`, `Ostf1`, `Cnr1`[r1] |

- VGN 侧拟时序出现 **VGN-1 / VGN-2 分叉**[r1]。
- `Sall3` 的 VGN-1 特异性经 *Tlx3-Cre;Ai9* 命运图谱 + `Sall3/Tuj1/Tdtomato` 三重标记验证[r1]。

**（2）E13.5 SGN 侧（尚无极型）**

- E13.5-3-1（570 细胞；`Shh+ Epha5+ Insm1`-high）**无可检出亚型**，拟时序亦**无对应分叉**[r1]。
- 唯一的亚型"预兆"是 `Lypd1`（成体 SGN 亚型标记）**仅在一小部分 SGN** 中开启[r1]。

**（3）时间推断与外部一致性**

- 作者推断 **SGN 亚型多样化发生在 E13.5 之后不久**[r1]。
- 这与**成体四个 SGN 亚型**的既有报道一致（Petitpré 2018 / Shrestha 2018 / Sun 2018，同一研究组的前作），并与**出生时已存在 SGN 亚型**的观察相符[r1]。

## Cross-modal Behavior

- **RNA（10x scRNA-seq，E13.5）**：亚型划分与 SGN 侧"无分叉"结论的唯一来源[r1]。
- **Protein（免疫荧光，*Tlx3-Cre;Ai9* 命运图谱）**：仅在 VGN 侧做亚型验证（`Sall3/Tuj1/Tdtomato` 三重标记）[r1]。
- **空间**：无原位验证；解离丢失 VGN 在前庭器官内的位置信息[r1]。

## Specificity & Pitfalls

- **成体 VGN 亚型 ≠ VGN-1/VGN-2**：VGN-1/VGN-2 的划分**严格限于 E13.5**；成体 VGN 亚型身份仅由 `Myt1`/`Casz1`/`Shox2` 的**异质性模式推断**，作者明确提示**可能还存在更多成体 VGN 亚型**[r1]。
- **"SGN 无亚型"是检出性结论**：E13.5 的 SGN 无亚型不等于生物学上没有早期异质性——`Lypd1` 的稀疏开启与亚型标记分辨率限制都可能掩盖弱结构[r1]。
- **SGN 亚型时间窗未被实测**：E13.5 之后无时间点（本研究只到 E13.5），"E13.5 之后不久"是外推 + 文献一致性论证，不是本数据集的直接观测[r1]。
- **`Sall3` 不是泛 VGN**：VGN-2 为 `Sall3`-low；`Pvalb` 更宽，无法区分两亚型（见 [[otic_vgn_sgn_specification_marker_axis]]）[r1]。
- **`Gata3` 需与 SGN type II 分开看**：成体 SGN 中也存在 `Gata3+` type II 细胞，因此 `Gata3+` 单基因不能跨龄等同 VGN-2，须联合 `Tlx3+` 与 `Sall3`-low[r1]。
- **VGN-1/VGN-2 与上/下前庭的位置关系未在本数据集内证实**：`Sall3+` VGN-1 主要对应**上（superior）前庭**神经元的解剖归属来自外部解剖学，不是本数据的空间读出[r1]。
- **亚型命名仅为簇编号**：VGN-1/VGN-2 与成体 VGN 亚型（以及成体 SGN type I/II、Ia/Ib/Ic/Id）没有已建立的一一映射；`Casz1`-high SGN 与 **type Ib（`Calb1+`）** 的对应仅是作者的**推测**[r1]。

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **承载细胞页**：[[otic_vestibular_ganglion_neuron_1_sall3]]（VGN-1）· [[otic_vestibular_ganglion_neuron_2_gata3]]（VGN-2）· [[otic_spiral_ganglion_neuron]]（SGN，E13.5 未亚型化）· [[otic_vestibular_ganglion_neuron]]。
- **相关程序页**：[[otic_vgn_sgn_specification_marker_axis]]（分流轴）· [[otic_neuroblast_maturation_cascade]]（成熟级联）· [[otic_concurrent_neurogenesis_differentiation_mode]]（并行产出与分化）。
- **上下文**：[[mouse_otic_neuronal_lineage_sun2022]]。
- 待补：E13.5 之后的时点（P0/P10/P21 成体 SGN/VGN 亚型）在同一建库体系下的可比数据。