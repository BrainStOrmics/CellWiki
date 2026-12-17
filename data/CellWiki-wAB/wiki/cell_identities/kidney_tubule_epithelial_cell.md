---
id: kidney_tubule_epithelial_cell
type: cell_identity
granularity: lineage
title: Kidney Tubule Epithelial Cell (broad lineage; Cdh16Cre-mTmG; metanephric-mesenchyme-derived clusters 2–5)
aliases: [Renal tubule epithelial cell, Kidney tubular epithelial cell, TEC, Tubule epithelium (Park 2018 clusters 2-5), Cdh16+ tubule cell]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [kidney_collecting_duct_cell, kidney_proximal_tubule_s1_s2_s3, kidney_loop_of_henle_slc12a1, kidney_dct_slc12a3_wnk]
core_signature:
  rna:   { pos: [Cdh16, Epcam, Krt8, Krt18], neg: [Pecam1, Ptprc] }
  protein: { pos: [CDH16 (Cdh16-Cre), E-cadherin] }
---

# Kidney Tubule Epithelial Cell (broad lineage)

> 肾脏**肾单位上皮**的广谱谱系板（Park 2018 聚类 2–5）：来源于**后肾间充质（metanephric mesenchyme）**，与**输尿管芽（ureteric bud）**来源的集合管上皮（[[kidney_collecting_duct_cell]]，聚类 6–8）构成肾脏上皮的两条独立发育来源[r1]。本页只写泛谱系门控与子类索引，**不做分段 marker 表**（见各子页）。

## Contexts

### Mus musculus · Kidney (adult, healthy male)
- **RNA** (`scRNA`, droplet 10x, whole-kidney suspension; 43,745 post-QC cells / 7 male mice): 聚类 2–5 共同门控 +Cdh16[r1], +Epcam[r1], +Krt8[r1], +Krt18[r1]；谱系纯度排除 -Pecam1[r1]（非内皮）, -Ptprc[r1]（非免疫）
- **Lineage validation** (`Cdh16Cre-mTmG` reporter, fig. S10): 报告阳性信号覆盖**皮质肾小管上皮**，即本谱系对应 `Cdh16` 启动子活性区间[r1]
- **Lineage geometry** (全肾 16 簇层次聚类): 后肾间充质来源上皮簇 2–5 **互相聚合**，与输尿管芽来源簇 6–8 **分列两支**；免疫与内皮各自独立成支 —— 支持「分段身份由发育来源决定」的读法[r1]
- **Segment bulk cross-check** (大鼠微解剖分段 bulk RNA-seq, fig. S8): 本谱系内各簇与对应解剖分段的 bulk 表达谱相关，用于给聚类指派 PT / 亨利袢 / DCT 身份[r1]
- **Mitochondrial caveat** (fig. S2–S3): 高线粒体基因比例与**溶质转运程序**相关（能量需求高的肾小管节段），**不是**应激或低质量信号；且分群不由线粒体含量驱动[r1] → 见 [[scrna_10x_3p]] 的通用 QC 阈值，勿在高耗能节段上直接剔除高 MT% 细胞

## Distinguishing

- **vs [[kidney_collecting_duct_cell]]**: 判别轴是**发育来源**而非单基因 —— 本谱系 = 后肾间充质来源（簇 2–5，皮质肾单位）；集合管 = 输尿管芽来源（簇 6–8，`Aqp2`/`Atp6v1b1` 轴）。全肾层次聚类中两支**平行而非嵌套**，任何跨这两支共享的「泛上皮」基因（`Cdh16`/`Epcam`）**不能**用于二者区分[r1]。
- **vs [[kidney_renal_endothelial_kdr]]**: 内皮为 `Kdr`+ 独立簇，`-Cdh16`；本文将其置于独立大分支，与上皮不混合[r1]。
- **vs [[kidney_pericyte_vsmc_mesangial_like]]**: 壁细胞/间质簇与内皮同属 cluster 1 侧（基质–血管区室），`-Cdh16`[r1]。
- **子页索引（谱系内分段）**: [[kidney_proximal_tubule_s1_s2_s3]]（簇 3）· [[kidney_loop_of_henle_slc12a1]]（`Slc12a1`+ 髓袢升支）· [[kidney_dct_slc12a3_wnk]]（`Slc12a3`+ 远曲小管）。三者 `parent` 均指向本页。
- **注意 Granularity**: 本页为 `lineage` 级「宽板」，其 `core_signature` 刻意只保留泛上皮门控；任何**分段判据**必须回到子页，不得在宽板上堆叠分段 marker 造成「万能 marker 表」[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B. B., ... & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **粒度选择**：`granularity: lineage` + `parent: epithelial_cell`；`cl_id: CL:0000066`（epithelial cell 借用本体层级），**不表示**存在独立的「kidney tubule epithelial cell」CL 术语。
- **命名去除论文前缀**：Park 2018 的簇标签（cluster 2–5）已收入 `aliases` 语义描述，跨论文通用名取「renal tubule epithelial cell」。
- **采样限制（作者自陈转述）**：全部样本为**雄性**小鼠、稳态、未处理；没有雌性、没有疾病模型（CKD 模型与人 CKD 活检只用于**去卷积**，非单细胞）[r1] —— 性别/疾病态下的本谱系组成不可外推。
- **Tissue 槽位**：解剖组织为 `Kidney`；「CKD / 疾病模型」等只能出现在 context 页条件括号中，不得写入 Tissue 槽位。
- **批量与稀有类型**：downsampling triage（40k→10k→3k→1k，fig. S5）显示**稀有类型最先丢失**；判定某分段是否「缺失」前须先确认是否被抽样深度抹平[r1]。