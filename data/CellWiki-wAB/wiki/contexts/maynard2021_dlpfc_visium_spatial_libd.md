---
id: maynard2021_dlpfc_visium_spatial_libd
type: context
title: Human DLPFC 10x Visium Spatial Transcriptomics Cohort (Maynard 2021; 12 sections, 3 donors, 47,681 spots, spatialLIBD)
species: Homo sapiens
tissue: Dorsolateral Prefrontal Cortex
uberon_id: UBERON:0009834
aliases: [DLPFC Visium, spatialLIBD DLPFC, Maynard 2021 DLPFC, Human DLPFC BA46 Visium]
conditions: [normal, spatial_replicate, adjacent_serial_section]
---

# Human DLPFC 10x Visium Spatial Transcriptomics Cohort

> 成人**死后**背外侧前额叶皮层（DLPFC，Brodmann area 46）的 10x Genomics Visium 全转录组空间图谱：**3 名神经正常供体 × 2 个“空间重复”（spatial replicate）/供体 = 12 张切片，47,681 个 spot**，每张切片垂直于软膜面切取，覆盖 **L1–L6 + 白质（WM）** 全层。该队列是 [[spatial_libd_annotated_reference]] 的底层数据，并作为 Hodge MTG、Mathys BA10、Velmeshev ASD snRNA-seq 与本库 DLPFC snRNA-seq 的**空间配准参照系**[r1]。

## Spatial Compartments

- **Laminar axis（皮层分层）**: 垂直于软膜面的六层结构 L1 → L2 → L3 → L4 → L5 → L6，最内侧接 **WM**；这是全片转录组方差的**第一主成分**（灰质 vs 白质）[r1]
- **L1 / 分子层**: 细胞最稀疏、**神经纤维网（neuropil）与线粒体信号最富集**；33.4% 的 spot 无细胞体、21.7% 仅 1 个细胞体[r1]
- **WM / 白质**: 细胞密度最高、少突胶质谱系占优；仅 3.9% 零细胞 spot、5.9% 单细胞 spot；同时是层间 DEG 最多的区室（9,124 DEGs）[r1]
- **Neuropil 区室**: 全片 **9.7% 的 spot 不含任何细胞体**，属纯神经纤维网 spot，富集**突触末梢偏好基因**（ρ=0.38, p=1.9×10⁻³⁰），见 [[visium_neuropil_spot_synaptic_enrichment]][r1]
- **Spatial replicate 结构**: 每位供体 2 张**相邻 10 µm 连续切片**为一对；第二对位于第一对**后侧 300 µm**，用于评估技术重复性[r1]

## Cell Roster

### normal（成体 DLPFC，L1–L6 + WM）

> 本 cohort 为 **spot 层**数据（55 µm），spot 是**细胞混合体**（均值 3.3 细胞/spot，IQR 1–4），并非单细胞；下表的细胞身份由**层富集 DEG 配准**与外部 snRNA-seq 注册给出，非 spot 自身解析（见 [[spatial_spot_mixture_caveat]]）[r1]。

- **Excitatory（分层梯度明显）**: [[dlpfc_laminar_excitatory_layer_gradient]] —— 上颗粒层（L2/L3）与深颗粒层（L5/L6）两段构成主要层向梯度；兴奋性神经元的**层间多样性高于抑制性**[r1]
- **Inhibitory（层间多样性较低）**: 抑制性亚型在空间上分布更弥散，层富集程度弱于兴奋性；非层向的空间可变基因如 `NPY` 标记散在内神经元[r1]
- **Astrocyte**: 空间注册偏向 **L1**（Mathys BA10、Velmeshev ASD 两套外部 snRNA-seq 一致）[r1]
- **Oligodendrocyte**: 空间注册偏向 **WM**，与白质 DEG 数最大一致[r1]
- **Microglia / OPC / Pericyte / Endothelial**: 空间注册落于 **L1 + WM** 两端[r1]

### spatial replicate / 相邻连续切片（technical）

- 同一供体的两张相邻（10 µm）切片之间，层富集 DEG **高度一致**，说明层向表达差异不是切片级技术噪声[r1]
- 跨供体的第三维（3D）配准受**皮层脑回（gyri）** 走向影响，见 [[guiding_spots_layer_annotation]] 与对应 caveat[r1]

## Annotation Pitfalls

