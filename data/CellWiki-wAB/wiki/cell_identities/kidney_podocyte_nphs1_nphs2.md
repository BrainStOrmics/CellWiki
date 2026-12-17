---
id: kidney_podocyte_nphs1_nphs2
type: cell_identity
granularity: cell_type
title: Kidney Podocyte (Nphs1+ Nphs2+; novel Cdkn1c+ Bcam+; 21/29 monogenic proteinuria genes restricted)
aliases: [Podocyte, Glomerular visceral epithelial cell, Visceral epithelial cell of glomerulus, NPHS2+ podocyte, Cluster podocyte (Park 2018)]
cl_id: CL:0000653
parent: epithelial_cell
confused_with: [kidney_renal_endothelial_kdr, kidney_pericyte_vsmc_mesangial_like, kidney_proximal_tubule_s1_s2_s3]
core_signature:
  rna:
    pos: [Nphs1, Nphs2, Cdkn1c, Bcam]
    neg: [Kdr, Slc34a1, Aqp2, Ptprc]
---

# Kidney Podocyte (Nphs1+ Nphs2+; novel Cdkn1c+ Bcam+)

> 肾小球脏层上皮细胞（glomerular visceral epithelial cell）——小鼠全肾 unbiased scRNA-seq 图谱中**唯一**的足细胞簇，门控 `Nphs1+ Nphs2+`，并由 **`Cdkn1c` + `Bcam`** 这两个此前未用于足细胞注释的标记共同强化[r1]。本文最重要的功能性结论是**细胞类型特异性**：人类 **21/29 个孟德尔型蛋白尿致病基因**的表达被限制在足细胞之内[r1] —— 尽管内皮与近端小管同样在结构上受累，**单基因蛋白尿的致病细胞是足细胞**（见 [[monogenic_kidney_disease_celltype_specificity]]）。

## Contexts

### Mus musculus · Kidney (healthy adult, normal — whole-kidney droplet scRNA-seq)
- **RNA** (`scRNA`, 10x droplet, whole kidney; 7 male mice, 57,979 pre-QC / **43,745 post-QC** cells; 16 clusters → 21 cell types): +Nphs1[r1], +Nphs2[r1], +Cdkn1c[r1], +Bcam[r1] —— `Cdkn1c` 与 `Bcam` 为本文**新提**的足细胞标记，与经典 `Nphs1`/`Nphs2` 同簇共富集[r1]
- **Lineage reporter** (`Nphs2Cre-mTmG`, merged with untreated mouse kidney scRNA-seq): 报告阳性细胞落在本簇，与转录本定义互证[r1]
- **Lineage geometry**: 足细胞属**上皮区室**，但与后肾间充质来源的小管上皮（clusters 2–5，[[kidney_tubule_epithelial_cell]]）分开；与输尿管芽来源的集合管（clusters 6–8，[[kidney_collecting_duct_cell]]）亦分开 —— 见 [[park2018_mouse_kidney_scrna_atlas]][r1]
- **Rarity / detection**: 足细胞为**低丰度**群体，在全肾悬液中比例极小；本文的降采样分诊（downsampling 40k → 10k → 3k → 1k cells）显示稀有类型最先掉出，故**低比例簇的存在不应读作「缺失」**[r1]
- **Disease-gene specificity** (`Mendelian`, Fig. 2): 人类单基因**蛋白尿**致病基因 **21/29 仅表达于足细胞**；同批检验中肾小管酸中毒基因限于 [[kidney_intercalated_cell_atp6v1b1]]、血压基因限于 [[kidney_dct_slc12a3_wnk]] 与 [[kidney_principal_cell_aqp2]]、CKD/血浆代谢物基因限于 [[kidney_proximal_tubule_s1_s2_s3]] [r1]
- **Complex traits** (`GWAS`, 本文以人-鼠直系同源基因集在细胞类型上做富集): 单基因蛋白尿为**足细胞限制**；复杂性状（CKD、血浆代谢物、肾结石）信号则不落在足细胞而落在近端小管[r1]

### Mus musculus · Kidney (anatomy-guided scRNA-seq with psychrophilic-protease dissociation)
- **RNA** (`scRNA`, 10x Chromium, anatomy-guided dissection; 2M+2F C57BL/6J, 31,265 cells): +Nphs1[r2], +Nphs2[r2], +Pth1r[r2]
- **Severe underrepresentation caveat**: 足细胞因**强细胞间连接**（cell-cell junctions）抵抗酶解分离，在 scRNA-seq 数据中**严重低估**（severely underrepresented）[r2] —— 即便使用改良低温蛋白酶方案（psychrophilic-protease protocol，见 [[psychrophilic_protease_dissociation_protocol]]），足细胞的回收率仍远低于组织学预期比例
- **Novel marker**: `Pth1r`（PTH/PTHrP receptor）在本图谱中被观察到在足细胞中**高表达**[r2] —— 提示足细胞可能直接响应 PTH/PTHrP 信号，但此发现在 [r1] 中未被报告
- **Non-epithelial bias**: 本图谱的上皮优化分离方案导致非上皮细胞（免疫、基质、内皮）回收固有偏差[r2]；足细胞的低回收属于同一技术偏置谱的一部分

