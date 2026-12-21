---
id: striatal_spn_dspn
type: cell_identity
granularity: cell_type
title: Direct-Pathway Striatal Projection Neuron (dSPN; cluster 10, n=30,835; Drd1+, 68 DEGs vs iSPN)
aliases: [dSPN, direct pathway SPN, dMSN, D1-MSN, Drd1+ SPN, striatal cluster 10, SPN-dSPN, striatonigral neuron]
cl_id: CL:0000751
parent: neuron
confused_with: [striatal_spn_ispn, striatal_eccentric_span_espn, neuroblast_postnatal]
core_signature:
  rna:
    pos: [Drd1, Ppp1r1b, Tac1, Tshz1, Necab1]
    neg: [Adora2a, Penk, Drd2]
---

# Direct-Pathway Striatal Projection Neuron (dSPN; cluster 10, n=30,835; Drd1+, 68 DEGs vs iSPN)

> 纹状体投射神经元的**直接通路**一半：`Drd1+ Ppp1r1b+ (DARPP-32)`，Saunders 2018 纹状体 **cluster 10（n = 30,835）**[r1]。与间接通路 [[striatal_spn_ispn]] 之间的分离轴仅由 **68 个 DEG** 承载——这一数量在随后出现的 [[striatal_eccentric_span_espn]]（110 DEGs）衬托下，反而显出经典 dSPN/iSPN 二分并非纹状体最大的转录差异轴[r1]。Patch 区室占各类 SPN 约 **10%**，以 pan-patch 的 `Tac1`, `Pdyn`, `Tshz1` 与 **dSPN-patch 专属 `Necab1`** 标记[r1]。

## Contexts

### Mus musculus · Brain (normal, adult P60–70, Striatum)
- **RNA** (`Drop-seq`, 9-region atlas, 690,207 cells): +Drd1[r1], +Ppp1r1b[r1], +Tac1[r1], +Tshz1[r1], +Necab1[r1], -Adora2a[r1], -Penk[r1]
- **簇身份**: 纹状体 **cluster 10**，n = **30,835**；与 cluster 11（[[striatal_spn_ispn]]）构成经典 dSPN/iSPN 对照[r1]
- **对照轴（dSPN vs iSPN）**: 仅 **68 个 DEG**；`Drd1`（dSPN 侧）↔ `Adora2a`（iSPN 侧）为代表性判别基因[r1]
- **Patch 区室**: patch 约占各 SPN 亚型的 **10%**；pan-patch 标志 `+Tac1`, `+Pdyn`, `+Tshz1`；**dSPN-patch 专属 `+Necab1`**[r1]（iSPN-patch 则以 `Asic4` 标记，见 [[striatal_spn_ispn]]）
- **第三轴对照**: cluster 13（[[striatal_eccentric_span_espn]]）共表达 `Ppp1r1b + Adora2a + Drd1`，与 dSPN+iSPN 相距 **110 DEG**——比本页与 iSPN 的 68 DEG 更远；因此本页的判别力不能外推为「纹状体只有两型」[r1]
- **群体比例语境**: dSPN 细胞数多于 iSPN（30,835 vs 25,305），二者共同构成 `Ppp1r1b+` 投射神经元主体；eSPN 仅约 **4.5%**[r1]
- **注记（见页面 Notes）**: 单模态 `Drop-seq`，转录本层面；无蛋白/电生理验证[r1]

## Distinguishing

