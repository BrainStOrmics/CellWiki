---
id: spatially_constrained_leiden_stereoseq_clustering
type: assay
title: Spatially-Constrained Leiden Clustering (spatial kNN=8 ∪ expression kNN=30) for Stereo-seq bins
modality: spatial
aliases: [Spatially constrained clustering, Space-constrained Leiden, SCC, spatial-expression union graph clustering, MOSTA clustering]
---

# Spatially-Constrained Leiden Clustering (Stereo-seq bins)

> Chen et al. 2022 的**组织域分割方法**：先把每个 bin 的**空间近邻（k = 8）**与**表达近邻（k = 30）**各建 kNN 图，**取并集（union）**后再跑 **Leiden**。这样得到的簇**同时是空间连续域与表达相似域** —— 这是 MOSTA 全胚胎 bin50 分割的默认口径（见 [[mosta_mouse_organogenesis_stereoseq_chen2022]]）。

## Detection Biases

- **空间 kNN 强加"连续性先验"**：k = 8 的空间邻域把**不表达连续但空间相邻**的 bin 拉进同一簇，因此结果**不是纯表达簇**；组织学上"刀切般的边界"与表达上"连续梯度"（如皮层板吻→尾梯度）之间的差异会被平滑掉，见 [[rostral_caudal_cortical_plate_nrg3_axonogenesis_gradient]][r1]
- **k 值是自由度**：k_spatial = 8 / k_expr = 30 是**作者选定的固定参数**；任何参数扫描或 k 敏感性报告在原文中都**没有给出**，因此"域数目"应视为该参数下的读法[r1]
- **尺度耦合**：该方法默认跑在**聚合 bin**（bin50 全胚胎、bin20 端脑）上；bin1/bin3 下邻域内 UMI 过稀，图会退化 —— **不能在 bin1 直接套用**（见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]）[r1]
- **簇边界无视细胞边界**：聚类单元是 bin，**无细胞分割**参与；因此一个"簇"是**多细胞的空间域**，不保证等于一种细胞类型[r1]
- **邻域图是二维切片图**：邻域基于单张切片的 2D 坐标（14 张切片来自不同胚胎），**无 3D 邻接**，跨切片同一结构的"同簇"要求不能保证[r1]

## QC & Artifact Signals

- **簇大小分布极不均衡**：大域（如神经上皮、肝）与极小簇（如 `Nhlh1/2+` 神经母细胞簇）并存，簇大小**受取样面积与细胞密度支配**，不能当丰度比较[r1]
- **过度平滑的簇数下降**：若空间 kNN 权重过高，会让邻近但不同域被合并（例如薄的脑室层被并入更厚的套层）；诊断方式是**关掉空间项做对照聚类**，看边界变化[r1]
- **空间邻域跨越切片空洞**：切片折叠/撕裂处，2D 坐标相邻的 bin 在组织上并不相邻 → 产生伪连续域；须用 ssDNA 染色图像检查组织完整性[r1]
- **低 UMI bin 的并入**：背景/无组织 bin 会被空间项拉进最近域，故**聚类前必须先按 UMI 密度过滤**，否则域边界被吹胀[r1]
- **迭代稳定性未报告**：Leiden 的 resolution 参数与随机种子未做敏感性报告；跨时点"域数变化"（如 E13.5–E15.5 模块数回落）**不是**聚类稳定性的度量[r1]

## Cross-modal Alignment

- **与 Hotspot 模块层互补**：聚类给"域"（离散分割），Hotspot 给**空间自相关基因模块**（连续场，见 [[hotspot_spatial_autocorrelation_gene_modules_developing]]）—— 两者不可互替：域 = 哪里，模块 = 哪些基因在空间上成团[r1]
- **与 SCENIC/AUCell regulon 并置**：同一并图上叠加 regulon 活性（见 [[tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a]]）；regulon 模块数随发育先升后降，而簇数不承担这一读法[r1]
- **与 SPOTlight 细胞类型映射对齐**：bin 域 → 通过 scRNA 参考 label transfer 才能得到"投射神经元层位"类语义（见 [[cortical_projection_neuron_lamina_subtype_spatial_mapping_mosta]]）[r1]
- **与 Dynamo RNA velocity 对齐**：在 bin20 端脑的邻域图上跑 velocity，得到**双流**（径向/切向）结构 —— 该流结构依赖 >10% intronic reads（见 [[radial_vs_tangential_migration_dual_flow_dynamo]]）[r1]
- **与 cell-cycle 打分并置**：以 S/G2M 打分把连续域拆成"增殖-分化"轴；但 cell-cycle phase 是**状态变量、非谱系变量**，不得作为簇身份门控[r1]
- **方法谱系对照**：与 [[visium_spatial]] 常用的**纯表达聚类 + 形态后验**、[[slideseqv2_spatial]] 常用的**邻域统计 / 置换检验**（见 [[spatial_nonrandomness_permutation_test]] 一类）在方法论上互补：本方法是"把空间写进图并按图分割"，不是"分割后再做空间统计"[r1]

## References

- [r1] Chen, A., Liao, S., Cheng, M., Ma, K., Wu, L., Lai, Y., ... & Wang, J. (2022). Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays. Cell, 185(10), 1777-1792. 10.1016/j.cell.2022.04.003 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **宿主图谱**：[[mosta_mouse_organogenesis_stereoseq_chen2022]]；**平台**：[[stereoseq_dna_nanoball_spatial]]。
- **参数备忘**：空间 kNN = 8、表达 kNN = 30、并图、Leiden；bin50（全胚胎）/ bin20（E15.5 端脑）。
- **使用界限**：本页是**方法卡**，不是 `cell_identity`；由该方法得到的簇名（如"cortical plate cluster"）在跨研究引用前须注明是本方法的域读法。