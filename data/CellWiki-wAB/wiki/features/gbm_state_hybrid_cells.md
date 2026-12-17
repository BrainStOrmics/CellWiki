---
id: gbm_state_hybrid_cells
type: feature
feature_kind: program
title: GBM Hybrid Malignant Cells (~15% of malignant cells co-expressing two distinct meta-modules; AC/MES, NPC/OPC, AC/OPC at independence rates)
aliases: [GBM hybrid cells, GBM intermediate states, bi-modular malignant cells, hybrid malignant state]
modalities: [rna, spatial]
key_cells: [gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, gbm_malignant_ac_like_state, gbm_malignant_mes_like_state]
---

# GBM Hybrid Malignant Cells

> **~15% 的恶性细胞同时共表达两个不同的 meta-module**。Hybrid 的**组合频率符合独立（independence）预期**，且保留增殖潜能 —— 直接支持 GBM 状态空间是**连续的、非离散的**，四个状态是其中**相互相邻的占据区域**而非四个终末身份。

## Composition / Mapping

**检出与判定**[r1]

- 以单细胞层面的 meta-module 打分（见 [[gbm_four_state_meta_module_repertoire]]）：若某细胞在**两个不同 meta-module** 上同时显著富集，则判为 hybrid（原文报告 **~15% 恶性细胞**）[r1]。
- 判「符合独立预期」的方式：比较**观测组合频率**与**按各态边际频率乘积的期望**；主导组合——**AC-like/MES-like**、**NPC-like/OPC-like**、**AC-like/OPC-like**——落在独立预期附近，少数组合**稀有**（即非所有配对都等概率出现）[r1]。
- **hybrid 保留增殖潜能**：hybrid 与中间态中仍可见 cycling 细胞 → 它们不是「耗竭终末」状态（对照 [[gbm_cycling_state_heterogeneity]]）[r1]。

**可组合的配对（原文列出）**[r1]

- 高频率：AC-like / MES-like、NPC-like / OPC-like、AC-like / OPC-like
- 稀有：其余组合（原文未给出完整频率矩阵）

## Cross-modal Behavior

- **SMART-seq2（全长）**：hybrid 检出**能力更强** —— 全长、高基因深度（~5,730 基因/细胞）才能可靠识别「双程序同时激活」[r1]。
- **Droplet scRNA-seq（10x）**：状态结构可复现（见 [[neftel2019_glioblastoma_cellular_states_scrna]]），但**对低纯度 hybrid 的判别力弱于全长数据**；在低深度数据上「hybrid 减少」不应直接解读为生物学差异[r1]。
- **RNA-ISH（10 例）**：原位验证 meta-module 的共现/互斥模式，与单细胞 hybrid 读数一致；且**未观察到状态/杂交流式的空间分区**[r1]。

## Specificity & Pitfalls

- **不是双细胞（doublet）**：以独立组合频率 + 可重复的组合结构 + 保留增殖潜能三项证据与 doublet 伪影区分；但**低深度 droplet 数据中 doublet 率会抬高表观 hybrid 率**，须专门做 doublet 过滤后方可比较[r1]。
- **不是「第五种状态」**：hybrid 是四态坐标系中的**中间位置**，不得另建独立 `cell_identity`；任何「混合型」命名都应写为组合式（如 `AC-like/MES-like`）[r1]。
- **不是遗传混合**：hybrid 与 CNA 亚克隆无关 —— **每一个亚克隆内都同时含有四态与中间态细胞**（见 [[gbm_cell_state_plasticity_not_genetically_determined]]），故不可把 hybrid 读作「两个克隆的融合」[r1]。
- **不把 meta-module 双阳性读成「谱系双潜能」**：状态是程序量，不是分化潜能层级；把 hybrid 读成「干细胞」无证据支撑[r1]。
- **打分阈值敏感**：hybrid 比例（~15%）依赖于富集判定的阈值与所用基因集；跨数据集比较时须先对齐打分与阈值[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- **hybrid 的存在是「连续状态空间」而非「四类离散身份」的核心证据**，并与 plasticity 证据（分选单态后复原全集，见 [[gbm_cell_state_plasticity_not_genetically_determined]]）互为支撑。
- 状态与环境的耦合（MES2 低氧程序）提示「中间态」的定位可随微环境轴移动；把 hybrid 当固定身份会在环境变化时失效。
- 证据总体与采样设计见 [[neftel2019_glioblastoma_cellular_states_scrna]]。