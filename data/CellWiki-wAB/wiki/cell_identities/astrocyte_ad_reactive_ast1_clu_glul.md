---
id: astrocyte_ad_reactive_ast1_clu_glul
type: cell_identity
granularity: cell_state
title: Reactive AD-Associated Astrocyte Subpopulation Ast1 (CLU+ GLUL+; female-enriched)
aliases: [Ast1, Ast1 (Mathys 2019), AD-associated astrocyte Ast1]
cl_id: CL:0000127
parent: astrocyte
confused_with: [astrocyte, microglia_ad_associated_mic1_apoe_c1qb]
core_signature:
  rna:
    pos: [CLU, GLUL, AQP4]
    neg: [PTPRC, P2RY12]
---

# Reactive AD-Associated Astrocyte Subpopulation Ast1 (CLU+ GLUL+; female-enriched)

> [[astrocyte]] 的 AD-rich 反应性状态（Mathys 2019 共 4 个 Ast subpopulation）。判别：`+CLU`（AD 风险基因）+`+GLUL`；**female-enriched**。本页同时承载该文最重要的**方法学示范**：`APOE` 在星形胶质中**下调**、在微胶质中**上调** —— bulk 组织无法回收这种 opposite-directionality。

## Contexts

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem)
- **RNA** (`10x 3' v2 snRNA-seq`, 48 ROSMAP, 70,634 核 post-QC；见 [[snrna_10x_3p_v2_postmortem_pfc]]): +CLU[r1], +GLUL[r1]
- **主类型门控**：星形胶质主类型以 `AQP4` 为阳性标志[r1]；Ast1 的三联需与主类型门控分层判读（先 `+AQP4` 确认星形胶质身份，再 `+CLU/+GLUL` 定亚群）
- **DEG 极性（与神经元相反）**：星形胶质主类型 AD 相关 DEG **多数为上调**（ astrocytes are net-upregulated ）[r1] —— 构成「神经元下调 / 胶质上调」双向轴的一侧
- **`APOE` 方向（本页最重要观测）**：星形胶质中 `APOE` **下调**，而 [[microglia_ad_associated_mic1_apoe_c1qb]] 中 `APOE` **上调**[r1] —— 同一基因在同一组织内的**相反方向**变化，是 bulk 组织不可回收 opposite-directionality 的**经典示范**（见 [[cell_state_vs_subtype_abundance_confound]]）
- **性别组成**：**female-enriched**[r1]（AD 相关亚群 Ex4/Ast1/Oli0/Mic1 皆为 female-enriched；镜像为 male-enriched、no-pathology 的 Ast0）
- **晚期共享 proteostasis 上调**：cross-cell-type 的上调模块（`HSP90AA1`, `HSPA1A`, `HSPB1`, `CRYAB`）在**晚期**才跨主类型出现；下调基因则始终保持 cell-type-specific[r1]（见 [[ad_early_late_pathology_transcriptional_two_phase]]）
- **正交验证**：FACS-sorted `NeuN+` 核 RT-qPCR（6/6 中 5 个确认）、bulk ROSMAP（n=484）、RNAscope、IHC[r1]
- **nuclear readout 前提**：低丰度/低 RNA 的胶质核在核数据中检出深度更低[r1]（见 [[nuclear_vs_cellular_read_composition]]）

### Homo sapiens · Prefrontal cortex (AD / no-pathology, postmortem) · 统计与组成学限制
- **统计功效**：胶质主类型核数较少 → **DEG 数更少**、检出功效更弱[r1]；Ast1 的「DEG 少」不可直接读作「变化小」
- **state vs abundance**：本数据**无法区分 Ast1 是「新状态」还是「扩张/存活亚群」**[r1]（见 [[cell_state_vs_subtype_abundance_confound]]）

## Distinguishing

