---
id: bulk_deconvolution_dirichlet_mds
type: assay
title: Bulk RNA-seq Cell-Proportion Deconvolution (DirichletReg) + isoMDS Compositional Separation of Age (p<0.005)
modality: rna
aliases: [DirichletReg deconvolution, isoMDS compositional age separation, bulk composition deconvolution]
---

# Bulk RNA-seq Deconvolution (DirichletReg) + isoMDS Compositional Age Separation

> 用 scRNA-seq 参考分布对 **bulk RNA-seq** 做细胞比例回归（**DirichletReg**，Dirichlet 回归天然适配「比例之和为 1」的组成数据），再用 **isoMDS** 在组成空间里检验年龄是否可分离。核心产出不是一个比例表，而是一条**方法学警告**：**组成变化本身就能伪造 bulk 差异表达**[r1]。

## Detection Biases

- **组成 ≠ 细胞内在状态**：isoMDS 能把 **3-mo vs 22-mo 分开（p<0.005）**，说明两年龄的 bulk 差异表达里**包含纯粹的组成位移** —— 把 bulk age-DE 直接读作「细胞内转录变化」会系统性高估[r1]
- **参考依赖**：比例估计依赖 scRNA 参考的簇定义与完整性；参考缺失的细胞类型（如本图谱稀有群体）其真实占比不会被恢复[r1]
- **Dirichlet 假设**：比例向量的方差随均值变化（异方差），须用 Dirichlet 回归；普通线性/对数比线性模型会低估"高比例类型"的方差[r1]
- **bulk 队列与 scRNA 队列不同批**：去卷积验证用 3-mo vs 22-mo（n=3），scRNA 为 3-mo vs 24-mo（n=8/7）—— **年龄点与样本量均不重合**，比例结论只在定性层面对齐[r1]

## QC & Artifact Signals

- **阳性对照（组成轴能被独立确认）**：**纤毛:club 比值随年龄上升**被本方法**与** `Foxj1`/`CC10` 免疫染色（2,647 cells, 28 airways, 2 mice/age）**双重确认** —— 见 [[aged_airway_ciliated_club_ratio_shift]] [r1]
- **其他被确认的组成扩张**：CD4+/CD8+ T cells、**嗜酸性粒细胞**、**经典单核细胞**（`Ly6c2+`）[r1]
- **阴性对照口径**：若某 bulk age-DE 在 scRNA 层面同向且同细胞类型内亦成立（且被流式分选 bulk 复现），才可按细胞内在程序读（如 [[aging_mhc1_upregulation_epithelial_flow_validated]]）[r1]
- **p<0.005 只是「可分」，不是效应量**：isoMDS 可分并不表示组成位移解释了大部分差异表达；须逐基因判断[r1]

## Cross-modal Alignment

- **对齐链**：scRNA（[[dropseq_scrna_whole_lung_angelidis2019]]）→ 比例参考 → bulk（3-mo vs 22-mo）→ isoMDS；另配**流式分选 AM + AT2 bulk RNA-seq（n=4/age）**，即**先把细胞类型分出来再做 bulk**，直接把组成混杂因子消掉[r1]
- **与蛋白臂的关系**：组成位移**不能**解释蛋白层的 mRNA–蛋白解耦（如 [[collagen_iv_mrna_protein_decoupling_aging]]），后者是半衰期/周转问题而非比例问题[r1]
- **报告边界**：本 assay 的输出是「组成位移的量级」，不是「细胞状态变化」；任何把 isoMDS 结果当作机制结论的引用都不成立[r1]

## References

- [r1] Angelidis, I., Simon, L. M., Fernandez, I. E., Strunz, M., Mayr, C. H., Greiffo, F. R., ... & Schiller, H. B. (2019). An atlas of the aging lung mapped by single cell transcriptomics and deep tissue proteomics. Nature Communications, 10, 963. 10.1038/s41467-019-08831-9 | year: 2019 | if: 14.7 | weight: 11.2

## Notes

- **参数**：`DirichletReg`（R）拟合比例；`isoMDS`（MASS）做组成空间排序；3-mo vs 22-mo bulk（n=3/age）[r1]
- **作者自陈的最大 caveat**：**composition 是 bulk age-DE 的混杂因子** —— 本页即该 caveat 的操作化记录[r1]
- **上游 context**：[[angelidis2019_aging_mouse_lung_dropseq_proteomics]] [r1]
- **待补**：把组成位移量化为「每个基因的 bulk 差异中被组成解释的百分比」（当前论文只给定性可分性）；人肺同类分析 [r1]