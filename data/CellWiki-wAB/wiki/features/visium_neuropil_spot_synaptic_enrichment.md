---
id: visium_neuropil_spot_synaptic_enrichment
type: feature
feature_kind: spatial_niche
title: Neuropil Spot Compartment & Synaptic-Terminal Transcript Enrichment (9.7% of spots; ρ=0.38, p=1.9e-30)
aliases: [Neuropil spots, Neuropil-only spots, Synaptic-terminal gene enrichment, Zero-cell-body spots, Neuropil compartment DLPFC]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Neuropil Spot Compartment & Synaptic-Terminal Transcript Enrichment

> 在成人 DLPFC 的 Visium 数据中，**9.7% 的 spot 不含任何细胞体**（纯**神经纤维网 / neuropil** spot），且这些 spot 显著富集**突触末梢偏好基因**（**ρ=0.38, p=1.9×10⁻³⁰**）。这是**捕获式空间转录组独有**的区室证据：它记录的是轴突、树突与突触末梢的**胞浆转录本**，而基于细胞核的 snRNA-seq **在原理上看不到**[r1]。

## Composition / Mapping

- **定义**：将 H&E 形态学的细胞体位置与 Visium spot 对齐后分层 —— 均值 **3.3 细胞/spot**（IQR 1–4）；**15.0%** spot 恰含 1 个细胞体；**9.7%** spot **无细胞体**[r1]
- **突触末梢富集**：neuropil spot 与“突触末梢偏好基因”评分的相关为 **ρ=0.38（p=1.9×10⁻³⁰）** —— 说明无细胞体 spot 并非“空捕获”，而是**富集突触末端转录本**的独立区室[r1]
- **层分布**：**L1（分子层）是全片神经纤维网 spot 与线粒体信号最富集的层**（33.4% spot 无细胞体、21.7% 仅 1 个细胞体）；**WM 最致密**（仅 3.9% 零细胞 spot、5.9% 单细胞 spot）[r1]
- **读段背景**：本队列 **83.3% 为 exon 比对**（成熟 mRNA 富集），即 neuropil spot 测到的是**已剪接的成熟胞浆 mRNA**，与核内新生转录本截然不同[r1]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 唯一能直接给出该区室的模态 —— 55 µm spot 覆盖细胞间 neuropil，捕获轴突/树突/突触末梢 mRNA[r1]。
- **RNA（snRNA-seq / 单核图谱）**: **结构性缺失** —— 核制备洗去胞浆，突触末梢转录本不在核内；因此 neuropil 富集基因在核图谱中**系统性欠采样**，不是“不表达”而是“采集不到”[r1]。参见 [[nuclear_vs_cellular_read_composition]]。
- **成像型空间方法**: 以细胞分割为前提的靶向原位方法同样偏向细胞体内转录本，对无细胞体区室覆盖有限；本队列的捕获式设计反而是**优势**。
- **代价（另一侧）**: spot 是**细胞混合体**，因此本区室证据与细胞类型特异丰度不可同时成立，见 [[spatial_spot_mixture_caveat]]。

## Specificity & Pitfalls

- **不要把 neuropil spot 当低质量 spot 剔除**：9.7% 的无细胞体 spot 是**有生物学信息的区室**（突触末梢富集），在 QC 时按“低 UMI/无细胞”一律丢弃会系统性抹掉突触区室；判读须结合 H&E 形态而非仅 UMI 阈值[r1]。
- **相关不是因果方向**：ρ=0.38 是**评分-评分相关**，不能推断“突触末梢转录本导致 neuropil spot 形成”；仅支持“无细胞体 spot 富集该程序”。
- **与 L1 的混淆**：L1 既是 neuropil 最富的层，也是线粒体信号最富的层；把 L1 的高线粒体 spot 解读为“受损细胞”是错误的 —— 更可能是 neuropil/突起切片所致[r1]。
- **疾病风险相关性 ≠ 本队列内病例对照证据**：本 cohort 全为 neurotypical 供体；把 neuropil 区室与 SCZD/ASD 突触风险联系起来的论证来自**基因集层富集**，见 [[neuropil_synaptic_compartment_risk]] 与 [[asd_sczd_gene_set_laminar_enrichment]][r1]。
- **模态互补而非替代**：不能用 Visium 的 neuropil 结果去否证核图谱的阴性结论，反之亦然；两者测量的是**不同亚细胞区室**[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **相关**：[[neuropil_synaptic_compartment_risk]]（把该区室与精神疾病遗传风险连起来）、[[spatial_spot_mixture_caveat]]（spot 混合的另一面）、[[nuclear_vs_cellular_read_composition]]（exon 83.3% vs intron 41.8% 的模态对照）。
- **平台层**：[[visium_spatial]] 已记录 Maynard 2021 的 Visium 应用与无脂褐素自发荧光优势。
- **待补**：neuropil spot 的**亚层细分**（如 L1 内软膜下 vs 深部）与突触前后标志分相（`SLC17A7` vs `GAD1/GAD2` 极性）尚未在库内建页。