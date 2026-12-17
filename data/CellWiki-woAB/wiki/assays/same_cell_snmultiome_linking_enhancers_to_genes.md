---
id: same_cell_snmultiome_linking_enhancers_to_genes
type: assay
title: Same-Cell snMultiome (snATAC + snRNA) Linking Enhancers to Genes — 129 Samples
modality: multiome
aliases:
- same-cell multiome
- snMultiome
- 10x Multiome same-nucleus
- enhancer-to-gene same cell
- 129-sample multiome
---

# Same-Cell snMultiome (snATAC + snRNA) Linking Enhancers to Genes

> 在同一**细胞核**内同时拿到可及性与转录本，因此 enhancer→gene 的链接不再只是跨细胞的相关性。Terekhanova 2023 中该模态覆盖 **129/225** 样本 —— 它是把「大部分 ACR–gene 链接是相关性推断」这一限制**部分**解除的技术支点。

## Detection Biases

- **覆盖有限**：只有 129 个样本同核；剩余的 ACR–gene 链接仍为**相关性**推断（见 [[cancer_specific_enhancer_gene_links_epimap_genehancer_fraction]]）[r1]
- **双模态深度权衡**：与 [[multiome_10x]] 一致 —— 每个核的 UMI 少于单独 snRNA，且继承 [[snrna_seq]] 的全部核内偏置（内含子富集、胞浆缺失）[r1]
- **稀疏不对称**：ATAC 臂为几十万二元区域、RNA 臂为几千基因；核内 RNA 捕获率低 → **低表达基因的链接会被系统性漏检** [r1]
- **基因表达分来自 integration，不是原始 UMI**：ArchR `addGeneIntegrationMatrix` 用配对数据把 snRNA 表达分**转移**进 snATAC 核（见 [[archr_pancancer_snatac_epigenome_processing]]）[r1]

## QC & Artifact Signals

- **单模态过 QC、另一模态不过**：一个 barcode 可能 snRNA 通过而 snATAC TSS 富集失败（反之亦然）；须两模态联合 QC（同 [[multiome_10x]]）[r1]
- **整合分不等于实测表达**：`addGeneIntegrationMatrix` 输出是**预测/转移**分；用它算「同核」相关性会把转移误差算进链接强度 [r1]
- **样本层异质**：129 个样本跨越多个癌种且来源不一（部分为既往数据）→ 同核链接的**跨癌种可比性受 chemistry 差异限制** [r1]

## Cross-modal Alignment

- **核内链接用途**：把 enhancer 的开放度与**同核**目标基因表达配对，为远端增强子主导的 DACR 架构（见 [[distal_enhancer_dominance_cancer_dacr_architecture]]）提供核内证据 [r1]
- **无法覆盖时的替代**：无同核的样本只能做**跨核**相关（最近基因 / EpiMap / GeneHancer 注释）；本库引用「ACR–gene link」时必须写清是**同核**还是**跨核相关** [r1]
- **与 CNC 对比的接口**：cancer-vs-CNC 差异可及性在肿瘤核上算（见 [[closest_normal_cell_cnc_dacr_baseline_assignment]]）；同核链接只保证「该 ACR 与该基因在同一核内共变」 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- 通用 paired snRNA+scATAC 平台卡：[[multiome_10x]]；核法 ATAC 偏差：[[scatac_seq]]。
- 衍生资源层见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]；队列层见 [[terekhanova2023_pancancer_snatac_11_tumor_atlas]]。
- **使用纪律**：129/225 的覆盖率意味着「同核」不能当作全图谱的默认证据等级。