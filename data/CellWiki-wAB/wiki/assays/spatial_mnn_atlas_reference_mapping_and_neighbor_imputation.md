---
id: spatial_mnn_atlas_reference_mapping_and_neighbor_imputation
type: assay
title: Spatial-to-scRNA Atlas Mapping via Batch-Aware MNN Correction plus Nearest-Neighbor Expression Imputation ('10,000-plex' weighted map)
modality: multiome
aliases: [seqFISH-to-gastrulation-atlas mapping, MNN spatial projection, 10,000-plex imputation, nearest-neighbor expression transfer, spatial label transfer to Pijuan-Sala atlas]
---

# Spatial-to-scRNA Atlas Mapping + Nearest-Neighbor Expression Imputation

> 把**靶向面板空间数据**接到**全转录组 scRNA 图谱**上的两步计算流程（Lohoff 2022 口径）：
> ① **批次感知降维 + MNN（mutual nearest neighbour）校正**，把 seqFISH 细胞投影到 E8.5 原肠胚图谱（[[mouse_gastrulation_early_organogenesis_pijuansala2019]]）的坐标系里，再用**解剖与联合聚类**人工精修簇标签；
> ② 对每个 seqFISH 细胞，取其在参考图谱中的**最近邻的加权平均表达**，得到**插补的全转录组**（作者称 "10,000-plex" 图谱）[r1]。
> 本页记录该流程的系统偏差与不可读法（对应 context: [[mouse_embryo_e8_5_seqfish_organogenesis_lohoff2022]]）。

## Detection Biases

- **面板外基因全部来自邻居，不是测量**：插补值 = **参考图谱最近邻的加权表达**，因此**继承了参考图谱的标注体系、批次与细胞类型先验**；凡面板外基因的空间断言都必须写成「**插补（imputed）**」，不得写成观测[r1]。
- **插补性能不齐**: 中位数**归一化性能得分 0.73（IQR 0.32–1.09）**；**9 个基因插补差**（低/稀有表达或重复间可变），性特异 `Xist` 被排除[r1] → 详见 [[organogenesis_seqfish_gene_panel_imputation_performance_caveat]]。同一细胞的插补谱中，**不同基因的可信度不同**，不存在「整体可信/不可信」的二元判读。
- **有监督的面板设计**：387 基因面板本身是从 E8.5 图谱的 marker 里挑的（并要求低–中表达、避免转录本拥挤）[r1] → 该面板对**原肠胚图谱已注释的群体**有选择优势；对图谱里**未出现的新群体**（如本图谱用空间坐标新分出来的 5 个间充质亚簇、MHB 七亚簇、肺/食管分叉）只能靠**坐标**发现，无法靠面板增益[r1]。
- **MNN 校正把空间细胞「拉向」参考流形**：MNN 假定两模态共享同一生物学流形；若某一 seqFISH 簇在参考中**无对应**（或参考的分辨率更低），MNN 会把它并入最近的参考簇 —— 这正是「分离群体在 dissociated 图谱中表现为单一转录状态」的机制（见 [[spatial_coordinate_addition_recovers_anatomical_states_missing_from_dissociated_atlases]]）[r1]。
- **随机子集模拟：靶向面板的召回率低于同规模 scRNA-seq**：以随机基因子集做模拟，**细胞类型恢复准确率低于 scRNA-seq**；推论是 **marker 面板必须比 scRNA-seq 计算估计所建议的更大**（即刻意超额取样）[r1]。不得把「scRNA-seq 上 100 基因够用」的直觉迁移到空间靶向面板。
- **混合图谱的 `10,000-plex` 不是 10,000 个独立测量**：插补维度之间高度相关（同一最近邻集合的加权和），做 DE / 富集时**自由度被高估**，p 值不可按独立观测解读[r1]。

## QC & Artifact Signals

