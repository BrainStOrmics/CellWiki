---
id: spatially_variable_genes_and_layer_clustering_benchmark
type: feature
feature_kind: program
title: Spatially Variable Gene (SVG) Clustering Benchmark (semi-supervised > unsupervised HVG/SVG > marker-based; x,y coordinates improve ARI)
aliases: [SVG clustering benchmark, DLPFC layer clustering benchmark, ARI benchmark Visium, Layer clustering comparison]
modalities: [spatial, rna]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# Spatially Variable Gene (SVG) Clustering Benchmark (DLPFC Layers)

> 在**不给手工层标签**的前提下，把 DLPFC 的 Visium spot 聚成皮层各层，并用手工层注释作金标准比较 **ARI**。排名：**半监督（层富集 DEG 引导）> 无监督（HVG 最好，SVG 相当）> 既有 marker 集合（Zeng et al.）**；在每种方法中**加入 spot 的 x,y 空间坐标都一致但中等地提升 ARI**[r1]。

## Composition / Mapping

- **金标准**：手工层注释（由层富集 DEG 签名引导），见 [[guiding_spots_layer_annotation]][r1]
- **三类方法学路线**[r1]:
  1. **半监督**：以层富集 DEG 作为引导特征做聚类 —— ARI 最高
  2. **无监督**：HVG（高变基因）表现最好，**SVG（空间可变基因）与之相当**
  3. **既有 marker 集合**：直接用已发表层向 marker（Zeng et al. 面板）聚类 —— ARI 最低
- **空间坐标的作用**：把 spot 的 **x,y 坐标**并入特征后，**所有方法**的 ARI 都一致提升（幅度中等）[r1]
- **非层向 SVG 的解读**：SVG 同时捕获**非层向**的空间模式 —— `HBB`（混入的血细胞/血红蛋白）、`IGKC`（免疫球蛋白）、`NPY`（抑制性中间神经元神经肽）[r1]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 基准的原生模态；spot 级聚类是“无注释条件下”层注释的可行替代路线[r1]。
- **RNA（snRNA-seq 簇）**: 金标准层标签与核图谱的层注册是两条独立路线（见 [[snrna_spatial_registration_enrichment_model]]）；二者若一致可互证，但两者都引用同一 Visium 层谱，**非完全独立**[r1]。
- **既有 marker 面板**: 用 [[dlpfc_laminar_marker_panel_visium_smfish]] 类面板做聚类在本基准中**表现最差** —— 与本队列仅 59.5% 既有 marker 可复现互为呼应[r1]。

## Specificity & Pitfalls

- **半监督优势部分循环**：引导特征来自层富集 DEG，而金标准也由这些 DEG 引导标注，因此“半监督 > 无监督”的差距被**高估**[r1]。公平比较应看**无监督 HVG/SVG 与半监督的差距是否可接受**（本研究中二者接近）。
- **SVG ≠ 层 marker**：非层向 SVG（`HBB`、`IGKC`、`NPY`）捕捉的是血细胞污染、免疫球蛋白与中间神经元分布，若把全部 SVG 都当层向特征，会把非层向模式混进层聚类[r1]。
- **ARI 是层粒度的度量**：ARI 只评价“层是否分开”，不评价**层内细胞类型**或 **neuropil 区室**（9.7% 无细胞体 spot）的解析[r1]。
- **x,y 提升有限**：空间坐标虽一致提升 ARI，但幅度中等；坐标提供的是几何先验而非替代转录特征[r1]。
- **脑回（gyri）与 3D 配准**：皮层脑回使切片方向在切片间不一致，**跨供体的 3D 层配准**困难；本基准的 ARI 提升结论**限于同一供体/切片内**[r1]。
- **spot 混合体的天花板**：55 µm spot（均值 3.3 细胞）内含多种细胞类型，聚类得到的是**层组成**而非细胞类型边界，见 [[spatial_spot_mixture_caveat]]。
- **不构成“聚类方法通用排名”**：结论依赖本队列（成人 DLPFC，层结构强、12 切片、3 供体）与 ARI 度量；不可直接外推到无层结构或高异质性组织[r1]。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **相关**：[[guiding_spots_layer_annotation]]、[[dlpfc_laminar_marker_panel_visium_smfish]]、[[layer_enrichment_de_linear_mixed_model]]、[[spatial_libd_annotated_reference]]。
- **待补**：具体的 ARI 数值、HVG/SVG 的数量阈值与聚类算法（如 BayesSpace / Louvain）参数未在本页展开；精确复现应以 spatialLIBD 的分析代码为准。