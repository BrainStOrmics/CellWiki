---
id: gbm_cell_state_plasticity_not_genetically_determined
type: feature
feature_kind: program
title: GBM Cellular-State Plasticity — Every CNA Subclone Spans Multiple States (37 subclones/12 tumors; 51% vs 46% same-state pairs; median 20 DE genes per subclone)
aliases: [GBM state plasticity, non-genetic state diversity, GBM state plasticity model, subclone-state decoupling]
modalities: [rna, spatial]
key_cells: [gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, gbm_malignant_ac_like_state, gbm_malignant_mes_like_state]
---

# GBM Cellular-State Plasticity — State Diversity Is Largely Not Genetically Determined

> **核心结论**：GBM 的瘤内状态多样性**主要由非遗传机制维持**。CNA 定义的**每一个亚克隆内部都同时含有多个（甚至全部）状态的细胞**；遗传改变（`CDK4`/`PDGFRA`/`EGFR`/`NF1`）**偏向状态分布的平衡点**，而不是把细胞锁定在某一态（→ [[gbm_genetic_driver_to_cellular_state_axis]]）。

## Composition / Mapping

**证据 A — 亚克隆与状态解耦（37 subclones / 12 tumors）**[r1]

- 以 CNA（每染色体臂 ~100 基因窗口）推断亚克隆：**12 例肿瘤中 37 个 CNA 亚克隆**（2–5 个/肿瘤；见 [[smartseq2_gbm_malignant_state_profiling_neftel2019]]）[r1]。
- **每一个亚克隆都含有处于多个（多种）状态的细胞** → 「一个状态 = 一个克隆」不成立[r1]。
- 定量：**同状态细胞对**在**同一亚克隆内**出现的频率 **51%**，与**跨亚克隆**的 **46%** 接近**基线**；仅 **8/37** 亚克隆显示状态偏向（同态率 ~63%）[r1]。
- 亚克隆间差异表达极小：**中位仅 20 个 DE 基因**，且这些基因**主要位于该亚克隆自身的 CNA 区段**，与 meta-module **无关**[r1]。

**证据 B — PDX 分选后状态收敛**[r1]

- 自 MGH143（EGFRvIII）分选 **CD24-hi（NPC-like）**、**CD44-hi（MES-like）**、**CD45-neg（多为 AC-like）** 三类群体，**各自单独**原位移植；所得肿瘤**仍复现原患者的状态分布** → 单态群体能向其余状态迁移[r1]。

**证据 C — 条形码直接追踪体内状态转换**[r1]

- **小鼠模型（GFAP-cre + H-Ras/shP53 海马慢病毒）**：肿瘤呈现人四态中的 3 态；**39% 的共享 heritable barcode** 出现在**不同状态**的细胞中 → 直接证明体内状态转换[r1]。
- **人原代培养 + 条形码（MGH143、MGG23 原位异种移植）**：跨状态共享 barcode；并观察到**单一 barcode 出现在全部四个状态** → 单个细胞可产生完整状态谱系[r1]。

**机制框架（steady-state model）**[r1]

- 用**基因型依赖的状态间转换速率**解释平衡分布：各状态之间的 transition rate 由 `CDK4`/`PDGFRA`/`EGFR`/`NF1` 等改变调制 → 决定肿瘤在 bulk 层的 TCGA 亚型归属（见 [[gbm_tcga_bulk_subtype_state_mapping]]）。

## Cross-modal Behavior

- **SMART-seq2**：亚克隆–状态解耦的定量（51% vs 46%、中位 20 DE 基因）来自全长数据；CNA 推断本身受限（点突变不可测，见 [[gbm_cna_subclone_inference_limitation]]）[r1]。
- **Droplet scRNA-seq（9 样本 / 16,201 细胞）**：四态结构复现；但**亚克隆级别的 CNA 推断在低深度 droplet 上更难** → 解耦证据主要建立在 SMART-seq2 之上[r1]。
- **RNA-ISH（10 例）**：状态混杂分布于肿瘤内（无状态分区），与「同一克隆内多态」的读法一致[r1]。
- **人×鼠异种移植 / 小鼠模型**：plasticity 的正向证据；但须记住**小鼠脑微环境可能部分贡献**所观察状态（见 [[gbm_cna_subclone_inference_limitation]]）[r1]。

## Specificity & Pitfalls

- **「51% vs 46%」是频率对比，不是等效性检验**：原文以近似基线陈述支持「无亚克隆特异的状态偏向」，**不是**统计等价性检验；**8/37 亚克隆确有状态偏向**（同态 63%）——因此结论应写作「**大体上**非遗传决定」，而非「完全与遗传无关」[r1]。
- **状态 ≠ 克隆命名**：禁止用 meta-module 给亚克隆命名，也禁止以 CNA 给状态命名（→ [[gbm_four_state_meta_module_repertoire]]）[r1]。
- **遗传学仍然重要**：`CDK4`/`PDGFRA`/`EGFR` 扩增与 `NF1` 改变**确实**塑造状态分布（[[gbm_genetic_driver_to_cellular_state_axis]]）——「非遗传决定」只指**瘤内多样性的维持**，不是指基因型无用[r1]。
- **PDX/培养体系里的转换率可能被高估**：体外/异种环境能增大可塑性；小鼠模型与培养体系下的状态转换速率**不能直接外推**为人类原发肿瘤的转换率[r1]。
- **barcode 共享率 ≠ 转换率**：39% 共享 barcode 是「跨态共现」的积分量，无法给出转换方向或速率；不可用它反推转换速率数值[r1]。
- **CNA 亚克隆分辨力限制**：亚克隆边界由臂级 CNA 定义，**点突变与微小事件不可见**；「一个亚克隆」实为「一个可分辨的 CNA 组合」（见 [[gbm_cna_subclone_inference_limitation]]）[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- **本页是 GBM 注释策略的直接推论来源**：既然状态可在同一克隆内共存且可迁移，注释应以**状态（`cell_state`）**而非**克隆**为单位。
- 与 [[gbm_state_hybrid_cells]]（中间态/共表达细胞）同属「连续状态空间」证据链；与 [[gbm_cycling_state_heterogeneity]]（增殖在各态均出现）互相支撑。
- 证据总体与采样设计见 [[neftel2019_glioblastoma_cellular_states_scrna]]。