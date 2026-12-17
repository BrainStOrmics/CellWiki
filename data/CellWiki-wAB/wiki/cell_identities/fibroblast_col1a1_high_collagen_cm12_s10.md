---
id: fibroblast_col1a1_high_collagen_cm12_s10
type: cell_identity
granularity: cell_state
title: COL1A1+ COL1A2+ COL3A1+ High-Collagen Connective-Tissue Fibroblast (S10; CM12 Breast Module; Declines Post-Menopause)
aliases: [S10, s10-COL1A1, S10 fibroblast, High-collagen connective-tissue fibroblast, Collagen-rich fibroblast, CM12 S10]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_breast_lobule_cm12_s06, fibroblast_col15a1_progenitor, mycaf_lrrc15_terminal, fibroblast_pi16_progenitor]
core_signature:
  rna:
    pos: [COL1A1, COL1A2, COL3A1, DCN, LUM]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    neg: [CD45, CD31, CD326]
---

# COL1A1+ COL1A2+ COL3A1+ High-Collagen Connective-Tissue Fibroblast (S10)

> 人类跨组织**通用（universal）**高胶原成纤维亚型之一；核心门控：`COL1A1+ COL1A2+ COL3A1+`（间质胶原), 伴随 `+DCN +LUM`、`-EPCAM -PTPRC -PECAM1`。在乳腺中为 **CM12（乳腺模块）** 的三大特化成纤维成分之一（S06 / S09 / S10），并沿**绝经轨迹一致下降**——是全库中「以细胞外基质产出为身份锚点、以激素状态为丰度轴」的表型样本。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x 3′ scRNA-seq`, 2,293,951 cells / 706 samples / 35 tissues / 317 donors): +COL1A1[r1], +COL1A2[r1], +COL3A1[r1], +DCN[r1], +LUM[r1]; 谱系排除 `-EPCAM`（上皮）、`-PTPRC`（CD45）、`-PECAM1`（CD31）[r1]
- **Protein 门控**: 沿用泛成纤维谱系排除面 `-CD45 -CD31 -CD326(EPCAM)`（与 `-EPCAM/-PTPRC/-PECAM1` 的 RNA 排除一一对应）→ 谱系层证据见 [[fibroblast]][r2]；本图谱**未**产出 S10 的蛋白层实测数据[r1]
- **Universal 属性**: S10 属成纤维细胞 **S01–S12 共 12 个 universal 亚型** 之一（S01–S04 为最普适的四支）——即在多数被取样的器官间共享，而非单组织特异[r1]
- **取谱约束（跨图谱可比性）**: 本图谱**仅收录新鲜组织 10x 单细胞 RNA-seq**（刻意排除 snRNA-seq 与冷冻组织，以规避核-浆组分偏置）；QC 500–8,000 genes、线粒体 <20%、Scrublet 同型/异型 doublet 去除；统一 **21,812 基因**注释集[r1]
- **注释链路**: scIB 基准测试 → **BBKNN** 整合 → Leiden 聚类 → CellTypist（Immune_All_High/Low）[r1]

### Homo sapiens · Breast (normal / pre-menopausal)
- **RNA** (`10x 3′ scRNA-seq`, 乳腺 MCP dot-plot，Ext. Data Fig. 9): +COL1A1[r1], +COL1A2[r1], +COL3A1[r1]（高胶原 `MCP`）；与 S06（小叶相关）、S09（导管相关）共同构成 **CM12**[r1]
- **Spatial** (`10x Visium` + `cell2location` 反卷积 + `CellCharter` niche): S10 在乳腺切片上有明确空间映射（Ext. Data Fig. 9）[r1]
- **Module**: CM12 = **乳腺特化模块**（CoVarNet 12 个跨组织模块中的生殖/乳腺支）→ 见 [[cm12_breast_menopausal_fibroblast_trajectory]][r1]

### Homo sapiens · Breast (post-menopausal)
- **NoV / 丰度 Delta**: **绝经后 S10 比例一致下降**；与之相对 S09 与免疫细胞基本不变，S06 下降出现更晚[r1]
- **Program shift（模块级）**: CM12 的**绝经前**高表达程序以炎症 / HLA 基因为主，**绝经后**转为 **SCGB2A2, SCGB1D2** 高（二者即乳腺肿瘤生物标志物）[r1]
- **Pseudotime 复现（独立数据集）**: PHATE 伪时间沿「绝经前 → 绝经后」排布，成纤维**炎症评分沿伪时间 LOESS 单调下降**[r1]
- **Caveat（作者自陈）**: 模块活性下降在 **>50 岁后趋缓**，提示该轴更贴近**绝经生物学**而非纯计时年龄；且细胞–细胞互作方向**未做因果验证**[r1]

### Homo sapiens · Breast (tumor)
- **Annotation transfer**: 泛癌图谱以 **TOSICA** 迁移学习（prob ≥0.5）将肿瘤细胞注释回健康亚型；S10 为其一，但**癌环境中的丰度/状态重排不在本页结论范围**（见 [[pan_cancer_cross_tissue_rewiring_atlas_shi2025]]）[r1]

## Distinguishing

- **vs [[fibroblast_breast_lobule_cm12_s06]]**: 二者同属 CM12 乳腺模块，但 S06 为**小叶/小叶周解剖定位**的成纤维，S10 以**高胶原（COL1A1/COL1A2/COL3A1）** 为判据、定位在结缔组织间质；绝经轨迹上 **S10 先降、S06 后降**，是区分两表型的可操作时间窗[r1]。
- **vs [[fibroblast_col15a1_progenitor]]（c03-COL15A1）**: 二者都在跨组织通用池内，但 c03 是**上皮周/基底膜祖细胞**（`+COL15A1 +DPT +LAMA2 +COL18A1 +APOD`、`+CD34 +CD55`、FOXP2 regulon）；S10 是**间质胶原产出端**（`+COL1A1 +COL1A2 +COL3A1`），不携带 `COL15A1/LAMA2` 基底膜组合[r1,r2]。
- **vs [[fibroblast_pi16_progenitor]]（c05-PI16）**: c05 为**血管周祖细胞**（`+PI16 +MFAP5 +ACKR3 +FBN1`, `-ACTA2 -LRRC15`）；S10 不落在血管周祖细胞状态，胶原产出更高[r1,r2]。
- **vs [[mycaf_lrrc15_terminal]]（c04-LRRC15）**: c04 为**肿瘤终末肌成纤维细胞**（`+LRRC15 +FAP +COL10A1 +MMP11 +ADAM12`）；共同点仅是胶原输出。S10 是**稳态通用成纤维亚型**，`-LRRC15 -FAP -COL10A1`，且不属肿瘤终末分化程序[r1,r2]。
- **vs [[fibroblast_breast_lobule_cm12_s06]] 之外的乳腺 S09**: S09 为**导管相关、与免疫细胞空间共定位**的 CM12 成分，绝经后**基本不变**——是绝经轨迹中的「锚点」参照群[r1]。

## Annotation Pitfalls

- **S 编号为图谱内部标签**：`S10` 是 Shi 2025 健康图谱的簇编号（S01–S14 stroma），跨数据集复用前须以 `COL1A1/COL1A2/COL3A1` 高胶原组合 + `DCN/LUM` 确认，**不得以编号直接对齐**其它图谱的成纤维簇[r1]。
- **"universal" ≠ 等比例**：S10 虽被列为 universal 亚型，但各组织中比例差异大；S01–S04 才是普及度最高的一档，跨组织比例**不可直接相互比较**[r1]。
- **Universe = 非上皮、非 ECM 基因、非微生物信号**：CM 框架（含 CM12）**明确排除上皮细胞、ECM 基因本体与微生物来源信号**，因此「高胶原」这一身份在 CM 打分层面只体现为其所属模块（CM12）活性，而非直接进入模块定义[r1]。
- **CM 是共现（co-occurrence）而非邻近性**：CoVarNet 依据 NMF 因子权重建节点、相关细胞对建边——局部与远距共现都计入；**不得把 CM12 共现等价于空间相邻**；空间相邻需另用 Visium 的 colocalization 与 aggregation 两个分数分别判读（见 [[spatial_colocalization_vs_aggregation_score]]）[r1]。
- **绝经轨迹的因果性缺位**：S10 下降为**关联性**观察（横断面 + 伪时间），激素因果未在人体中做干预验证；且 >50 岁后差异趋缓[r1]。
- **snRNA-seq 对照不可用**：本图谱**未纳入** snRNA-seq；若要与核转录组数据集比较，需自行扣除核-浆组分偏置（常见 `MALAT1` 高、胞浆胶原 mRNA 低）[r1]。
- **`COL1A1/COL1A2` 亦高表达于部分活化内皮与肿瘤细胞**：单纯胶原高不等于成纤维身份，须联合 `-PTPRC -PECAM1 -EPCAM` 与 `+DCN +LUM` 门控[r1]。

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50
- [r2] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- **Child state of [[fibroblast]]**（`CL:0000057`）；与 [[fibroblast_breast_lobule_cm12_s06]] 同为 [[cm12_breast_menopausal_fibroblast_trajectory]] 的成分。
- **建页锚点**：新论文的簇名 `S10` / `s10-COL1A1` 记入 `aliases`，`id` 保持 marker 语义（去编号化）。
- **与既有 universal 成纤维页的关系**：Gao 2024（[r2]）的 universal 轴为 **progenitor（c03/c05）→ intermediate（c16）→ terminal myoF（c04）**；Shi 2025（[r1]）的 universal 轴为 **S01–S12 稳态亚型谱**，S10 落在「胶原高产稳态间质」一格。二者**轴不同**，不应互为父子或互相替代；重叠仅在共享 `COL1A1/COL1A2/DCN/LUM` 的泛成纤维门控上。
- **母上下文**：[[cross_tissue_human_healthy_atlas_shi2025]]（健康，2.29M cells）与 [[pan_cancer_cross_tissue_rewiring_atlas_shi2025]]（泛癌，3.04M cells，TOSICA 转移注释）。
- **方法学上下文**：模块构建见 [[covarnet_multicellular_module_cooccurrence]]；模块活性向下游 bulk / 空间数据的可移植性见 [[gt_ex_gtex_bulk_module_classification_cmt]]。
- **年龄轴的横向关联**：本页的「绝经下降」属激素/年龄轴；脾脏的年龄轴表现为 CM05 活性上升 + 8 个 AP-1 hub TF 收敛（见 [[spleen_ageing_ap1_regulon_convergence]]）——两条年龄轴方向相反，**不可互相外推**。