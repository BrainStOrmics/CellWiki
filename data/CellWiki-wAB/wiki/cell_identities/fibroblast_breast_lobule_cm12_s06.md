---
id: fibroblast_breast_lobule_cm12_s06
type: cell_identity
granularity: cell_state
title: Breast Lobule-Associated Fibroblast (S06; CM12 Breast Module)
aliases: [S06, s06-LOBULE, S06 fibroblast, Lobule-associated fibroblast, Breast lobular fibroblast, CM12 S06]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_col1a1_high_collagen_cm12_s10, fibroblast_col15a1_progenitor, fibroblast_pi16_progenitor]
core_signature:
  rna:
    pos: [COL1A1, DCN, LUM, PDGFRA]
    lo: [COL3A1]
    neg: [EPCAM, PTPRC, PECAM1]
  protein:
    neg: [CD45, CD31, CD326]
---

# Breast Lobule-Associated Fibroblast (S06)

> 人类乳腺**小叶相关（lobule-associated）**成纤维细胞亚型；Shi 2025 健康图谱成纤维簇 `S06`，**CM12（乳腺特化模块）** 的三大成分之一（S06 / S09 / S10）。核心门控为泛成纤维门控 `+COL1A1 +DCN +LUM +PDGFRA`（`-EPCAM -PTPRC -PECAM1`）+ **小叶解剖定位**；沿绝经轨迹下降**晚于** S10。

## Contexts

### Homo sapiens · Breast (normal)
- **RNA** (`10x 3′ scRNA-seq`; 图谱共 2,293,951 cells / 706 samples / 35 tissues / 317 donors): 泛成纤维门控 +COL1A1[r1], +DCN[r1], +LUM[r1], +PDGFRA[r1]; 谱系排除 `-EPCAM`（上皮）、`-PTPRC`（CD45）、`-PECAM1`（CD31）[r1]
- **Protein 门控**: 沿用泛成纤维谱系排除面 `-CD45 -CD31 -CD326(EPCAM)`（对应 RNA 侧 `-PTPRC/-PECAM1/-EPCAM`）→ 谱系层证据见 [[fibroblast]][r2]；本图谱**未**产出 S06 的蛋白层实测数据[r1]
- **Marker dot-plot（Ext. Data Fig. 9）**: S06 与 S09、S10 一并展示为该乳腺模块的组成亚型；与 [[fibroblast_col1a1_high_collagen_cm12_s10]]（高胶原 `COL1A1/COL1A2/COL3A1`）相比，**胶原三联的高表达归属 S10**，S06 的判别依赖**小叶解剖定位**而非胶原强度[r1]
- **Spatial** (`10x Visium` + `cell2location` + `CellCharter`): S06 有乳腺切片的空间映射（Ext. Data Fig. 9）[r1]
- **Module**: CM12 = 乳腺特化模块（CoVarNet 12 模块之生殖/乳腺支）→ 见 [[cm12_breast_menopausal_fibroblast_trajectory]][r1]
- **注释链路**: scIB 基准 → **BBKNN** 整合 → Leiden + CellTypist（Immune_All_High/Low）；QC 500–8,000 genes、线粒体 <20%、Scrublet 去 doublet、统一 21,812 基因注释集；**仅新鲜组织 10x 单细胞数据（不含 snRNA-seq / 冷冻组织）**[r1]

### Homo sapiens · Breast (post-menopausal)
- **丰度 Delta**: 绝经后 **S06 下降，但晚于 S10**；S09（导管相关、免疫共定位）与浸润免疫细胞**基本不变**，被作者用作导管共定位的「锚点」[r1]
- **Module-level shift**: CM12 活性**绝经后下降**；绝经前以**炎症 / HLA 程序**为高，绝经后转为 **SCGB2A2, SCGB1D2** 高[r1]
- **轨迹复现（独立数据集）**: PHATE 伪时间按「绝经前 → 绝经后」排列，成纤维炎症评分沿伪时间 LOESS 下降[r1]
- **Caveat（作者自陈）**: 活性下降在 **>50 岁后趋缓**，提示反映绝经生物学而**非单纯计时年龄**；细胞–细胞互作**因果未解**[r1]

### Homo sapiens · Breast (tumor)
- **Annotation transfer**: 泛癌图谱用 **TOSICA**（prob ≥0.5）将肿瘤细胞转注回健康亚型；S06 为其一，癌环境丰度重排另见 [[pan_cancer_cross_tissue_rewiring_atlas_shi2025]][r1]

## Distinguishing