- **vs [[astrocyte]]（本页 parent）**：parent 为稳态星形胶质身份（`+AQP4/+GFAP/+SLC1A2/+SLC1A3/+ALDH1L1/+SOX9`、`-PTPRC/-P2RY12`）；本页是 **AD-rich 的 cell_state 层**，判别依赖 `+CLU/+GLUL` 与 female-enrichment。`CLU` 亦是 AD 风险基因与经典 reactive-astrocyte marker —— 不得把 `CLU` 当作稳态星形胶质门控。
- **vs [[microglia_ad_associated_mic1_apoe_c1qb]]**：Mic1 为 `+CD74/+HLA-DRB1/+C1QB/+CD14/+APOE`（MHC-II-high，female-enriched）；两者**同为 AD-rich/female-enriched**，但 `APOE` 极性**相反**（Mic1 上调 vs 本页下调）—— 这是本页最必须标注的对照，也是禁止用 bulk 结论互套的直接理由[r1]。
- **vs Ast0（同主类型的镜像亚群）**：Ast0 为 **no-pathology, male-enriched**[r1]；判读 AD 富集时必须同时给出对照轴（AD-pathology vs no-pathology × 性别）。
- **vs `GFAP`-hi 反应性读法**：在成年疾病语境中不得用 mouse 全神经系统图谱的「`Gfap`-hi = 环境驱动的纤维性/界膜」判据替代本页的 `CLU/GLUL` 亚群判别（see [[astrocyte]] 记录的区域型/环境型 cautions）[r1]。

## Annotation Pitfalls

- **`CLU` 是 AD 风险基因，不是身份专属 marker**：`CLU` 既出现在 AD 遗传风险清单，也作为 reactive astrocyte 的经典标志[r1]；它在本页的判别力来自与 `GLUL` 的共现，而非单独使用。
- **`APOE` 与 bulk 结论互斥**：任何引用「AD 脑中 APOE 升高/降低」的 bulk 表述都必须限定细胞类型 —— 本页下调、微胶质上调[r1] 不可合并成「APOE 上调」。
- **state vs abundance（首要）**：Ast1 的富集可能是 cell-state 转变也可能是丰度/易感性差异[r1]；写作须保留两说。
- **低丰度导致的 DEG 数量偏差**：胶质 DEG 更少主因是核数少/统计功效低[r1]，不可据 DEG 数目比较「受影响程度」。
- **female-enriched 不等于女性特异**：这是组成比例偏移[r1]，非女性专属；机制未做。
- **核内 dropout**：低 RNA 胶质核（每核检出基因数可低至神经元的约一半）[r1] 中 `CLU/GLUL` 单核缺失不作排除依据；须 cluster-level。
- **因果方向未解**：作者明确声明任一模态的因果方向（神经保护 vs 致病、响应 vs 驱动）未解决[r1]。

## References

- [r1] Mathys, H., Davila-Velderrain, J., Peng, Z., Gao, F., Mohammadi, S., Young, J. Z., ... & Tsai, L.-H. (2019). Single-cell transcriptomic analysis of Alzheimer's disease. Nature, 570(7761), 332-337. 10.1038/s41586-019-1195-2 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **粒度**：`cell_state`（AD 相关亚群，非独立谱系）；`parent` = [[astrocyte]]（`cl_id = CL:0000127`，仅作本体层级锚定）。
- **上下文页**：[[mathys2019_ad_pfc_snrna_rosmap]]；测序手册：[[snrna_10x_3p_v2_postmortem_pfc]]。
- **4 个 Ast subpopulation**：Mathys 2019 共 4 个（Ast0–Ast3）；Ast1 为 AD-rich/female-enriched 一支，Ast0 为 no-pathology/male-enriched[r1]。完整 marker 表待补。
- **bulk 局限的原文语境**：bulk RNA 被 Ex 与 Oli 信号主导、微胶质被低估，且无法回收 opposite-directionality（`APOE` 的微胶质上调/星形胶质下调即典型）[r1]。
- **待补**：Ast1–Ast3 逐亚群 marker；`CLU/GLUL` 蛋白层验证（IHC/RNAscope）；层/区分布；mouse 反应性星形胶质（DAA）对应关系。