---
id: neftel2019_glioblastoma_cellular_states_scrna
type: context
title: Glioblastoma Cellular States, Plasticity & Genetics — Smart-seq2 + Droplet scRNA-seq + RNA-ISH Cohort (Neftel 2019; 28 tumors, 7,930 cells)
species: Homo sapiens
tissue: Brain
uberon_id: UBERON:0000955
aliases: [Neftel 2019 GBM cohort, GBM four-state cohort, Neftel GBM SMART-seq2 cohort, GBM cellular-states atlas]
conditions: [glioblastoma, adult_gbm, pediatric_gbm, recurrent_gbm, pdx_model]
---

# Glioblastoma Cellular States, Plasticity & Genetics — Smart-seq2 + Droplet scRNA-seq + RNA-ISH Cohort (Neftel 2019; 28 tumors, 7,930 cells)

> 该页记录 **Neftel 2019（Cell 178(4):835-849）** 的 GBM 多平台采样设计、恶性/非恶性先验池、空间与分子分区先验，以及**群体层面**的采样陷阱。**不**复写单细胞 marker 表：四大恶性状态的门控定义见各自 `cell_identity` 页。该研究是**四态 meta-module 模型**的来源文献。

## Cohort Design / Sampling

**主队列（SMART-seq2 全长 scRNA-seq）**[r1]

- **28 例 GBM**：**20 成人 + 8 儿童**（含原发与复发、含 1 例 PDX 对比），QC 通过 **7,930 细胞**，中位 **~5,730 基因/细胞**；其中推断为恶性者 **6,864**。
- **纯度导向排序**：多数文库为 **CD45 阴性富集**（去除非恶性免疫细胞），**CD45 阳性**群体仅有限profiling → 非恶性区室在本队列中**系统性欠采样**（见 Annotation Pitfalls）。

**正交验证层**[r1]

- **Droplet scRNA-seq**（10x 3'）：**16,201 细胞 / 9 样本**，其中 **9,870 恶性**；用于验证 SMART-seq2 得到的 meta-module 与状态结构不是全长平台的假象。
- **RNA-in-situ hybridization (RNA-ISH)**：**10 例 GBM 标本**；用于验证 meta-module 在**组织原位**的空间共现 / 互斥关系（关键：在体内证明细胞状态是**空间上混杂而非分区**）。

**恶性判定基础**：CNAs 推断（每条染色体臂 ~100 基因的滑动窗口），成人 GBM 大多数可见 **chr7 获得 + chr10 缺失**，**儿童 GBM 中缺如** → 儿童样本的恶性判定须依赖细胞类型 marker 基因集而非 CNA（见 [[smartseq2_gbm_malignant_state_profiling_neftel2019]]）。

## Spatial Compartments

- **Malignant parenchyma (state-mixed, not spatially segregated)**: 四种恶性细胞状态在肿瘤内**互相混杂**，RNA-ISH 未观察到状态级别的分区[r1]。→ [[gbm_malignant_npc_like_state]], [[gbm_malignant_opc_like_state]], [[gbm_malignant_ac_like_state]], [[gbm_malignant_mes_like_state]] [r1]
- **Hypoxic / stress niche (proposed)**: [[gbm_malignant_mes_like_state]] 的 **MES2** 亚程序由 hypoxia-response / 糖酵解 / ER-stress 基因定义，提示该类细胞在**低氧微区**中获得 MES2 program；而 **MES1** 与之解耦（非同一定义轴）[r1]。
- **Myeloid-rich niche (inferred, bulk-level)**: 恶性 MES-like 丰度与微环境 **microglia/macrophage** 占比正相关（TCGA-MES 侧），提示髓系细胞可能**非细胞自主地**维持 MES-like 状态 —— 该推论来自 bulk 相关，**未经本队列功能验证**[r1]。→ [[gbm_tcga_bulk_subtype_state_mapping]]
- **Non-malignant compartment (CNA-negative clusters)**: 巨噬细胞 / T 细胞 / 少突胶质细胞；**TCGA-Neural** 亚型即由此非恶性富集所反映[r1]。

## Cell Roster

