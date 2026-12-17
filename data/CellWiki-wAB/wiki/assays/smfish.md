---
id: smfish
type: assay
title: Single-Molecule RNA FISH (smFISH) Validation of Otic Lineage Markers
modality: spatial
aliases: [smFISH, single-molecule FISH, single molecule RNA FISH, RNAscope-like single molecule ISH]
---

# Single-Molecule RNA FISH (smFISH) Validation of Otic Lineage Markers

> 单分子荧光原位杂交：在**保留组织空间结构**的条件下对单个转录本计数，用于在解离型 scRNA-seq 之后**正交验证候选 marker**的细胞归属与组织域分布。在小鼠内耳胚胎学中，它承担两项任务：① 确认 E9.5 蜗前庭神经节（CVG）富集候选基因与 `Neurod1` 的**单细胞水平共表达**；② 确认耳囊（OV）**背侧**的域特异基因富集[r1]。

## Detection Biases

- **靶向性面板**：一次只能看少数几个基因，**不能用于发现新 marker**、也不能评估全转录组强度；与 scRNA-seq 是"发现 → 验证"的单向关系[r1]。
- **非定量幅度**：smFISH 给的是**每细胞转录本点数**，与 scRNA-seq 的 UMI 深度不可直接换算；跨模态比较只能比**方向与共表达关系**[r1]。
- **探针位置效应**：杂交效率依赖探针组对目标转录本的覆盖与可及性；"未检出"应先怀疑探针效率而非生物学缺失[r1]。
- **切片厚度效应**：厚切片会把核外转录本叠加成"共表达假象"；判定共表达必须以**单细胞轮廓内的点计数**为依据[r1]。

## QC & Artifact Signals

- **三维覆盖破坏**：胚胎组织切片会丢失整体解剖第三维，域归属需依赖切片定位（背–腹轴）而非重建[r1]。
- **自发荧光与背景**：耳周组织的基质与色素（黑色素细胞 `Dct+ Ednrb+ Tyr+`）易产生自发荧光，需以阴性探针通道设定阈值[r1]。
- **信号叠加伪影**：高表达基因（如 `Tmsb4x`、`Miat`）的密集点群可能溢出到相邻细胞轮廓，造成假共表达[r1]。
- **与 cRNA 原位杂交互补**：本研究同时使用 **cRNA in situ hybridization** 作为第二正交通道——两者结论一致时才作为域/共表达的确证[r1]。

## Cross-modal Alignment

- **与 scRNA-seq 的对应**：smFISH 验证 E9.5 **已承诺 CVG** 富集候选 `Gadd45g`、`Tmsb4x`、`Hes6`、`Miat`、`Dll1` —— 均与 `Neurod1` **共表达**；这些基因来自 scRNA-seq 的差异表达，smFISH 独立确认其单细胞归属[r1]。
- **与 OV 域标记的对应**：验证 `Sp5` 与 `Id3` 在**背侧 OV** 富集，从而锚定背–腹空间轴[r1]。
- **与遗传命运图谱的互补**：E9.5 的 CVG `Miat`/`Dll1` 等结果与 *Dll1-CreER* 谱系追踪搭配使用；免疫荧光（E9.5–P30）、*Myt1-EGFPiCre*、*Tlx3-Cre*、*Shox2-3×V5-P2A-Cre*、*Casz1-3×HA-P2A-Tdtomato* 构成同一正交验证链的其余节点[r1]。
- **边界**：smFISH 在本图谱中**未被用于** VGN/SGN 分流轴或 VGN-1/VGN-2 亚型的验证（那些由 `Tlx3-Cre;Ai9` + `Sall3/Pvalb/Tuj1/Tdtomato` 三重免疫标记承担）[r1]。

## References

- [r1] Sun, Y., et al. (2022). Single-cell transcriptomic landscapes of the otic neuronal lineage at multiple early embryonic ages. Cell Reports, 39(12), 110542. 10.1016/j.celrep.2022.110542 | year: 2022 | if: 7.5 | weight: 5.5

## Notes

- **验证链角色**：本页记录 smFISH 的偏置与对齐规则；具体被验证的 marker 归属以对应 `cell_identity` 页为唯一真相源（E9.5 承诺 CVG 见 [[otic_neuroblast_early]]，背侧 OV 见 [[otic_epithelium_tbx1_ov]]）。
- **相关程序页**：[[otic_neuroblast_maturation_cascade]]（被 smFISH 验证的早期节点的上位程序）。
- **上下文**：[[mouse_otic_neuronal_lineage_sun2022]]。
- 待补：本库尚无 smFISH 平台级偏置卡（如 10x Xenium / MERSCOPE 类靶向成像）时，本页作为**用途与对齐规则**的模板，而非平台偏差手册。