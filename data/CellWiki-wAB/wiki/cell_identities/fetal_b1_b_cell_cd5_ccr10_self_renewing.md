---
id: fetal_b1_b_cell_cd5_ccr10_self_renewing
type: cell_identity
granularity: cell_type
title: Putative Fetal B1 B Cell — CD5-hi CD27+ SPN(CD43)+ CCR10-subset-specific, IL7R-low, IGHM-hi IGHD-low, Productive Light Chains
aliases: [Fetal B1 B cell, Putative B1 cell, Prenatal B1 cell, Fetal B-1 cell, CD5+ CD43+ fetal B cell, CCR10+ fetal B cell, B1 B cell]
cl_id: CL:0000819
parent: b_cell
confused_with: [b_cell, memory_b_cell, plasma_cell, age_associated_b_cell_itgax_tbx21, taab_b_abc_fcrl4]
core_signature:
  rna:
    pos: [CD5, CD27, SPN, CCR10, IGHM]
    lo: [IL7R, IGHD]
    neg: [CD3E, SDC1]
  protein:
    pos: [CD20, CD5, CD27, CD43]
    neg: [CD3]
  chromatin:
    motifs: [NFKB1, REL]
---

<!-- 注释锚点（供本页判读）：protein neg 门控写作 `-CD3`；染色质 motif 写作 `motif:NFKB1`, `motif:REL`（NF-κB 亚基）-->

# Putative Fetal B1 B Cell

> 胎儿期**自我更新**的 B 谱系：`CD5^hi CD27+ SPN(CD43)+`、**CCR10 仅在亚群中阳性**、`IL7R^low`、`IGHM^hi IGHD^low`、配对的**生产性轻链**；`B1:mature-B` 比值在**第一 → 第二孕期下降**，**唯独胸腺中 B1 持续存在**；功能读出为**自发分泌 IgM**（CCR10^hi 组分最高）[r1]。**成体中没有任何 B 细胞群体与产前 B1 转录组相似** —— 这是一个**胎儿限制**的 B 细胞身份[r1]。

## Contexts

