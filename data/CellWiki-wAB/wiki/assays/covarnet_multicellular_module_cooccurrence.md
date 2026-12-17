---
id: covarnet_multicellular_module_cooccurrence
type: assay
title: CoVarNet — NMF Co-Occurrence Network for Cross-Tissue Multicellular Modules (CMs)
modality: rna
aliases: [CoVarNet, Cellular Variational Network, NMF co-occurrence network, CM framework, multicellular module inference]
---

# CoVarNet — NMF Co-Occurrence Network for Cross-Tissue Multicellular Modules (CMs)

> 把**细胞 subset 的 NMF 因子权重**作为图节点、**样本间相关的 subset 对**作为边，从而在跨组织尺度上推断多细胞共现模块（cellular module, CM）。在 Shi 2025 健康图谱的 76 个非上皮 subset 上产出 **12 个 CM**，并扩展到肿瘤的 4 个 **cCM** [r1]。

## Detection Biases

- **共现 ≠ 邻近**：CoVarNet 捕捉的是**共现（local + distal）**，不是物理邻近；与仅基于邻近性的空间方法（CellCharter niche 调用等）结论不可互换 [r1]
- **必须先有 subset 词表**：模块在网络层构建，输入是已注释的 subset 级 NMF 因子权重；注释误差会直接传播为模块成员错误 [r1]
- **排除三类主体**：**上皮细胞、ECM 基因、微生物来源信号**均不进入 CM 框架 — CM 只描述非上皮（免疫 + 基质 + 内皮）协同 [r1]
- **单组织特异性群体被剔除**：B09（germinal-centre B）、M13/M14（中性粒）、S18（骨骼肌）因单组织特异/代表性不足被排除（见 [[excluded_subsets_single_tissue_caveats]]）[r1]
- **输入平台齐一性**：健康臂仅用**新鲜组织 10x 3′ single-cell**（排除 snRNA-seq），QC 500–8,000 genes、<20% mito、Scrublet 去 doublet、21,812 基因共同集；换平台/换门禁会改变节点权重 [r1]

## QC & Artifact Signals

- **模块连通度分布**：76 个 subset 中 **67 个**至少进入 1 个 CM，**17 个**进入多个 CM，**无 hub 节点** — 网络为分布式而非层级式；若某 subset 出现极端中心度，应疑为注释/批次伪迹而非真实生物学 [r1]
- **样本量依赖**：模块由跨样本共现相关性定义，样本构成（组织分布、供者年龄）变化会改变边权重；跨 atlas 比较前须对齐组织构成 [r1]
- **低信号样本**：模块活性分在部分样本中不可评估 — GTEx bulk 复现时 278/12,240（**2.3%**）低分样本被剔除 [r1]
- **模块级统计单位**：CM 层面的显著性取**成员 subset 的最小 FDR**（见 [[cm_cytokine_responsiveness_module_specificity]]），意味着一个 subset 的强信号即可驱动模块判定；不得把模块级结论当作「全体成员一致」[r1]

## Cross-modal Alignment

- **到 bulk（GTEx）**：CM 活性分可迁移到 bulk RNA-seq，按主导 CM 给组织赋 **CMT**，复现 12 个 CMT — 见 [[gt_ex_gtex_bulk_module_classification_cmt]] [r1]
- **到空间（Visium / Xenium / CODEX）**：Visium 配合 [[cell2location_deconvolution]] 与 CellCharter 计算 **colocalization 与 aggregation 双评分**（见 [[spatial_colocalization_vs_aggregation_score]]）；Xenium 用于肠道，CODEX 用于 Peyer's patch 原位验证 CM05 [r1]
- **到配体–受体层**：CellPhoneDB / CellChat 在 CM 内部 vs CM 之间比较互作富集；内皮与基质 subset 贡献最广的配体库 [r1]
- **到功能层**：**Immune Dictionary** 细胞因子刺激评分按 subset 计算、再聚合到 CM，得到 module-restricted responsiveness [r1]
- **到调控层**：SCENIC 式 convergent regulon 分析给出跨 CM 的共享 TF hub（见 [[spleen_ageing_ap1_regulon_convergence]]）[r1]
- **肿瘤扩展**：健康 CM 框架延伸到 4 个 cCM；模块活性可给出「健康 CM 在肿瘤中丢失/保留」的读数（见 [[cm_activity_loss_barrier_module_cm08]]）[r1]

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- 相关分析工具：[[cell2location_deconvolution]]、CellCharter、CellPhoneDB、CellChat、Immune Dictionary 细胞因子打分。
- 上游整合管线：scIB benchmark → **BBKNN** → Leiden + CellTypist；本 assay 处在注释之后的模块推断层。
- 与「空间邻近」类判读的分工：CoVarNet 给出**谁与谁共变**，空间方法给出**谁与谁相邻**；两者必须分别报告，不得互相替代。