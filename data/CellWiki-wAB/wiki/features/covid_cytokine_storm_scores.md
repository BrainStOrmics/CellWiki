---
id: covid_cytokine_storm_scores
type: feature
feature_kind: program
title: Hyper-Inflammatory Dual-Score Calling (Cytokine Score + HALLMARK_INFLAMMATORY_RESPONSE)
aliases:
- cytokine score
- inflammatory score
- hyper-inflammatory subtype calling
- dual-positive score
modalities:
- rna
key_cells:
- mono_cd14_il1b_cytokine_storm
- megakaryocyte
- mono_cd14_hladpb1
- mono_cd14_vcan
- t_cd8_tnf_ifng
- mait_cell_trav1_2_slc4a10_gzmk
- t_cd4_anxa2
- neutrophil_cst7
---

# Hyper-Inflammatory Dual-Score Calling

> SC4 图谱用于把「细胞因子风暴候选细胞」从各谱系中客观筛出的双评分程序：**细胞因子评分**（人工整理的细胞因子清单，原文 Table S6）+ **炎症评分**（MSigDB `HALLMARK_INFLAMMATORY_RESPONSE`），逐细胞 `Seurat::AddModuleScore`；对每个亚型 vs 其余所有细胞做**单尾 Mann-Whitney**，**两个评分均 p < 0.0001** 才判为 dual-positive hyper-inflammatory subtype。

## Composition / Mapping

- **评分构造**: `cytokine score` = Seurat `AddModuleScore`（Table S6 细胞因子清单）；`inflammatory score` = `AddModuleScore`（`HALLMARK_INFLAMMATORY_RESPONSE`）。两者均按细胞打分、阈值无关，仅用 p 值界定亚型[r1]。
- **PBMC — 7 个 dual-positive 亚型**: [[mono_cd14_il1b_cytokine_storm]]（Mono_c1-CD14-CCL3，重型进展期最高）、[[megakaryocyte]]、[[mono_cd14_hladpb1]]、[[mono_cd14_vcan]]、T_CD4_c08-GZMK-FOS^high、[[t_cd8_tnf_ifng]]（T_CD8_c06-TNF，唯一 IFNG 特异富集者）、[[mait_cell_trav1_2_slc4a10_gzmk]]（T_CD8_c09）[r1]。
- **PBMC — 8 个仅细胞因子评分阳性亚型**: T_CD8_c08-IL2RB、T_CD4_c11-GNLY、NK_c01-FCGR3A、T_CD8_c05-ZNF683、T_CD8_c04-COTL1、T_CD8_c07-TYROBP、T_CD8_c03-GZMK、T_gdT_c14-TRDV2；共享 pan-cytokine 模块 `IGF1, TXLNA, SCYL1, IL16, VEGFB, MIF, CCL5, IL32`（NK_c01 另有 XCL1/XCL2）[r1]。
- **BALF — 5 个 dual-positive 亚型**: Macro_c2-CCL3L1（`CCL8, CXCL10, CXCL11, IL6`, IL1RN^hi, TNFSF10^hi；以 CCR2/IL1R2 接收信号）、[[mono_cd14_il1b_cytokine_storm]]（`IL1B, CCL20, CXCL2/3, CCL3/4, HBEGF, TNF, IL18`；CCR5+）、[[mono_cd14_hladpb1]]、[[mono_cd14_vcan]]、[[neutrophil_cst7]]（`TNFSF13B, CXCL8, FTH1, CXCL16, OSM, VEGFA`）[r1]。
- **组织限制**: **BALF 的 CD4/CD8 T 细胞与上皮细胞评分 ≈ 0** → 高细胞因子评分 T 细胞程序是**血源限制**的，不可从 PBMC 外推至肺内 T 细胞[r1]。

## Cross-modal Behavior