## Distinguishing

- **vs [[kidney_renal_endothelial_kdr]]**: 肾小球内皮与足细胞同处肾小球，但内皮由 `Kdr`(VEGFR2) 定义、`SclCre-mTmG` 谱系报告阳性；两条谱系在本文的降维空间**明确分离**，不得因同属肾小球而混标[r1]。足细胞为 `-Kdr`。
- **vs [[kidney_pericyte_vsmc_mesangial_like]]**: 系膜样壁细胞落在 cluster 1 的亚簇中（与内皮、血管平滑肌同区），属**间质/壁细胞**区室；足细胞是**上皮**（脏层上皮），本文的上皮-间质/内皮-免疫分离在聚类层面成立[r1]。不得以「肾小球内细胞」作为合并判据。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]**: 小管侧以 `Slc34a1`/`Slc17a3`/`Slc51a`/`Slc16a9` 定义；`Nphs1`/`Nphs2` 在近端小管不表达[r1]。本页不得借 `Slc34a1`（近端小管同样强阳）作判据。
- **泛上皮门控（非本页专属）**: 足细胞仍属上皮区室，但 `Cdh16Cre-mTmG`（小管上皮报告）在本图谱中用于标记**小管**簇（clusters 2–5），不等于足细胞；因此**不得**把 `Cdh16` 谱系阳性当作足细胞门控[r1]。
- **非免疫/非集合管排除**: 足细胞不属免疫区室（本文免疫簇为巨噬细胞、中性粒细胞、NK，与本簇在聚类层面分开，故 `-Ptprc`）；亦不表达集合管的水通道 `Aqp2`（`-Aqp2`，见 [[kidney_principal_cell_aqp2]]）[r1]。
- **命名陷阱**: `Cdkn1c`（p57^KIP2）是普遍使用的细胞周期/CIP/KIP 家族基因，**单独阳性不构成足细胞身份**；本页仅将其作为与 `Nphs1`/`Nphs2` **联合**的强化标记（本文原文即并列陈述）[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., Mak, M., Knecht, A. L., Polak, L., Debnath, J., Gross, B., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7
- [r2] Ransick, A., Lindström, N. O., Liu, J., Zhu, Q., Guo, Z., Alvarado, G. F., Kim, A. D., & McMahon, A. P. (2019). Single-Cell Profiling Reveals Sex, Lineage, and Regional Diversity in the Mouse Kidney. Developmental Cell, 51(3), 399-413.e7. 10.1016/j.devcel.2019.10.005 | year: 2019 | if: 10.7 | weight: 7.2

## Notes

- **为何足细胞是「单基因蛋白尿的细胞」**: 本文的论点是**细胞类型限制性表达**——21/29 个孟德尔型蛋白尿基因只在一个簇里表达，这个簇就是足细胞；因此即便表型的结构损害涉及内皮与近端小管，**遗传风险的作用位点**是足细胞[r1]。这是「用健康图谱去定位疾病基因的作用细胞」的方法学示范，汇总见 [[monogenic_kidney_disease_celltype_specificity]]。
- **忠实度声明**：本页 `core_signature` 仅收录 [r1] 正文/图表明确给出的四个标记（`Nphs1`、`Nphs2`、`Cdkn1c`、`Bcam`）；`neg` 项由 [r1] 的聚类分离与细胞类型对照推出，未引入文献常识外推。[r2] 新增的 `Pth1r` 仅在正文引用，未纳入 `core_signature`。
- **cluster 标签**: 本文的 21 个细胞类型中，足细胞为独立类型（未使用 `s0X_` 类前缀命名）；原论文图表标签已收入 `aliases`。
- **粒度为 `cell_type`**: 足细胞在本文中**未**再做亚聚类（无足细胞亚型/状态），故不与任何 `cell_state` 子页挂钩；如后续文献在小鼠中给出足细胞亚型，再以 `parent: kidney_podocyte_nphs1_nphs2` 挂接。
- **技术 caveat**: 全肾悬液中的足细胞丰度低、体大而脆弱，常规酶解易丢失；本文以 7 只雄性小鼠合并（**单一性别**）作为稳态参考，未覆盖雌性、年龄与品系变异[r1]。[r2] 进一步确认足细胞因强细胞间连接抵抗酶解而在 scRNA-seq 中**严重低估**，即便采用改良低温蛋白酶方案亦未能完全解决[r2]。
- **`Pth1r` 新发现 caveat**: [r2] 观察到足细胞高表达 `Pth1r`，但此标记未在 [r1] 中出现，且尚未有独立研究以蛋白层验证其在足细胞的特异性；当前仅作为转录组层观察记录。
