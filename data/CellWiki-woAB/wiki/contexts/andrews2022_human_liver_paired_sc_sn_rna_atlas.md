---
id: andrews2022_human_liver_paired_sc_sn_rna_atlas
type: context
title: Human Liver Paired scRNA-seq + snRNA-seq + Visium Atlas (Andrews 2022; 73,295 cells/nuclei, 4 neurologically normal donors, caudate lobe)
species: Homo sapiens
tissue: Liver
uberon_id: UBERON:0002107
aliases: [Andrews 2022 Human Liver Atlas, Paired sc/snRNA-seq human liver atlas, Human Liver Paired sc-sn Atlas, Andrews liver snRNA-seq atlas]
conditions: [normal]
---

# Human Liver Paired scRNA-seq + snRNA-seq + Visium Atlas (Andrews 2022)

> **配对**单细胞 + 单核转录组图谱的人类**神经学正常、可移植供体肝**（尾状叶，4 例供体，共 **73,295 细胞/核**）：新鲜 10x Chromium 3′ **scRNA-seq 29,432 cells** 与冻存 **snRNA-seq 43,863 nuclei**[r1]。三种核裂解去垢剂（NP-40 / Tween-20 / CHAPS）测试，去垢剂对簇结构影响极小[r1]。**先分别缩放、再 Harmony 整合**（原生 scRNA 与 snRNA 不共聚）[r1]；**Visium（16 µm spot，167.4 M reads）+ Human Protein Atlas IHC** 原位验证；配对 mod-ality 差异本身作为设计轴，见 [[snrna_vs_scrna_cell_recovery_modality_stratification]]。

## Spatial Compartments

- **Periportal / portal triad（门管区）**: [[hepatocyte]] `HAL/CPS1/HMGCS1`[r1]；[[cholangiocyte_epcam_krt19_high]] 胆管衬里[r1]；[[hepatic_fibroblast_mes2_aox1_tgfb1]]（periportal）[r1]；[[myofibroblast_hepatic_mes4_acta2_timp1]]（periportal）[r1]；[[smooth_muscle_cell]]（Mes3/Mes6 periportal）[r1]；非炎性 [[hepatic_macrophage_inflammatory_vs_noninflammatory_zonal]] 签名（Visium）[r1]
- **Central vein / pericentral zone（中央静脉周）**: [[hepatocyte]] `CYP3A4/ADH4/GLUL/BCHE`（**CV1 在 snRNA-seq 中 ~2× 富集**）[r1]；cVL-SEC（central-venous LSEC，7.52% nuclei vs 5.2% cells）签名在 Visium 中呈中央限制[r1]；炎性巨噬细胞签名**更贴近中央静脉**[r1]
- **Interzonal zone（中间带）**: [[hepatocyte]] IZ1/IZ2 — `HINT1/COX7C/APOC1/FABP1/MT2A/MT1G/NDUFB1`，与人类显微切割 interzonal layer 4 对应；**最技术分歧群体**，见 [[hepatocyte_zonation_technology_discordance_interzonal]][r1]
- **Bile duct（胆管）**: [[cholangiocyte_bipotent_progenitor_anpep_notch2]]（Chol-1）marker 经 **Visium + IHC 定位于胆管**，为原位候选 progenitor niche[r1]；[[cholangiocyte_epcam_krt19_high]]（Chol-4）成熟大胆管[r1]；[[small_cholangiocyte_hlnf1b_bcl2]]（Chol-5）**BCL2 经 IHC 证实为管道限制**、区分小/大胆管细胞[r1]
- **Space of Disse / sinusoid**: [[hepatic_stellate_cell]]（Mes1/Mes5 HSC，含 HGF+ 神经元通路富集 + Mes5 抗原呈递/LRAT/RBP1）[r1]；LSEC（periportal LSEC + portal EC）[r1]
- **Spatial-detection limitation**: periportal LSEC（`ppLSEC`）签名在 Visium 中**捕获不佳** → 门管区内皮的空间验证存在已知盲区[r1]

## Cell Roster

