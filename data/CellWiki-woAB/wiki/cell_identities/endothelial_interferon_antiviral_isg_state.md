---
id: endothelial_interferon_antiviral_isg_state
type: cell_identity
granularity: cell_state
title: Interferon/Antiviral Brain Endothelial State (IC 10; Ifit1/2/3, Ifitm3, Iigp1, Irgm1, Gbp7, Isg15, Rsad2)
aliases: [IC 10 endothelial, EC IC 10, IFN endothelial state, antiviral EC state, ISG-high brain EC, interferon endothelial independent component]
cl_id: CL:0000257
parent: endothelial_cell
confused_with: [endothelial_cytl1_arterial_remodeling, endothelial_tm4sf1_slc38a5_a_v_gradient, microglia, pericyte]
core_signature:
  rna:
    pos: [Ifit1, Ifit2, Ifit3, Ifitm3, Iigp1, Irgm1, Gbp7, Isg15, Rsad2]
    neg: [Slc38a5, Bmx, Cytl1]
---

# Interferon/Antiviral Brain Endothelial State (IC 10; Ifit1/2/3, Ifitm3, Iigp1, Irgm1, Gbp7, Isg15, Rsad2)

> 成体小鼠脑内皮的**跨血管类型**干扰素/抗病毒转录状态：一个独立成分（**IC 10**）而非一个解剖节段，其信号在**动脉内皮与静脉内皮中被共享**，故不能按 `Tm4sf1/Slc38a5` 动脉–静脉轴归类[r1]。核心程序为经典 ISG 块：`Ifit1`, `Ifit2`, `Ifit3`, `Ifitm3`, `Iigp1`, `Irgm1`, `Gbp7`, `Isg15`, `Rsad2`。

## Contexts

### Mus musculus · Brain (normal, adult P60–70)
- **RNA** (`Drop-seq`, 9-region atlas, 690,207 cells; 内皮 n = 16,248、7 亚簇、601 个保留的生物学 IC): +Ifit1[r1], +Ifit2[r1], +Ifit3[r1], +Ifitm3[r1], +Iigp1[r1], +Irgm1[r1], +Gbp7[r1], +Isg15[r1], +Rsad2[r1]
- **状态载体**: **IC 10** —— 内皮大类中唯一以干扰素/抗病毒模块定义的独立成分；其余 6 个内皮亚簇由血管节段或 `Cytl1` 特异身份定义[r1]
- **跨血管类型**: IC 10 的活性同时在**动脉内皮**（`Bmx` 侧，ICs 5/20 所在区段）与**静脉内皮**（`Slc38a5` 侧，ICs 3/12 所在区段）细胞中出现，因此它是**状态（state）**而非节段（segment）[r1]
- **正交性**: 与 [[endothelial_tm4sf1_slc38a5_a_v_gradient]] 的 A–V 连续梯度、与 [[endothelial_cytl1_arterial_remodeling]] 的 `Cytl1+` 动脉重塑模块互不重叠——三者构成内皮的三条独立轴[r1]
- **注记（见页面 Notes）**: 单模态 `Drop-seq`，无蛋白/原位验证；`10x` 或 `snRNA-seq` 上本状态尚未交叉确认[r1]

## Distinguishing

- **vs [[endothelial_cytl1_arterial_remodeling]]**: 该页为动脉限制、`+Cytl1/+Bmx` + 弹性纤维重塑模块（`Mgp/Fbln5/Eln/Igfbp4/Clu`），无 ISG 模块；本页跨动静脉、以 `Ifit1/Ifit3/Isg15/Rsad2` 定义[r1]。
- **vs [[endothelial_tm4sf1_slc38a5_a_v_gradient]]**: 该页是节段轴（`Tm4sf1`↔`Slc38a5` 互反梯度、ICs 5/20 vs 3/12）；本页是叠加在任一节段之上的**响应状态**，两者可同时成立（动脉内皮细胞可以处于 IC 10 状态）[r1]。
- **vs 脑内其它 IFN 状态细胞（小胶质细胞/星形胶质）**: `Ifit3`/`Isg15`/`Rsad2` 并非内皮专属，小胶质与星形胶质同样可呈现 ISG 程序；本页须保留泛内皮骨架 `+Pecam1`/`+Cldn5` 并核 `-Ptprc`（排除髓系）[r1]。
- **vs 循环免疫细胞污染**: `Isg15`/`Ifitm3` 在浸润白细胞中极高；血管内白细胞会导致假 ISG+ 内皮簇，须 `-Ptprc` + `-Tyrobp`/`-Ctss` 排除[r1]。

## Annotation Pitfalls

- **ISG 程序不是细胞身份，是状态**: 本页设为 `granularity: cell_state`——`Ifit1/Ifit3/Isg15` 高表达可出现在任意血管节段的内皮上；任何把 IC 10 当作「第 8 个内皮细胞类型」的用法均为误读[r1]。
- **「正常成体脑」语境下的 IFN 信号需谨慎**: 数据来自 P60–70 未处理雄性 C57BL/6N 小鼠的正常脑；该状态的存在提示稳态下存在**基线干扰素张力**，也可能来自取材/解离应激或环境 RNA（ambient）污染。Saunders 2018 未做 ambient RNA 校正[r1]。
- **IC 与簇不是同一粒度**: 本页以 **IC 10**（独立成分）而非 subcluster 编号锚定。IC 是共表达模块分解的产物，与图谱 subcluster 的划分数目（565）无一一对应，禁止把 IC 10 写成「内皮 subcluster 10」[r1]。
- **`Rsad2`（viperin）与 `Iigp1`/`Irgm1` 是鼠源 IFN 特异基因**: 人同源基因命名不同（`RSAD2`, `IRGM` 等），跨物种套用 ISG 名单前须做同源对齐[r1]。
- **无蛋白/原位验证**: 全图谱为单模态 Drop-seq；本状态在蛋白层（如 p-STAT1 或 ISG15 免疫）未被验证[r1]。
- **单细胞捕获偏置**: 神经元被过度代表（0.76 vs 组织 0.51），非神经元（含内皮）整体被压低，本状态的**比例**估计偏不稳定[r1]。
- **不可与疾病 IFN 状态直接拼接**: 本页为**稳态成体脑**；病毒感染/自身免疫（如 IRG1/ISG15+ 内皮样）语境下的内皮 IFN 状态需另建页，不能与本页互相覆盖[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- 内皮（`CL:0000115` 谱系，本页以 `parent: endothelial_cell` 挂接）的**跨血管类型转录状态**；`granularity: cell_state`。
- **与同批页面的分工**: 本页 = 跨节段的 IFN/抗病毒状态（IC 10）；[[endothelial_cytl1_arterial_remodeling]] = 动脉端 `Cytl1+` 重塑态；[[endothelial_tm4sf1_slc38a5_a_v_gradient]] = A–V 节段梯度。
- 数据来源与图谱架构见 [[mouse_brain_dropseq_atlas_saunders2018]]；IC 分解与聚类方法见 [[drop_seq_mouse_brain_saunders2018]]。
- **开放问题**: ① 该 ISG 程序是稳态基线（血脑屏障的生理性抗病毒监视），还是取材应激诱导的伪影——需 ambient RNA 校正 + 未解离对照（snRNA）验证；② 是否与 [[pericyte]]/成纤维样细胞共享同一 IFN 微环境（即局部 IFN 源）；③ 蛋白层（p-STAT1 / ISG15）原位确认。