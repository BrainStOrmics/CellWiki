---
id: vglut1_vglut2_regional_transition
type: feature
feature_kind: program
title: VGLUT1 vs VGLUT2 Regional Transition at the Telencephalon-Diencephalon Border
aliases: [Slc17a7 vs Slc17a6 axis, VGLUT1/VGLUT2 AP boundary, VGLUT3 co-release rule]
modalities: [rna, spatial]
key_cells: [neuron, astrocyte, ependymal_cell]
---

# VGLUT1 vs VGLUT2 Regional Transition at the Telencephalon-Diencephalon Border

> 小鼠 CNS 谷氨酸能的**前后轴分子边界**：`VGLUT1` (`Slc17a7`) 端脑主导、`VGLUT2` (`Slc17a6`) 尾侧主导，二者在**端脑–间脑边界**切换（丘脑两者并存）。该边界与星形胶质 `Mfge8`/`Agt` 分区边界重合，是无神经元形态/电生理情况下的**分区判据**。附加规则：`VGLUT3` (`Slc17a8`) 常与胆碱能/单胺能**共释放**；**VGLUT2 是唯一在所有解剖区间都出现的递质**。

## Composition / Mapping

- **`Slc17a7` (VGLUT1)**：端脑（皮层投射神经元、海马锥体、齿状回颗粒细胞）为绝对主导[r1]。
- **`Slc17a6` (VGLUT2)**：间脑及尾侧（下丘、脑干、脊髓）主导；**丘脑是两者共存的过渡带**[r1]。
- **切换边界**：**端脑–间脑边界**；同一条带也是星形胶质 `Mfge8+`（端脑 ACTE1/2）与 `Agt+`（非端脑 ACNT1/2）的分界，二者互为平行读数[r1]，见 [[astrocyte]]。
- **互斥规则**：GABA 与谷氨酸**互斥**（`Slc32a1`/`Gad1`/`Gad2` vs `Slc17a6`/`Slc17a7`）——CNS 神经元不存在经典 GABA/谷氨酸共表型[r1]。
- **VGLUT3 共释放**：`Slc17a8` 通常不与 VGLUT1/VGLUT2 的 AP 轴相关，而是与**胆碱能、单胺能**神经元共表达[r1]；血清素能神经元可**单独**使用血清素，或与 `VGLUT3`/GABA 共释[r1]。
- **乙酰胆碱**可与**大多数**其他递质共表达[r1]。
- **VGLUT2 的普遍性**：在 Zeisel 2018 的全部解剖区间（端脑↔脊髓）均可检出 `Slc17a6+` 兴奋性神经元，是**唯一一个"全区间存在"的递质**[r1]。

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`)**：`Slc17a7`/`Slc17a6` 为胞体 mRNA，液滴 scRNA 定量稳健，是 Zeisel 2018 划分兴奋性 type 的骨干[r1]。
- **Spatial (`osmFISH` + Allen ISH)**：簇级 `VGLUT1`/`VGLUT2` 表达图经 Allen Mouse Brain Atlas ISH 体素相关性校验，可复现皮层分层与端脑–间脑交界（见 [[osmfish_spatial]]）[r1]。
- **蛋白**：本篇为单模态 scRNA 图谱，**未提供** VGLUT1/2 蛋白验证；切片上的 `VGLUT1/2` 抗体染色属文献常态但非本页依据[r1]。

## Specificity & Pitfalls

- **不得单用 `Slc17a7` 判"皮层"**：丘脑、下丘也有 `Slc17a7+` 群（过渡带），必须联合 `VGLUT2` + 区域 TF（`Foxg1` 端脑 / `En1` 中脑 / `Hoxc6` 脊髓）[r1]。
- **`Slc17a6+` 不是尾侧专属**：端脑亦有少量 VGLUT2 神经元，故「VGLUT2 = 皮层外」是**倾向而非硬门控**[r1]。
- **语境依赖的 marker 极性（同类陷阱）**：`Sst` 在端脑为**抑制性**、在尾侧为**兴奋性**；`Pvalb` 在端脑为抑制性、在中/后脑为**兴奋性**。同一个基因的极性不能跨解剖区套用；与 VGLUT1/VGLUT2 的 AP 轴必须配对判读[r1]。
- **共释放 ≠ 谱系**：`VGLUT3` 或乙酰胆碱共表达标记的是**递质表的组合**，不构成独立 taxon[r1]。
- **肠神经元例外**：小肠肌间丛 ENT7/ENT8 亦共表达 `Slc17a6`（VGLUT2），见 [[enteric_neuron]]——`VGLUT2+` 不可径判为中枢来源[r1]。

## References

- [r1] Zeisel, A., Hochgerner, H., Lönnerberg, P., Johnsson, A., Memic, F., van der Zwan, J., ... & Linnarsson, S. (2018). Molecular Architecture of the Mouse Nervous System. Cell, 174(4), 999-1014. | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 对应 context: [[mouse_nervous_system_cell_atlas_zeisel2018]]。
- 与星形胶质分区（[[astrocyte]] 的 Mfge8/Agt 边界）互为同一 AP 边界的两类细胞读数，建议联合用于边界判定。