### normal（4 例神经学正常移植供体，配对 sc + sn）
- **Hepatocyte**: [[hepatocyte]]（6 簇：pericentral `CYP3A4/ADH4/GLUL/BCHE`、periportal `HAL/CPS1/HMGCS1`、interzonal `HINT1/APOC1/FABP1/MT2A/MT1G/NDUFB1`；另有一个 ALB+ SERPINA1+ TTR+ APOA1+ APOC3+ HP+ FTL+ SAA1+ STAB1+ B2M+ LIFR+ 的**推定人类特有中间带簇**，缺 `HAL/CPS1/HMGCS1`、无小鼠 zonation 对应，**身份未确认**）[r1]
- **Cholangiocyte（3.4% nuclei vs 2.4% cells —— 核富集）**: [[cholangiocyte_bipotent_progenitor_anpep_notch2]]（Chol-1，621 nuclei vs 134 cells）、[[hepatic_progenitor_chol2_chol6_proliferative]]（Chol-2 非增殖 / Chol-6 增殖）、[[cholangiocyte_cv_hepatocyte_like_cyp3a4]]（Chol-3，中央静脉肝细胞样）、[[cholangiocyte_epcam_krt19_high]]（Chol-4，成熟）、[[small_cholangiocyte_hlnf1b_bcl2]]（Chol-5，snRNA-seq-only）[r1]
- **Mesenchymal（2.5% nuclei vs 1.0% cells；1,069 nuclei / 2.5%）**: [[hepatic_stellate_cell]]（Mes1/Mes5，~70% 间充质核）、[[hepatic_fibroblast_mes2_aox1_tgfb1]]（Mes2，24%）、[[myofibroblast_hepatic_mes4_acta2_timp1]]（Mes4）、[[smooth_muscle_cell]]（Mes3 非激活 / Mes6 fibrogenic contractile）；Mes7（`RBP1/HGF/LRAT/DCN` + 淋巴细胞转录本）判为**双体、已剔除**[r1]
- **Endothelial / LSEC**: cVL-SEC（7.52% sn vs 5.2% sc）、periportal LSEC（1.15% sn vs 1.32% sc）、portal EC（0.76% sn vs 0.63% sc；`VWF/CLEC14A/ID1/SPARCL1/CTGF`，sn 侧 fold-change 更小）[r1]
- **Myeloid（7.4% nuclei vs 4.1% cells）**: [[hepatic_macrophage_inflammatory_vs_noninflammatory_zonal]]（共享 `CD68/PTPRC/MARCO`；炎性 `LYZ/S100A8/S100A9` 在 scRNA-seq 检出更好，46% sc 59% 的炎性占比差异：炎性 59% sc vs 46% sn）[r1]
- **Lymphoid（scRNA-seq 富集 3×；5.2% cells vs 1.8% nuclei）**: [[cholinergic_immune_dissociation_cd45_sort_workflow]]（resident memory T `IL7R+ S100A4+`）；B 细胞 0.5% cells vs 0.2% nuclei；**γδ T 与 NK marker 高度重叠**；**TCR/BCR 转录本在 snRNA-seq 中不被捕获**[r1]

### normal — 跨模态比例 Delta（sc vs sn）
- **核侧更多**: cholangiocyte（3.4% vs 2.4%）、mesenchymal（2.5% vs 1.0%）、macrophage（7.4% vs 4.1%）、cVL-SEC（7.52% vs 5.2%）、hepatocyte CV1（17% vs 9%，P<1e-30）[r1]
- **细胞侧更多**: lymphocyte（5.2% vs 1.8%）、B 细胞（0.5% vs 0.2%）、hepatocyte IZ1（15% vs 8%，P<1e-15）、IZ2（9% vs 3%）[r1]
- **两法相等（诊断性对照）**: [[cholangiocyte_epcam_krt19_high]]（Chol-4）、[[myofibroblast_hepatic_mes4_acta2_timp1]]（Mes4）[r1]

## Annotation Pitfalls

