---
id: snrna_spatial_registration_enrichment_model
type: feature
feature_kind: program
title: snRNA-seq-to-Visium Spatial Registration (enrichment-model mapping of nuclei clusters onto cortical layers)
aliases: [Spatial registration of snRNA-seq, Layer registration enrichment model, Nuclei cluster to layer mapping, Cross-atlas spatial registration]
modalities: [rna, spatial]
key_cells: [dlpfc_laminar_excitatory_layer_gradient]
---

# snRNA-seq-to-Visium Spatial Registration

> 用 Visium 的**层富集统计量作为配准统计量**：把任意独立单核（snRNA-seq）簇的表达谱投影到 DLPFC 的 76 个层聚合谱（L1–L6 + WM）上，得到“簇 → 层”的富集 p 值。这一“注册层”让**没有空间信息的核图谱**获得**层坐标**，是 [[spatial_libd_annotated_reference]] 的框架底座[r1]。

## Composition / Mapping

- **注册统计量**：与 [[layer_enrichment_de_linear_mixed_model]] 的 **enrichment model（一层 vs 其余）**同源；输出为“簇-层”富集显著性与偏好层[r1]
- **Hodge et al. 层解剖 NeuN+ MTG snRNA-seq**：Visium 层 DEG 与核簇的**层来源高度一致**，验证了统计量的外部效度[r1]
- **自产 DLPFC snRNA-seq（5,231 nuclei / 2 供体 / 30 簇 / 7 大类）**：兴奋性与抑制性亚类均可分辨**上颗粒层 vs 深颗粒层**；胶质注册到 **WM**[r1]
- **Mathys et al. BA10（48 供体 / 70,634 nuclei / 44 簇）**：少突胶质亚型 → **WM**；星形胶质亚型 → **L1**；**小胶质 / OPC / 周细胞 / 内皮 → L1 + WM**；兴奋性神经元的层多样性**大于**抑制性（L2/L3、L4、L5、L6）[r1]
  - **AD 相关兴奋性亚类 Ex2 / Ex4 / Ex6 优先定位于上层（L2/L3）** —— 与既往**连续切片**的分配（Ex4/Ex6 归深层、Ex2 无富集）**直接冲突**[r1]
- **Velmeshev et al. ASD（104,559 nuclei / PFC+ACC / 41 样本 / 31 供体 / 17 簇）**：少突胶质 → **WM**；星形胶质 → **L1**；被注释为 **“L4” 的兴奋性神经元更可能实际对应 L5**；抑制性亚型空间分布更分散、兴奋性层富集更强[r1]

## Cross-modal Behavior

- **Spatial（[[visium_spatial]]）**: 提供**层定义与层谱**（76 个伪批量谱）；注册的本质是把核簇“读”到这张层坐标系上[r1]。
- **RNA（snRNA-seq）**: 核图谱提供**细胞类型分辨率**，但无空间坐标；注册把两者拼接为“细胞类型 × 层”的联合注释[r1]。
- **代价与互补**：核数据**丢弃胞浆/神经纤维网转录本**（与 Visium 83.3% exon 富集的胞浆侧互补，见 [[nuclear_vs_cellular_read_composition]]）；纯 neuropil 区室（9.7% spot）在核图谱中无对应物，见 [[visium_neuropil_spot_synaptic_enrichment]]。
- **跨图谱可比性**：BA10 与 MTG 的外部核簇能注册到 BA46 的层谱上，说明**层向转录程序跨脑区共享**；但共享的是“层”，不是细胞类型一一对应。

## Specificity & Pitfalls

- **注册到“层”而非“细胞类型”**：注册结果是簇的**层偏好**，不是该簇在层内的**细胞密度**；不能用富集 p 值反推比例[r1]。
- **与既往层分配冲突时双保留**：Mathys Ex2/Ex4/Ex6 的**上颗粒层（L2/L3）**注册与既往连续切片分配（Ex4/Ex6 深、Ex2 未富集）矛盾；Velmeshev 的 **“L4”→ L5** 亦与作者原注释不一致。两说并存，**不得**用注册结果静默改写原注释；消解需独立原位验证（见下文），已登记于 `contradictions.md`[r1]。
- **原注释的层标签不可当作真值**：注册显示原论文的“L4”标签可能是**注释系统性偏移**；任何以原标签为金标准的比较都需重算[r1]。
- **只能注册有转录对应的簇**：层富集统计量依赖转录本谱；**突触末梢/neuropil 来源的信号没有核对应物**，这类层向成分在注册中被系统丢弃[r1]。
- **抑制性 vs 兴奋性功效不同**：抑制性亚型层多样性低，其层富集检验**功效更低**；“抑制性某簇未见层偏好”可能只是分辨力不足[r1]。
- **供体与取材偏差**：BA10（48 供体）、MTG（层解剖）、ASD PFC+ACC（31 供体）来自不同取材方式；层解剖法与切割方向差异会影响注册的层锐度[r1]。
- **半循环风险**：注册用的层谱与层注释都源自同一 Visium 数据；跨数据集应用时应报告独立的正交验证。

## References

- [r1] Maynard, K. R., Collado-Torres, L., Weber, L. M., Uytingco, C., Barry, B. K., Williams, S. R., ... & Jaffe, A. E. (2021). Transcriptome-scale spatial gene expression in the human dorsolateral prefrontal cortex. Nature Neuroscience, 24(3), 425-436. 10.1038/s41593-020-00787-0 | year: 2021 | if: 21.2 | weight: 18.7

## Notes

- **所属上下文**：[[maynard2021_dlpfc_visium_spatial_libd]]。
- **上游统计量**：[[layer_enrichment_de_linear_mixed_model]]；**应用层**：[[asd_sczd_gene_set_laminar_enrichment]]、[[dlpfc_laminar_excitatory_layer_gradient]]（兴奋性神经元的层归属）。
- **资源**：注册结果在 [[spatial_libd_annotated_reference]] 中提供交互查询。
- **待补**：外部核数据集（Hodge / Mathys / Velmeshev）各自未在本库独立建 context 页；本页只记录其**注册结论**，不承载其细胞类型 marker 表。