---
id: scrna_high_throughput_qrtpcr
type: assay
title: Single-Cell High-Throughput qRT-PCR (Microfluidic Array, 96-Gene Panel)
modality: rna
aliases: [single-cell multiplex qRT-PCR, microfluidic single-cell qRT-PCR, BioMark single-cell qPCR, sc-qRT-PCR]
---

# Single-Cell High-Throughput qRT-PCR (Microfluidic Array, 96-Gene Panel)

> 用微流控阵列对**单个细胞并行定量预设的 ~96 个转录本**（每个转录本由特异性引物对扩增，读数为 −Cp 的 `Log2Ex` 变换），适用于"低通量基因数 × 高灵敏度定量"的场景；代价是**面板外基因不可回填**且**解离抹除空间信息**。

## Detection Biases

- **靶向面板、非全转录组**：只有预置引物的基因有读出；本研究中 96 基因面板 = 92 个信息基因 + 参考基因（*Actb*、*Gapdh*、*Egfp*）+ 非耳阴性对照 *Pax6*；其中 85 个用于 biclustering（另 8 个仅 <5 个细胞检出被剔除）[r1]。
- **高灵敏度、宽动态范围**：单细胞裂解后经预扩增再上芯片，低丰度转录本（如 *Brip1*）比 10x 3' 短读长更易检出；但**扩增效率与引物效率相关**，跨基因的绝对量不可直接比较，只能在同一基因的细胞间比较[r1]。
- **未检出置零**：低于检出限的转录本在相关性分析中被**下限定为 0**；这会**系统性放大"共同缺失"相关**，使共表达网络与双聚类的簇内一致性偏高[r1]。
- **参考基因作为归一化与质控**：本次以 *Actb*/*Gapdh*/*Egfp* 作参考；QC 剔除 384 个分选细胞中的 2 个[r1]。
- **无空间信息**：组织酶解/解离后分选（FACS），**原有空间位置被完全破坏**；所有"域"结论必须由表达协方差计算反演（见 [[otic_octant_spatial_signaling_map]]）[r1]。

## QC & Artifact Signals

- **参考基因崩陷**：*Actb*/*Gapdh* 过低提示裂解失败或空液滴；三者整体漂移提示预扩增效率问题[r1]。
- **非耳对照泄漏**：面板纳入 *Pax6* 作为**非耳阴性对照**；分选后仍见 *Pax6* 阳性信号提示非耳组织污染或环境 RNA 污染[r1]。
- **报告基因通道**：*Egfp* 用于确认 *Pax2-Cre* 驱动的 mEGFP 报告细胞身份（与 mTomato(−) 结合完成门控）；*Egfp* 过低的细胞可能为误选或转录本丢失[r1]。
- **低检出基因剔除**：<5 个细胞检出即从聚类中剔除（本次 8 个基因），这是针对零下限伪影的必要步骤，但会**移除稀有状态标志**（如极罕见的区域化基因）[r1]。
- **样本规模与自由度**：382 细胞 × 96 基因 ≈ 36,800 次测量；单细胞 qRT-PCR 的细胞数是**分选决定的**，不是测序深度决定的，扩样无法弥补面板缺失[r1]。

## Cross-modal Alignment

- **与 scRNA-seq 换算**：单细胞 qRT-PCR 的 `Log2Ex` 与 scRNA-seq 的归一化 UMI 不是线性关系；跨平台比较应以**同一基因内的细胞间排序/阳性比例**（如 *Neurog1* 93.3% → 50.0%）为主，而非绝对量[r1]。
- **与原位/空间数据换算**：本方案不产生坐标；空间验证须外接原位杂交/HCR 或空间转录组，且投影坐标须先于解剖坐标锚定（*Oc90* 背侧、*Gbx2* 内侧）[r1]。
- **下游分析链**：Pearson 相关 → [[biclustering_bipartite_spectral]]（二分谱图划分 + 单链层次聚类）→ Girvan–Newman 共表达网络社区 → PCA（PC1 成熟向量）[r1]。
- **与 snRNA-seq 差异**：本方案测的是**胞浆 + 核**的已剪接/未剪接混合扩增产物，不存在 snRNA-seq 的核内富集偏置（见 [[snrna_seq]]），但同样受细胞解离应激影响。

## References

- [r1] Durruthy-Durruthy, R., Gottlieb, A., Hartman, B. H., Benner, C. W., Faridi, R., Wu, H., ... & Heller, S. (2014). Reconstruction of the mouse otocyst and early neuroblast lineage at single-cell resolution. Cell, 157(4), 964-978. 10.1016/j.cell.2014.03.036 | year: 2014 | if: 45.5 | weight: 39.5

## Notes

- 面板构建三轴：文献 curated 耳囊/神经母细胞 marker、芯片候选基因（见 [[otic_microarray_candidate_panel]]）、五条信号通路（Fgf/Shh/Notch/Wnt/Tgfβ）的配体-受体-效应子-拮抗子全覆盖。
- 上下文应用见 [[mouse_e10_5_otocyst_development]]；成熟程序读出见 [[neuroblast_maturation_competence_shutoff]]。
- 方法学局限（作者自陈）：解离破坏空间信息、零下限放大共缺失相关、面板不可扩展。