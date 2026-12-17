---
id: otic_neuroblast_maturation_cascade
type: feature
feature_kind: program
title: Otic Neuroblast Maturation Cascade (Neurog1/Insm1/Shox2 → Myt1 → Casz1; Epcam Loss; Permanent Shox2)
aliases: [otic neuroblast maturation, CVG maturation cascade, Insm1-Shox2-Myt1-Casz1 cascade, Myt1 activation order]
modalities: [rna, protein, spatial]
key_cells: [otic_neuroblast_early, otic_neuroblast_late, otic_vestibular_ganglion_neuron, otic_spiral_ganglion_neuron]
---

# Otic Neuroblast Maturation Cascade (Neurog1/Insm1/Shox2 → Myt1 → Casz1; Epcam Loss; Permanent Shox2)

> 小鼠耳囊神经母细胞从 **OV 上皮 → 脱层承诺 CVG → 分化 VGN/SGN** 的**顺序激活–顺序关闭**程序：`Neurog1/Neurod1`（E9.5, OV）→ `Insm1` + `Shox2` 共激活（承诺 CVG）→ 脱层 → **`Myt1`**（E9.5 缺失、**E10.5 首次检出**）→ **`Casz1`**（略晚）→ `Epcam` 渐进丢失；终末 `Myt1`/`Casz1`/`Shox2` 在**成体 VGN 与 SGN 中永久维持**[r1]。

## Composition / Mapping

**（1）顺序激活（sequential activation）**

| 阶段 | 分子事件 | 时间/来源 |
|---|---|---|
| 1 | `Neurog1` / `Neurod1` 在 OV 上皮启动 | E9.5，OV 上皮 [r1] |
| 2 | `Insm1` + `Shox2` **共激活**（承诺 CVG 的标志） | E9.5，已承诺 CVG [r1] |
| 3 | 脱层（delamination） | E9.5–E11.5 [r1] |
| 4 | **`Myt1`** 上调（E9.5 **完全缺失**，**E10.5 首次可检出**） | 脱层之后 [r1] |
| 5 | **`Casz1`** 上调（略晚于 `Myt1`） | E11.5–E13.5 [r1] |
| 6 | `Epcam` **渐进丢失**（上皮身份随脱层沉默） | E9.5 残存 → E13.5 CVG 簇 `Epcam−` [r1] |

**（2）顺序关闭（sequential shutdown）**

- 关闭速度：**`Neurog1`/`Sox2` 最快 → 其次 `Insm1` → 最后 `Neurod1`**；`Insm1` **在 E15.5 完全关闭**[r1]。
- **`Insm1`/`Neurod1` 下调是 `Myt1` 上调的前提**（作者推论：`Myt1` 的开启需要先下调 `Insm1`/`Neurod1`）[r1]。

**（3）永久维持（permanent markers）**

- `Myt1`、`Casz1`、`Shox2` 在**成体（P30–P42）VGN 与 SGN** 中持续表达；`Myt1` 与 `Shox2` 在跨龄成体的 `Map2+` 神经元中维持[r1]。
- `Myt1` 亦标记成体毛细胞（utricle, P1）——但 `Shox2` 谱系细胞为 `Myo7a+` 毛细胞**阴性**，故 `Shox2` 谱系才是干净的 CVG 足迹[r1]。
- `Myt1` / `Tuj1` 双阳细胞为 `Sox2−`，可排除胶质；`Myt1` 同时存在于 `Gata3−` type I 与 `Gata3+` type II SGN[r1]。

**（4）`Casz1` 的边界与轨迹**

- `Casz1` 在**分化中的 VGN 与 SGN** 中上调，E13.5 时 **mRNA 与蛋白在 VGN 更高**[r1]。
- 也表达于前庭（E13.5）与耳蜗（E15.5）毛细胞；P10/P21 呈**异质性**（约 19.4% SGN、约 17.9% VGN 为高），P3 时均一[r1]。
- 亚细胞定位：早期为**PML-body 样核内点状**，成体转为弥散[r1]。
- 高 `Casz1` SGN 很可能对应 **type Ib（`Calb1+`）神经元**[r1]。

