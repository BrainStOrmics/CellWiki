---
id: hspc_continuum_broadly_distributed_no_niche_enrichment
type: feature
feature_kind: program
title: HSPC Continuum Broadly Distributed Across BM Niches (No Niche Enrichment)
aliases: [HSPC no niche enrichment, Lin-Kit+ continuum, Broadly distributed HSPC, HSPC continuum across four niches]
modalities: [rna, spatial]
key_cells: [adipo_car_cell_perisinusoidal_cxcl12, osteo_car_cell_arteriolar_cxcl12_alpl]
---

# HSPC Continuum Broadly Distributed Across BM Niches (No Niche Enrichment)

> 小鼠骨髓 `Lin− Kit+` **HSPC 连续谱在四个生态位中广泛分布，未显示任何生态位富集**；其中 **HSC 位于 LMPP / megakaryocyte progenitor 的"交界"位置**。作者据此提出：HSPC 接收的间充质信号随**分化承诺（commitment）**逐步向"免疫生态位"偏移，而非被固定在某一解剖生态位[r1]。

## Composition / Mapping

- **连续谱**：以 `Lin− Kit+` 为门控的造血干/祖细胞**连续统**，不是离散簇；HSC 位于 **LMPP ↔ megakaryocyte progenitor** 的交界 [r1]
- **空间**：CIBERSORT 去卷积 LCM-seq 后，**未观察到**任一生态位（endosteal / arteriolar / sinusoidal / non-vascular）对 HSPC 的显著富集 → 见 [[bone_marrow_niche_four_compartment_spatial_map]] [r1]
- **配体侧**：CAR 细胞为该连续谱（尤其 myeloid / lymphoid progenitor）的**主要配体来源** → [[car_cells_professional_cytokine_producers]] [r1]
- **信号网络结构**：**immune ↔ non-hematopoietic 之间的 signaling network 基本不相连**（largely disconnected）；HSPC 侧接收的间充质信号在承诺推进时**转向免疫生态位** [r1]
- **与血管侧产出不对称的张力**：血管生态位的细胞因子池显著更高（p<0.001），但 HSPC **并不**因此富集于血管侧 → [[vascular_vs_nonvascular_niche_cytokine_output]] [r1]

## Cross-modal Behavior

- **scRNA (`10x 3'`)**: 连续谱在分群中表现为 `Lin− Kit+` 的连续区段，作者以 HSC 处于 LMPP/megakaryocyte-progenitor 交界的方式描述其拓扑 [r1]
- **LCM-seq + CIBERSORT**: 空间归属的唯一依据；结果显示"广泛分布、无富集" [r1]
- **RNA-Magnet**: 以黏附受体–配体 + 配体–受体对评分预测 HSPC 目的地（CAR→progenitor），与 LCM-seq 结果一致 [r1]
- **未做**：HSPC 的谱系追踪、移植重建或原位 IF 定量计数 [r1]

## Specificity & Pitfalls

- **"无富集" ≠ "无信号"**: HSPC 在各生态位均存在且接收间充质信号；否定的是**空间偏倚**，不是"微环境无关" [r1]。
- **megakaryocyte / osteoclast 缺失**：成熟 megakaryocyte 与 osteoclast 未被回收（体积），故 megakaryocyte-progenitor 的"交界"读法缺少其成熟端锚点 [r1]。
- **cluster 频率非定量**：混合解离 + 压碎骨样本；HSPC 的生态位比例来自 CIBERSORT 相对估计，**不得**用于与其它数据集比较 [r1]。
- **`Lin− Kit+` 门控的粗粒度**：连续谱内部（HSC vs MPP vs LMPP）未以表面标记细分；跨研究比较需注意门控差异 [r1]。
- **不得据本文反驳"HSC 位于 specific niche"的其它证据**：本文的生态位划分是**间充质定义**的物理切区，不含细胞水平坐标（不需要做细胞级定位）[r1]。

## References

- [r1] Baccin, C., Al-Sabah, J., Velten, L., Helbling, P. M., Grün-Schläfli, K., Hernández-Malmierca, P., ... & Haas, S. (2020). Combined single-cell and spatial transcriptomics reveal the molecular, cellular and spatial bone marrow niche organization. Nature Cell Biology, 22(1), 38-48. 10.1038/s41556-019-0439-6 | year: 2020 | if: 17.3 | weight: 14.3

## Notes

- 上下文页：[[baccin2020_bone_marrow_niche_sc_lcm]]。
- 方法：[[lcm_seq_laser_capture_microdissection_rnaseq]]、[[cibersort_deconvolution_of_lcmseq_niches]]、[[rna_magnet_niche_attraction_prediction]]、[[scrna_10x_3p]] [r1]。
- 本文未做疾病/照射/老化模型；HSPC 的空间结论限于**稳态、8–12 周 C57BL/6J 雌性 femur** [r1]。