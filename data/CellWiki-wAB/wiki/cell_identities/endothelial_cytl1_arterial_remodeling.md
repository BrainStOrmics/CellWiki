---
id: endothelial_cytl1_arterial_remodeling
type: cell_identity
granularity: cell_state
title: Cytl1+ Arterial Remodeling Endothelial Cell (subcluster 6; Bmx, Mgp, Fbln5, Eln, Igfbp4, Clu)
aliases: [Cytl1+ EC, Cytl1 arterial EC, brain EC subcluster 6, EC-6, Cytl1+ arterial remodeling endothelium, arterial remodeling EC]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [endothelial_tm4sf1_slc38a5_a_v_gradient, endothelial_interferon_antiviral_isg_state, pericyte, brain_fibroblast_like_ecm_collagen]
core_signature:
  rna:
    pos: [Cytl1, Bmx, Mgp, Fbln5, Eln, Igfbp4, Clu, Pecam1, Cldn5]
    neg: [Slc38a5, Pdgfrb, Acta2, Rgs5, Ptprc]
---

# Cytl1+ Arterial Remodeling Endothelial Cell (subcluster 6; Bmx, Mgp, Fbln5, Eln, Igfbp4, Clu)

> 成体小鼠脑内皮中唯一以 **`Cytl1`** 为排他性标志物的亚群（Saunders 2018 内皮 7 亚簇之 **subcluster 6**），同时携带**动脉身份基因 `Bmx`** 与一套**基质重塑模块（`Mgp`, `Fbln5`, `Eln`, `Igfbp4`, `Clu`）**[r1]。它不是动静脉梯度上的一个刻度，而是叠加在动脉端的**独立重塑态**——因此与 [[endothelial_tm4sf1_slc38a5_a_v_gradient]]（连续 A–V 梯度）互不替代。

## Contexts

### Mus musculus · Brain (normal, adult P60–70)
- **RNA** (`Drop-seq`, 9-region atlas, 690,207 cells; 内皮 n = 16,248、7 亚簇): +Cytl1[r1], +Bmx[r1], +Mgp[r1], +Fbln5[r1], +Eln[r1], +Igfbp4[r1], +Clu[r1]；泛内皮骨架 `+Pecam1`/`+Cldn5`[r1]
- **簇身份**: 内皮 subcluster **6**；`Cytl1` 在本图谱**仅**该亚簇表达，是最干净的亚簇专属标记[r1]
- **动脉归属**: 共表达 `+Bmx`（Saunders 2018 动脉内皮身份基因），与静脉侧的 `+Slc38a5` 亚簇互相排斥[r1]
- **重塑模块**: `+Mgp`（钙化抑制/基质 Gla 蛋白）、`+Fbln5`（弹性纤维组装）、`+Eln`（弹性蛋白）、`+Igfbp4`、`+Clu`（clusterin）——一套**弹性纤维生成/基质重塑**组合，与 [[brain_fibroblast_like_ecm_collagen]] 的 `Col4a1/Col4a2/Col15a1` 胶原模块不同轴[r1]
- **与 A–V 梯度的关系**: 同一内皮大类中，arterial ICs 5/20 与 venous ICs 3/12 构成 `Tm4sf1`–`Slc38a5` 的**连续互反梯度**；本亚簇不以该梯度定义，而是单独的 `Cytl1` 轴[r1]
- **注记（见页面 Notes）**: 本图谱为单模态 `Drop-seq`，上述 marker 仅转录本层面，无蛋白/原位验证[r1]

## Distinguishing

