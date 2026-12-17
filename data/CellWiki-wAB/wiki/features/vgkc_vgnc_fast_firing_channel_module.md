---
id: vgkc_vgnc_fast_firing_channel_module
type: feature
feature_kind: program
title: VGKC/VGNC Fast-Firing Channel Module (Kcnc1/Kcnc2/Kcna1/Scn1a/Scn8a; variable Kcnc4; low Scn2a1) with Hcn2/Slc6a8/Foxj1
aliases: [71-gene VGKC/VGNC module, fast-firing channel module, Kcnc1/Kcnc2/Kcna1/Scn1a/Scn8a module, voltage-gated potassium/sodium channel module]
modalities: [rna]
key_cells: [neuron]
---

# VGKC/VGNC Fast-Firing Channel Module

> Saunders 2018 在 565 亚簇上定义的 **71 基因电压门控离子通道模块**：**快放电（fast-firing）细胞类型整体高表达** `Kcnc1`/`Kcnc2`/`Kcna1`/`Scn1a`/`Scn8a`（VGKC/VGNC），`Kcnc4` 表达**多变**，而 **`Scn2a1` 与之反向（anti-correlated，低）**。这组通道基因还与 **`Hcn2`、`Slc6a8`、`Foxj1`** 共表达[r1]。

## Composition / Mapping

- **高表达核心（快放电侧）**：`Kcnc1`（Kv3.1）、`Kcnc2`（Kv3.2）、`Kcna1`（Kv1.1）、`Scn1a`（Nav1.1）、`Scn8a`（Nav1.6）[r1]。
- **方向性变量**：`Kcnc4`（Kv3.4）——在不同快放电细胞类型间**变化而不可预测**，故不可用作「快放电」的硬门控[r1]。
- **反相关成员**：`Scn2a1`（Nav1.2）——**与模块主成分方向相反**（快放电细胞里低）；这是本模块最有诊断价值的**负向读数**[r1]。
- **共表达伴随基因**：**`Hcn2`**（超极化激活环核苷酸门控通道，节律性放电）、**`Slc6a8`**（肌酸转运体）、**`Foxj1`**（纤毛生成 TF）——与通道块同址共变，说明模块带有代谢/形态侧翼[r1]。
- **尺度**：71 基因 × 565 亚簇的相关结构；「快放电类型」是本文按 `Pvalb`/`Kcnc3` 等表型归入的组，**不是**电生理实测分组[r1]。

## Cross-modal Behavior

- **RNA (`Drop-seq scRNA`, Saunders 2018)**：模块方向由亚簇级平均表达得到（见 [[drop_seq_mouse_brain_saunders2018]]）；单细胞层面低丰度通道（`Scn1a`、`Kcnc2`）dropout 显著，**必须按亚簇聚合**判读[r1]。
- **与神经丝块的耦合**：本模块与 [[neurofilament_ic_fast_firing_program]]（`Nefl`/`Nefm`/`Nefh` + `Syt2`/`Vamp1`/`Cplx1` + `Pvalb`/`Caln1` + `Kcnc3`）在快放电细胞上**共高**，但两者在 IC 空间中**是不同表达块**——不可互换或合并[r1]。
- **Spatial / 蛋白**：本篇未对通道基因做原位或免疫定量；smFISH 复核对象为神经丝块、GPe `Pvalb+` 亚簇与纹状体 SPN 轴[r1]。

## Specificity & Pitfalls

- **不得单用 `Kcnc4`**：本文明确指出 `Kcnc4` 在快放电类型间**变异方向不一致**，用它判快放电会漏/误判；改用 `Kcnc1`/`Kcnc2` + `Scn8a` 高、`Scn2a1` 低[r1]。
- **`Scn2a1` 是负向而非缺席**：低 `Scn2a1` 是本模块的**正向支持证据**（反相关轴），但 `Scn2a1` 在少突胶质/未成熟神经元等其他细胞中亦高——**跨大类使用必须先过泛神经元门控**（如 `Snap25`/`Syt1`）[r1]。
- **`Foxj1` 共表达 ≠ 纤毛身份**：`Foxj1` 在本模块中以伴随基因出现，但它是室管膜/纤毛细胞的**谱系门控**（见 [[ependymal_cell]]），且本篇室管膜与脉络丛只出现在海马取材中；把 `Foxj1+` 直接读出为室管膜会错[r1]。
- **`Slc6a8` 不是通道**：它被纳入 71 基因模块仅为共表达伴随（肌酸代谢），不可当作电兴奋性 marker[r1]。
- **模块高 ≠ 更兴奋**：模块方向是**转录共变**的统计主轴，本文**无电生理**验证；`Kcna1`/`Scn1a` 亦在抑制性中间神经元按特定亚型分布，跨区套用需谨慎[r1]。
- **采样偏置**：本篇 `Pvalb+`/`Sst+` 被欠采样（GABA:Glu 11:1 vs ISH 5.1:1），故「快放电类型高」的排序只在**簇内相对**意义上成立[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 母 context：[[mouse_brain_dropseq_atlas_saunders2018]]；平台：[[drop_seq_mouse_brain_saunders2018]]。
- 姊妹共表达页：[[neurofilament_ic_fast_firing_program]]、[[nAChR_subunit_coexpression_blocks]]。
- 与区域程序的接口：[[cortical_excitatory_regionalization]]（谷氨酸能区域特化最强）——通道模块的强弱排序在**区域内部**比较，不要与区域 DEG 数混为一谈。
- 待补：`Hcn2`/`Slc6a8` 在纹状体 SPN 三轴（[[striatal_spn_dSPN]]/[[striatal_spn_iSPN]]/[[striatal_eccentric_span_espn]]）上的方向，及任何 patch-clamp 验证。