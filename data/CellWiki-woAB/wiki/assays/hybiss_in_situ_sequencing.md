---
id: hybiss_in_situ_sequencing
type: assay
title: HybISS Targeted In-Situ Sequencing (119-gene spatial panel, E10.5 mouse brain)
modality: spatial
aliases: [HybISS, Hybridization-based In Situ Sequencing, padlock-probe ISS, 119-gene HybISS panel]
---

# HybISS Targeted In-Situ Sequencing

> **Padlock-probe 原位测序（ISS）** 变体，用于胚胎脑图谱的空间验证：在 **E10.5 小鼠脑切片** 上解析 **119 个基因**，在 **40 个胚胎 territor（区域）** 中给出每个区域的信号/patterning repertoire。与 [[xenium_spatial]] 同属「padlock 探针 + 滚环扩增」家族，但是**低重数靶向面板**（119 基因）而非数千基因的全景面板[r1]。

## Detection Biases

- **靶向面板（119 基因）**：面板外基因**未测量**，绝不可读作阴性；对本批次而言，绝大多数 marker 不在面板内——因此 HybISS 只能验证**少数被选中的 patterning 基因**，不能用于全基因组的 `core_signature` 门控校验[r1]。
- **单时点（E10.5）**：所有空间断言仅成立于 E10.5；E7–E9 的 NEpit 八分区与 E12–E16 的胶质转变**不在覆盖范围**（见 [[neuroepithelial_octant_spatial_divergence]] 的时序提示）[r1]。
- **切片 vs 三维**：ISS 为**组织切片**二维读法；与 Voxhunt→Allen ISH 的三维体素对照时，切片深度与方向引入**采样偏差**（并非所有 territor 都被完整取样）[r1]。
- **territor（区域）为人工/半自动分区**：40 个 territor 的边界界定依赖形态学与信号聚类，**territor 数 > 转录组簇数**（12 个 NEpit 簇）——两者非一一对应，映射规则原文未给出[r1]。

## QC & Artifact Signals

- **Padlock 探针的解码错误**：需以阴性控制/blank 探针估计假阳性解码率；ISS 类方法的标准 QC 项（本页沿用同家族 [[xenium_spatial]] 的 QC 逻辑）[r1]。
- **细胞分割溢出**：细胞边界不清时邻细胞转录本被误指派，模拟双胞/共表达；在**胚胎组织**（细胞密集、无成熟边界）尤需注意[r1]。
- **信号缺失 vs 真阴性的不可分辨性**：组织穿透/切片质量不佳时整段区域可整体掉信号——「某 territor 缺某基因」须先排除区域整体低信号[r1]。
- **面板内 `Bmp6` 等形态发生素信号**：背侧组织者共享模块含 `Bmp6`，其在切片上的信号属**组织者/背侧域**读法；不得跨语境套用到其他器官的 `Bmp6` 极性判读[r1]。

## Cross-modal Alignment

- **HybISS ↔ scRNA**：以**面板内 119 基因**为桥做 label transfer；面板外基因无桥接，跨模态推断必须显式标注「仅面板内」[r1]。
- **HybISS（E10.5）↔ Voxhunt / Allen Developing Mouse Brain ISH（E11/E13）**：存在 **1–2 天的时间差**；同一基因在两时点域的偏移属 temporal shift，不得读作方法冲突[r1]。
- **territor 与 cell_identity 的映射**：见 [[neuroepithelial_octant_spatial_divergence]] 的「开放问题」；当前不做一一对应，转写时以 marker 组合而非簇编号锚定[r1]。
- 与 [[xenium_spatial]] 的关系：同属 padlock-probe ISS 家族，但**面板规模与细胞分割策略不同**，不能把 Xenium 的数千基因敏感性迁移到 119 基因面板上[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- **在本图谱中的角色**：空间 ground truth，用于验证 [[neuroepithelial_octant_spatial_divergence]] 的八分区划分与 [[secondary_organizer_morphogen_repertoire]] 的形态发生素组合[r1]。
- **上游 context**：[[mouse_embryonic_brain_development_lamanno2021]]。
- **配套计算空间工具**：**Voxhunt**（映射到 Allen Developing Mouse Brain ISH，E11/E13）——与本 assay 互补：HybISS 是**实测**原位，Voxhunt 是**计算映射**，二者不可互相替代[r1]。
- **对比说明**：本页为 119 基因的**胚胎脑验证面板**，与 [[xenium_spatial]] 的肿瘤/成人组织全景面板分属不同用例；复用 QC 逻辑时须注明面板规模差异[r1]。