### adult_gbm
- **Malignant states (4-state meta-module)**: [[gbm_malignant_npc_like_state]], [[gbm_malignant_opc_like_state]], [[gbm_malignant_ac_like_state]], [[gbm_malignant_mes_like_state]]（同一肿瘤内四态通常**共存**，比例各异）[r1]
- **Hybrid / intermediate malignant cells**: 见 [[gbm_state_hybrid_cells]]（~15% 恶性细胞共表达两个 meta-module）[r1]
- **Non-malignant (CNA-negative)**: 巨噬细胞、T 细胞、少突胶质细胞（CD45 阴性富集策略下**显著欠采样**）[r1]

### pediatric_gbm
- **Malignant states**: 同上四态谱系存在，但 **AC-like 显著贫乏**（与儿童 GBM 中 EGFR 改变缺如一致）[r1]
- **Proliferation skew**: NPC-like / OPC-like 中的 cycling 比例更高 → 见 [[gbm_cycling_state_heterogeneity]][r1]
- **Malignancy calling**: chr7 gain / chr10 loss 多数**缺如**，须改用 marker gene-set 判别[r1]

### pdx_model
- **PDX state convergence**: 从同一肿瘤（MGH143，EGFRvIII）分选 CD24-hi（NPC-like）/ CD44-hi（MES-like）/ CD45-neg（多为 AC-like）后**单独**注射，所得肿瘤仍复现**原患者**的状态分布 → 单态分选群体可向其余状态迁移[r1]

## Annotation Pitfalls

- **CD45 阴性富集导致免疫区室欠采样**：本队列宏观比例（尤其恶性/免疫比值、髓系贡献）不可直接与全组织解离数据（如 [[scrna_10x_3p]] 全细胞图谱）比较[r1]。
- **儿童 GBM 的 CNA 判定失效**：以 chr7/chr10 作为恶性判据会在儿童样本上系统性漏判；须并用以细胞类型 marker 基因集为基础的恶性/非恶性判别（见 [[smartseq2_gbm_malignant_state_profiling_neftel2019]]）[r1]。
- **Cycling 基因污染 meta-module**：原始基因签名中 **44%** 实为 cell-cycle-only → 若不去除细胞周期轴，状态打分与增殖打分将被混淆（见 [[gbm_four_state_meta_module_repertoire]]）[r1]。
- **单细胞水平无法检点突变**：亚克隆推断只能依赖**大尺度 CNA（臂级/亚克隆级）**；点突变不可探测，遗传分辨率受限（见 [[gbm_cna_subclone_inference_limitation]]）[r1]。
- **PDX / 异种移植的微环境混杂**：小鼠脑微环境可能部分贡献所观察状态，尽管状态分布的复现性支持结论稳健（见 [[gbm_cna_subclone_inference_limitation]]）[r1]。
- **TCGA-Neural ≠ 恶性状态**：该 bulk 亚型无独立恶性程序，其成因是**非恶性少突胶质细胞/神经元富集**（见 [[gbm_tcga_bulk_subtype_state_mapping]]）[r1]。

## References

- [r1] Neftel, C., Laffy, J., Filbin, M. G., Hara, T., Shore, M. E., Rahme, G. J., ... & Suvà, M. L. (2019). An integrative model of cellular states, plasticity, and genetics for glioblastoma. Cell, 178(4), 835-849.e21. | year: 2019 | if: 45.5 | weight: 42.0

## Notes

- **本页是本批 8 个派生页的 evidence hub**：四态 `cell_identity`（[[gbm_malignant_npc_like_state]], [[gbm_malignant_opc_like_state]], [[gbm_malignant_ac_like_state]], [[gbm_malignant_mes_like_state]]）、四个 `program/spatial_niche` 类 feature（[[gbm_four_state_meta_module_repertoire]], [[gbm_state_hybrid_cells]], [[gbm_cell_state_plasticity_not_genetically_determined]], [[gbm_genetic_driver_to_cellular_state_axis]]）、三项横向描述（[[gbm_cycling_state_heterogeneity]], [[gbm_tcga_bulk_subtype_state_mapping]], [[gbm_cna_subclone_inference_limitation]]）与平台手册（[[smartseq2_gbm_malignant_state_profiling_neftel2019]]）。
- **与 TGCA bulk 亚型的对应不是身份**：四个状态与 TCGA-PN/CL/MES 的对应是**群体组成**层面的推断（[[gbm_tcga_bulk_subtype_state_mapping]]），不得当作单细胞级判定。
- **状态 ≠ 亚克隆**：状态多样性与 CNA 亚克隆结构**解耦**（[[gbm_cell_state_plasticity_not_genetically_determined]]），因此「一个状态 = 一个克隆」是错误读法。