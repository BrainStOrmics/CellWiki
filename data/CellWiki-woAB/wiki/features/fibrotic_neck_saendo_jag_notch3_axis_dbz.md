---
id: fibrotic_neck_saendo_jag_notch3_axis_dbz
type: feature
feature_kind: spatial_niche
title: SAEndo → SAMes JAG1/JAG2/DLL4 → NOTCH3 Axis (DBZ- and NOTCH3-knockdown-Sensitive)
aliases: [JAG1-NOTCH3 scar axis, SAEndo-to-SAMes Notch axis, Notch3 fibrotic niche signalling, DBZ-sensitive Notch axis]
modalities: [rna, spatial]
key_cells: [saendo1_profibrogenic_plvap_vwa1_scar, saendo2_immunomodulatory_ackr1_scar, sames_scar_associated_mesenchymal_pdgfra]
---

# SAEndo → SAMes JAG1/JAG2/DLL4 → NOTCH3 Axis (DBZ- and NOTCH3-knockdown-Sensitive)

> 纤维化生态位内的**内皮→间充质**通路：肝硬化内皮的 [[saendo1_profibrogenic_plvap_vwa1_scar]] / [[saendo2_immunomodulatory_ackr1_scar]] 提供非经典 Notch 配体 `JAG1`/`JAG2`/`DLL4`，作用于 PDGFRα⁺ [[sames_scar_associated_mesenchymal_pdgfra]] 上的 `NOTCH3`；该轴被泛 Notch 抑制剂 **DBZ（dibenzazepine）** 与 **HSC 内 `NOTCH3` 敲低**双向验证[r1]。

## Composition / Mapping

- **配体来源 = 硬化肝内皮**：CellPhoneDB 在纤维化生态位内把 `JAG1`、`JAG2`、`DLL4` 的供给指向 SAEndo；更直接地，**原代硬化肝内皮细胞 `JAG1` 表达升高**（↑JAG1）[r1]。`JAG1` 本身即被作者列入内皮簇的判别基因集合（与 `CD34`, `CLEC4M`, `PLVAP`, `VWA1`, `ACKR1` 并列）[r1]。
- **受体靶细胞 = SAMes**：`NOTCH3` 在 PDGFRα⁺ 瘢痕相关间充质细胞上表达，且 **NOTCH3 信号定位于纤维化生态位内**（原位定位）[r1]。
- **配体–受体对**（纤维化生态位 CellPhoneDB）[r1]：

| 配体（SAEndo） | 受体（SAMes） | 验证方式 |
|---|---|---|
| **`JAG1`** | `NOTCH3` | 计算推断 + 硬化 EC 原代细胞 ↑JAG1 + 共培养/抑制实验[r1] |
| `JAG2` | `NOTCH3` | 计算推断[r1] |
| `DLL4` | `NOTCH3` | 计算推断[r1] |

- **功能验证链**（三层，由粗到细）[r1]：
  1. **共培养**：硬化肝内皮 + 原代 HSC 共培养 → **纤维状胶原表达 ↑**。
  2. **药理学阻断**：上述共培养的胶原升高被 Notch 抑制剂 **DBZ** 抑制。
  3. **遗传学敲低**：HSC 内 **`NOTCH3` 敲低** 直接降低纤维状胶原。
- **与 SAEndo 亚型的分工**：`JAG1` 是原文用于拆分内皮亚群的判别基因之一；两型 SAEndo 共享 `CD34`+`PLVAP`，以 `VWA1`（SAEndo(1)，促纤维化 metagene，含 `PDGFD`/`PDGFB`/`LOX`/`LOXL2`）与 `ACKR1`（SAEndo(2)，免疫调节 metagene）区分[r1]。Notch 配体的供给**以「硬化 EC」整体陈述为据**，原文未逐亚型定量 `JAG1` 在 SAEndo(1) vs SAEndo(2) 的分配。

## Cross-modal Behavior

- **RNA（`10x 3' scRNA`，受体侧）**：`NOTCH3` 在 SAMes 簇水平可回收；Notch 通路基因整体表达偏低，**单细胞阴性不构成排除依据**[r1]。
- **RNA（`10x 3' scRNA`，配体侧）**：`JAG1`/`JAG2`/`DLL4` 在内皮簇内的差异表达 + CellPhoneDB 共表达统计；推断只在 SAEndo 与 SAMes **同时共处于瘢痕区**时成立[r1]。
- **Spatial（smFISH + 多重 IF）**：NOTCH3 的**原位信号定位于纤维化生态位**，为配体–受体推断提供空间锚定；该生态位由 [[fibrotic_niche_three_cell_scar_core]] 的三元核心定义[r1]。
- **Protein / 功能层（ex vivo）**：硬化 EC × 原代 HSC 共培养 + DBZ / `NOTCH3` siRNA 的纤维状胶原读出（见上），是本文三条生态位轴中**唯一同时具备药理学与遗传学双向验证**的一条[r1]。
- **跨物种**：小鼠 CCl4 纤维化臂未对该轴单独做阻断实验；跨物种守恒性证据来自 MP 区室的 CCA（见 [[sc_aggregation_cross_species_human_mouse_liver]]），**不覆盖内皮–间充质 Notch 轴**[r1]。

