---
id: park2018_mouse_kidney_scrna_atlas
type: context
title: Mouse Kidney Single-Cell Transcriptomic Atlas (Park 2018; 43,745 cells, 7 male mice, 21 cell types)
species: Mus musculus
tissue: Kidney
uberon_id: UBERON:0002113
aliases: [Mouse Kidney Park 2018 Atlas, Park 2018 Kidney Cell Atlas, mouse whole-kidney droplet atlas]
conditions: [normal, ckd_folic_acid, human_ckd_biopsy_crosscheck]
---

# Mouse Kidney Single-Cell Transcriptomic Atlas (Park 2018)

> 健康成年小鼠**全肾**无偏 droplet scRNA-seq 先验池（7 只雄鼠、57,979 捕获 / **43,745 过 QC**、**16 无监督簇 → 21 个主要细胞类型**）。本页只写**空间分区 / 候选先验池 / 群体 Delta**；marker 门控请查各 `cell_identity` 页。图鉴的三重校验：Nphs2Cre / SclCre / Cdh16Cre-mTmG 谱系报告[fig. S10]、大鼠肾段 bulk RNA-seq 相关性[fig. S8]、人免疫细胞 microarray 相关性[fig. S9]（[r1]）。

## Spatial Compartments

- **Glomerulus（血管球）**: [[kidney_podocyte_nphs1_nphs2]]（内脏上皮）、[[kidney_renal_endothelial_kdr]]（毛细血管内皮）、[[kidney_pericyte_vsmc_mesangial_like]]（系膜样壁细胞）；Nphs2Cre-mTmG 与 SclCre-mTmG 分别验证前后两者[r1]
- **Proximal tubule（皮质/外髓迷路）**: [[kidney_proximal_tubule_s1_s2_s3]]（簇 3），S1/S2/S3 三亚段 + PCT/PST 二分（[r1] fig. S7）
- **Loop of Henle（髓放线 / 外髓）**: [[kidney_loop_of_henle_slc12a1]]（簇 2 系髓袢升支；降支小节落于簇 1 间质/血管群内）[r1]
- **Distal convoluted tubule**: [[kidney_dct_slc12a3_wnk]]（簇 4）
- **Collecting duct（集合管，ureteric-bud 起源，簇 6–8）**: [[kidney_principal_cell_aqp2]]、[[kidney_intercalated_cell_atp6v1b1]]、[[kidney_collecting_duct_transitional_cell]]；三者构成 `Aqp2 ↔ Atp6v1b1` 连续谱，见 [[collecting_duct_ic_pc_interconversion_plasticity]] 与 [[notch_jag1_hes1_intercalated_to_principal_axis]] [r1]
- **Peritubular capillary / interstitium**: [[kidney_renal_endothelial_kdr]]、[[kidney_pericyte_vsmc_mesangial_like]]（簇 1 子簇，同簇内含降支与内皮子群）[r1]
- **Immune compartment**: 巨噬细胞、中性粒细胞、NK 细胞独立成簇，与上皮分离[r1]

**谱系几何（lineage geometry）**：ureteric-bud 起源的簇 6–8 与 metanephric-mesenchyme 起源的上皮簇 2–5 在聚类上彼此**分离**；免疫与内皮各自外分。这一二分是本图谱所有后续疾病基因特异性推断的解剖学前提[r1]。

## Cell Roster

