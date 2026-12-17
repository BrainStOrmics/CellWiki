---
id: layer_enrichment_de_linear_mixed_model
type: feature
feature_kind: program
title: Laminar Layer-Enrichment Differential Expression Model (linear mixed-effects; 76 pseudo-bulked layer profiles; 10,633 DEGs)
aliases: [Layer enrichment model, Laminar DE linear mixed model, Layer-vs-rest enrichment, Pseudo-bulked laminar profiles, 76 layer profiles model]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Laminar Layer-Enrichment Differential Expression Model

> 把 **47,681 个 spot 伪批量（pseudo-bulk）聚合为 76 个“层聚合谱”（12 切片 × [L1–L6 + WM]）**，再用**线性混合效应模型**做层向差异表达的统计框架。它给出三类结果：① 跨层 ANOVA；② **层 vs 其余**（enrichment model，本研究主用）；③ 成对层对照。同一统计量还被复用于**把外部 snRNA-seq 簇注册到 Visium 层**（见 [[snrna_spatial_registration_enrichment_model]]）[r1]。

## Composition / Mapping

- **输入设计**：12 切片 × 7 区室（L1–L6 + WM）= **76 个层聚合谱**；混合效应把**供体/切片**作为随机效应，层作为固定效应[r1]
- **跨层 ANOVA**：**10,633 DEGs（47.6%）**；**剔除 WM 后 8,581（38.4%）**（FDR<0.05）[r1]
- **Enrichment model（一层 vs 其余各层）**: **WM 9,124 DEGs（最多）**；**L3 183 DEGs（最少）** —— 层间统计功效**极不均衡**[r1]
- **成对层对照**: WM vs L3 = **8,500 DEGs**（最大）；**L4 vs L5 = 292 DEGs**（最小）[r1]
- **方差结构**：**层向（灰质 vs 白质）是全片转录组方差的第一主成分**；**空间重复（spatial replicate）之间高度一致**，说明层向信号不是切片级噪声[r1]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 模型的原生模态；spot 级计数先聚合再建模，避免 spot 级零膨胀与混合误差[r1]。
- **RNA（snRNA-seq 图谱）**: **层富集统计量被复用为“注册统计量”** —— 把核簇的表达谱投影到 76 个层谱上，得到簇→层的 enrichment p 值。据此注册 Hodge MTG、Mathys BA10、Velmeshev ASD 与本队列自产 DLPFC snRNA-seq（5,231 nuclei），共同构成 [[spatial_libd_annotated_reference]] 的配准层[r1]。
- **RNA（cluster 层注释）**: 层富集 DEG 又被反用于**引导手工层注释**（见 [[guiding_spots_layer_annotation]]），因此“金标准”与“模型输出”部分同源。
- **基因集层富集**: 同一层聚合谱可对任意临床基因集做 OR/p 检验，见 [[cortical_gene_set_layer_enrichment_approach]]。

## Specificity & Pitfalls

- **循环性风险**：层富集 DEG 既用于引导手工层注释、又用于评估聚类 ARI，因此方法学基准存在**部分循环**；比较时应同时报告不依赖注释的 SVG/HVG 基线，见 [[spatially_variable_genes_and_layer_clustering_benchmark]][r1]。
- **DEG 数不是层“差异性”的生物学度量**：WM 的 9,124 vs L3 的 183 主要由**细胞密度与组成差异**（WM 几乎全为少突胶质谱系；L3 与相邻层组成相近）驱动，不代表 L3 “表达上均匀”[r1]。
- **伪批量的代价**：把 spot 聚合成层谱会抹掉**层内异质性**与**neuropil 区室**（9.7% 无细胞体 spot）的信息；要问层内亚结构须回到 spot 级分析[r1]。
- **混合效应不可省**：3 名供体 × 2 空间重复的设计下，把 spot 当独立样本会**极大高估自由度**、制造假阳性层 DEG；随机效应项是此设计的必需项[r1]。
- **跨区室不可比**：本模型的 DEG 是**spot 混合体**层面的层向差异，不能直接读成“某细胞类型在某层高”；细胞类型归属需外部核数据注册，见 [[spatial_spot_mixture_caveat]]。
- **仅在 neurotypical 供体上建立**：层向基线来自 3 名神经正常供体；疾病推断走的是基因集富集而非病例-对照 DE[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **下游消费者**：[[dlpfc_laminar_marker_panel_visium_smfish]]（层 marker 由此发现）、[[asd_sczd_gene_set_laminar_enrichment]]（临床基因集层富集）、[[snrna_spatial_registration_enrichment_model]]（注册统计量）、[[guiding_spots_layer_annotation]]、[[spatial_libd_annotated_reference]]。
- **待补**：模型的**随机效应明细（供体 vs 切片 vs 300 µm 后侧对）与协变量项**未在本页展开；如需复现应以 spatialLIBD 的 R 包流程为准。