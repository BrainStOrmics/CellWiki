---
id: gbm_genetic_driver_to_cellular_state_axis
type: feature
feature_kind: program
title: GBM Genetic Driver → Cellular State Axis (CDK4 amp → NPC-like; PDGFRA amp → OPC-like; EGFR amp → AC-like; NF1 alt → MES-like; Chr5q-del negatively related to MES)
aliases: [GBM driver-state axis, genotype to cellular state, GBM genetic bias of state distribution, steady-state transition rate model]
modalities: [rna]
key_cells: [gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, gbm_malignant_ac_like_state, gbm_malignant_mes_like_state]
---

# GBM Genetic Driver → Cellular State Axis

> GBM 的**基因型偏向状态分布**：四类经典 GBM 遗传改变各自把恶性细胞的稳态分布推向一个状态 —— **`CDK4` amp → NPC-like；`PDGFRA` amp → OPC-like；`EGFR` amp → AC-like；`NF1` alteration → MES-like**；**Chr5q 缺失**与 MES-like **负相关**。该轴向是「**遗传设定平衡点、非遗传决定单细胞状态**」这一框架（→ [[gbm_cell_state_plasticity_not_genetically_determined]]）的另一半。

## Composition / Mapping

| 遗传改变 | 偏向状态 | 证据层级 | 原文要点 |
|---|---|---|---|
| `CDK4` amplification | [[gbm_malignant_npc_like_state]] | 相关性 + 功能验证 | CDK4-overexpressed 肿瘤在其他 TCGA variant 之上更靠 NPC 轴；小鼠 NPC 过表达 CDK4 → NPC program + 增殖上升[r1] |
| `PDGFRA` amplification | [[gbm_malignant_opc_like_state]] | 相关性 | PDGFRA 改变与 OPC-like 状态打分相关[r1] |
| `EGFR` amplification | [[gbm_malignant_ac_like_state]] | 相关性 + 功能验证 | AC-high 肿瘤的 EGFR 表达在**所有状态**中都 **>7 倍**于 AC-low；小鼠 NPC 过表达 EGFR → **GFAP+ 星形胶质程序** + 增殖上升[r1] |
| `NF1` alteration | [[gbm_malignant_mes_like_state]] | 相关性 | NF1 改变富集于 MES-like[r1] |
| **Chr5q deletion** | （负向）MES-like | 相关性 | 5q 编码 `SMAD5`, `TGFBI`, `CSF2`, `IL3/4/5/13`, `CXCL14` → 与 MES-like **负相关**[r1] |

**关键定量细节**[r1]

- `EGFR` 的富集是**肿瘤层（AC-high vs AC-low）而非细胞层**的差异：在**所有四个状态内**都成立 → 说明 EGFR 扩增改变的是**整个肿瘤的状态平衡**，而非给单个细胞「贴 AC 标签」[r1]。
- **儿童 GBM 侧证**：AC-like 在儿童中**显著贫乏**，与儿童 GBM 中 EGFR 改变**缺如**相呼应 → 支持 EGFR→AC 轴向的真实性[r1]。

**稳态分布模型（steady-state model）**[r1]

- 框架：四态之间的**转换速率（transition rates）由基因型调制** → 决定在 bulk 层测得的平衡分布，从而决定 TCGA 亚型归属（见 [[gbm_tcga_bulk_subtype_state_mapping]]）。
- 该模型与 plasticity 证据自洽：单态分选群体仍可复原全集（见 [[gbm_cell_state_plasticity_not_genetically_determined]]）；遗传改变只是给**转换速率矩阵**赋值，而非锁定状态。

## Cross-modal Behavior

- **SMART-seq2 单细胞**：状态打分 + CNA/突变判定 → 建立 driver–state 相关性（同态率/打分与 driver 的关联）[r1]。
- **小鼠 NPC 功能验证（过表达）**：`CDK4` → NPC program 增强 + 增殖；`EGFR` → `GFAP+` 星形胶质 program + 增殖 → **因果性背书**（但为小鼠 NPC 外源过表达，非人类内源基因型）[r1]。
- **Bulk（TCGA）**：CDK4-overexpressed 肿瘤在 NPC 轴上高于其他 variant；TCGA-CL ↔ AC-like、TCGA-MES ↔ MES-like（见 [[gbm_tcga_bulk_subtype_state_mapping]]）[r1]。
- **RNA-ISH**：用于确认状态在原位的共现/互斥结构，**未**做 driver 的原位组合验证[r1]。

## Specificity & Pitfalls

- **相关性 ≠ 充分性**：除 `CDK4` 与 `EGFR` 做过（小鼠 NPC 过表达）功能验证外，**`PDGFRA`、`NF1`、Chr5q-del 只有相关性证据** → 不可写成因果[r1]。
- **不是「细胞级门控」**：`EGFR`-high 是肿瘤层属性且在所有状态中都可见；用它给单个细胞判 AC-like 是层级错配（→ [[gbm_malignant_ac_like_state]]）[r1]。
- **Chr5q-del 是负相关**：缺失 → MES-like 减少（反向指标），**不得**当作 MES 的正向 marker[r1]。
- **单细胞层无法检点突变**：`NF1` 等 alteration 的判定受限于 CNA/拷贝数推断与临床注释（见 [[gbm_cna_subclone_inference_limitation]]）[r1]。
- **driver–state 轴向不解释亚克隆结构**：同一亚克隆内可含多种状态（见 [[gbm_cell_state_plasticity_not_genetically_determined]]）→ 不可从 driver 反推克隆–状态一一对应。
- **儿童 GBM 的例外性**：chr7 gain / chr10 loss 与上表典型改变在儿童中多缺如 → 把成人 driver–state 轴向直接搬到儿童数据会失真[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- 本页与 [[gbm_cell_state_plasticity_not_genetically_determined]] 构成**一对**：**遗传设定转换速率 / 非遗传维持多样性**。引用时须同时带上两侧，否则任一单独引用都会被误读成「遗传决定性」或「遗传无关」。
- 功能验证仅覆盖两个 driver（`CDK4`、`EGFR`）且为**小鼠 NPC** 体系 —— 外推到人类原发肿瘤需谨慎。
- 证据总体与采样设计见 [[neftel2019_glioblastoma_cellular_states_scrna]]。