- **先缩放后 Harmony（强制）**：单个 scRNA-seq 细胞与 snRNA-seq 核的转录组**不共聚**；须**先按数据集各自 scaling、再 Harmony**，否则跨模态簇被强制分开——见 [[harmony_batch_integration_paired_sc_sn]][r1]。供体批次（尤其 [[hepatocyte]]）在整合步处理[r1]。
- **基因长度检测偏置（本图谱最重要的定量陷阱）**：snRNA-seq 偏好 **>37 kb** 基因，scRNA-seq 偏好 **<15 kb** 基因；因此"某基因只在 snRNA-seq 中检出"**不等于**该基因在细胞中不存在 —— 判型前先查 [[hepatocyte_zonation_technology_discordance_interzonal]] 的长度偏置说明[r1]。
- **snRNA-seq 环境 RNA 更高**：snRNA-seq 捕获更多 ambient RNA（需 **SoupX** 过滤）；同时其宿主-线粒体/核糖体 UMI 占比更低[r1]。
- **中间带 hepatocyte 的解离损伤**：IZ1/IZ2 在 scRNA-seq 中更丰富，但 **snRNA-up 基因在 scRNA-seq 中反而下降** → 提示解离损伤而非生物学差异[r1]。不得把 IZ 的 scRNA-seq 富集读作组织丰度。
- **肝细胞通路活性整体 snRNA-seq 更高**（代谢/解毒类通路），跨模态做通路比较须先做模态归一[r1]。
- **核专属"新亚型"不等于新细胞类型**：Chol-1（621 vs 134）、Chol-5（177 vs 33）、Mes3/Mes6 等核侧富集群的**绝对计数低**，且未见 scRNA-seq 侧独立支持（Chol-5 为 **BCL2 IHC 证实**，故非伪影）[r1]；未做 IHC/Visium 的核侧亚群一律按"候选"记账。
- **scRNA-seq-only 的免疫精细分型**：所有淋巴亚群在 scRNA-seq 中均更高；**TCR/BCR 与克隆性分析必须走 scRNA-seq**[r1]。而 `LYZ/S100A8/S100A9` 这类**炎性标记在 scRNA-seq 中更好检出**，故巨噬细胞炎性/非炎性比例（59% sc vs 46% sn）**不可跨模态直接比较**[r1]。
- **scmap-cell 投影失配**：把本图谱投影到既往健康肝 scRNA-seq 参考时**只回收 Chol-4 与 Chol-1**，即中间亚群需要 **sc+sn 合并图谱**才能解析 —— 既有 scRNA-seq-only 参考不能用于胆管亚型判型[r1]。
- **去垢剂不是变量**：NP-40 / Tween-20 / CHAPS 三种核裂解方案对簇结构影响可忽略，跨批次按此可放心合并[r1]。
- **双体**：Mes7 同时带 `RBP1/HGF/LRAT/DCN` 与淋巴细胞转录本 → 判为双体并**剔除**；不要把"间充质+淋巴"共表达簇当作真实杂交态[r1]。

## Notes

- **取材**：caudate lobe，神经学正常、可移植供体肝（4 例）——**无疾病臂**（无纤维化/肝硬化/NASH 对照），故本上下文不可用于 HSC 激活或瘢痕间充质判定；非患病对照见 [[aizarani2019_human_liver_atlas]]，疾病（硬化）语境见 [[human_cirrhotic_liver_cd45_npc_ramachandran2019]]。
- **平台**：10x Chromium 3′（v2/v3；Cell Ranger 3.01；GRCh38）+ 10x nuclei（GRCh38 含 intronic 序列）；空间为 10x Visium（16 µm spot，167.4 M reads）。相关 assay 页：[[harmony_batch_integration_paired_sc_sn]]。
- **核心方法学结论（feature 页）**：[[hepatocyte_zonation_technology_discordance_interzonal]]、[[snrna_vs_scrna_cell_recovery_modality_stratification]]、[[cholangiocyte_bipotent_progenitor_branching_pseudotime]]。
- **人类间充质三分**：HSC（Mes1/Mes5）vs 成纤维细胞（Mes2/Mes4）vs VSMC（Mes3/Mes6）；以 FACS 小鼠（健康/四氯化碳急性与慢性）跨物种相关性锚定：Mes1↔HSC、Mes2/Mes4↔fibroblast、**Mes3/Mes6↔VSMC（而非活化 HSC）** —— 纠正了长期以来的"人类 myofibroblast 簇 = 星状细胞"混同；**多数间充质 DE 基因仅在 snRNA-seq 达显著**[r1]。→ 已登记 `contradictions.md`（人肝间充质标签张力）。
- **轨迹**：Slingshot / diffusion maps 显示从 Chol-1 双潜能祖细胞**分叉向胆管与肝细胞两命运**；Chol-6 为同一祖细胞对的增殖臂；所有亚簇在 4 例供体**均存在**（非供体伪影）[r1] → [[cholangiocyte_bipotent_progenitor_branching_pseudotime]]。
- **冲突状态**：本批与既有 `[r1]..[rK]` 在 marker 极性/富集方向上无直接矛盾；但 (i) 本图谱把 Mes3/Mes6（`ACTA2+`）判为 **VSMC 而非激活 HSC**，与既往肝图谱把 `ACTA2+` 间充质统一标签为"stellate cell / myofibroblast"的写法存在张力；(ii) 本图谱的 Chol-1 "双潜能祖细胞"与 Aizarani 2019 的 TROP2^int 祖细胞为**不同数据集、不同判型体系（ANPEP/CD133 + NOTCH2 模块 vs TROP2 梯度）**。两点均已登记 `contradictions.md`，双方陈述并行保留。

## References

- [r1] Andrews, T. S., Atif, J., Liu, J. C., Perciani, C. T., Ma, X. Z., Thippard, C., MacParland, S. A., et al. (2022). Single-cell, single-nucleus, and spatial RNA sequencing of the human liver identifies cholangiocyte and mesenchymal heterogeneity. Hepatology Communications, 6(4), 821-840. 10.1002/hep4.1854 | year: 2022 | if: na | weight: 1