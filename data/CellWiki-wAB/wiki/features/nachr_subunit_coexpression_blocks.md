---
id: nachr_subunit_coexpression_blocks
type: feature
feature_kind: program
title: nAChR Subunit Co-Expression Blocks (Chrna3/Chrnb4, Chrna6/Chrnb3, Chrna4/Chrnb2) vs Homomeric-Like Profile (Chrna7/9/10/1/2)
aliases: [nicotinic acetylcholine receptor subunit blocks, nAChR co-expression modules, Chrna3-Chrnb4 block, Chrna6-Chrnb3 block, Chrna4-Chrnb2 block]
modalities: [rna]
key_cells: [neuron]
---

# nAChR Subunit Co-Expression Blocks

> 在 Saunders 2018 的 **565 个亚簇**上做的全脑跨群体共表达分析：烟碱型乙酰胆碱受体（nAChR）亚基**并非独立表达**，而是成块共变——**`Chrna3`/`Chrnb4`**、**`Chrna6`/`Chrnb3`**、**`Chrna4`/`Chrnb2`** 三对高相关；而 **`Chrnb1`–`Chrnb2` 不相关**。同时存在一个**同聚（homomeric-like）样**的共表达谱，覆盖 **`Chrna7`/`Chrna9`/`Chrna10`/`Chrna1`/`Chrna2`**[r1]。

## Composition / Mapping

- **异聚配对块（共变，可读作受体组装的转录本指纹）**[r1]：
  - **`Chrna3` + `Chrnb4`**——经典自主/脑干样异聚受体（α3β4）配对块；
  - **`Chrna6` + `Chrnb3`**——多巴胺能轴经典配对块（α6β3），与中脑多巴胺能群（cluster 4）的生物学一致；
  - **`Chrna4` + `Chrnb2`**——皮层/丘脑高亲和力（α4β2）配对块，为脑内占比最高的受体组合。
- **反例（不共变）**：**`Chrnb1` 与 `Chrnb2` 不相关**——故 **β 亚基不可互换**，不能以「表达任一 β 亚基」推断某一受体组合[r1]。
- **同聚样谱（homomeric-like profile）**：**`Chrna7`、`Chrna9`、`Chrna10`、`Chrna1`、`Chrna2`** 共处一个相对独立的表达谱——与上述三个异聚块互斥地分离[r1]。
- **分析尺度**：所有结论出自**亚簇级平均表达的相关结构**（565 个亚簇），不是单基因 marker 诊断；跨簇共变是本页的唯一证据层[r1]。

## Cross-modal Behavior

- **RNA (`Drop-seq scRNA`, Saunders 2018)**：亚基块在液滴 scRNA 上的**伪多样本（pseudo-bulk）相关**检出；单细胞层面 `Chrna6` 等低丰度亚基 dropout 高，故必须依赖亚簇聚合并行[r1]。
- **Spatial**：本篇未做 nAChR 的空间原位验证；smFISH 复核对象是神经丝/快放电与纹状体 SPN 轴，非本模块[r1]。
- **蛋白**：**无**配对蛋白/配体结合数据；受体的「功能组装」是由 mRNA 共变推断的，见 Specificity & Pitfalls[r1]。

## Specificity & Pitfalls

- **共表达 ≠ 组装验证**：mRNA 共变只支持「同一细胞同时表达这两条链」，**不证明**该 α/β 组合在膜上组装成功能性受体；需要蛋白共沉淀/电生理才可作为组装证据[r1]。
- **`Chrnb1` 陷阱**：`Chrnb1` 不与 `Chrnb2` 相关，故**任何把 β 亚基视为可替换背景基因的做法都会错**；判受体组时必须 α 与 β 成对（α3↔β4、α6↔β3、α4↔β2）[r1]。
- **同聚样谱是「谱」不是「配对」**：`Chrna7`/`9`/`10`/`1`/`2` 被归为同聚样共表达谱，但 α7（同聚型）、α9/α10（异聚型 α9α10）、α1（肌肉型）在**功能上并不等价**；该归纳是**相关结构**，不可当受体分型学[r1]。
- **α7 的神经元/非神经元不限定**：`Chrna7` 在神经元与胶质均有报道，且本篇未对其做细胞类型限定——不得用 `Chrna7+` 判神经元身份[r1]。
- **采样偏置**：本篇 GABA 能（尤其 `Vip+` 过度、`Pvalb+`/`Sst+` 不足）与神经元整体过度代表（0.76 vs 0.51 ISH），故**表达某块的亚簇比例不可外推为组织学频率**（见 [[cortical_excitatory_regionalization]]）[r1]。
- **物质层面未验证**：本文**没有** nAChR 的拮抗剂/激动剂实验或电生理——「块」的边界是统计分割，非功能分割[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular Diversity and Specializations among the Cells of the Adult Mouse Brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 母 context：[[mouse_brain_dropseq_atlas_saunders2018]]；平台：[[drop_seq_mouse_brain_saunders2018]]；同为共表达架构页的还有 [[vgkc_vgnc_fast_firing_channel_module]] 与 [[neurofilament_ic_fast_firing_program]]。
- 与多巴胺能的接口：`Chrna6`/`Chrnb3` 块与 cluster 4（VTA/SN，919 细胞，9 亚簇）的生物学对应是本页最可复用的细胞类型级判读入口。
- 待补：α 亚基块在胆碱能群（cluster 1, GP/NB, 218 细胞）与 GPe/SNr 亚簇上的分布，以及任何蛋白/电生理层面的验证。