- **spot ≠ 细胞**：55 µm spot 均值 3.3 细胞（15.0% 单细胞体 spot、9.7% 纯 neuropil spot）。将 spot 级丰度直接读成“某细胞类型的表达”会引入混合误差；细胞类型特异丰度须谨慎解读，详见 [[spatial_spot_mixture_caveat]][r1]。
- **层注释是“引导式手工注释”**：金标准层标签由**层富集 DEG 签名引导**人工标注得到，而非独立组织学标注；用该金标准评估聚类的方法学基准因此部分**循环**，见 [[guiding_spots_layer_annotation]]、[[spatially_variable_genes_and_layer_clustering_benchmark]][r1]。
- **经典层 marker 的复用风险**：仅 **59.5%** 的既有已发表层向 marker 在本队列达到 FDR<0.05；`BCL11B`（经典 L5）层向信号弱/缺失 —— 不可直接把啮齿类/灵长类或发育期 marker 面板跨物种、跨脑区、跨发育阶段搬运[r1]。参见 [[dlpfc_laminar_marker_panel_visium_smfish]]。
- **L3 的“贫信息”假象**：L3 是层特异 DEG 最少的层（183 DEGs），而 WM 最多（9,124 DEGs）；跨层统计功效极不均衡，L3 的“低 DEG”不等于生物学上的层间均一[r1]。
- **读段构成的模态偏置**：本队列 **83.3% exon 比对（成熟 mRNA 富集）**，与 snRNA-seq 的 intron 富集相反；因此**胞浆/神经纤维网/突触末梢转录本在 Visium 可见、在核图谱不可见**，反之核内 lncRNA/内含子在核图谱更稳，见 [[nuclear_vs_cellular_read_composition]][r1]。
- **无脂褐素自发荧光干扰**：与成像型空间方法不同，Visium 为**捕获式 barcoding**，不受成人脑脂褐素自发荧光影响[r1]。
- **切片方向依赖**：切片须**垂直于软膜面**才可得层向梯度；斜切会把层边界抹平，进而压低层富集 DEG 与聚类 ARI[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **样本与规模**：12 张切片 / 3 名神经正常供体 / 47,681 spots；median **291.1M reads/sample**；spot 均值 **3,462 UMI / 1,734 genes**；**83.3% exon 比对**[r1]。
- **细胞构成定量**：55 µm spot 均值 **3.3 细胞/spot**（IQR 1–4）；**15.0%** 单细胞体 spot；**9.7%** 无细胞体 neuropil spot[r1]。
- **差分表达规模**：47,681 spot 伪批量（pseudo-bulk）为 **76 个层聚合谱**（12 切片 × (L1–L6 + WM)）后以**线性混合效应模型**建模 —— 跨层 ANOVA 得 **10,633 DEGs（47.6%）**，去 WM 后 **8,581（38.4%）**；含 WM 的 7 级分层（含 WM）FDR<0.05。
- **层 vs 其余（enrichment model）**：WM 9,124 DEGs（最多）→ L3 183（最少）；成对对照 WM vs L3 = 8,500 DEGs，L4 vs L5 = 292 DEGs。模型细节见 [[layer_enrichment_de_linear_mixed_model]]。
- **临床基因集层富集**：SFARI ASD 风险基因 L2（OR=2.74, p=6.0×10⁻²¹）/L5（OR=2.1）/L6（OR=2.7）；de novo ASD（102）L2/L5；ASD-dominant-trait（53）L5（OR=4.9）；NDD（49）L2（OR=4.5）。SCZD/BPD 遗传力与风险叠加 L2/L5。方法学见 [[cortical_gene_set_layer_enrichment_approach]]，结果见 [[asd_sczd_gene_set_laminar_enrichment]]。
- **空间配准**：同一 enrichment-model 统计把 Hodge MTG、Mathys BA10（70,634 nuclei）、Velmeshev ASD（104,559 nuclei）与本队列自产 DLPFC snRNA-seq（**5,231 nuclei / 2 供体 / 30 簇**）注册到 Visium 层上，见 [[snrna_spatial_registration_enrichment_model]]。
- **资源**：http://research.libd.org/spatialLIBD —— spot 级浏览、手工层注释、层向差异表达、基因集富集与外部核数据的空间注册，见 [[spatial_libd_annotated_reference]]。
- **相关 assay 页**：[[visium_spatial]]（平台偏置卡）、[[smfish]]（层 marker 的 RNAscope 正交验证）。
- **仅有 neurotypical 供体**：本 cohort 无疾病样本，临床比较全部通过**基因集富集**（而非病例-对照）实现[r1]。
- **待补**：跨供体 3D 层配准与脑回曲率校正的标准化流程尚未在库内建页。