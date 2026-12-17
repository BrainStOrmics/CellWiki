---
id: neurofilament_ic_fast_firing_program
type: feature
feature_kind: program
title: Neurofilament IC — Fast-Firing Neurofilament/Presynaptic Module (Nefl/Nefm/Nefh, Syt2, Vamp1, Cplx1, Pvalb, Caln1, Kcnc3)
aliases: [Neurofilament IC, Neurofilament program, NF IC, Nefl/Nefm/Nefh module, fast-firing program, IC_NF]
modalities: [rna, spatial]
key_cells: [neuron, striatal_spn_dSPN, brain_mural_sma_acta2_cell]
---

# Neurofilament IC — Fast-Firing Neurofilament/Presynaptic Module

> Saunders 2018 全脑图谱中**跨区域、跨类型**共享的一个独立成分（IC）模块：由**轴突细胞骨架**（`Nefl`/`Nefm`/`Nefh`）、**突触前/胞吐**（`Syt2`/`Vamp1`/`Cplx1`）、**Ca²⁺ 结合**（`Pvalb`/`Caln1`）与**钾通道**（`Kcnc3`）组成。其表达强度**追随快放电（fast-firing）表型**——在 `Pvalb+` 中间神经元最高，其次是海马 `Pvalb±` 锥体细胞与 GPe 的「原型」`Pvalb+` 神经元。该模块是本文报告的**三个 IC 共表达块之一**（另两个为：即刻早期基因 IEG 签名、丘脑程序）[r1]。

## Composition / Mapping

- **轴突细胞骨架三联**：`Nefl`、`Nefm`、`Nefh`（神经丝蛋白轻/中/重链）——本模块同名来源，沿轴突投射的形态学程序[r1]。
- **突触前/胞吐四联**：`Syt2`（synaptotagmin-2，快释放系 Ca²⁺ 感受器）、`Vamp1`、`Cplx1`（complexin-1）[r1]。
- **Ca²⁺ 缓冲**：`Pvalb`（parvalbumin）、`Caln1`（calneuron-1）——与快放电表型的钙缓冲需求对应[r1]。
- **离子通道**：`Kcnc3`（Kv3.3，快放电钾通道）——把本模块直接接到 [[vgkc_vgnc_fast_firing_channel_module]][r1]。
- **共同表达范围**：`Pvalb+` 中间神经元 > 海马 `Pvalb+`/`Pvalb−` 锥体细胞 > GPe 原型 `Pvalb+` 神经元；**GP/NB 胆碱能群（cluster 1）亦仅显示该 Neurofilament 样 IC**，是其唯一可辨识的组学特征[r1]。
- **三块独立共表达结构**：本文在同一 IC 框架下区分出 ① **IEG 签名（15 个 IC）**、② **丘脑程序**、③ **Neurofilament 程序**——三者彼此独立，不可合并为单一「神经元激活」轴[r1]。

## Cross-modal Behavior

- **RNA (`Drop-seq scRNA`, Saunders 2018)**：`Nefl`/`Nefm`/`Nefh` + `Syt2`/`Vamp1`/`Cplx1`/`Pvalb`/`Caln1`/`Kcnc3` 的**共变异**被提取为一个 IC，而非按单基因 marker 归类；按亚簇打分的强弱排序即快放电谱（见 [[drop_seq_mouse_brain_saunders2018]]）[r1]。
- **Spatial (`smFISH`)**：多重单分子原位杂交在组织层面复核了该模块在对应亚簇中的强弱排序（含 GPe `Pvalb+` 亚簇）[r1]。
- **独立细胞核验证 (`snRNA-seq`, 28,194 nuclei)**：在本篇之外的独立 snRNA 队列中重复了同一共表达模块与快放电排序，**排除本体液滴平台的假象**（平台偏置见 [[snrna_seq]]）[r1]。
- **蛋白**：本篇为单模态 scRNA + smFISH，**未**提供 PVALB/神经丝蛋白的免疫定量；引用本页不得写作蛋白阳性证据[r1]。

## Specificity & Pitfalls

- **是「程序」不是「类型」**：本模块横跨中间神经元、锥体细胞与 GPe 神经元——**不得**把 `Nefh+` 读作某个亚型身份；它在同一细胞类型内部也有强弱梯度[r1]。
- **`Pvalb` 极性依赖解剖语境**：端脑 `Pvalb` = 抑制性中间神经元，中/后脑 `Pvalb` = 兴奋性——与本模块联用时必须先固定解剖语境（参见 [[vglut1_vglut2_regional_transition]]）[r1]。
- **模块级 ≠ 电生理级**：本文**无直接电生理记录**，「fast-firing」是由 `Pvalb` + `Kcnc3` + `Syt2` 的共表达**推断**的生理表型[r1]。
- **不要与 IEG 签名合并**：IEG（即刻早期基因）块与本模块同属「神经元共享 IC」，但在 IC 空间中彼此独立；把二者并作一个「激活/兴奋性」评分会抹掉区分（见 [[mouse_brain_dropseq_atlas_saunders2018]] 的 Annotation Pitfalls）[r1]。
- **与 [[vgkc_vgnc_fast_firing_channel_module]] 的分工**：本页是**神经丝 + 突触前 + 钙缓冲 + Kcnc3** 的混合块；后者是**通道基因**的 71 基因模块（`Kcnc1`/`Kcnc2`/`Kcna1`/`Scn1a`/`Scn8a`，`Scn2a1` 反向）。二者在快放电细胞上**共高**，但基因组成与方向性不同，不可互替[r1]。
- **组成偏置限制**：本篇 `Pvalb+`/`Sst+` 被**欠采样**（GABA:Glu 11:1 而 ISH 仅 5.1:1），故本模块的「峰值在 Pvalb+ 中间神经元」是**簇内相对排序**结论，不可用于估计人群丰度[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 母 context：[[mouse_brain_dropseq_atlas_saunders2018]]；平台：[[drop_seq_mouse_brain_saunders2018]]。
- 相邻程序：[[vgkc_vgnc_fast_firing_channel_module]]（通道模块）、[[cortical_excitatory_regionalization]]（区域程序）、[[nAChR_subunit_coexpression_blocks]]（受体亚基共表达块）。
- 待补：模块评分在 [[striatal_spn_dSPN]] / [[striatal_spn_iSPN]] / [[striatal_eccentric_span_espn]] 三轴上的差异尚未在本文报告中给出。