- **vs [[endothelial_tm4sf1_slc38a5_a_v_gradient]]**: 该页谱系状态由 `Tm4sf1`/`Slc38a5` 的**连续 A–V 梯度**与 ICs 5/20/3/12 编码；本页由 `+Cytl1` 单点标志 + `+Bmx` 动脉端 + `Mgp/Fbln5/Eln/Igfbp4/Clu` 重塑模块定义。梯度页等于「动脉–静脉位置」，本页等于「动脉端的一个特化状态」[r1]。
- **vs [[endothelial_interferon_antiviral_isg_state]]**: IC 10 是**跨血管类型**（动脉、静脉内皮共享）的干扰素/抗病毒状态，标志为 `Ifit1/Ifit2/Ifit3/Ifitm3/Iigp1/Irgm1/Gbp7/Isg15/Rsad2`；本页为动脉限制、无 ISG 模块[r1]。二者属正交轴：一个按**血管节段**、一个按**干扰素响应状态**。
- **vs [[pericyte]] / 脑壁细胞**: 壁细胞 `+Rgs5`/`+Pdgfrb`/`+Vtn` 且 `-Pecam1`；本页 `-Rgs5`, `-Pdgfrb`, `-Acta2`, `+Pecam1`。注意 `Mgp`、`Clu`、`Igfbp4` 在间质/壁细胞亦常见，**不可凭基质基因跨区室判归**[r1]。
- **vs [[brain_fibroblast_like_ecm_collagen]]**: 后者为 `Col4a1/Col4a2/Col15a1` 胶原型脑成纤维样细胞（基底节/丘脑偏置），`-Pecam1`/`-Cldn5`；本页是内皮，胶原模块不主导[r1]。

## Annotation Pitfalls

- **`Cytl1` 是本页最强但最脆弱的门控**: 该簇的辨识度几乎完全依赖 `Cytl1` 单一基因，而 Drop-seq 的 3' 捕获对低丰度转录本 dropout 明显；cluster 边界对测序深度与聚类分辨率敏感。跨数据集迁移时不要要求 `Cytl1+` 绝对阳性，改用 `+Bmx` + 重塑模块 + `-Slc38a5` 的组合[r1]。
- **`Bmx` 是动脉内皮身份基因，不是本亚簇专属**: `Bmx` 在动脉内皮（含 ICs 5/20 侧）普遍表达，因此 `+Bmx` 只能用于**动脉归属**，不能用于把本亚簇与其它动脉内皮区分开[r1]。
- **基质重塑基因不是内皮专属**: `Mgp`/`Clu`/`Igfbp4`/`Fbln5` 在成纤维样细胞、壁细胞、乃至脉络丛/室管膜均有表达；判读本亚簇须保留 `+Pecam1`/`+Cldn5` 泛内皮骨架并核 `-Pdgfrb`/`-Rgs5`/`-Acta2`[r1]。
- **「remodeling」是标记基因的功能注解，非实测**: 该标签来自 `Fbln5/Eln/Mgp` 的弹性纤维与基质通路注释，不是功能实验（无谱系追踪、无损伤/修复模型）。不要把本亚簇写成「损伤诱导/纤维化」的既证状态[r1]。
- **无蛋白或原位确认**: 全图谱为 `Drop-seq` 单模态，Saunders 2018 未对本亚簇做 smFISH/RNAscope 或蛋白验证；其存在性在其它平台（10x、snRNA）中尚未交叉确认[r1]。
- **比例不可直接跨区比较**: 神经元在数据集中被过度代表（0.76 vs 组织 0.51），非神经元整体被压低；内皮亚簇的绝对/相对比例存在采样偏置[r1]。
- **命名与簇号绑定**: 「subcluster 6」是单篇论文编号，不是通用命名；跨文献引用请锚定 `Cytl1/Bmx/Mgp/Fbln5/Eln` marker 组合，而非簇号[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 内皮谱系的**组织特异亚态**，经 `parent: endothelial_cell` 挂接；Canonical Cell Ontology anchor `CL:0000115`。
- **与同批页面的分工**: 本页 = 动脉端 `Cytl1+` 重塑态；[[endothelial_tm4sf1_slc38a5_a_v_gradient]] = A–V 连续梯度；[[endothelial_interferon_antiviral_isg_state]] = 跨血管类型的 IFN 状态。三者在 Saunders 2018 内皮 7 亚簇中彼此独立，不要合并。
- 数据来源与图谱架构见 [[mouse_brain_dropseq_atlas_saunders2018]]；平台偏置见 [[drop_seq_mouse_brain_saunders2018]]。
- **开放问题**: `Cytl1+` 动脉内皮是稳态下本就存在的亚群，还是取材/解剖过程（大血管机械处理）诱导的应激态，需在带蛋白或原位验证且含大血管完整分离的队列中重算。