---
id: gbm_four_state_meta_module_repertoire
type: feature
feature_kind: program
title: GBM Four-State Meta-Module Repertoire (6 meta-modules of 39–50 genes derived from ≥6 tumors; 44% of original signatures were cell-cycle-only)
aliases: [GBM meta-module, four-state meta-module framework, GBM cellular-state meta-modules, NPC/OPC/AC/MES meta-modules]
modalities: [rna, spatial]
key_cells: [gbm_malignant_npc_like_state, gbm_malignant_opc_like_state, gbm_malignant_ac_like_state, gbm_malignant_mes_like_state]
---

# GBM Four-State Meta-Module Repertoire

> GBM 恶性细胞状态注释的**参考程序库**：由 Neftel 2019 从 ≥6 例肿瘤中反复出现的基因签名**取交集/提炼**得到 **6 个 meta-module（每个 39–50 基因）**。它把原先「肿瘤特异性签名」的不可比问题归一化为一个**跨患者可移植的四态坐标系**。

## Composition / Mapping

**构建规则**[r1]

- 候选签名先在**单例肿瘤**内 enrichment 计算，只有**在 ≥6 例肿瘤中重复出现**的签名才被提炼为 meta-module（每模块 **39–50 基因**）[r1]。
- 关键的前置清洗：**原始基因签名中 44% 实为 cell-cycle-only**（即仅反映增殖而非状态身份）→ 这些被剔出，避免把「正在分裂」读成「某种状态」[r1]。
- 得到 **6 个 meta-module**：**4 个核心态**（NPC, OPC, AC, MES）+ **2 组亚程序**（**NPC1/NPC2**、**MES1/MES2**）[r1]。

**四核心态 → `cell_identity` 索引**

| Meta-module | 对应页面 | 关键基因（原文） | 遗传偏好 |
|---|---|---|---|
| NPC | [[gbm_malignant_npc_like_state]] | `SOX4`, `SOX11`, `DCX`, `CD24` | CDK4 amp |
| OPC | [[gbm_malignant_opc_like_state]] | `OLIG1`, `OMG`, `PLP1`, `PLLP`, `TNR`, `ALCAM` | PDGFRA amp |
| AC | [[gbm_malignant_ac_like_state]] | `S100B`, `GFAP`, `SLC1A3`, `MLC1`, `HOPX` | EGFR amp |
| MES | [[gbm_malignant_mes_like_state]] | `VIM`, `CD44` | NF1 alt |

**亚程序拆分**[r1]

- **NPC1** 携带 OPC 相关基因（`OLIG1`, `TNR`）；**NPC2** 携带神经元谱系基因（`STMN1/2/4`, `DLX5/6-AS1`）。
- **MES1** = 低氧**非依赖**的 mesenchymal 程序；**MES2** = 低氧**依赖**程序（hypoxia-response、ER stress `DDIT3`、糖酵解 `ENO2`, `LDHA`）。
- 亚程序富集是**肿瘤间异质**的读数（不同患者偏向 NPC1 vs NPC2、MES1 vs MES2），并不新增第五/第六种状态。

## Cross-modal Behavior

- **SMART-seq2（全长）**：meta-module 打分是坐标系原生建立方式；细胞 **可同时有效携带两个 meta-module** → 即 [[gbm_state_hybrid_cells]]（~15%）[r1]。
- **Droplet scRNA-seq（10x，16,201 细胞 / 9 样本）**：4 态 meta-module 结构**在 droplet 平台上可复现** → 说明该坐标系不依赖全长建库[r1]。
- **RNA-ISH（10 例标本）**：meta-module 在**组织原位**共现/互斥关系与单细胞读数一致；**未见状态级空间分区**（四态在组织内混杂）[r1]。
- **Bulk（TCGA，n=401）**：meta-module 打分可对 bulk 肿瘤投影，得到与 TCGA 亚型的对应（见 [[gbm_tcga_bulk_subtype_state_mapping]]）[r1]。

## Specificity & Pitfalls

- **44% cell-cycle-only 的前车之鉴**：任何「状态签名」在作为状态门控前必须先去除增殖轴；否则 [[gbm_cycling_state_heterogeneity]] 中 3–51% 的 cycling 比例变化会被误读成状态比例变化[r1]。
- **状态打分 ≠ 细胞身份**：meta-module 是**连续的程序量**（hybrid 与中间态大量存在，见 [[gbm_state_hybrid_cells]]），把 argmax 打分当作唯一身份会人为制造离散感[r1]。
- **meta-module ≠ 遗传亚克隆**：同一 meta-module 在**所有** CNA 亚克隆内都能被找到（见 [[gbm_cell_state_plasticity_not_genetically_determined]]），故不可用 meta-module 给克隆命名[r1]。
- **不覆盖非恶性细胞**：meta-module 仅从恶性细胞建立；非恶性（巨噬细胞 / T 细胞 / 少突胶质细胞）用独立 marker 基因集判别 → 见 [[smartseq2_gbm_malignant_state_profiling_neftel2019]][r1]。
- **别把亚程序当新状态**：尤其 MES2 的「低氧」属性来自环境轴，非细胞身份；在无低氧微区时 MES2 打分下降不应判为状态丢失[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- **本页是四态 `cell_identity` 的正面坐标系**；引用任一 meta-module 时应带上「Neftel 2019 meta-module」限定，避免与单篇论文的肿瘤特异签名混淆。
- **meta-module 的可移植性**是后续跨队列复用该体系的前提：其定义**不依赖**任何一个患者的检测深度，而依赖**跨 ≥6 例重复性**。
- 与 [[gbm_state_hybrid_cells]]、[[gbm_cell_state_plasticity_not_genetically_determined]]、[[gbm_genetic_driver_to_cellular_state_axis]] 同属本批 feature 层；证据总体见 [[neftel2019_glioblastoma_cellular_states_scrna]]。