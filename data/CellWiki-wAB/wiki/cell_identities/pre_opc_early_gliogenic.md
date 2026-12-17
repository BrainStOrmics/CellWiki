---
id: pre_opc_early_gliogenic
type: cell_identity
granularity: cell_state
title: Pre-OPC (Earliest Gliogenic Progenitor; Egfr+ Dll1+ Dll3+ Dll4+ Olig1+ Olig2+ Crlf1+)
aliases: [Pre-OPC, PreOPC, Earliest gliogenic progenitor, Early gliogenic state, Gliogenic onset state]
cl_id: CL:0002086
parent: glioblast
confused_with: [glioblast, opc_oligodendrocyte_precursor, radial_glia_neurogenic]
core_signature:
  rna:
    pos: [Egfr, Dll1, Dll3, Dll4, Olig1, Olig2, Crlf1]
    neg: [Neurog2, Nhlh1]
---

# Pre-OPC

> 图谱中可解析的**最早胶质发生态**（E12–E13）：`Egfr+` 且 **Notch 配体高**（`Dll1/Dll3/Dll4`）、`Olig1/Olig2` 高、`Crlf1+`（可溶性 Cntfr 通路）。与 OPC 关系极近，标志着**少突谱系承诺的起点**与 **OPC 谱系区域身份的丢失**。

## Contexts

### Mus musculus · Brain (embryonic, E12–E13)
- **RNA** (`10x Chromium 3' scRNA-seq`, E7–E18, 96 samples): +Egfr[r1], +Dll1[r1], +Dll3[r1], +Dll4[r1], hi:Olig1[r1], hi:Olig2[r1], +Crlf1[r1], -Neurog2[r1], -Nhlh1[r1]
- **时间定位**：出现在 **E12–E13**，是胶质发生（gliogenesis）窗口（E12–E16）中**最早**的胶质态[r1]
- **Notch 侧信号**：同时高表达三种 DSL 家族 Notch 配体 `Dll1/Dll3/Dll4`[r1] —— 该状态既是 Notch 信号的**接收者**（`Egfr`/增殖）也是**发送者**（侧向抑制维持邻近前体未分化态）
- **`Crlf1+`**：可溶性 Cntfr（ciliary neurotrophic factor receptor）通路的胞因子样配体，与 OPC 共有[r1]
- **与 OPC 的关系**：作者描述其「**closely related to OPCs**」[r1]，即 Pre-OPC→OPC 是同一谱系的连续状态，而非两条平行类型
- **上游**：位于 [[glioblast]] 之下；与 [[radial_glia_neurogenic]] 的区别在于神经发生程序（`Neurog2/Dlx2`）已关闭[r1]
- **区域身份事件**：OPC/少突谱系在 committed 后**丢失区域身份**（神经发生期 radial glia 则保留区域簇）；但 TF 区域分类器仍能回收低水平 region-defining 基因 → 区域身份为**衰减而非抹除**[r1]（详见 [[glioblast_radial_glia_transition_program]]）
- **星形胶质分支**：端脑偏向 glioblast 支持 astrocyte 谱系，~E15 首次出现 `Gfap+ Agt+ Aqp4+` 星形胶质[r1]

## Distinguishing

- **vs [[glioblast]]**：Pre-OPC 以 **Notch 配体三连（`Dll1/Dll3/Dll4`）+ `Crlf1`** 为判别增量；glioblast 是更上游、`Tnc+` 主导的胶质已定前体，不含该配体/Crlf1 组合[r1]。
- **vs [[opc_oligodendrocyte_precursor]]**：Pre-OPC 与 OPC 关系最近（作者明述「closely related」），但 Pre-OPC 携带 `Dll1/Dll3/Dll4`+`Crlf1` 组合，为**已承诺前后的最早态**；OPC 为后续 committed 态[r1]。
- **vs [[radial_glia_neurogenic]]**：radial glia 为 `Neurog2+ Dlx2+`、保留区域簇、富集 ~89% 细胞周期基因；Pre-OPC 关闭 `Neurog2`、区域身份衰减[r1]。
- **vs [[astrocyte]]**：Pre-OPC 为 `Olig1/Olig2` 高 + `Egfr` + `Crlf1`，`Gfap/Agt` 不构成其门控[r1]。

## Annotation Pitfalls

- **`Olig2` 高 ≠ OPC**：`hi:Olig2` 必须在 `Dll1/3/4` + `Crlf1` + `Egfr` 的组合语境下才读作 Pre-OPC；否则极易与 glioblast 或已 committed OPC 混淆[r1]。
- **`Dll1/3/4` 是状态信号，不是簇后缀**：Notch 配体的高表达反映**信号时相**而非独立亚型；不可据此再建平行 `cell_type` 页[r1]。
- **`Crlf1` 不是 Schwann 特异**：`Crlf1` 亦见于外周未成熟非髓鞘 Schwann 细胞（[[schwann_crlf1_immature_nonmyelinating]]），单凭 `Crlf1+` 不可判为 Pre-OPC；须联合 `Olig1/Olig2` + 胚胎脑来源语境[r1]。
- **「区域身份丢失」不等于无区域信息**：分类器仍可回收低水平信号；不要把「衰减」写成「抹除」[r1]。
- **粒度**：本页为 `cell_state`（同一谱系上的过渡态），不是独立 `cell_type`；`cl_id` 借 `CL:0002086` 仅作本体层级锚定。
- **自动注释下限**：原图谱注释为 Cytograph trinarization 规则驱动（每簇 2–3 marker 的 +/-），无亚聚类；Pre-OPC 这一状态的时间窗口（E12–E13）来自作者陈述，不是逐细胞拟时序推断[r1]。

## References

- [r1] La Manno, G., Siletti, K., Furlan, A., Gyllborg, D., Vinsland, E., Mossi Albiach, A., ... & Linnarsson, S. (2021). Molecular architecture of the developing mouse brain. Nature, 596(7870), 92-96. 10.1038/s41586-021-03775-x | year: 2021 | if: 50.5 | weight: 48

## Notes

- 主图谱页：[[mouse_embryonic_brain_development_lamanno2021]]；谱系上游：[[glioblast]]。
- **`parent` 说明**：挂在 [[glioblast]] 之下（`cell_state` 继承 `cell_type`），不表示二者分子等价。
- 待补：Pre-OPC 到 OPC 的定量轨迹（当前图谱以 RNN geodesic 树做 pseudolineage，未逐层解析 Pre-OPC 的位置）；`Crlf1` 蛋白层面验证。