### Homo sapiens · Multi-organ Fetal (4–17 pcw, normal)
- **RNA** (`10x scRNA-seq`, 908,178 QC-passed cells / 127 populations): +CD5（**全 B 区室最高**）[r1], +CD27[r1], +SPN (CD43)[r1], +CCR10（**亚群特异**）[r1], lo:IL7R[r1], +IGHM（高）[r1], lo:IGHD[r1]；**配对生产性轻链**（productive light chain）为其特征[r1]
- **Proliferation / self-renewal**: **循环细胞比例高于成熟 B**（提示自我更新而非外周扩增）[r1]
- **Abundance Delta**: **最早孕期胚胎中频率最高**；`B1 : mature-B` 比值**随孕期（1st → 2nd trimester）下降**，**但胸腺例外 —— B1 在胸腺中持续存在**（见 [[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]）[r1]
- **BCR repertoire** (`paired BCR-seq`, 14,506 B cells): **N/P 核苷酸添加更短、CDR3 junction 更短**；**轻链突变频率低于**成熟 B 与成体 B；V(D)J 使用**与成熟 B 不同**；**克隆扩增极小**（repertoire 多样）[r1]
- **Functional / signaling**: B 细胞**活化评分升高**，**TNF-α / NF-κB 转录因子活性升高** —— 解读为**类 tonic BCR 信号**（无需外来抗原的持续 BCR 张力）[r1]
- **Protein-based readout** (`ELISpot`, 冻存胎脾 F144 17 pcw / F145 15 pcw): **自发 IgM 分泌**，其中 **CCR10^hi 组分最高**；分选 B 组分的 scRNA-seq（F149, 18 pcw）见 [[elispot_spontaneous_igm_secretion_sorted_b_intermediates]] [r1]
- **Niche / localization axis**: 配体 **CCL28** 见于**骨髓基质（chondrocyte, osteoblast）**、**肠上皮**、**皮肤（keratinocyte / melanocyte）** —— 与 CCR10 受体构成候选的组织定位线索[r1]

### Homo sapiens · Thymus (fetal, 4–17 pcw) — 唯一的 B1 持续器官
- **RNA** (`scRNA-seq`): B1 信号在**胸腺中跨孕期持续**（与其余器官的下降相反）[r1]
- **Spatial** (`Visium`, 16 & 18 pcw 胸腺): B 细胞亚群位于**胸腺相关淋巴聚集体**内（与 ILC、巨噬细胞共处）[r1]

### Homo sapiens · Bone marrow / Gut / Skin (fetal) — CCL28 轴
- **Niche 配体**: CCL28 由 BM 基质（chondrocyte/osteoblast）、肠上皮、皮肤 keratinocyte/melanocyte 表达[r1]

## Distinguishing

- **vs [[b_cell]]（mature/naive B）**: 成熟 B 的 `CD5` 阴性/低、`CD27` 分 naive/memory、`IGHM`/`IGHD` 双阳（naive）而非 `IGHM^hi IGHD^low`；B1 则以 **`CD5^hi + CD27+ + SPN(CD43)+ lo:IL7R + IGHM^hi IGHD^low`** 为组合门控，且**循环比例更高**、**BCR 更少 N/P 添加、轻链突变更低**、**克隆扩增极小**[r1]。
- **vs [[memory_b_cell]]**: memory B 为 `CD27+`、但具**类别转换**与**突变**积累、跨组织克隆共享；本型为 `IGHM^hi IGHD^low`、**低突变**、**无克隆扩增**、**成体无对应物**[r1]。
- **vs [[plasma_cell]]**: 浆细胞 `+SDC1(CD138) +MZB1 +XBP1 +PRDM1`；本型保留 `+MS4A1(CD20)`、**无 SDC1**，但**已具备自发 IgM 分泌能力**（ELISpot 阳性）—— 即「分泌功能性，非浆细胞身份」[r1]。
- **vs [[age_associated_b_cell_itgax_tbx21]]（ABC）**: ABC 是**成体**群体，门控 `+ITGAX(CD11c) +TBX21 +FCRL2 lo:CR2 CD27−`，在健康供体中**不克隆扩增**；本型是**胎儿限制**、`+CD5 CD27+ SPN(CD43)+ CCR10±`，**无 ITGAX/TBX21 门控**[r1]。
- **vs [[taab_b_abc_fcrl4]]（肿瘤相关非典型 B）**: TAAB 为肿瘤语境、`FCRL4+ FCRL5+ ITGAX+ TBX21+`、**克隆扩增显著、SHM/CSR 高**；本型为**产前、克隆扩增极小、轻链突变低**，两者不得互标[r1]。
- **vs [[fetal_monocyte_cxcr4_hi_bm_retention]] 等胎儿限制髓系状态**: 同属"胎儿限制、成体无对应物"这一类论断，但谱系完全不同[r1]。

## Annotation Pitfalls

- **"putative" 是原文措辞**：作者以 *putative* B1 命名（基于 `CD5/CD27/CD43/CCR10` 表型 + 自发 IgM 分泌 + 自我更新），**并非**谱系追踪确证；不得在页面内写成已确立的 B1 谱系[r1]。
- **`CD5` 不是 B 谱系特异**：`CD5` 亦标记 T 细胞与部分 ILC；判型须带 `+MS4A1(CD20)/+CD19/-CD3E`[r1]。
- **`CCR10` 是亚群特异而非泛 B1 门控**：B1 内部只有**部分**细胞 `CCR10+`；**用 `CCR10+` 作为唯一门控会漏掉 CCR10− B1**。ELISpot 分层（CCR10^hi / CCR10^lo CD27+CD43+ / CCR10^lo CD27−CD43+ / CCR10^lo CD27−CD43−）正是为处理这一异质性而设[r1]。
- **`SPN`(CD43) 在 3′ scRNA 深度低**：低表达/低深度下阴性**不等于**表达缺失；须合并 `+CD5 +CD27 +IGHM` 组合[r1]。
- **`IL7R` 为 "low" 而非阴性**：本型是 `lo:IL7R`，与成熟/naive B 的 IL7R 高表达区分；不可硬门控为 `-IL7R`[r1]。
- **"无成体对应物" 是双向的不对称论断**：本文同时报告**所有成体 B 亚群（progenitor、naive、memory、plasma）都有产前对应物**，而**产前 B1 无成体对应物**；引用时必须双侧同时写出（见 [[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]）[r1]。
- **器官覆盖不足**：Milo 差异丰度对 yolk sac、MLN、kidney、gut 因"连续 2-pcw 箱不足 3 个"被排除 —— 这些器官中 B1 的"无变化"不等于"不存在变化"[r1]。
- **FACS 分选组分混杂**：文库含未分选 / CD45+ / CD45− 三种组分，比例比较须带 FACS 校正（Milo confounder）[r1]。
- **胸腺持续 vs 其余器官下降**：凡引用 B1:mature-B 下降必须同时写"胸腺例外"，否则把胸腺误并入全局趋势[r1]。

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Teichmann, S. A. (2022). Mapping the developing human immune system across organs. Science, 376(6599), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000819`（B-1 B cell）作宽带借用[r2]；lineage 父级为 [[b_cell]]。
- 主 context 页：[[suo2022_developing_human_immune_system_cross_organ_atlas]] [r1]。
- 配套 feature：[[b1_to_mature_b_ratio_gestational_decline_thymic_exception]]（比值下降 + 胸腺例外；成体无对应物 vs 产前全覆盖的不对称）[r1]。
- 配套 assay：[[elispot_spontaneous_igm_secretion_sorted_b_intermediates]]（自发 IgM 分泌，CCR10^hi 最高）[r1]。
- 关联但不同型：[[age_associated_b_cell_itgax_tbx21]]（成体 ABC）、[[taab_b_abc_fcrl4]]（肿瘤 TAAB）—— **三者不得合并**。
- 待补：B1 的蛋白层多标（CD5/CD27/CD43/CCR10 FACS 四标）；产前 B1 的谱系追踪；B1 在出生后/儿童期的残留定量；CCL28–CCR10 轴的**功能性**验证（当前只有表达定位 + 相关性）。