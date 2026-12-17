---
id: kidney_renal_endothelial_kdr
type: cell_identity
granularity: cell_type
title: Kidney Endothelial Cell (Kdr/VEGFR2+; SclCre-lineage; glomerular + peritubular capillary)
aliases: [Renal endothelial cell, Kidney EC, Kdr+ endothelial cell, SclCre-mTmG endothelial cluster, Glomerular and peritubular capillary endothelium (Park 2018 cluster 1 subclusters)]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [kidney_pericyte_vsmc_mesangial_like, kidney_tubule_epithelial_cell, kidney_collecting_duct_cell]
core_signature:
  rna:   { pos: [Kdr, Pecam1, Cdh5], neg: [Cdh16, Aqp2, Ptprc] }
  protein: { pos: [KDR/VEGFR2, CD31 (PECAM1)] }
---

# Kidney Endothelial Cell (Kdr/VEGFR2+)

> 肾脏血管内皮：以 `Kdr`（VEGFR2）为判别基因[r1]，构成独立于上皮的自身簇。本文的区间读法是**肾小球内皮 + 管周毛细血管内皮**并存于同一 endothelial 簇（`SclCre-mTmG` 报告验证），与肾小管/集合管上皮**截然分离**，不形成过渡态。

## Contexts

### Mus musculus · Kidney (adult, healthy male)
- **RNA** (`scRNA`, droplet 10x, whole-kidney; 43,745 post-QC cells / 7 male mice): +Kdr[r1]（本文给出的判别基因）; 泛内皮扩展 +Pecam1[r1], +Cdh5[r1]; 排除 -Cdh16[r1]（非上皮）, -Aqp2[r1]（非集合管）, -Ptprc[r1]（非免疫）
- **Subclustering**: 内皮位于**聚类 1 的 subclusters** 内（聚类 1 同时容纳壁细胞/间质成分），需在子簇层面区分内皮与 [[kidney_pericyte_vsmc_mesangial_like]][r1]
- **Lineage validation** (`SclCre-mTmG` reporter): 报告信号标记血管内皮，与本簇对应；与 `Nphs2Cre`（足细胞）、`Cdh16Cre`（肾小管上皮）报告互不重叠[r1]
- **Lineage geometry** (全肾 16 簇层次聚类): 内皮/基质支与**上皮两支（后肾间充质簇 2–5；输尿管芽簇 6–8）明确分离**，也在免疫支之外[r1]
- **Cross-species cross-check** (人免疫细胞 microarray 相关, fig. S9): 用于确认免疫簇身份，**不涉及**内皮指派 —— 内皮身份的依据是报告小鼠与 `Kdr`，不是跨物种免疫芯片[r1]
- **Vascular–stromal vicinity**: 髓袢**降支（DLH）**簇被置于同一基质/血管亚聚类（subcluster 1）内，与内皮相邻；这是**解离缠绕造成的聚类邻近**，不是谱系同一性[r1]

## Distinguishing

- **vs [[kidney_pericyte_vsmc_mesangial_like]]（同一亚聚类内的壁细胞）**: 两者同处聚类 1 的子簇，但内皮 `Kdr`+/`Pecam1`+，壁细胞为收缩/基质表型（`Acta2`/`Rgs5` 类）；**不可**用 cluster 1 这一粗标签同时命名两者，必须下潜到子簇[r1]。共享 `Pdgfrb`/`Pdgfrb` 配受体轴的解读须回到各自页，勿在两者间互借 marker。
- **vs [[kidney_tubule_epithelial_cell]]**: 上皮 `Cdh16`+/`Epcam`+，内皮 `-Cdh16`；本文层次聚类中二者分列不同大支[r1]。
- **vs [[kidney_collecting_duct_cell]]**: 集合管 `Aqp2`+/`Atp6v1b1`+，内皮 `-Aqp2`[r1]。
- **vs 髓袢降支（DLH）**: DLH 虽与内皮同落 subcluster 1，但属**上皮**（节段身份见 [[kidney_loop_of_henle_slc12a1]]）；不要把 subcluster 归属当成内皮身份证据[r1]。
- **`Kdr` 单独判定的局限**: 本文正文同时在描述壁细胞亚簇时提到 `Kdr`，故**单凭 `Kdr` 不足以把 cluster 1 子簇判为内皮**，须与 `Pecam1`/`Cdh5` 及 `SclCre-mTmG` 报告共同判定[r1]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B. B., ... & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **命名去除论文前缀**：本文未给内皮独立簇编号（属聚类 1 子簇），故 `aliases` 记其描述性来源；跨论文通用名取「kidney endothelial cell」，本体术语 `CL:0000115`。
- **粒度选择**：`granularity: cell_type`（未按 glomerular vs peritubular 拆两个 `cell_state`）—— 本文只在**描述层面**指出两个解剖分布，未给出两群各自的判别基因集，故不拆页；后续若获得肾小球内皮 vs 管周毛细血管内皮的分离门控再建子页。
- **`core_signature` 忠实度**：`Kdr` 为本文直接给出的判别基因[r1]；`Pecam1`/`Cdh5` 为泛内皮扩展，本文未作为本簇判别项列出。
- **样本限制**：全部为雄性小鼠稳态肾；无内皮在 CKD/糖尿病肾病下的单细胞数据（CKD 侧仅去卷积）[r1]。
- **与分选偏置**：whole-kidney 悬液解离下，内皮与壁细胞因紧密缠绕易共捕（hence subcluster 1）；评价内皮比例时须考虑该共簇效应[r1]。