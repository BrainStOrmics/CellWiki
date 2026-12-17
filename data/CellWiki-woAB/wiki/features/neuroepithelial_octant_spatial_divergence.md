---
id: neuroepithelial_octant_spatial_divergence
type: feature
feature_kind: program
title: Neuroepithelial Octant Spatial-Patterning Divergence (shared Fez1/Sox3/Pax6/Pdzph1 stem module + octant-specific repertoire)
aliases: [NEpit octant divergence, neuroepithelial spatial-patterning program, 12-cluster NEpit programme]
modalities: [rna, spatial]
key_cells: [neuroepithelial_early_embryo, secondary_organizer_shh_ventral, secondary_organizer_wnt_bmp_dorsal]
---

# Neuroepithelial Octant Spatial-Patterning Divergence

> **同一套干细胞程序 + 区域化 positional 基因集**的双层结构：12 个 NEpit 簇共享 `Fez1+ Sox3+ Pax6+ Pdzph1+` 的经典神经上皮干细胞模块，却沿前后轴/背腹轴/中线-神经褶轴分化为不同的形态发生素与转录因子组合。含义是——**最早期的胚胎脑是一组区域性化的干细胞池（马赛克）**，而不是一张均质的上皮板[r1]。

## Composition / Mapping

### 共同干细胞模块（12 簇共享）
- `Fez1+`、`Sox3+`、`Pax6+`、`Pdzph1+` —— 四个基因构成 NEpit 家族的**识别底座**；任何一个 NEpit 簇都应先满足该模块[r1]。
- 该模块与「神经上皮干细胞性（neuroepithelial stemness）」等价，随后的区域分化是在其之上**叠加**而非替换[r1]。

### Octant（八分区）特异性 repertoire
| 簇 | 位置 | 备注 |
|---|---|---|
| `NEpitA1`–`NEpitA3` | 前脑 / 前神经嵴（anterior neural ridge）/ 眼场 | 三簇沿 anterior 端分层[r1] |
| `NEpitMd` | 中脑 | [r1] |
| `NEpitMH` | 中脑-后脑边界（MHB） | 边界组织者邻域[r1] |
| `NEpitH` | 后脑 | [r1] |
| `NEpitC` | 脊髓 | 最尾侧[r1] |
| `NEpitML` | 中线（midline） | 与中线两侧组织者分离[r1] |
| `NEpitB` | 神经褶（neural fold） | 沿内外侧（mediolateral）轴[r1] |

- 每一簇的 discriminator 是 **positional 基因组合**（前后 → 尾侧 Hox / 中脑-后脑边界 Fgf 邻域 / 腹侧 Shh 邻域 / 背侧 Wnt-Bmp 邻域），而非干细胞模块本身[r1]。

### 空间 ground truth
- **HybISS 119 基因原位测序（E10.5）**（见 [[hybiss_in_situ_sequencing]]）解析出 **40 个胚胎 territor**，每个 territor 具有**唯一的信号/patterning repertoire** —— 与 NEpit 簇的 octant 划分互为印证[r1]。
- **Voxhunt → Allen Developing Mouse Brain ISH（E11/E13）** 提供独立的基因-空间体素映射，用于校验「spatial-patterning 基因确实定位在对应 octant」[r1]。

## Cross-modal Behavior

- **scRNA ↔ HybISS**：HybISS 仅 119 个基因（靶向面板），因此**只能验证面板内基因**；面板外基因的空间位置属**未测量**，不得读作阴性[r1]。
- **scRNA ↔ Voxhunt/Allen ISH**：Allen ISH 为 E11/E13 的三维体素，与 E10.5 HybISS 存在 **1–2 天的时间差**；同一基因在两时点可能因 temporal shift 而呈现不同域，跨时点比较须显式标注[r1]。
- **时序注意**：NEpit 是**早期（E7–E9）** 状态；E12 以后的放射状胶质（[[radial_glia_neurogenic]]）**继承了**区域身份（保留区域簇），可视为本 feature 的延续而非重复[r1]。

## Specificity & Pitfalls

- **共享模块 ≠ 同一细胞类型**：`Fez1/Sox3/Pax6/Pdzph1` 阳性只证明「神经上皮」，**不能**用于区分 octant；判区域必须看 positional 基因组合。反向亦成立：octant 基因阳性但缺干细胞模块，可能是已分化的邻域细胞[r1]。
- **`Pax6` 的极性有语境依赖**：`Pax6` 在本 feature 中是**泛神经上皮干细胞模块**成员；而在前脑发育语境中 `Pax6` 常被用作**背侧前脑 TF**。同一基因在「干细胞门控」与「区域判定」两种用途上不可混用（见 [[neuroepithelial_early_embryo]] 的 pitfalls）[r1]。
- **不要用簇编号作唯一依据**：`NEpitA1/A2/A3` 等标签来自 cytograph trinarization 规则自动注释（基因 +/- 定义），**规则非人工精审**；跨数据集映射应以 marker 组合为准[r1]。
- **`NEpitB`（神经褶）不是「中线」**：神经褶是 mediolateral 轴的边缘,与 `NEpitML`（中线）分属不同轴；把二者混为「边界细胞」会丢失轴信息[r1]。
- **与继发组织者的边界**：`NEpitML` 与之相邻的 Shh+ / Wnt-Bmp+ 组织者（[[secondary_organizer_shh_ventral]]、[[secondary_organizer_wnt_bmp_dorsal]]）共享部分形态发生素邻近信号——**组织者的定义是「分泌形态发生素并对区域产生诱导」**，不是「表达某个形态发生素基因」；见 [[secondary_organizer_morphogen_repertoire]] 的判定规则[r1]。
- **早期神经母细胞的空间偏向**：ENbl（[[early_neuroblast_nhlh]]）富集中脑/后脑特征、端脑基因低 → 这是「**最先诞生的神经元在后方**」的统计读数；不得据此认为前脑 NEpit 更晚出现[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **归属细胞**：[[neuroepithelial_early_embryo]]（12 簇 NEpit 家族）为唯一承载页；[[secondary_organizer_shh_ventral]] / [[secondary_organizer_wnt_bmp_dorsal]] 为其邻域衍生组织者[r1]。
- **上游 context**：[[mouse_embryonic_brain_development_lamanno2021]]（E7–E18 图谱；本 feature 属 E7–E9 段）。
- **assay 依赖**：空间 side 依赖 [[hybiss_in_situ_sequencing]]；scRNA 侧依赖 [[scrna_10x_3p]]。
- **开放问题**：40 个 HybISS territor 与 12 个 NEpit 簇并非一一对应（territor 数目 > 簇数），提示切片内的空间细分度高于转录组簇细分度；两者的对齐规则（哪些 territor 合并到一个簇）未在原文给出，属 doc-level 未解[r1]。