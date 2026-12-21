---
id: kidney_pericyte_vsmc_mesangial_like
type: cell_identity
granularity: cell_type
title: Kidney Pericyte / Vascular Smooth Muscle / Mesangial-Like Mural Cell
aliases: [Kidney pericyte, Renal pericyte, Renal VSMC, Glomerular mesangial-like mural cell, Stromal/vascular subcluster 1 mural cells (Park 2018)]
cl_id: CL:0000669
parent: pericyte
confused_with: [kidney_renal_endothelial_kdr, fibroblast, kidney_loop_of_henle_slc12a1]
core_signature:
  rna:   { pos: [Acta2, Rgs5, Pdgfrb, Des], neg: [Kdr, Cdh16, Ptprc] }
---

# Kidney Pericyte / Vascular Smooth Muscle / Mesangial-Like Mural Cell

> 肾脏**壁细胞（mural）**区室：涵盖周细胞、血管平滑肌与**系膜样**细胞的转录组，是聚类 1 内的一个**子簇**，与内皮同处基质–血管区室[r1]。本文对该群的读法是**基质/血管邻近成分**，与肾小管上皮及集合管上皮均不共簇。

## Contexts

### Mus musculus · Kidney (adult, healthy male)
- **RNA** (`scRNA`, droplet 10x, whole-kidney; 43,745 post-QC cells / 7 male mice): +Acta2[r1], +Rgs5[r1], +Pdgfrb[r1], +Des[r1]（壁细胞收缩/基质程序）; 排除 -Kdr[r1]（子簇层面与内皮区分）, -Cdh16[r1]（非上皮）, -Ptprc[r1]（非免疫）
- **Subcluster provenance**: 属**聚类 1 的子聚类**（与内皮 subclusters 并列），故 cluster 1 是**混合基质–血管区室**，不能整体命名为内皮或壁细胞[r1]
- **Spatial adjacency（组织学读法）**: 本子簇**邻近内皮**、且**邻近髓袢降支（DLH）**——DLH 簇被归入同一基质/血管亚聚类 1，源于髓袢细段与血管在解离中的缠绕[r1]
- **Lineage geometry** (全肾 16 簇层次聚类): 与内皮同属**独立于两支上皮（簇 2–5、簇 6–8）与免疫**的基质–血管分支[r1]
- **Validation**: 本文用 `SclCre-mTmG` 验证**内皮**、`Nphs2Cre-mTmG` 验证**足细胞**、`Cdh16Cre-mTmG` 验证**肾小管上皮**；**没有**针对壁细胞/系膜的特异报告小鼠行，故本页身份依据为转录组程序 + 解剖邻近，而非遗传学谱系追踪[r1]

## Distinguishing

- **vs [[kidney_renal_endothelial_kdr]]**: 同处聚类 1，判别靠子簇而非粗簇 —— 内皮 `Kdr`+/`Pecam1`+；本页壁细胞为收缩/基质程序且 `-Kdr`（子簇层面）[r1]。**禁止**用 `Pdgfrb` 在两页间互判（两者均可表达该受体）。
- **vs [[kidney_loop_of_henle_slc12a1]]（DLH 簇）**: 降支虽被并入 subcluster 1，但属**上皮**、`+Cdh16`、节段特异表达溶质转运体；本页 `-Cdh16`[r1]。subcluster 归属是解离缠绕的**技术性邻近**，不是细胞身份。
- **vs 成纤维细胞（fibroblast）**: 本文的基质区室与壁细胞子簇未做严格切割；`Acta2`/`Des` 与肌成纤维共享，**不得**仅凭 `Acta2` 判定壁细胞（须联合 `Rgs5`/`Pdgfrb` 与解剖定位）[r1]。本页 `parent` 挂在 pericyte（`CL:0000669`）仅作本体层级借用；**系膜样**成分与周细胞/VSMC 在本文转录组层面**未分离**。
- **vs 上皮两支**: `-Cdh16`/`-Epcam` 排除 [[kidney_tubule_epithelial_cell]] 与 [[kidney_collecting_duct_cell]][r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B. B., ... & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **命名去除论文前缀**：本文以「pericyte / vascular smooth muscle / mesangial」合并描述（属聚类 1 子簇），无独立编号；该三合一的描述性标签已收入 `aliases`。
- **粒度选择**：`granularity: cell_type` + `parent: pericyte`；**未**拆 pericyte / VSMC / mesangial 三个 `cell_state` 子页 —— 本文未提供三者的判别基因集，强行拆分即为外推。
- **系膜样（mesangial-like）措辞**：本文用转录组相似性描述，**无**系膜细胞特异的遗传学或形态学验证；不得据此把肾小球系膜细胞（glomerular mesangial cell）当作已确认身份。
- **缺报告小鼠**：三类报告（`SclCre`/`Nphs2Cre`/`Cdh16Cre`）都不覆盖本页，这是本文对壁细胞区室最大的证据等级限制[r1]。
- **疾病关联**：本文的孟德尔/复杂性状富集（蛋白尿→足细胞；RTA→IC；BP→DCT/PC；CKD/代谢物→PT）**均未**落到本页 → 见 [[monogenic_kidney_disease_celltype_specificity]]；不得在未获文献支持时给壁细胞指派疾病靶点。
- **QC 提示**：高线粒体基因比例在高耗能节段与溶质转运程序相关（fig. S2–S3）[r1]，基质/血管簇通常 MT% 较低，若壁细胞子簇出现高 MT% 应先怀疑解离损伤而非生物学。