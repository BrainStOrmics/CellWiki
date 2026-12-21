---
id: basset_cnn_tf_motif_filter_grammar_per_cluster
type: assay
title: Per-Cluster Basset CNN TF-Motif Filter Grammar (600 filters; 278 assigned motifs via TomTom; filter ablation)
modality: chromatin
aliases:
- Basset CNN per cluster
- Basset filter grammar
- ATAC motif filter ablation
- Cusanovich 2018 Basset
- per-cluster Basset
---

# Per-Cluster Basset CNN TF-Motif Filter Grammar

> 对 85 个染色质模式**各训练一个 Basset CNN**，用**第一层卷积 filter** 作为 motif 探测器、以 **filter ablation/importance** + 每细胞汇总 motif score 读出「哪几个 TF motif 主导该簇的可及性」。这是**motif 层的"语法"**，与表达层 TF grammar（[[transcription_factor_grammar_136_tf_atlas_entanglement]]）互为类比[r1]。

## Protocol Architecture

- **模型**：对 [[sci_atac_mouse_cell_atlas_cusanovich2018]] 的**每一个簇（85 个）单独训练一个 Basset CNN**[r1]
- **第一层 filter**：**600 个 filter**（每簇）[r1]
- **motif 指派**：**278 个** 第一层 filter 经 **TomTom** 比对到已知 motif（其余 filter 未指派）[r1]
- **重要性读出**：**filter ablation / importance**（消去某 filter 后模型性能下降幅度）+ **per-cell aggregate motif score**（把 filter 命中汇总到单细胞）[r1]
- **配对输入**：与簇的 **gene activity score / GO-MPO 富集**（见 [[cicero_coaccessibility_gene_activity_atac]]）共同用于簇注释[r1]

## Detection Biases

- **CNN filter ≠ motif 结合**：278/600 指派是**序列相似性**（TomTom）而非 ChIP/HT 实验验证；未指派的 322 个 filter 中可能包含真正的 TF motif，也可能包含非 motif 的序列组成特征（GC、核小体定位）[r1]
- **filter 重要性依赖簇与训练集**：「某 filter 在某簇重要」是**簇内判别力**，不是 TF 活性绝对值；跨簇比较 filter importance 需要在同一模型体系内[r1]
- **簇内 pseudo-bulk / 位点集驱动**：输入是可及位点序列，**不含表达量**——因此 motif 重要性读的是「该簇可及位点的序列语法」，与「该 TF 在该簇表达」是两件事（需与表达层对齐）[r1]
- **单簇训练 ⇒ 过拟合风险**：85 个独立模型，簇内细胞数与位点数差异大（如 cluster 12.5 仅 359 个 DA 位点）；小簇模型稳定性较低[r1]
- **novel filter 的身份未定**：作者报告一个**在几乎所有簇中都高度 influential 的新 filter**，但**除外非小脑神经元与精子**（"everywhere except non-cerebellar neurons and sperm"）——该 filter 未能指派到已知 motif，身份**未确定**[r1]

## QC & Artifact Signals

- **novel broadly-influential filter 的解读陷阱**：一个「处处重要」的 filter 更可能是**可及性的泛在决定因素**（染色质开放性/核小体定位语法、或数据质控相关序列），而非细胞类型特异 TF；作者明确指出其例外是**非小脑神经元与精子**，即该 filter 在**染色质高度致密/特殊核类型**中被削弱——这与「可及性通用语法」的解释相容[r1]
- **motif 层面的「富集」不等于「因果」**：filter ablation 是**模型内**的因果代理，不是基因层面的遗传学因果[r1]
- **cluster 数（85）与 filter 数（600）不成比例**：多数簇只有少量真正 influential 的 filter；不可把 600×85 的矩阵当作「85 簇 × 600 个独立证据」[r1]

## Cross-modal Alignment

- **与表达层 TF grammar 的关系**：本页是 [[transcription_factor_grammar_136_tf_atlas_entanglement]] 的 **motif/filter 层类比**——后者来自 Tabula Muris 表达层 TF 组合语法，本页来自 ATAC 序列层 filter grammar；**两者不能互证 TF 活性，只能互为补充**（一个测「位点序列里有什么 motif」、一个测「TF 转录本有多高」）[r1]
- **与 gene activity score 的分工**：activity score 给「基因→簇」，Basset filter 给「motif→簇」；两者共同支撑簇注释与 TF-motif 词典[r1]
- **落点实体（motif 层的具体归属）**：
  - **MEF2 filter**：在**心肌细胞**、**神经元**、**造血祖细胞**中 influential → [[cardiomyocyte_chromatin_atac_heart_cluster7]][r1]
  - **PPAR filter**：在**肝细胞**、**肠上皮细胞（enterocyte）**、**肾上皮**中 influential → [[hepatocyte]]、[[proximal_tubule_chromatin_cluster_gout_atac]][r1]
  - **GATA3 motif**：在 cluster 12.5（T 细胞发育）**高度 influential** → [[early_lymphoid_t_lymphocyte_gata3]][r1]
- **跨模态对齐层**：gene activity score 与 scRNA 合并做 KNN 标签转移见 [[scatac_scrna_knn_label_transfer_integration]][r1]

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility. Cell, 174(5), 1309-1324. 10.1016/j.cell.2018.06.052 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **可迁移规则 ①**：per-cluster CNN filter **不可跨模型直接比较重要性**（85 个独立模型）；比较必须限定于同一模型内或同一训练框架[r1]。
- **可迁移规则 ②**：一个「处处 influential」的 filter 应当作**泛在可及性语法**的候选（含 QC 相关序列），而非细胞类型特异 TF；本图集的例外是其**非小脑神经元 / 精子**缺席，暗示其依赖核小体/染色质通用结构[r1]。
- **可迁移规则 ③**：motif 指派率（278/600 = 46%）意味着**过半 filter 无注释**——任何 motif 层的「全谱 TF 语法」结论都受此限制[r1]。
- 配对 assay：[[cicero_coaccessibility_gene_activity_atac]]；配对 context：[[sci_atac_mouse_cell_atlas_cusanovich2018]]；流程层面参照 [[sci_atac_seq_polyploid_nucleus_workflow]]。
- 与既有 motif 富集方法（chromVAR 等）的差异：本页是**监督式 CNN filter 消去**，chromVAR 是**无监督偏差校正的 motif 富集**；两者对同一簇可给出不同排序，不存在「谁对谁错」的互驳。