- **vs [[fibroblast_col1a1_high_collagen_cm12_s10]]（S10）**: 同属 CM12，但判据不同——S10 以 **`COL1A1/COL1A2/COL3A1` 高胶原**为表型锚点、属**结缔组织间质**；S06 以**小叶解剖定位**为锚点。绝经轨迹上 **S10 先降、S06 后降**，构成可操作的时间窗[r1]。
- **vs [[fibroblast_col15a1_progenitor]]（c03-COL15A1）**: c03 是**跨组织通用祖细胞**、上皮周/基底膜定位（`+COL15A1 +DPT +LAMA2 +COL18A1 +APOD`、`+CD34 +CD55`、FOXP2 regulon）；S06 为**乳腺（小叶）解剖定位**的成纤维，不携带该基底膜祖细胞组合[r1,r2]。
- **vs [[fibroblast_pi16_progenitor]]（c05-PI16）**: c05 为**血管周通用祖细胞**（`+PI16 +MFAP5 +ACKR3 +FBN1`, `-ACTA2 -LRRC15`）；S06 不依赖血管周定位，且非通用祖细胞轴[r1,r2]。
- **vs S09（导管相关，本页无独立页）**: S09 与免疫细胞**空间共定位**、绝经后**基本不变**；S06 与 S10 才是绝经后下降的两支[r1]。
- **通用 vs 组织特异**: 本页 S06 属**组织/器官解剖位点特异**的稳态亚型；当注释遇到跨组织共享的成纤维（尤其 S01–S04 最普适档）时应优先考虑通用亚型而非 S06[r1]。

## Annotation Pitfalls

- **S 编号为图谱内部标签**：`S06` 是 Shi 2025 健康图谱的成纤维簇编号（S01–S14 stroma），跨数据集复用前须确认解剖位点与 `COL1A1/DCN/LUM/PDGFRA` 门控，**不得以编号直接对齐**_Gao 2024 的 `cXX` 或其它图谱簇[r1]。
- **"lobule-associated" 依赖空间信息**：小叶定位来自 Visium 空间映射与组织学对照，纯 scRNA-seq 无法直接读出；脱离空间证据时，S06 与 S10 的表型差距**仅靠转录组难以稳健区分**[r1]。
- **CM12 非邻近性定义**：CoVarNet 以 NMF 因子权重为节点、相关细胞对为边，**局部与远距共现均计入**；CM12 共现**不等价于空间相邻**，空间相邻须用 Visium 的 colocalization 与 aggregation 分数分别判读（见 [[spatial_colocalization_vs_aggregation_score]]）[r1]。
- **CM 框架的排除项**：**上皮细胞、ECM 基因本体、微生物来源信号均被排除**在 CM 框架之外；因此 CM12 成员判定不掺入 ECM 基因列表[r1]。
- **未纳入 snRNA-seq**：图谱仅用新鲜组织 10x 单细胞 RNA-seq（刻意排除核转录组以规避组分偏置）；若要迁移到 snRNA-seq 数据集，需自行扣除核-浆偏置[r1]。
- **绝经轨迹是关联性证据**：横断面（跨供体年龄/状态）+ 伪时间排序 + LOESS 趋势，**未经激素干预或谱系示踪**；且原始细胞–细胞互作因果未解[r1]。
- **比例绝对值的跨组织不可比性**：跨 35 组织的整合图谱中，簇比例受取样组织构成影响；`S06` 的「乳腺相关」判断须在同组织内比较[r1]。

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50
- [r2] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8

## Notes

- **Child state of [[fibroblast]]**（`CL:0000057`）。
- **建页锚点**：论文原始簇名 `S06`（图谱内部编号）收入 `aliases`，`id` 保留生物学语义（乳腺小叶相关成纤维）。
- **与既有成纤维页的轴差异**：Gao 2024（[r2]）的通用轴是 **progF（c03/c05）→ intermediate（c16）→ myoF（c04）**；Shi 2025（[r1]）的通用轴是 **S01–S12 稳态亚型谱**，其中 CM12 由 **S06 + S09 + S10** 三支组成。S06 不在前者任何一支上——**两条轴正交，不可互设父子或互相替代**。
- **两条年龄轴的对照（重要）**：乳腺 CM12 随**绝经**活性**下降**（本页），而脾脏 CM05 随**年龄**活性**上升**、并伴随 8 个 AP-1 hub TF 的收敛（见 [[spleen_ageing_ap1_regulon_convergence]]）。两者方向相反，属不同器官/不同机制轴，**不可互相外推**。
- **母上下文**：[[cross_tissue_human_healthy_atlas_shi2025]]（健康图谱）与 [[pan_cancer_cross_tissue_rewiring_atlas_shi2025]]（泛癌图谱，TOSICA 转移注释）。
- **方法学上下文**：模块构建见 [[covarnet_multicellular_module_cooccurrence]]；模块活性的 bulk 可移植性见 [[gt_ex_gtex_bulk_module_classification_cmt]]。
- **排除组提示**：本图谱对单组织特异/代表性不足的簇（如 B09 生发中心 B、M13/M14 中性粒细胞、S18 骨骼肌）**排除出 CM 构建**，见 [[excluded_subsets_single_tissue_caveats]]；S06 虽为乳腺解剖位点特异但**未**被排除，仍作为 CM12 成员参与模块构建。