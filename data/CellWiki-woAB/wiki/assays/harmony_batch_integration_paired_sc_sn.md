---
id: harmony_batch_integration_paired_sc_sn
type: assay
title: Harmony Integration of Individually Scaled scRNA-seq and snRNA-seq Datasets (paired transcriptomic modality integration)
modality: rna
aliases: [Per-dataset scaling + Harmony, Harmony scRNA/snRNA integration, Paired sc-sn integration, Harmony integration of cells and nuclei]
---

# Harmony Integration of Individually Scaled scRNA-seq and snRNA-seq Datasets

> **配对** scRNA-seq 与 snRNA-seq 的整合工作流：**先对每个数据集各自做 scaling（归一化 + 变量基因 + 缩放），再投 Harmony 做跨模态/跨供体校正**。该顺序是必需的 —— 单个细胞与单个核的转录组**在原生降维空间里不共聚**，直接合并会把同一细胞类型按技术拆成两个簇[r1]。

## Detection Biases

- **不共聚是默认状态（不是失败）**：scRNA-seq 全细胞 vs snRNA-seq 核的转录组在整体分布上系统偏移（内含子/外显子比例、环境 RNA 负荷、线粒体与核糖体 UMI 占比），故未整合时同一生物学类型会按模态分裂[r1]。
- **必须"按数据集各自 scaling"**：把两个数据集合并后再统一选变量基因与缩放，会让技术驱动的变量基因占据高变基因列表；分数据集 scaling 后再 Harmony 才恢复生物学共聚[r1]。
- **基因长度偏置残留**：Harmony 校正不了检测层面的长度偏置（snRNA-seq 偏好 >37 kb、scRNA-seq 偏好 <15 kb）；整合后的表达矩阵仍带此偏置，见 [[hepatocyte_zonation_technology_discordance_interzonal]][r1]。
- **供体批次（尤其 hepatocyte）**：供体效应在 hepatocyte 中最显著，属 Harmony 校正的目标批次之一[r1]。
- **核裂解去垢剂不是批次轴**：NP-40 / Tween-20 / CHAPS 三种核裂解方案对簇结构影响极小，可按同一批次的处理方式合并[r1]。

## QC & Artifact Signals

- **整合成功判据**：同一细胞类型（如 [[cholangiocyte_epcam_krt19_high]] Chol-4、[[myofibroblast_hepatic_mes4_acta2_timp1]] Mes4）在 sc 与 sn 两侧被**同等捕获并落在同一簇**[r1]；反之若某类型被按模态劈开，则整合顺序有误。
- **过度整合风险**：Harmony 会缩小模态差异，使"核专属"亚型（如 [[small_cholangiocyte_hlnf1b_bcl2]]）与"细胞专属"群（淋巴细胞）在嵌入中距离压缩 —— 判型必须回到**原始计数与模态特异 marker**，不可只看整合后 UMAP[r1]。
- **ambient RNA**：snRNA-seq 环境 RNA 更高，整合前须 **SoupX** 过滤；未过滤会把 hepatocyte 转录本（ALB 等）灌入低表达簇[r1]。
- **双体**：整合不消除双体，须独立剔除（例：Mes7 带 `RBP1/HGF/LRAT/DCN` + 淋巴细胞转录本，判为双体并剔除）[r1]。
- **簇比例不可作为模态比较的终点**：整合后统一嵌入**不等于**统一捕获效率 —— 比例仍须分模态报告（见 [[snrna_vs_scrna_cell_recovery_modality_stratification]]）[r1]。

## Cross-modal Alignment

- **标准顺序**：① 各数据集独立 QC/归一化/选高变基因/scaling → ② 合并 → ③ **Harmony**（批次 = 模态 + 供体）→ ④ 联合聚类 → ⑤ Visium / IHC 原位验证[r1]。
- **与参考映射的差异**：把配对图谱用 `scmap-cell` 投影到**既往 scRNA-seq-only 参考**时只回收 Chol-4 与 Chol-1，中间亚群丢失 —— 说明**参考数据集缺模态时，映射不能替代配对采样**[r1]。
- **空间对齐**：Visium（16 µm spots）用于验证 zonation 与胆管定位；但 periportal LSEC 签名在 Visium 中捕获不佳，属空间侧的已知盲区[r1]。
- **与既有多模态整合的区别**：本工作流整合的是**两种转录组模态**（细胞 vs 核），不是 RNA+蛋白（CITE-seq）或 RNA+ATAC（Multiome）式的"同一细胞的双模态"；因此不存在 per-cell 配对校正，只有分布层面的对齐[r1]。

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X. Z., Thippard, C., MacParland, S. A., et al. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **核心结论**：配对 sc/sn 设计的**第一步不是整合而是"承认不共聚"**；整合的作用是让模态差异退居次要维度，而不是让两个模态变得可比。
- 本页为**通用方法卡**：除人肝（[[andrews2022_human_liver_paired_sc_sn_rna_atlas]]）外，任何"新鲜组织 sc + 冻存组织 sn"的配对设计均可复用此顺序。
- 相关：[[snrna_vs_scrna_cell_recovery_modality_stratification]]、[[hepatocyte_zonation_technology_discordance_interzonal]]。