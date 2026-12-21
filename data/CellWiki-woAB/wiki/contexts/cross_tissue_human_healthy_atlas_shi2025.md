---
id: cross_tissue_human_healthy_atlas_shi2025
type: context
title: Cross-Tissue Human Healthy Cell Atlas (Shi 2025)
species: Homo sapiens
tissue: Multi-tissue
uberon_id: null
aliases: [Shi 2025 healthy atlas, Cross-tissue healthy CM atlas, healthy arm of Shi 2025 Nature, 35-tissue healthy reference]
conditions: [normal, ageing, menopause]
---

# Cross-Tissue Human Healthy Cell Atlas (Shi 2025)

> 健康参考臂：2,293,951 个细胞 / 706 样本 / 35 个组织 / 317 位成年供者，以严格统一的入组门禁构建的跨组织单细胞免疫–基质先验池。核心产出是 76 个非上皮 subset（S01–S14 基质、E01–E05 内皮、B/CD4T/CD8T/NK/M/I 免疫簇）+ 26 个上皮细胞类型，以及由 [[covarnet_multicellular_module_cooccurrence]] 推导出的 **12 个跨组织多细胞模块（CM01–CM12）** [r1]。

## Spatial Compartments

- **Pan-tissue structural backbone (CM01)**: 组织驻留巨噬细胞（M09）+ 通用成纤维细胞（S03、S05）+ 淋巴管内皮（E05），是跨组织最稳定的空间骨架 [r1]
- **GI / urinary mucosa effector niche (CM02 / CM03)**: [[iga_plasma_cell]]、记忆 CD4 T、CD8 Trm、innate I08/I09；CM03 偏 **lamina propria**，CM02 分布更广；C1 niche 富集 **IL7 + IL18** [r1]
- **Inductive immune-organ niche (CM05)**: 见 [[cm05_inductive_module_ltalb_tfh_niche]]；Peyer's patch 中显著升高，**CODEX** 原位验证 [r1]
- **Barrier / mucosal niche (CM08)**: 皮肤、口腔黏膜、舌、阴道、气管 — 表皮 + 真皮免疫，**TNF-responsive**（见 [[cm_activity_loss_barrier_module_cm08]]）[r1]
- **Vascular unit (CM10)**: 周细胞（S13）+ 平滑肌（S14）+ 内皮 E01/E02，真皮富集 [r1]
- **Reproductive (CM07 / CM12)**: CM12 = 乳腺，由特化成纤维细胞 S06/S09/S10 构成（见 [[cm12_breast_menopausal_fibroblast_trajectory]]）[r1]
- **Metabolic (CM11)**: 肺、肾、肝、脂肪 [r1]
- **Bulk 空间映射**：10x Visium + [[cell2location_deconvolution]] / CellCharter 给出 CM **colocalization vs aggregation** 双评分（见 [[spatial_colocalization_vs_aggregation_score]]）；**Xenium** 用于肠道，**CODEX** 用于 Peyer's patch [r1]

## Cell Roster

### normal（跨组织健康先验池）

- **Stromal (S01–S14)**: [[fibroblast]]（S01–S12 为通用成纤维 subset，S01–S04 最普适）；其中 [[fibroblast_col1a1_high_collagen_cm12_s10]]（S10, collagen-high）与 [[fibroblast_breast_lobule_cm12_s06]]（S06, 乳腺小叶相关）是 CM12 特有成分；周细胞（S13）、平滑肌（S14）构成 CM10 [r1]
- **Endothelial (E01–E05)**: 通用毛细血管/血管内皮 E01、E02；淋巴管内皮 E05 落于 CM01 [r1]
- **B lineage**: 初始 B（B03，CM05 成分）、记忆 B、[[plasma_cell]] 亚群（含 B12 [[iga_plasma_cell]]）、[[germinal_center_b_cell]]（B09，**被排除出 CM 框架**）[r1]
- **CD4 T**: 初始 CD4（CD4T03，CM05 成分）、记忆 CD4（CD4T06）、[[cd4_tfh_il6st]]（CD4T04，CM05 成分）、[[cd4_treg]] [r1]
- **CD8 T / NK**: CD8 Trm（CD8T03、CD8T04，CM02/CM03 成分）、[[cd8_t_tem_tnf_responsive_cm_restricted]]（CD8T02）、NK 亚群 [r1]
- **Myeloid**: 组织驻留巨噬细胞（M09，CM01）、[[monocyte]] 亚群、[[dendritic_cell]] 亚群；中性粒 M13/M14 **被排除出 CM 框架**（见 [[excluded_subsets_single_tissue_caveats]]）[r1]
- **Innate lymphoid / other**: I08、I09（CM02/CM03 成分）[r1]
- **Epithelial**: 26 个上皮细胞类型仅作注释背景，**不进入 CM 构建** [r1]

### ageing（老龄相关群体变化）

- **Spleen**: CM05 活性随年龄**升高**、CM06 活性**降低**；10 个年龄相关脾脏 subset 中 8 个是 CM05/CM06 成分（见 [[spleen_ageing_ap1_regulon_convergence]]）[r1]
- **Age-associated B cells**: [[age_associated_b_cell_abc_expansion]]（B08，<1% B 细胞；肝、骨髓、脾富集）[r1]
- **Thymus (CM09)**: 胸腺富集模块随年龄**下降**，伴初始 CD8/CD4 T 与 Treg 耗竭，归因于胸腺退化 [r1]

### menopause（乳腺 CM12 轨迹）

- 绝经后 CM12 活性**下降**；S10（collagen-high）持续下降，S06 下降更晚，S09 与免疫细胞基本不变（见 [[cm12_breast_menopausal_fibroblast_trajectory]]）[r1]

## Annotation Pitfalls

- **入组门禁决定可比性**：仅纳入**新鲜组织**、**10x 3′ single-cell**（明确排除 snRNA-seq，避免核/浆组成偏置）、成年供者；QC 500–8,000 genes、<20% 线粒体、**Scrublet** 去异型 doublet，并统一到 **21,812 基因**共同注释集 [r1]。在别的数据集上复刻本 atlas 注释前，先确认这些门禁是否对齐。
- **整合与注释链**：scIB benchmark → **BBKNN**（跨组织整合）→ Leiden 聚类 + **CellTypist**（Immune_All_High / Immune_All_Low）[r1]。
- **CM 不是「空间邻近」**：CM 由 CoVarNet 的 NMF 共现网络（local + distal）定义，与仅基于邻近性的空间方法不等价；解读「同一 CM」≠「同一 spot」[r1]。
- **被排除的主体**：上皮细胞、ECM 基因、微生物来源信号**不进入** CM 框架 [r1]。
- **无 hub 结构**：76 个 subset 中 67 个至少落入 1 个 CM，17 个落入多个，**无 hub 节点** — 不要把任一 subset 当作网络的中心 [r1]。
- **Bulk 迁移**：~12,240 个 **GTEx** bulk 样本（23 组织）可复现 12 个 CMT；278/12,240（2.3%）低分样本被剔除（见 [[gt_ex_gtex_bulk_module_classification_cmt]]）[r1]。
- **不用本页抄 marker**：subset 的门控与跨模态特征一律回到对应 `cell_identity` 页。

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- 与癌变臂配对页面：[[pan_cancer_cross_tissue_rewiring_atlas_shi2025]]（3.04M 细胞 / 29 癌种）。
- 方法学入口：[[covarnet_multicellular_module_cooccurrence]]；空间评分：[[spatial_colocalization_vs_aggregation_score]]。
- 未覆盖：胎儿/发育期组织、snRNA-seq 样本、儿童供者均不在本 atlas 范围内。