---
id: stereoseq_dna_nanoball_spatial
type: assay
title: Stereo-seq — DNA Nanoball (DNB) Patterned-Array Spatial Transcriptomics (~220 nm spots, 500–715 nm pitch, random 4^25 CID barcode pool)
modality: spatial
aliases: [Stereo-seq, STOmics, Spatial Enhanced Resolution Omics-sequencing, DNB patterned array, DNA nanoball spatial transcriptomics]
---

# Stereo-seq — DNA Nanoball (DNB) Patterned-Array Spatial Transcriptomics

> Chen et al. 2022 的**平台原始文献**：以光刻制备的 **DNA 纳米球（DNB）图案阵列**实现 **亚细胞级 spot（~220 nm 直径）+ 500–715 nm 中心间距**的全转录组原位捕获，通过 **bin1–bin140 的 DNB×DNB 聚合**在"分辨率"与"灵敏度"之间连续可调。MOSTA 小鼠器官发生图谱（[[mosta_mouse_organogenesis_stereoseq_chen2022]]）即建立在其上。

## Detection Biases

- **spot 尺度 ≈ 亚细胞，但 bin 尺度决定一切**：单 DNB 直径 ~220 nm、间距 500–715 nm（**up to ~400 spots / 100 µm²**），但单个 DNB 的捕获量极低；**实际分析单元是聚合 bin**（bin20 ≈ 14 µm、bin50 ≈ 36 µm、bin140 ≈ 100 µm）。因此"分辨率"是**用户选择的分析参数**，不是固定的平台属性[r1]（见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]）
- **聚合造成的多细胞混合**：bin50（36 µm）覆盖**多个细胞**，其表达谱是**组织域混合谱**；bin 级"身份"= **domain-level**，**不得**作 single-cell identity 读出[r1]
- **barcode 解码架构**：捕获寡核苷酸 = **CID（coordinate identity barcode）+ UMI + poly(T)**；CID 取自**随机 4²⁵ 条形码池**（随机序列而非"芯片上每 spot 一个已知坐标"的预设阵列），因此坐标需**由测序解码后反推**，解码错误/低质量 DNB 需过滤——这是与预定义阵列（Visium 类）与传统 bead 阵列（Slide-seq 类）的核心架构差异[r1]
- **仅 RNA 通道**：无配对蛋白/染色质读出；形态学只能靠**核酸染料（ssDNA）染色**的可视化图像，**不是 H&E、也不是抗体信号**[r1]
- **3′ poly(A) 捕获**：基于 poly(T) 的 3′ 捕获，**无异构体/剪接分辨**；短基因与低复杂度转录本系统性低检（与 droplet 3′ 同类偏置）[r1]
- **intronic reads ~ >10%**：约 **>10% 读段为内含子**，使 **RNA velocity 可在空间数据上运行**（Dynamo）；但这也意味着"内含子比例"依赖组织类型与切片质量，跨样本比较前须统一口径[r1]
- **组织贴附/渗透**：10 µm 冰冻切片直接贴于阵列上原位透化 —— 胞浆 RNA 可横向扩散（与 [[visium_spatial]] 同类的 lateral diffusion 风险），边界模糊；组织折叠与切片脱落需排除[r1]

## QC & Artifact Signals

