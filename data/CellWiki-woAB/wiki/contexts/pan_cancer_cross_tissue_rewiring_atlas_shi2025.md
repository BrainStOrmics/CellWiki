---
id: pan_cancer_cross_tissue_rewiring_atlas_shi2025
type: context
title: Pan-Cancer Cross-Tissue Rewiring Atlas (Shi 2025)
species: Homo sapiens
tissue: Pan-cancer
uberon_id: null
aliases: [Shi 2025 pan-cancer atlas, Cancer arm of Shi 2025 Nature, 29-cancer-type rewiring atlas]
conditions: [tumour, adjacent_non_tumour, healthy]
---

# Pan-Cancer Cross-Tissue Rewiring Atlas (Shi 2025)

> 癌变臂：3,038,535 个细胞 / 1,062 样本 / 29 个癌种 / 717 位供者。以 [[cross_tissue_human_healthy_atlas_shi2025]] 的 76 个健康 subset 为落地基底，用 **TOSICA**（transformer 迁移学习，prob ≥ 0.5）把癌组织细胞投射回健康 subset 词表，得到 91 个非上皮 subset（含 **15 个 cancer-associated subset**），并在 [[covarnet_multicellular_module_cooccurrence]] 框架下把健康 CM 扩展到 **4 个 cancer-associated CM（cCM）** [r1]。

## Spatial Compartments

- **Pairing design**: 8 个癌种具备 **healthy / adjacent non-tumour / tumour** 三联样本（CESC、CRC、cSCC、HCC、HNSC、KIRC、LUAD、OV）[r1]
- **Adjacent non-tumour field**: 已见 cCM02 活性自 healthy → adjacent → tumour 的**渐进升高**，说明「场效应」在形态学正常区已启动 [r1]
- **cCM02 niche**: 干扰素 + IL-18 + IL-15 细胞因子环境，CD8⁺ T 来源的 **IFNγ** 被强调为组织化信号（见 [[ccm02_pan_cancer_rewiring_module]]）[r1]
- **Barrier niche (CM08) 的两种命运**: cSCC 中 CM08 **保留**（与 cSCC 免疫治疗响应性一致）；HNSC 中 CM08 **丢失**；CRC 中 CM03 **丢失**（见 [[cm_activity_loss_barrier_module_cm08]]）[r1]
- **Tissue prevalence metric**: 每个肿瘤样本按**主导 cCM** 归类为 cCMT，组织层面以 **R_o/e**（observed/expected）量化富集 [r1]

## Cell Roster

### tumour（癌组织重塑池）

- **cCM02 富集群体**: 15 个既往已报道的 cancer-associated subset 在 cCM02 中富集；跨成分上调的 **MCP = `S100A2` / `S100A8` / `S100A9`**（见 [[ccm02_pan_cancer_rewiring_module]]）[r1]
- **Stromal / CAF**: 健康 S01–S12 通用成纤维 subset 仍可映射到肿瘤；[[fibroblast]] 谱系在肿瘤内重编程为 CAF 状态 [r1]
- **Endothelial**: E01–E05 映射基底；内皮/基质 subset 贡献**最广的配体库**（CellPhoneDB / CellChat）[r1]
- **T / NK**: CD8T02 在 CM02/CM08/CM09 中 TNF 响应、在 CM04/CM06 中不响应（见 [[cd8_t_tem_tnf_responsive_cm_restricted]]、[[cm_cytokine_responsiveness_module_specificity]]）[r1]
- **Module-context 依赖性**: 同一 subset 的细胞因子敏感性随所属 CM 变化 — 不要用健康上下文的功能读数外推肿瘤上下文 [r1]
- **被排除出 CM 框架**: B09（germinal-centre B）、M13/M14（中性粒）、S18（骨骼肌）— 见 [[excluded_subsets_single_tissue_caveats]] [r1]

### adjacent_non_tumour（场效应区）

- cCM02 成分已升高但尚未达肿瘤水平；cCM02 的**共现强度**在肿瘤内进一步增加 [r1]

### healthy（对照）

- 直接复用 [[cross_tissue_human_healthy_atlas_shi2025]] 的 subset 词表与 CM 活性分 [r1]

## Annotation Pitfalls

- **迁移注释的置信门**：癌组织细胞用 TOSICA 打分投射至健康 subset，**prob ≥ 0.5** 为接受门；低分细胞不应强行赋予 subset 标签 [r1]
- **cCM 不是新细胞类型**：cCM 是既有健康 subset 的**模块级重组**，不代表新 subset 的产生；解读肿瘤特异群体时区分「subset 存在」与「subset 的模块归属改变」[r1]
- **预浸润病变的方向性检验**：cCM02 的 MCP 在**进展 vs 消退**的浸润前肺病变中，进展者更高 — 支持 cCM02 为可用于早期分层的读数，但仍是关联性证据 [r1]
- **TCGA 扩展**：除 8 个三联癌种外，TCGA 覆盖 BLCA、BRCA、COAD、ESCA、KICH、KIRP、LIHC、LUSC、PRAD、STAD、THCA、UCEC 等 12 个以上癌种，验证 cCM 活性 [r1]
- **CM 框架排除项**：上皮细胞、ECM 基因、微生物来源信号不参与 cCM 构建 [r1]
- **不用本页抄 marker**：subset 层面的门控回到对应 `cell_identity` 页。

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- 健康臂页面：[[cross_tissue_human_healthy_atlas_shi2025]]；方法学：[[covarnet_multicellular_module_cooccurrence]]。
- 模块活性可迁移至 bulk（GTEx CMT 与 TCGA）：见 [[gt_ex_gtex_bulk_module_classification_cmt]]。
- 本页只写空间分区、先验池与群体变化 Delta，不复制单细胞 marker 表。