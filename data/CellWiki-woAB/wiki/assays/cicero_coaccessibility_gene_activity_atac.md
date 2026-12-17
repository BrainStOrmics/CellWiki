---
id: cicero_coaccessibility_gene_activity_atac
type: assay
title: Cicero Co-Accessibility & Gene Activity Score Workflow (4.4M connections; promoter-linked distal regulatory wiring)
modality: chromatin
aliases: [Cicero co-accessibility, Cicero gene activity score, co-accessibility cis-regulatory wiring, gene activity score ATAC, Cusanovich 2018 Cicero]
---

# Cicero Co-Accessibility & Gene Activity Score Workflow

> Cusanovich 2018 的**核心方法学**：以 Cicero 在 436,206 个可及位点上构建**共可及性连接**，再把「启动子 + 与之连线的 distal 元件」汇总为 **gene activity score**，替代「仅启动子可及性」作为基因层读出。核心结论是：**细胞类型特异性承载于 distal regulatory wiring，而非启动子可及性本身**[r1]。

## Protocol Architecture

- **输入位点集**：4.4M co-accessibility connections 建立在 **436,206** 个 master peak list 可及位点上（图集来自 13 组织 / 17 样本 / 81,173 核）；见 [[sci_atac_mouse_cell_atlas_cusanovich2018]][r1]
- **连接数**：**4.4M 条 co-accessibility 连接**，其中位 **39,502 条/簇**[r1]
- **连接架构**：**50% distal–distal**、**37% distal–proximal**、**11% proximal–proximal**[r1]
- **distal 位点的启动子连接率**：**64%（232,766 / 362,293）** 的 distal 位点至少连到一个启动子[r1]
- **簇特异性连接**：**29%（69,071）** 的 distal 位点**仅在一个簇**中连到启动子；平均 **4.9 个 distal 位点 / 启动子 / 簇**[r1]
- **gene activity score 定义**：由「启动子 + 与之 co-accessible 的 cis 元件」的可及性汇总得到；作者报告其与**表达量的相关性优于单用启动子可及性**[r1]

## Detection Biases

- **共可及性是相关，不是因果**：Cicero 连接来自**跨细胞的共变**，需要位点在细胞间**存在可及性变异**才能检出；恒定可及的启动子-增强子对会被系统性漏检（同 [[sci_atac_seq_polyploid_nucleus_workflow]] 中对 Cicero 的口径警示）[r1]。
- **低深度下连接稀疏**：本图集每细胞最小仅 656 unique reads、中位 8,743–23,456，远浅于 10x scATAC；连接数的簇间差异部分来自**簇内细胞数与深度**，不是纯生物学[r1]
- **cluster-restricted 的 distal 位点占比 29% 是「下界」**：该数字是**在能被检出连接的位点中**的簇特异性比例；无法连线、或连线在多个簇中泛在的位点不会计入[r1]
- **gene activity score ≠ 表达量**：activity score 是可及性加权和，没有转录本稳定性/翻译控制信息；细胞类型特异性高但不表达的基因也会得高分，故作者用 GO/MPO 富集而非逐基因相关性来做簇注释[r1]
- **cluster-level pseudo-bulk 汇总**：连接与 activity score 均在**每簇 pseudo-bulk** 上计算（单细胞位点稀疏）——稀有类型的连线功效不足[r1]

## QC & Artifact Signals

- **连接方向性缺失**：co-accessibility 是无向图；`distal–proximal` 不等于「增强子→启动子」的方向性因果[r1]
- **11% proximal–proximal 连接**反映**启动子-启动子**邻接（常为双向启动子/邻近 TSS），不应读作「增强子-启动子」连接[r1]
- **跨簇连线冲突**：同一 distal 位点可在不同簇连到**不同启动子**（29% 的簇特异性即由此产生）——这既是发现信号（簇特异 wiring），也是注释陷阱：不能跨簇并集做连接表[r1]
- **与 HiChIP/HiC 的一致度有限**：co-accessibility 与 3D 接触图谱的重叠通常不高（同 [[hi_chip_vs_coaccessibility_loop_discordance]] 一类的已知分歧），两路线互为补充而非互证[r1]

## Cross-modal Alignment

- **下游用途 ①（簇注释）**：gene activity score 的 **GO/MPO 富集**被用于指派簇身份（91% 肝细胞 = cluster 3 的 lipid-metabolism GO 即由此得出）[r1]
- **下游用途 ②（dev wiring）**：β-globin LCR（HS1–6）与成人 `Hbb-b1`/`Hbb-b2`、3′HS1、−62/60、−85 HS 的连接沿红系伪时序分支 F4 **渐进增长**，而**胚胎/胎儿期球蛋白不被连线** → [[beta_globin_lcr_developmental_enhancer_wiring]]；分支 enhancer 集见 [[pseudotime_enhancer_branch_hematopoiesis_f1_f5]][r1]
- **下游用途 ③（跨图谱转移）**：gene activity score 与 scRNA 表达合并后做 PCA + KNN 标签转移 → [[scatac_scrna_knn_label_transfer_integration]][r1]
- **下游用途 ④（GWAS 层）**：activity score 派生基因集进入遗传力富集 → [[ldsc_cell_type_heritability_enrichment_gwas_lift]][r1]
- **与相关方法的关系**：本页是「co-accessibility → gene activity」的**簇级**版本；[[sci_atac_seq_polyploid_nucleus_workflow]] 记录了 Cicero 在人心（±250 kbp，15,000 抽样核，>0.1 阈值；中位连线距离 88.7 kbp）与胰腺/PBMC（1,028,428 连接，score>0.05，1 Mb 窗口）上的具体参数[r1]

## References

- [r1] Cusanovich, D. A., Hill, A. J., Aghamirzaie, D., Daza, R. M., Pliner, H. A., Berletch, J. B., ... & Trapnell, C. (2018). A Single-Cell Atlas of In Vivo Mammalian Chromatin Accessibility. Cell, 174(5), 1309-1324. 10.1016/j.cell.2018.06.052 | year: 2018 | if: 45.5 | weight: 41.5

## Notes

- **可迁移的第一条规则**：在报告任何"细胞类型特异增强子"之前，必须同时给出**该位点的启动子连接率**（本图集 64%）与**簇特异性比例**（29%）——否则无法区分「泛在调控元件」与「簇特异 wiring」[r1]。
- **可迁移的第二条规则**：gene activity score 的高分**不等于表达**；以 activity score 驱动的 GO/MPO 富集可以作为簇注释证据，但不能替代表达层验证[r1]。
- **可迁移的第三条规则**：连接表**不能跨簇并集**（29% 的 distal 位点在单一簇中改变其目标启动子）[r1]。
- 配对 context：[[sci_atac_mouse_cell_atlas_cusanovich2018]]。
- 双保留警告：本页与 [[sci_atac_seq_polyploid_nucleus_workflow]] 对 Cicero 的**参数口径不同**（簇级 pseudo-bulk vs 100k-scale、不同距离窗口/score 阈值）——引用具体数字时必须写明出自哪一套。