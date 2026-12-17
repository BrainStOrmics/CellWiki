---
id: otic_concurrent_neurogenesis_differentiation_mode
type: feature
feature_kind: program
title: Concurrent CVG Production and VGN/SGN Differentiation (Unlike Delayed Cochlear Hair-Cell Differentiation)
aliases: [concurrent otic neurogenesis, otic neurogenesis differentiation mode, ongoing CVG production, neurogenesis vs hair cell differentiation timing]
modalities: [rna]
key_cells: [otic_neuroblast_late, otic_neuroblast_early, otic_spiral_ganglion_neuron, otic_vestibular_ganglion_neuron]
---

# Concurrent CVG Production and VGN/SGN Differentiation (Unlike Delayed Cochlear Hair-Cell Differentiation)

> 小鼠内耳**神经发生的时间组织方式**：在 E9.5–E13.5 全程，**未分化 CVG 的持续产出**与**VGN/SGN 的分化**是**同时**进行的（同一簇内并存增殖性神经母细胞与已分化神经元）。这与耳蜗**毛细胞**的"先产完所有感觉前体、随后才启动分化"的**延迟分化**模式形成对照[r1]。

## Composition / Mapping

**（1）并行模式的直接证据**

- E13.5 的 CVG 簇（E13.5-3，1,310 细胞）内部**同时**包含：`Neurog1`-high 的未分化 CVG（E13.5-3-2，238 细胞，以 SGN 祖细胞为主）、分化中的 SGN（E13.5-3-1，570 细胞，`Shh+ Epha5+ Insm1`-high）以及已亚型化的 VGN-1/VGN-2（195 / 174）[r1]。
- **拟时序排序**：E13.5 的未分化 CVG 在拟时序上**比 E11.5 已分化的 SGN 更"年轻"**——即发育更晚的时点仍存在比更早时点更原始的细胞，说明祖细胞池在 E11.5→E13.5 期间**未耗竭**[r1]。

**（2）与毛细胞模式的区别（对照轴）**

| | 耳蜗毛细胞 | 耳蜗/前庭神经元（本页） |
|---|---|---|
| 前体产出 | 所有感觉前体**先产完** | 祖细胞池**持续产出**至 E13.5+ [r1] |
| 分化起始 | 前体产出**结束后**才开始 | 与祖细胞产出**并行** [r1] |
| 结果 | 分化波次单一 | 同一时点并见未分化 CVG 与终末 VGN/SGN [r1] |

**（3）两条谱系的轨迹分析方式**

- 轨迹与拟时序分析对 **VGN 与 SGN 谱系分别**进行；每个谱系的动态基因划分为 **6 个 cluster**[r1]。
- VGN 侧拟时序识别出 **VGN-1 / VGN-2 分叉**；E13.5 的 SGN 侧**无对应的分叉**（见 [[otic_vgn_subtype_emergence_asynchrony]]）[r1]。

**（4）共享祖细胞池**

- *Ngn1-CreER+* 命运图谱显示 `Neurog1+` 祖细胞可产生 **VGN 或 SGN** 任一命运 → 两命运的"生产"与"分化"共用同一前体池[r1]。

## Cross-modal Behavior

- **RNA（10x scRNA-seq，E9.5/E11.5/E13.5）**：并行模式的全部证据（簇内共现 + 拟时序排序）；无蛋白或空间模态的独立验证[r1]。
- **Fate mapping（*Ngn1-CreER*、*Dll1-CreER*）**：确认 `Neurog1+` 前体池的双能性，间接支持"同一池"的并行产出[r1]。
- **空间**：解离丢失空间坐标，本模式的"位置"维度（前–腹侧 OV 为神经发生出口）来自微解剖与标记归属，非原位成像[r1]。

## Specificity & Pitfalls

- **拟时序 ≠ 真实时间**：E13.5 未分化 CVG 比 E11.5 SGN "更年轻"是**拟时序排序**的结论，不是分期胚胎的实测时间戳[r1]。
- **并行 ≠ 无限期**：本数据仅覆盖至 E13.5；祖细胞池何时耗竭不在证据范围内[r1]。
- **毛细胞对照是文献对比，不是本数据集结果**：本研究**未**对毛细胞进行同样的单细胞时序测序；毛细胞"延迟分化"来自既有文献，仅作为时间组织方式的对照轴[r1]。
- **簇内共现受解离影响**：同一簇内并见未分化与已分化细胞也可能部分反映酶解/捕获效率差异，需与拟时序结论合并判读[r1]。
- **不要把"持续产出"读作"持续增殖"**：未分化 CVG 的增殖基因（`Mki67`, `Top2a`, `Pclaf`, `Birc5` 等）见 [[otic_neuroblast_late]]；本页只主张其**持续存在**，不主张增殖速率[r1]。

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **承载细胞页**：[[otic_neuroblast_late]]（持续产出的未分化 CVG）· [[otic_neuroblast_early]]（脱层承诺态）· [[otic_vestibular_ganglion_neuron]] / [[otic_spiral_ganglion_neuron]]（并行分化输出）。
- **相关程序页**：[[otic_neuroblast_maturation_cascade]]（单细胞内部的分化级联）· [[otic_vgn_subtype_emergence_asynchrony]]（亚型出现的时间不对称）。
- **上下文**：[[mouse_otic_neuronal_lineage_sun2022]]。