---
id: snrna_vs_scrna_cell_recovery_modality_stratification
type: feature
feature_kind: program
title: Modality-Stratified Cell Recovery — snRNA-seq Favors Cholangiocytes/Mesenchymal/Immune-Non-Inflammatory; scRNA-seq Favors Lymphocytes/NK/B and TCR/BCR
aliases: [sc-sn recovery stratification, Modality recovery bias liver, Nuclei-favored populations, scRNA-favored lymphocytes]
modalities: [rna]
key_cells: [cholangiocyte_epcam_krt19_high, small_cholangiocyte_hlnf1b_bcl2, cholangiocyte_bipotent_progenitor_anpep_notch2, hepatic_stellate_cell, hepatocyte, hepatic_macrophage_inflammatory_vs_noninflammatory_zonal]
---

# Modality-Stratified Cell Recovery (scRNA-seq vs snRNA-seq)

> 配对 sc/sn 图谱的最重要设计结论：**回收率按模态分层，且不是可忽略的噪音而是必须记账的设计轴**。按本图谱（人肝，4 供体）实测：**snRNA-seq 侧更多**胆管细胞、间充质细胞、巨噬细胞、中央静脉 LSEC 与 pericentral 肝细胞；**scRNA-seq 侧更多**淋巴细胞（约 **3 倍**）、NK、B 细胞与**中间带肝细胞**；**TCR/BCR 转录本只在 scRNA-seq 出现**[r1]。合并图谱才是完整覆盖，见 [[andrews2022_human_liver_paired_sc_sn_rna_atlas]]。

## Composition / Mapping

- **snRNA-seq 侧富集（≥50% 更多）**:
  - 胆管细胞 **3.4% nuclei vs 2.4% cells**；间充质 **2.5% vs 1.0%**（1,069 nuclei）[r1]
  - 巨噬细胞 **7.4% vs 4.1%**；其中**非炎性**占比 46% (sn) vs 59% (sc 炎性) → 核侧非炎性更多[r1]
  - cVL-SEC（central-venous LSEC）**7.52% vs 5.2%**[r1]
  - 肝细胞 CV1 **17% vs 9%**（P<1e-30）[r1]
- **scRNA-seq 侧富集**:
  - 淋巴细胞 **5.2% cells vs 1.8% nuclei**（1,524/29,432 vs 804/43,863，≈3×）；**每一个淋巴亚群在 scRNA-seq 都更高**；B 细胞 0.5% vs 0.2%[r1]
  - 肝细胞 IZ1 **15% vs 8%**、IZ2 **9% vs 3%**（P<1e-15）—— 但为解离损伤假象，见 [[hepatocyte_zonation_technology_discordance_interzonal]][r1]
- **两法相等（诊断性对照）**: [[cholangiocyte_epcam_krt19_high]]（Chol-4，成熟胆管细胞）、[[myofibroblast_hepatic_mes4_acta2_timp1]]（Mes4）[r1]
- **核侧独有的"新亚型"发现**: [[small_cholangiocyte_hlnf1b_bcl2]]（Chol-5，177 vs 33）、[[cholangiocyte_bipotent_progenitor_anpep_notch2]]（Chol-1，621 vs 134）、[[hepatic_fibroblast_mes2_aox1_tgfb1]]（Mes2）、[[smooth_muscle_cell]]（Mes3/Mes6）、fibrogenic VSMC（Mes6）[r1]

## Cross-modal Behavior

- **分子层机制（两轴）**：① **基因长度检测偏置** —— snRNA-seq 偏好 >37 kb、scRNA-seq 偏好 <15 kb；② **解离应激** —— snRNA-up 的 IZ 基因在 scRNA-seq **反而下降**[r1]。
- **ambient / UMI 组成**：snRNA-seq 捕获**更多环境 RNA**（SoupX 过滤），但**宿主-线粒体与核糖体 UMI 占比更低**[r1]。
- **通路层**：hepatocyte 通路活性在 snRNA-seq **整体更高** → 跨模态比较通路前须做模态归一[r1]。
- **免疫精细分型只能走 scRNA-seq**：TCR/BCR 转录本在 snRNA-seq 中**不被捕获**，克隆性分析因此必须用全细胞；resident memory T 在本图谱最好由 `+IL7R +S100A4` 标记（见 [[cholinergic_immune_dissociation_cd45_sort_workflow]]），且 **γδ T 与 NK 的 marker 集高度重叠**、两法均难以分辨[r1]。
- **炎性 vs 非炎性巨噬细胞的模态分工**：`LYZ/S100A8/S100A9`（炎性）在 **scRNA-seq 检出更好**；非炎性标志与 IFNγ/白细胞活化/吞噬/细菌应答通路在 **snRNA-seq 更好** → **解离敏感程序**；因此炎性比例（59% sc vs 46% sn）**不可跨模态直接比较**[r1]。
- **参考投影的模态依赖**：`scmap-cell` 投影到既往 scRNA-seq 参考只回收 Chol-4 与 Chol-1 → **scRNA-seq-only 参考不能用于胆管亚型判型**[r1]。

## Specificity & Pitfalls

- **比例不是丰度**：任一模态的簇比例都是「捕获效率 × 组织丰度」的乘积；报告比例必须标注模态与是否配对采样[r1]。
- **"snRNA-seq 未见" ≠ 不存在**：淋巴细胞在 snRNA-seq 中占比低但存在；同理核侧富集群在 scRNA-seq 中欠采样并不意味着组织内稀少[r1]。
- **配对设计不可用单模态替代**：本页的定量关系建立在**同一批供体的配对新鲜 sc + 冻存 sn** 上；跨数据集套用前须确认配对性、去垢剂与解离强度（NP-40/Tween-20/CHAPS 三法差异可忽略）[r1]。
- **解离强度会改变分层**：scRNA-seq 侧的免疫（淋巴细胞）优势与间充质劣势部分来自解离；温和解离或 FACS 富集后的比例不可与此图直接比较[r1]。
- **少标为多**：核侧"新亚型"绝对计数低（Chol-5 177 nuclei、Chol-1 621 nuclei），若无 IHC/Visium 佐证一律按**候选**记账；Chol-5 的 `BCL2` 有 IHC 管道限制证据，故非伪影[r1]。

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X. Z., Thippard, C., MacParland, S. A., et al. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1

## Notes

- **一句话规则**：**间质/胆管要核，免疫/克隆要细胞，两法都跑才完整**；跨模态只比方向不比幅度。
- **与本库其他模态偏置页的关系**：核内富集 `MALAT1/NEAT1` 与胞浆 marker 缺失的一般性 snRNA 偏置见 [[snrna_seq]]；本页给出的是**细胞类型层面**的分层结果。
- 相关：[[harmony_batch_integration_paired_sc_sn]]、[[hepatocyte_zonation_technology_discordance_interzonal]]、[[andrews2022_human_liver_paired_sc_sn_rna_atlas]]。