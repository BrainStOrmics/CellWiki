---
id: biclustering_bipartite_spectral
type: assay
title: Biclustering via Bipartite Spectral Graph Partitioning (Cheng-Church / Dhillon) on Single-Cell Correlations
modality: rna
aliases: [bipartite spectral biclustering, Cheng-Church biclustering, Dhillon spectral co-clustering, single-cell correlation biclustering]
---

# Biclustering via Bipartite Spectral Graph Partitioning (Cheng-Church / Dhillon) on Single-Cell Correlations

> 一种**同时划分"基因"与"细胞"**的无监督方法（Cheng–Church / Dhillon 二分谱图划分），在本研究中作用于 92 基因 `Log2Ex` 的**两两 Pearson 相关矩阵**，配合单链层次聚类，得到 A1/A2 与 B1–B6 两级双聚类；可与 Girvan–Newman 共表达网络社区、PCA 联用，但**全程不需要空间坐标**。

## Detection Biases

- **输入是相关而非表达**：以基因间 Pearson 相关作为二分图权重（单细胞 qRT-PCR，见 [[scrna_high_throughput_qrtpcr]]）；因此**绝对丰度差异不进入划分**，只保留协变结构[r1]。
- **零下限抬高共缺失相关**：未检出转录本置 0，使"两者都未检出"的细胞对产生高相关，可能把**互斥或弱共表达**的基因对拉入同一 bicluster[r1]。
- **双聚类 ≠ 独立细胞类型**：A1（110 神经母细胞）/ A2（272 耳囊上皮）为一级切分；B1–B6 为二级切分，其中 **B5（66 细胞）为广泛/梯度杂类**，40+ 基因呈梯度 —— 原作者明确警告**不可用于区室归属**[r1]。
- **相关阈值选择敏感**：单链层次聚类的链式效应会把连续过渡细胞（如 C2 过渡态、B2a 预前感觉子池）并入一侧，导致"簇"边界依赖阈值而非生物学断点[r1]。
- **社区分辨率依赖**：Girvan–Newman 社区划分的分辨率决定能否把 **B2a（22 细胞）** 从 B2（93 细胞）中拆出、把 C1/C2/C3 从 B1/B3 中拆出[r1]。

## QC & Artifact Signals

- **簇内一致性过高**：若某 bicluster 内平均相关异常高且由大量**零-零匹配**贡献，应判定为零下限伪影，而非真实共表达程序[r1]。
- **簇只含极少数细胞**：本次剔除 <5 细胞检出的 8 个基因，避免稀有基因随机成簇；但会损失真正稀有的区域化标志[r1]。
- **双聚类与 PCA 不一致**：biclustering 给出离散划分，PCA（PC1 22.28%，PC1+PC2 35.12%）给出连续轴；两者冲突处应视为**连续过渡**而非分类错误[r1]。
- **3D 投影的前置依赖**：球面投影（267 个耳囊细胞；锚定 *Oc90* 背侧、*Gbx2* 内侧）建立在 bicluster 分割之上；B1/B3 神经母细胞不入投影（已脱层，无空间参照）[r1]。

## Cross-modal Alignment

- **与空间模态的关系**：本流程是**替代空间测量的计算路径**——用表达协方差 + 解剖先验（*Oc90*/*Dlx5*/*Wnt2b* 背侧，*Lfng*/*Sox2* 腹侧，*Pax2*/*Gbx2*/*Lmx1a* 内侧）重建八分体；产物需与 in situ 结果对照（*Emx2* 此前未被 in situ 在耳囊检出，投影仍将其定位到 dorso-medio-posterior）[r1]。
- **与独立聚类方法交叉**：Girvan–Newman 共表达网络社区提供 bicluster 内部的子结构（B2a、C1–C3），与谱图划分互相验证；报告时应同时给两级结果[r1]。
- **跨平台迁移**：把同名字符（bicluster B1–B6、社区 C1–C3）作为**细胞身份**迁移到其他数据集前，须先用该数据集的 marker 阳性比例复现（如 *Neurog1* 93.3%/65.9%/50.0%；*Isl1* 上升约 20 倍）[r1]。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 本页为**分析流程卡**（社区归入 assay/多组学平台偏差手册口径），描述该 biclustering 组合流程的系统性偏差与判读陷阱。
- 与本流程配对：[[scrna_high_throughput_qrtpcr]]（测量端）、[[otic_octant_spatial_signaling_map]]（空间投影结果）、[[neuroblast_maturation_competence_shutoff]]（PCA 成熟向量结果）。
- 读数均为 `Log2Ex`；未检出置零后 Pearson 相关是全部下游统计的基础，是该卡片最关键的方法学风险点。