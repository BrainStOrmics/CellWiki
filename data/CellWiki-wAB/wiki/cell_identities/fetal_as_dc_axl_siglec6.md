---
id: fetal_as_dc_axl_siglec6
type: cell_identity
granularity: cell_state
title: AS-DC — AXL+ SIGLEC6+ Dendritic Cell (rare; resolvable only via cross-organ integration)
aliases: [AS-DC, AXL+SIGLEC6+ DC, AS DC, AXL+ SIGLEC6+ dendritic cell (fetal), AS-DC (fetal)]
cl_id: CL:0000451
parent: dendritic_cell
confused_with: [dendritic_cell, fetal_macrophage_mhcii_hi_late_gestation, monocyte, macrophage]
core_signature:
  rna:
    pos: [AXL, SIGLEC6, CD123, GZMB, IRF8]
    neg: [CD1C, CLEC9A, CD68, CD3E]
---

# AS-DC — AXL+ SIGLEC6+ Dendritic Cell

> **罕见**胎儿树突状细胞状态，定义为 `AXL+ SIGLEC6+`；其可分辨性**只在跨器官整合后才成立**（单器官分析中无法回收）。

## Contexts

### Homo sapiens · Multi-organ (fetal, 4–17 pcw)
- **RNA** (`10x 3' scRNA-seq`, 跨器官整合后): +AXL[r1], +SIGLEC6[r1], +IRF8[r1], +GZMB[r1], -CD1C（非 cDC2）[r1], -CLEC9A（非 cDC1）[r1], -CD68[r1], -CD3E[r1]（T 细胞排除门控）
- **Resolvability**: **只有在跨组织整合后**才被分辨为一个独立群体——单器官层面因细胞数过少而无法回收[r1]
- **Abundance**: 在多个组织中随孕周**比例上升**（与 DC 整体随孕周的占比上升一致）[r1]
- **Conservation**: 除本态外，DC 亚群在**成人 vs 产前之间转录组保守**[r1]

### Homo sapiens · Multi-organ (adult)
- **Conservation**: DC 亚群在成人—产前之间保守；`AXL+ SIGLEC6+` 作为 AS-DC 的识别在成人 DC 体系中亦有对应的 AS-DC 概念[r1]
- **Abundance trend**: DC 比例在多组织中随孕周增加[r1]

## Distinguishing

- **vs [[dendritic_cell]]（泛 DC 门控）**: 泛 DC 以 `+FLT3 +HLA-DRA +HLA-DPB1` 为门控；本态进一步以 **`+AXL +SIGLEC6`** 与**缺 cDC1/cDC2/pDC 三套经典 panel** 定义[r1,r2]。即：不能因 `-CD1C/-CLEC9A/-LILRA4` 就判其为「非 DC」。
- **vs cDC2（`+CD1C +FCER1A`）**: 本态 **`-CD1C`**，不要并入 cDC2 条目；AS-DC 是**独立的 `AXL+ SIGLEC6+` 状态**[r1]。
- **vs pDC（`+LILRA4 +TCF4 +IL3RA`）**: 本态与 pDC 共享部分 `CD123`/`GZMB` 特征，但以 `AXL`/`SIGLEC6` 与之分开；作者把它描述为 pDC 样 / AS-DC 的独立状态，故**不得**把 pDC 门控 `LILRA4` 直接套用于本态[r1]。
- **vs [[fetal_macrophage_mhcii_hi_late_gestation]]**: 两者都可能高 MHC-II，但本态缺 `CD68`/`C1QA` 且带 `AXL`/`SIGLEC6`[r1,r2]。
- **vs [[monocyte]] / [[macrophage]]**: 缺 `FCN1`/`VCAN`/`S100A8/A9` 与 `C1QA`/`MRC1`[r1,r2]。

## Annotation Pitfalls

- **单器官数据会漏掉 AS-DC**：本态的存在本身以**跨器官整合**为前提；在单器官分析中「未见 AS-DC」属**功效不足**而非否证。报告任何「某器官缺 AS-DC」的结论必须标注所用数据是否为跨器官整合[r1]。
- **`AXL` 不是 DC 专属**：`AXL` 亦见于巨噬细胞、基质细胞与多种肿瘤；`SIGLEC6` 亦见于胎盘/滋养层与部分 B 细胞。`AXL+ SIGLEC6+` 双标志必须在 `+FLT3/+IRF8` 的 DC 语境中读取，否则易把非 DC 误纳[r1,r2]。
- **`SIGLEC6` 在 10x 3' 中检出偏低**：罕见群体 + 低检出基因的组合使本态对**深度与整合策略高度敏感**；浅覆盖数据中 `SIGLEC6` 阴性不得作为排除依据[r1]。
- **不要与 cDC2 的 `AXL+` 报道混淆**：DC 亚群在成人—产前**整体保守**，但按 `AXL+SIGLEC6+` 定义的 AS-DC 是**单独命名**的状态；把 AS-DC 并入 cDC2 会与其 `-CD1C` 相冲突[r1]。
- **空间验证有限**：本文 Visium 空间转录组仅覆盖肝、胸腺、脾（16 & 18 pcw）；AS-DC 的**空间定位未经原位验证**，其生态位描述不得外推[r1]。

## References

- [r1] Suo, C., et al. (2022). Mapping the developing human immune system across organs. Science. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000451`[r3]. Modelled as a `cell_state` of [[dendritic_cell]] (`parent: dendritic_cell`).
- DC1 在本图谱中与 [[unconventional_t_cell_cd8aa_pdcd1_thymic]] 及 [[unconventional_t_cell_type1_innate_eomes_tbx21]] 在**皮髓质交界处**共定位，构成「type 1」髓质边缘微环境；这是 **DC1** 的空间结论，**不是** AS-DC 的结论[r1]。
- 图谱整体（4–17 pcw，25 供体，908,178 细胞，127 群体）见 [[suo2022_developing_human_immune_system_cross_organ_atlas]]。