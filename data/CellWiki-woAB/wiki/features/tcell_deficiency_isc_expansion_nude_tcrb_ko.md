---
id: tcell_deficiency_isc_expansion_nude_tcrb_ko
type: feature
feature_kind: program
title: T-Cell Deficiency Expands the Lgr5+ ISC Pool (B6 nude / TCRβ-KO)
aliases: [T-cell deficiency ISC expansion, nude ISC expansion, TCRb-KO ISC expansion, lymphocyte-deficiency stem expansion]
modalities: [rna, spatial]
key_cells: [intestinal_stem_cell_lgr5, isc_mhcii_neg_quiescent_isc1, transit_amplifying_cell, intestinal_goblet_cell, intestinal_enteroendocrine_cell, intestinal_enterocyte]
---

# T-Cell Deficiency Expands the Lgr5+ ISC Pool

> 两种 T 细胞缺陷模型**一致**给出 ISC 池扩张：**B6 nude（athymic）ISC 组分 +52.5%**（n=2，2,967 IECs）与 **TCRβ-KO ISC 池 +35.0%**（n=2，9,488 IEC profiles）；ISC marker 在差异基因中**过度代表（56/1,804 上调基因）**。即**稳态下 T 细胞对 ISC 是净负向约束**[r1]。

## Composition / Mapping

- **B6 nude**：ISC 组分 **+52.5%**；**↑TA**；**↑enteroendocrine**；**↓enterocyte progenitor**[r1]
- **TCRβ-KO**：ISC 池 **+35.0%**；**↓enterocyte progenitor**；**↑goblet**；**↑`Lgr5` mRNA 原位**[r1]
- **基因集富集**：TCRβ-KO 的 1,804 个上调基因中 **56 个为 ISC marker**（过度代表）[r1]
- **共同点**：两模型均**↓enterocyte progenitor**，且 ISC 比例↑ —— 表型定位在「**干性保留 / 分化出口变窄**」而非整体增殖爆发[r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA`，`EPCAM+` sorted IECs)**：ISC/TA/谱系比例与差异表达（2,967 与 9,488 个 IEC profiles）[r1]
- **Spatial (`RNA in situ`)**：TCRβ-KO 中 `Lgr5` mRNA 信号 ↑（与 scRNA 的 ISC 池扩张一致）[r1]
- **遗传对照轴**：与 [[treg_il10_isc_selfrenewal_feedback_axis]]（Treg/IL-10 维持 ISC）方向相反——但 T 细胞**总体**缺失 = 净扩张[r1]
- **扰动对照**：`Foxp3-DTR`（仅去 Treg）→ ISC **↓**（[[foxp3_dtr_treg_depletion_aberrant_iec_differentiation]]）—— 说明扩张不是「T 细胞越少越好」的单调关系[r1]

## Specificity & Pitfalls

- **动物数极小**：两模型均 **n=2**（2,967 / 9,488 profiles）——**cell 数不小但生物学重复只有 2**，比例差（+52.5% / +35.0%）只能作方向性证据[r1]。
- **nude 是「T 细胞缺」但不是「仅 T 细胞缺」**：athymic 小鼠伴多种免疫缺陷（NK/DC/菌群改变），不能用它单独把表型归因于 T 细胞[r1]。
- **TCRβ-KO 保留 γδ T 与 ILC**：[r1] 的场景下「无 αβ T 细胞」不等于「无 ILC」，而 ILC 正是 tuft–IL-2/IL-13 环路的成员；因此机制归属需保留余地[r1]。
- **模型间谱系差异不一致**：nude ↑enteroendocrine，TCRβ-KO ↑goblet —— 不可把两者混为同一表型；共同项只有「↑ISC、↓enterocyte progenitor」[r1]。
- **稳态 vs 感染**：本页是**稳态**观察；感染语境（[[salmonella_hpolygyrus_isc_state_shift]]）方向不同，不可互推[r1]。
- **不能推断「T 细胞抑制 ISC 自我更新」的分子机制**：本页无配体–受体或体外实验，只有遗传缺失表型[r1]。

## References

- [r1] Biton, M., Haber, A. L., Rogel, N., Burgin, G., Beyaz, S., Schnell, A., Ashenberg, O., Su, C.-W., Smillie, C., Shekhar, K., Chen, Z., Wu, C., Ordovas-Montanes, J., Alvarez, D., Herbst, R. H., Graham, D. B., Yu, M., Regev, A., & Xavier, R. J. (2018). T helper cell cytokines modulate intestinal stem cell renewal and differentiation. Cell, 175(5), 1307-1320.e22. 10.1016/j.cell.2018.10.008 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **系统语境**：[[biton2018_th_cytokine_isc_organoid_coculture]]（遗传扰动臂：MHCIIΔgut / MHCIIΔISC / Foxp3-DTR / B6 nude / TCRβ-KO）。
- **对 MBD 读数的意义**：T 细胞缺失会**抬升 ISC 比例**，故在对比疾病组与对照组时，**T 细胞浸润度本身**是 ISC 比例的混杂因素[r1]。
- **与 MHCII 消融的对照**：MHCIIΔgut **+17.6%** ISC 比例（[[mhcii_gut_ablation_isc_expansion_model]]）< T 细胞缺陷的 +52.5% / +35.0%，即「无 MHCII」只是「无 T 细胞」表型的一部分[r1]。