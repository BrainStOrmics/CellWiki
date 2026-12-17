---
id: gbm_cycling_state_heterogeneity
type: feature
feature_kind: program
title: GBM Cycling-Cell Variation Across States (3–51% cycling per tumor; enriched in NPC-like and OPC-like esp. pediatric; also AC-like and MES-like)
aliases: [GBM cycling fraction, GBM proliferation across states, cycling-cell heterogeneity GBM]
modalities: [rna]
key_cells: [gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, gbm_malignant_ac_like_state, gbm_malignant_mes_like_state]
---

# GBM Cycling-Cell Variation Across States

> GBM 恶性细胞的**增殖比例在肿瘤间从 3% 到 51% 大幅波动**；cycling 细胞在 **NPC-like 与 OPC-like 中富集**（儿童尤甚），但**在 AC-like 与 MES-like 中同样存在**。与 **IDH-mutant / H3K27M 胶质瘤**（cycling 细胞主要局限于祖细胞样状态）不同，**成人 GBM 的增殖不被限制在祖细胞样状态**。

## Composition / Mapping

- **肿瘤间变异幅度**：每例肿瘤的 cycling 细胞占恶性细胞 **3%–51%**[r1]。
- **状态间富集**：cycling 在 **[[gbm_malignant_npc_like_state]]** 与 **[[gbm_malignant_opc_like_state]]** 中比例更高；**儿科肿瘤中这一偏向更明显**[r1]。
- **非祖细胞样状态同样增殖**：**[[gbm_malignant_ac_like_state]]** 与 **[[gbm_malignant_mes_like_state]]** 中均含增殖亚群 → 四态皆可进入细胞周期[r1]。
- **与 IDH-mutant / H3K27M 的对比**：后者 cycling 主要局限于 progenitor-like 状态；**成人 GBM 不呈现这一限制**[r1]。
- **重要前置清洗**：原始基因签名中 **44% 为 cell-cycle-only**，在建立状态 meta-module 时被剔除；否则增殖轴会混入状态打分（见 [[gbm_four_state_meta_module_repertoire]]）[r1]。

## Cross-modal Behavior

- **SMART-seq2（全长，~5,730 基因/细胞）**：cycling 判定基于细胞周期基因集的富集；全长数据对低比例 cycling 群体更敏感[r1]。
- **Droplet scRNA-seq（9 样本 / 16,201 细胞）**：状态结构可复现；**cycling 比例的绝对值在低深度平台会偏低**（周期相关转录本稀疏）→ 跨平台比较须先校正[r1]。
- **RNA-ISH**：用于确认状态原位混杂；cycling 的定量未在 ISH 层展开[r1]。
- **混合态/中间态**：hybrid 与 intermediate 细胞**保留增殖潜能**（见 [[gbm_state_hybrid_cells]]）→ cycling 不能限定在「四态纯细胞」中统计[r1]。

## Specificity & Pitfalls

- **不许用「增殖」反推状态**：cycling 在四态均可出现 → `MKI67+`/细胞周期打分高**不能**作为 NPC/OPC 的身份判据（44% cell-cycle-only 签名正是此陷阱的来源）[r1]。
- **3%–51% 的跨肿瘤变异不得跨平台比较**：不同深度/不同解离方式对 cycling 比例影响显著；引用该范围时须注明平台与体系[r1]。
- **pediatric 偏向 ≠ 儿童专属**：NPC/OPC 富集在儿科更突出，但成人 GBM 同样存在该状态轴的增殖偏好[r1]。
- **cycling 不是独立状态**：增殖为状态之上的**循环变量**，不得建 `cell_identity`；见 [[gbm_four_state_meta_module_repertoire]] 对 cell-cycle 清洗的说明[r1]。
- **不要把 GBM 的增殖模式外推到低级别胶质瘤**：本页的「非局限于祖细胞样状态」是 GBM 特异性对照结果，IDH-mutant/H3K27M 有相反模式[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- 该页服务于注释陷阱：四态注释完成后，**须将细胞周期分数作为独立协变量**报出，而不是让其污染状态判定。
- 与 [[gbm_cell_state_plasticity_not_genetically_determined]] 相容：cycling 比例高不代表克隆优势——状态与克隆解耦。
- 证据总体与采样设计见 [[neftel2019_glioblastoma_cellular_states_scrna]]。