- **每 bin 的 UMI/基因数随 bin 尺度单调上升**（小鼠嗅球）：**~69 UMI/bin3（2 µm）→ ~1,450 UMI/bin14（10 µm）→ ~133,776 UMI/bin140（100 µm）**[r1] —— 引用灵敏度时必须**同时给出 bin 尺度**，否则数值无意义
- **MOSTA 全胚胎 bin50 水平**：检出基因 **1,088（E12.5，最低）– 3,153（E11.5，最高）**；UMI **3,473（E13.5）– 10,939（E11.5）**[r1]
- **低 UMI bin（ambient/背景）**：边缘与无组织区须按 UMI 密度剔除；与 ssDNA 染色图像上"无组织"区域对照可识别固有无细胞背景[r1]
- **高 UMI / 低基因数 bin** = 单一高表达转录本主导（如红细胞/心肌），属**生物学偏斜**，不应作质量差剔除[r1]
- **解码失败**：CID 解码不可靠的 DNB 表现为低质量坐标；须以解码质量阈值与坐标一致性检查（与 [[slideseqv2_spatial]] 的 barcode-decoding 检查同类逻辑）[r1]
- **bin1 层噪声**：bin1（单 DNB）绝大多数为 0/1 计数，**任何 bin1 级统计都须先聚合**；bin1 只用于超分辨定位与 DNB 质量诊断[r1]
- **多细胞混合导致的"共表达"伪影**：bin50 中 `geneA+ geneB+` 的共表达常来自**两群细胞的邻接**，不是单细胞共表达；跨谱系共定位结论须以"域级共定位"表述[r1]

## Cross-modal Alignment

- **vs [[slideseqv2_spatial]]（10 µm bead）**：本平台通过 bin 聚合可达同等或更高灵敏度，且**spot 尺度可缩到亚细胞（~220 nm）+ bin 可调**；Slide-seqV2 为固定 ~10 µm bead（E12.5 全胚胎中位 ≈550 UMI/bead），Stereo-seq 在其 10 µm 等效尺度（bin14）报告 **~1,450 UMI** —— 约 2.6 倍（**不同组织/物种，跨研究对照，非同片 benchmark**）[r1]
- **vs Seq-Scope**：本平台报告 **~1,450 UMI/10 µm** vs Seq-Scope **~848 UMI/10 µm**[r1]
- **vs DBiT-seq**：E10.5 全胚胎上报告 **7,386 vs 902 spots**（面积覆盖与灵敏度双优）[r1]
- **vs HDST**：报告优于 HDST（同类 2 µm 级阵列）的转录本/feature 产量[r1]
- **vs [[visium_spatial]]（55 µm spot）**：Stereo-seq 的分析尺度可下探到 10–14 µm（bin14–bin20），而 Visium 固定 55 µm 需去卷积；但 Visium FFPE 的**探针面板**（靶向、可跨归档样本）与 Stereo-seq 的**poly(A) 全转录组 + 新鲜冰冻**是两条互不可替代的路线[r1]
- **与 scRNA-seq 的桥**：本平台 bin 级数据需经 **label transfer / 去卷积**（MOSTA 用 SPOTlight 映射到 Di Bella 等皮层 scRNA 参考）才能得到"细胞类型"语义；bin 级信号本身不含细胞边界[r1]
- **跨模态解耦注意**：Stereo-seq 无蛋白层，故其 `+gene` 一律是**转录本**证据；与 CITE-seq/FACS 的蛋白阳性不可互替[r1]

## References

- [r1] Chen, A., Liao, S., Cheng, M., Ma, K., Wu, L., Lai, Y., ... & Wang, J. (2022). Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays. Cell, 185(10), 1777-1792. 10.1016/j.cell.2022.04.003 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **下游宿主图谱**：[[mosta_mouse_organogenesis_stereoseq_chen2022]]（E9.5–E16.5，14 张矢状切片，616,125 个 bin50）。
- **配套分析**：[[spatially_constrained_leiden_stereoseq_clustering]]（聚类）；Hotspot 模块见 [[hotspot_spatial_autocorrelation_gene_modules_developing]]；regulon 见 [[tissue_regulon_modules_410_regulons_gata4_gata1_sox2_dlx6_foxa2_hnf4a]]；bin 尺度权衡见 [[stereoseq_binning_resolution_sensitivity_tradeoff]]。
- **benchmark 口径提醒**：上文 Seq-Scope / DBiT-seq / HDST / Slide-seqV2 对比均为**原文报告值**，跨组织、跨时点、跨平台的间接对照，**不是同一张切片上的对照实验**；引用时须标注"原文 benchmark 声称"。
- PDF / protocol / 代码见原文 Data & Code Availability（Stereo-seq 数据处理与可视化流程同源）。