### normal（健康成年雄鼠，7 只）
- **Epithelial — 肾单位（metanephric mesenchyme 起源，簇 2–5）**: [[kidney_proximal_tubule_s1_s2_s3]]、[[kidney_loop_of_henle_slc12a1]]、[[kidney_dct_slc12a3_wnk]]、[[kidney_podocyte_nphs1_nphs2]]；上级门控页 [[kidney_tubule_epithelial_cell]]（Cdh16Cre-mTmG 验证）[r1]
- **Epithelial — 集合管（ureteric bud 起源，簇 6–8）**: [[kidney_collecting_duct_cell]]（上级）、[[kidney_principal_cell_aqp2]]（簇 6）、[[kidney_intercalated_cell_atp6v1b1]]（簇 7，含 A-IC / B-IC 子簇）、[[kidney_collecting_duct_transitional_cell]]（簇 8，**本图谱首次命名**）[r1]
- **Vascular / Mural**: [[kidney_renal_endothelial_kdr]]、[[kidney_pericyte_vsmc_mesangial_like]]（同属簇 1 的多个子簇）[r1]
- **Immune**: 巨噬细胞、中性粒细胞、NK 细胞（与本批未建页的独立簇）[r1]
- **Undefined / 细胞周期簇（簇 9、16）**: 本图谱中**唯一**高表达细胞周期基因的两个簇（[r1] fig. S18）；身份未定，注释时不得直接并入相邻谱系

### ckd_folic_acid（叶酸诱导 murine CKD）
- **Delta — 集合管重排**: 交替分布的 IC/PC 空间图式丢失；`Aqp2+` 群↑，`Atp6v1b1+`/`Adgrf5+` 群↓；去卷积复现 IC→PC 位移，并伴**总血 CO₂ 下降**（代谢性酸中毒）——见 [[ckd_ic_to_pc_shift_metabolic_acidosis]] [r1]

### human_ckd_biopsy_crosscheck（91 例人 CKD 活检，高血压+糖尿病）
- **Delta — 跨物种复核**: PC/IC 比值高于健康肾，伴 `HES1`（活跃 Notch）升高与更差组织学纤维化评分；PC 增殖或 IC 死亡基因**不能**解释该比值变化[r1]

## Annotation Pitfalls

- **线粒体高 ≠ 应激**：高线粒体基因细胞与**溶质转运程序**（能量需求高的肾段）相关，而非解离应激（[r1] fig. S2–S3）；聚类也不由线粒体含量驱动。不可用 MT% 阈值把 PT 判为低质量。
- **稀有类型在下采样中最先丢失**：40k→10k→3k→1k 的稀释试验（[r1] fig. S5）显示稀有细胞先消失；本图谱要求簇的贡献来自 **>4/7 批次**，因此小簇（如簇 8 过渡细胞）在低细胞数重聚类中会直接消失——「未回收 ≠ 不存在」。
- **仅 7 只雄鼠**：无雌性、无年龄梯度、无节段纯化；性激素相关与髓质梯度相关解读须留白。
- **簇编号 ≠ 细胞类型**：16 簇对 21 细胞类型，一个簇内常含多类型（簇 1 = 内皮 + 壁细胞 + 降支）；引用时以 cell_identity 页 id 为准，勿用簇号当身份。
- **疾病基因特异性是「表达层」限制**：见 [[monogenic_kidney_disease_celltype_specificity]]——21/29 单基因蛋白尿基因仅见于 podocyte，是 **RNA 表达限制**的读法，不等于功能已在其它细胞被排除[r1]。
- **集合管「双阳性」细胞**：[[kidney_collecting_duct_transitional_cell]] 为 `Aqp2+ Atp6v1b1+`，既非 PC 亦非 IC；若以 `Aqp2` 单阳性划 PC、以 `Atp6v1b1` 单阳性划 IC，会把它两端重复计数。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **上游资料**：全肾悬液 droplet scRNA-seq（10x 类平台），未做节段 FACS 富集；节段标识依靠 marker 与图 S7 的 PT 亚段再聚类。
- **物种差异未建立**：本页只覆盖小鼠；人肾对应 context 页尚未建，跨物种搬运集合管与 PT marker 前先查各自 cell_identity 页的物种限定。
- **抗体验证**：`JAG1` 蛋白在集合管中为 IC 独占（免疫荧光），与 `Jag1` mRNA 的 IC 高/PC 低一致[r1]（见 [[notch_jag1_hes1_intercalated_to_principal_axis]]）。