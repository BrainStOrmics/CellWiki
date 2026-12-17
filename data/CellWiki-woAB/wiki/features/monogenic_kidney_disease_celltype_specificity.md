---
id: monogenic_kidney_disease_celltype_specificity
type: feature
feature_kind: program
title: Mendelian Kidney Disease Gene Cell-Type Restriction (21/29 proteinuria → podocyte; RTA → IC; BP → DCT/PC; CKD/metabolites → PT)
aliases: [kidney disease gene cell-type specificity map, Figure 2 specificity map, cell-type restriction of monogenic kidney disease genes]
modalities: [rna, gwas_enrichment]
key_cells: [kidney_podocyte_nphs1_nphs2, kidney_intercalated_cell_atp6v1b1, kidney_dct_slc12a3_wnk, kidney_principal_cell_aqp2, kidney_proximal_tubule_s1_s2_s3]
---

# Mendelian Kidney Disease Gene Cell-Type Restriction

> 把已知人类肾病基因按**表达限制细胞类型**投影，可以读出一个「遗传风险在哪种细胞上起作用」的先验图（[r1] Fig. 2）。这张图的用途是**给候选细胞定标**，不是给细胞身份定标。

## Composition / Mapping

- **单基因蛋白尿（proteinuria）**: **21 / 29** 致病基因的表达**仅**见于 [[kidney_podocyte_nphs1_nphs2]] → podocyte 被定为「单基因蛋白尿的主导细胞」，即便内皮与近端小管也出现结构性改变[r1]。
- **肾小管酸中毒（RTA）**: `Atp6v1b1` 等 → 仅 [[kidney_intercalated_cell_atp6v1b1]]（IC 独占）[r1]。
- **血压（Mendelian BP / 单基因高血压-低钾）**: [[kidney_dct_slc12a3_wnk]]（`Wnk4`、`Wnk1`、`Klhl3`、`Slc12a3`）与 [[kidney_principal_cell_aqp2]]（`Nr3c2`、`Scnn1b`、`Scnn1g`、`Hsd11b2`，即 Liddle/PHA1/AME 类）双轴[r1]。
- **复杂性状（GWAS）**: BP → 集合管；**CKD / 血浆代谢物 / 肾结石 → 近端小管** [[kidney_proximal_tubule_s1_s2_s3]]（其转运体基因 `Slc17a3`/`Slc51a`/`Slc16a9`/`Slc34a1` 对应尿酸、胆汁酸、肉碱、磷酸盐）[r1]。

## Cross-modal Behavior

- **表达层限制（scRNA）**：本页所有陈述都建立在**单细胞转录组表达限制**之上；作者用大鼠肾段 bulk RNA-seq（[r1] fig. S8）与人免疫细胞 microarray（[r1] fig. S9）分别做了节段与免疫谱的正确性校验。
- **GWAS 富集（复杂性状）**：与单基因病不同，复杂性状的富集是**统计富集**（在该细胞类型高表达基因集中的过度代表），而非表达独占[r1]。
- **蛋白层**：仅 `JAG1` 一项有免疫荧光正交验证（与疾病特异性图无直接关系）[r1]。

## Specificity & Pitfalls

- **表达 restriction ≠ 功能专属**：21/29 只说明 mRNA 检出被限于 podocyte；不能推出「其它细胞无该基因功能」，也不能推出「该基因在 podocyte 以外的变异无表型」[r1]。
- **「21/29」的分母口径**：分母为作者整理的单基因蛋白尿基因集（29），不是全部肾病基因；转引时须保留口径与文献来源[r1]。
- **`Slc12a3` 命名陷阱**：`Slc12a3` 与 DCT/噻嗪类敏感 Na-Cl 共转运体对应，而 `Slc12a1` 对应髓袢升支的 Na/K/2Cl——两者在同侧血压轴但**不同细胞**（[[kidney_loop_of_henle_slc12a1]] vs [[kidney_dct_slc12a3_wnk]]），不可互换。
- **物种外推**：图由小鼠图鉴生成，人类对应基因集为策展对照；临床变异解读需人源表达证据[r1]。
- **缺性激素与年龄轴**：仅 7 只雄鼠，BP 相关基因的表达限制是否受性别/年龄调制在本图谱中无法检验[r1]。
- **与疾病位移的区分**：本页是「基因 → 细胞类型」的先验；疾病状态下的**群体位移**另见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]，二者不得互相替代[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B., Huang, H., & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- 归属 context：[[park2018_mouse_kidney_scrna_atlas]]。
- 该图亦是后续「以细胞类型为单位的靶点发现」范式的原型：先用表达限制定细胞，再在该细胞内找可成药通路。
- 与本页配套的可塑性页面：[[collecting_duct_ic_pc_interconversion_plasticity]]（同一轴上的疾病位移机制）。