## Specificity & Pitfalls

- **DBZ 不是 NOTCH3 特异抑制剂**：**DBZ（dibenzazepine）** 是泛 γ-secretase / 泛 Notch 抑制剂，S1/S2 位点切割阻断对所有 Notch 旁系同源物生效；因此「DBZ 抑制」只能说明「该共培养胶原升高依赖 γ-secretase 依赖的 Notch 信号」，**不能**单独归因为 NOTCH3。NOTCH3 的因果性由 `NOTCH3` 敲低那一层单独承担[r1]。写作/引用时必须保留这两层的区分。
- **受体侧与配体侧不可对调**：本轴方向为 **EC（配体）→ 间充质（受体）**；把 `JAG1` 写在 SAMes 或把 `NOTCH3` 写在 SAEndo 均与原文相反[r1]。
- **`JAG1` ≠ 经典 `DLL4` 血管生成轴**：`DLL4→NOTCH1` 是经典尖端细胞血管生成轴，与本处的 `JAG1/JAG2/DLL4→NOTCH3`（间充质靶）在**受体与靶细胞**上均不同；不得沿用 `DLL4-NOTCH1` 的机制叙述[r1]。
- **`NOTCH3` 不是 SAMes 的定义 marker**：SAMes 的定义门控是 `PDGFRA` + 高纤维状胶原（`COL1A1`/`COL1A2`/`COL3A1`）；`NOTCH3` 是**通路受体**，其表达强度不足以替代簇身份判据[r1]。
- **不得跨疾病移植证据等级**：本轴的共培养/抑制/敲低全部在**人类肝硬化**样本体系内完成；NAFLD/NASH 臂仅有全肝芯片去卷积（SAMΦ 丰度随 NAS/纤维化评分升高），**不含本轴的任何 NASH 功能数据**[r1]。
- **共培养的细胞身份**：功能实验使用的是**原代人类 HSC**（非已分化的 SAMes 系），因此「SAEndo → SAMes」这一标签是**生态位层面的定位陈述**，实验层面实为「EC → HSC 活化」；不得表述为「EC 对 SAMes 的直接证明」[r1]。

## References

- [r1] Ramachandran, P., Dobie, R., Wilson-Kanamori, J. R., Dora, E. F., Henderson, B. E. P., Luu, N. T., Portman, J. R., Matchett, K. P., Brice, M., Marwick, J. A., Taylor, R. S., Efremova, M., Vento-Tormo, R., Carragher, N. O., Kendall, T. J., Fallowfield, J. A., Harrison, E. M., Mole, D. J., Wigmore, S. J., Newsome, P. N., Weston, C. J., Iredale, J. P., Tacke, F., Pollard, J. W., Ponting, C. P., Marioni, J. C., Teichmann, S. A., & Henderson, N. C. (2019). Resolving the fibrotic niche of human liver cirrhosis at single-cell level. Nature, 575(7783), 512-518. | year: 2019 | if: 50.5 | weight: 47

## Notes

- **可药靶候选（原文列出的三条之一）**：**`NOTCH`**；本文把 `TNFRSF12A`、`PDGFRA`、`NOTCH` 并列为生态位内可干预靶点[r1]。巨噬细胞→间充质两支见 [[fibrotic_neck_tnfsf12_pdgfb_samphi_to_sames_axis]]。
- **上下游**：上游内皮状态见 [[saendo1_profibrogenic_plvap_vwa1_scar]]（`VWA1` + `PDGFD`/`PDGFB`/`LOX`/`LOXL2`）与 [[saendo2_immunomodulatory_ackr1_scar]]（`ACKR1`，白细胞跨内皮迁移）。
- **生态位 / 上下文**：[[fibrotic_niche_three_cell_scar_core]]、[[human_cirrhotic_liver_cd45_npc_ramachandran2019]]。
- **同一研究的检测工具**：[[smfish]]（RNAscope smFISH）、[[scrna_10x_3p_liver_cd45_sort_ramachandran2019]]。
- **冲突状态**：本批为单篇文献入库，与既有页面无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。