**（5）`Shox2` 的持续性**

- `Shox2` 自脱层起即为 CVG 特异，**SGN 高于 VGN**，且 E11.5 → E13.5 仅在 VGN 中轻度下降（SGN 不降）[r1]。
- E9.5 时 `Shox2` 镜像 `Insm1`，标记 OV 中承诺进入 CVG 的 `Neurog1+` 亚群[r1]。

## Cross-modal Behavior

- **RNA（10x 3′ scRNA-seq）**：三个时点（E9.5/E11.5/E13.5）重建顺序激活；`Myt1` 在 E9.5 的"缺失"为该时间点的**检出缺失**，而非实验证实的不表达[r1]。
- **Protein（免疫荧光，E9.5–P30）**：确认 `Myt1`/`Shox2`/`Casz1` 在 `Map2+`/`Tuj1+` 神经元中的蛋白级维持，并把成体（P30–P42）VGN/SGN 纳入证据链[r1]。
- **Spatial（smFISH，E9.5）**：验证 CVG 富集候选 `Gadd45g`/`Tmsb4x`/`Hes6`/`Miat`/`Dll1` 与 `Neurod1` 共表达（见 [[smfish]]）；`Casz1-3×HA` 报告信号过弱，改用 HA 抗体检测[r1]。
- **Genetic fate mapping**：*Myt1-EGFPiCre*、*Shox2-3×V5-P2A-Cre*、*Casz1-3×HA-P2A-Tdtomato*、*Dll1-CreER* 分别锚定该级联各节点的时间窗[r1]。

## Specificity & Pitfalls

- **`Myt1` 不是 CVG 独占**：成体 utricle 毛细胞（P1）亦 `Myt1+`；须用 `Shox2` 谱系（`Myo7a−`）或 `Sox2−` 排除毛细胞与胶质[r1]。
- **`Epcam` 丢失是连续量而非开关**：E9.5 承诺 CVG 仍有**残存** `Epcam`，E13.5 CVG 簇才 `Epcam−`；不要把 `Epcam−` 当作脱层的起始判据[r1]。
- **`Insm1` 是脱层态而非终末态**：`Insm1` 仅限**正在脱层的 CVG**，E15.5 完全关闭；成体 VGN/SGN 判定不得依赖 `Insm1`[r1]。
- **`Shox2` 的谱系 vs 表达要区分**：表达在 VGN 中随龄轻度下降，但 `Shox2-3×V5-P2A-Cre` 谱系标记永久保留——表达下降不等于谱系丢失[r1]。
- **`Casz1` 的年龄异质性**：P3 均一、P10/P21 仅约 1/5 高——跨龄比较 `Casz1` 丰度时必须锁定同一年龄窗[r1]。
- **`Myt1` 开启的因果性未证**：`Insm1`/`Neurod1` 下调与 `Myt1` 上调的**时序相关**被作者表述为"prerequisite"，非功能实验证明[r1]。

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **承载细胞页**：[[otic_neuroblast_early]]（`Insm1+ Shox2+` 承诺态，`Myt1−`）→ [[otic_neuroblast_late]]（`Myt1−` 未分化 CVG，`Myt1+` 标志退出该态）→ [[otic_vestibular_ganglion_neuron]] / [[otic_spiral_ganglion_neuron]]（`Myt1+ Casz1+ Shox2+` 永久维持）。
- **区分轴**：VGN vs SGN 的命运分化轴另见 [[otic_vgn_sgn_specification_marker_axis]]；级联的**时间组织方式**（并行产出 + 分化）见 [[otic_concurrent_neurogenesis_differentiation_mode]]。
- **上游对照**：与 E10.5 *Pax2-Cre* 单细胞 qRT-PCR 面板中"成熟度沿 PC1 连续变化"的结论互补，但本页新增了 `Myt1`/`Casz1`/`Shox2` 三个**逐级开启**的节点，且覆盖至成体。
- **上下文**：[[mouse_otic_neuronal_lineage_sun2022]]。