- **vs [[striatal_spn_ispn]]**: 本页 `+Drd1`、`-Adora2a`、`-Penk`；iSPN 为 `+Adora2a`（`Drd2` 侧）标志，`-Drd1`-low。二者为**同层级的经典二分**，判别基因集仅 68 DEG[r1]。
- **vs [[striatal_eccentric_span_espn]]**: eSPN **同时** `+Ppp1r1b/+Adora2a/+Drd1`，`-Arch`（即 `<Ppp1r1b <Adora2a <Drd1`），并以富含 `Drd1` 的 **13–5 亚型（`Adora2a` 弱、`Npffr1+`）** 与 dSPN 部分重叠。**关键**：不可因 `Drd1+` 就把 cluster 13 细胞并入 dSPN——判别须结合 `Adora2a` 共阳与 110-DEG 距离[r1]。
- **vs striatal interneurons（`Pvalb+`/`Sst+`/`Vip+`）**: 本页为 **principal neuron**（`Ppp1r1b+` 投射神经元），`-Gad2`-high 之外仍属 GABA 能但**非中间神经元**；eSPN 亦被作者明确判为 principal 而非 interneuronal[r1]。
- **vs 纹状体之外的 GABA 能投射神经元（GPe `Penk/Foxp2+` arkypallidal）**: 苍白球 arkypallidal 神经元同为 `Penk+`，但解剖位置不同、且不属 SPN 谱系；`Penk` 不可用作区域无关的 dSPN 阴性门控[r1]。

## Annotation Pitfalls

- **dSPN/iSPN 只差 68 个 DEG，判别窗口很窄**: 在 Drop-seq 稀疏数据下，单基因门控（`Drd1` 或 `Adora2a` 单独）易被 dropout 打翻；实践中须用 `Drd1`+`Ppp1r1b`+`Tac1` 正向组合与 `-Adora2a` 联合判定，并核对 patch 标志（`Necab1`/`Asic4`）[r1]。
- **`Tac1`/`Pdyn`/`Tshz1` 是 pan-patch，不是 dSPN 专属**: 三者在 dSPN 与 iSPN 的 patch 亚群**都**阳性——把 `Tac1+` 读作 dSPN 身份是典型误判；只有 `Necab1` 才是 dSPN-patch 的判别项[r1]。
- **`Drd1` 在 eSPN 中同样阳性**: cluster 13 的 `Drd1` 阳性（含 13–5 亚型的高 `Drd1` 梯度）使 `Drd1` 丧失 dSPN 排他性，须以 `Adora2a` 是否存在做反向排除[r1]。
- **`Ppp1r1b`(DARPP-32) 是泛 SPN 门控**: 它在 dSPN、iSPN、eSPN 三型中均表达，只能作「SPN 归属」门控，不能分型[r1]。
- **patch/matrix 比例是群体估计**: 「patch ≈ 10%」来自表达标志的推断而非解剖学 patch 分割；matrix 侧未被该比例约束[r1]。
- **神经元被过度代表 + GABA:Glu 偏斜**: 全图谱神经元占比 0.76（组织学 0.51），GABA:Glu 比 11:1（原位杂交 5.1:1），`Vip+` 过采样、`Pvalb+`/`Sst+` 欠采样——纹状体神经元亚型比例须加此偏置限定[r1]。
- **无蛋白/电生理验证**: 未做全细胞记录或逆行追踪；dSPN 的「直接通路」标签沿用解剖学既有定义，本文未提供通路连接证据[r1]。

## References

- [r1] Saunders, A., Macosko, E. Z., Wysoker, A., Goldman, M., Krienen, F. M., de Rivera, H., ... & McCarroll, S. A. (2018). Molecular diversity and specializations among the cells of the adult mouse brain. Cell, 174(4), 1015-1030.e16. 10.1016/j.cell.2018.07.028 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- Canonical Cell Ontology anchor: `CL:0000751`（striatal projection neuron / medium spiny neuron）；经 `parent: neuron` 挂接。
- **同组页面**: [[striatal_spn_ispn]]（间接通路，cluster 11, n = 25,305）与 [[striatal_eccentric_span_espn]]（eSPN，cluster 13, n = 2,744，约 4.5%）。
- 数据来源与图谱架构见 [[mouse_brain_dropseq_atlas_saunders2018]]；平台偏置见 [[drop_seq_mouse_brain_saunders2018]]。
- **开放问题**: dSPN 与 iSPN 仅 68 DEG 的窄判别轴是否源于 Drop-seq 低深度（10x 深度下 DEG 数可能上浮）；patch 亚群（`Necab1+`）在蛋白层的可分辨性未知；三层结构（dSPN / iSPN / eSPN）是否对应发育上先后产生的纹状体神经元亚谱系，本文无谱系追踪证据。