- **映射的手工精修环节**：MNN 投影后**人工用解剖学精修**簇指派[r1] → 该步骤**未量化**，无法给出「MNN 自动标签 vs 精修后标签」的一致率；引用簇标签时须注明其为**半自动**。
- **联合聚类的双通道依赖**：直接对 seqFISH 单独聚类得到**相似的**分组[r1]，但**坐标 + 表达联合**才分离出解剖态；两种方式结果相近并不等于结论稳健（见下）。
- **接触图（permutation contact map）作为空间随机性检验**：以置换检验比较「实际相邻」与「随机化后相邻」，得到细胞类型的**空间内聚性**读数 —— 心肌细胞与肠管**空间/形态上独立**，而**内皮细胞在整个胚胎中弥散**（见 [[mouse_embryo_endothelial_cdh5_interspersed]]）[r1]。**空间内聚性本身是细胞类型的性质**，不是空间图谱的普遍假设。
- **胚胎 2 尾端倾斜 → 参考映射被抽稀**：倾斜切片缺失尾部/中胚层，映射后表现为该胚胎「某些参考簇缺失」，属**采样伪影**而非生物学差异（见 [[seqfish_organogenesis_sectioning_and_tail_tilt_caveats]]）[r1]。
- **参考图谱侧的既有偏差会被继承**：E8.5 原肠胚图谱本身为 10x droplet（中位 ~3,436 基因/细胞）、Ward-linkage 合并（距离 < 1.6）过的**合并粒度**；插补与标签 transfer 都在该粒度上（见 [[whole_embryo_scrna_10x_gastrulation_pijuansala]]）[r1]。

## Cross-modal Alignment

- **验证层是独立的原位，不是同一测量**：插补预测以**36 个基因的独立 smFISH** 与 **HCR 整胚原位**（E8.75，N = 2，split-initiator V3.0 探针，60 pmol hairpin / 0.5 ml，12–14 h 室温）检验；被验证的例子包括 `Dlx5`（前部表面外胚层/第一鳃弓）、`Tmem54`（前部表面外胚层、肠管）、`Mesp1`（后部 presomitic mesoderm）、`Basp1`（广谱）与 `Utf1`（缺失，仅生殖系）[r1] → 通过者是**这 36 个基因的空间模式**，不可推广为「插补整体成立」。
- **与空间无偏图谱的互补**：[[mosta_mouse_organogenesis_stereoseq_chen2022]]（Stereo-seq，E9.5 起）是全转录组但 **bin50 多细胞域**；本流程是**单细胞级但靶向面板**。两者在时相与分辨率上互补，**不得互作 marker 极性搬运**。
- **与 padlock-ISS 面板（[[xenium_spatial]] / [[hybiss_in_situ_sequencing]]）**：同属「靶向面板 → 参考 scRNA label transfer」范式；面板规模与分割策略不同，`core_signature` 的门控须先检查面板是否覆盖。
- **对齐协议页**：上游实验平台见 [[seqfish_sequential_fish_hydrogel_organogenesis]]。

## References

- [r1] Lohoff, T., Ghazanfar, S., Missarova, A., Koulena, N., Pierson, N., Griffiths, J. A., ... & Marioni, J. C. (2022). Integration of spatial and single-cell transcriptomic data elucidates mouse organogenesis. Nature Biotechnology, 40(1), 74-85. 10.1038/s41587-021-01006-2 | year: 2022 | if: 33.1 | weight: 31.1

## Notes

- **两步分工**: ① MNN 校正 + 人工精修 → **细胞类型映射**；② 最近邻加权平均 → **全转录组插补**（"10,000-plex"）[r1]
- **性能数字**: 中位归一化得分 **0.73**；IQR **0.32–1.09**；**9 个基因**插补差；`Xist` 排除[r1]
- **面板规模建议**: 随机子集模拟显示恢复率 < scRNA-seq → **面板需超额取样**（大于 scRNA-based 估计）[r1]
- **独立验证**: 36 基因 smFISH + HCR 整胚（E8.75, N = 2, V3.0, 室温 12–14 h）[r1]
- **Conflict status**: 单篇文献方法卡，无既有 `[rN]` 冲突，未登记 `contradictions.md`