- **RNA (`scRNA`)**: 全部评分均在转录组层完成，无蛋白/CITE 版本；阳性亚型需以该亚型自身的 marker 面板回验[r1]。
- **患者层聚合（PBMC）**: 按 [[mono_cd14_il1b_cytokine_storm]] 与 [[megakaryocyte]] 的富集（>0.5 scaled ratio）分层——两者皆无 **42.1%**、仅 Mono **34.2%**、两者皆有 **15.8%**、仅 Mega **7.9%**；「both」与「Mono」组的 cytokinescore 与 inflammatory score 显著更高[r1]。
- **血浆蛋白一致性**: 19 例配对患者中重型者 IL1B、TNF、IL-6、CCL3 在 scRNA 与血浆双双升高；TNF 60→90 pg/mL（恢复期 p=3.67×10⁻⁵）、IFNG 20→32→52→55 pg/mL（恢复期 p=6.4×10⁻⁵）[r1]。
- **年龄轴**: `Mono_c1` 占比与 `CXCL8` 表达随年龄升高（进展期 p<0.0005 / p<0.008）；`Mono_c2`/`Mono_c3` 在恢复期随年龄（p<2×10⁻⁵ / p<0.0002）；`IFNG` 在 T_CD8_c06 中与年龄相关（p<0.05）。**相反，[[megakaryocyte]] 的 `PPBP` 与年龄无相关（p>0.7）**，提示其功能丧失并非年龄依赖[r1]。
- **流感对照**: 用 Scanpy `ingest` 映射 Lee 2020 流感数据，未见类似的年龄依赖细胞因子表达升高[r1]。

## Specificity & Pitfalls

- **「双阳性」不等于「风暴中心」**: 判定仅为分布差异，不含因果或分泌验证；PBMC 内的细胞互作总分远低于 BALF，唯一高分 PBMC 内部通路是 [[megakaryocyte]] IL1B → [[mono_cd14_il1b_cytokine_storm]]/macrophage IL1R2（9.2–25.0）[r1]。
- **仅细胞因子阳性 ≠ 超炎**: 8 个仅高细胞因子评分的 PBMC 亚型（多为 CD8/NK/γδ）在炎症评分上未达显著，不要与 7 个 dual-positive 混为一档[r1]。
- **模块评分易被分区膨胀污染**: `S100A8/S100A9` 在重型进展期几乎所有 BALF 与 PBMC 簇（含 T、B、NK、DC）均上调，主要来自 [[megakaryocyte]] 与 `Mono`；炎症评分比较必须配合聚类比例校正或 RO/E[r1]。
- **`ANXA1/FPR1` 极性在血/肺相反**: 重型 PBMC 多谱系上调（MAIT 与 γδ T 除外），而多数 BALF 免疫簇**下调**；`TLR4` 在 PBMC 不变、在部分 BALF 单核/巨噬下调 → 跨腔室评分不可直接比较[r1]。
- **簇比例方向自相矛盾（原文内部）**: `Mega`、`T_CD4_c08` 在组成表中为低而出现在进展期-重型富集列表；`T_CD8_c10-MKI67-GZMK` 同时被列为「重型升高」与「进展-重型降低」。引用时须写明所用的状态轴（progression-severe vs convalescence-severe），已登记于工作区根 `contradictions.md` [r1]。
- **协变量**: 冻存对照基线簇频率高于新鲜（~8.2% vs ~5.8%），且发病天数的相关性多数不显著（`B_c05-MZB1-XBP1` 名义 R=−0.28, p=0.0011 未过 ANOVA）→ 评分比较需批次内进行[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913.e19. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 宿主上下文见 [[covid19_sc4_single_cell_atlas_ren2021]]；病毒检出程序见 [[covid_viral_rna_cell_detection]]。
- **最小复现清单**：Seurat `AddModuleScore`（`ctrl = 100` 默认）× 2 个基因集 → 每亚型 vs 其余的单尾 Mann-Whitney → 双 p<0.0001 → 分层记录组织（PBMC/BALF）与状态（progression vs convalescence）。