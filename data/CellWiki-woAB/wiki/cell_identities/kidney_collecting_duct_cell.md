---
id: kidney_collecting_duct_cell
type: cell_identity
granularity: lineage
title: Kidney Collecting-Duct Cell (ureteric-bud-derived, clusters 6–8; parent of PC, IC, and CD-Trans)
aliases: [Collecting duct epithelium, Collecting duct principal/intercalated lineage, Ureteric-bud-derived kidney epithelium (Park 2018 clusters 6-8), CD epithelium]
cl_id: CL:0002071
parent: kidney_tubule_epithelial_cell
confused_with: [kidney_tubule_epithelial_cell, kidney_principal_cell_aqp2, kidney_intercalated_cell_atp6v1b1, kidney_collecting_duct_transitional_cell]
core_signature:
  rna:   { pos: [Aqp2, Atp6v1b1, Krt8, Krt18], neg: [Pecam1, Ptprc, Slc12a1] }
---

# Kidney Collecting-Duct Cell (ureteric-bud-derived lineage)

> 集合管上皮宽板（Park 2018 聚类 6–8）：发育上来自**输尿管芽（ureteric bud）**，与后肾间充质来源的肾单位上皮（[[kidney_tubule_epithelial_cell]]，簇 2–5）**分属两条独立发育分支**[r1]。本页承载「双来源之分」与「`Aqp2`/`Atp6v1b1` 连续谱」两条线索，具体亚型见子页。

## Contexts

### Mus musculus · Kidney (adult, healthy male)
- **RNA** (`scRNA`, droplet 10x, whole-kidney; 43,745 post-QC cells / 7 male mice): 簇 6–8 共同门控 +Aqp2[r1], +Atp6v1b1[r1]（两者在本谱系内**互斥分布**，见下）; 泛上皮 +Krt8[r1], +Krt18[r1]；排除 -Pecam1[r1], -Ptprc[r1]
- **Lineage geometry** (全肾层次聚类): 簇 6–8 **自成一支**、与簇 2–5 平行；免疫与内皮另成支 —— 该拓扑是「输尿管芽 vs 后肾间充质」双起源的转录组证据[r1]
- **Pseudotime** (`Monocle`, 簇 6–8): 过渡细胞（簇 8）落在 **IC（簇 7）与 PC（簇 6）之间**，即本谱系内部是**单一互变连续谱**；A-IC/B-IC 与 PC/连接管段在同一伪时序列上被分别分开[r1] → 见 [[collecting_duct_ic_pc_interconversion_plasticity]]
- **Proliferation excluded**: 集合管各簇**未富集细胞周期基因**；全数据集中只有未定义簇 9 与 16 具高细胞周期程序（fig. S18）→ IC↔PC 转换**不是增殖驱动**[r1]
- **Notch polarity**: IC = `Jag1`+（配体发送方，Notch-off）；PC = `Notch2`+ `Hes1`+（受体接收方，Notch-on）[r1] → 见 [[notch_jag1_hes1_intercalated_to_principal_axis]]
- **Disease-gene specificity** (fig. 2): 肾小管酸中毒（RTA）基因（如 `Atp6v1b1`）**仅**在本谱系 IC 表达；血压相关孟德尔基因在 PC 与 DCT 各有专属集合 → 见 [[monogenic_kidney_disease_celltype_specificity]]
- **CKD shift** (folic-acid 小鼠 CKD + 91 例人 CKD 活检, 去卷积): 模式化的 IC/PC 交替排列**消失**，`Aqp2`+ 上升、`Atp6v1b1`+/`Adgrf5`+ 下降；人 CKD 中 PC/IC 比值更高并伴 `HES1` 上升与更差纤维化评分[r1] → 见 [[ckd_ic_to_pc_shift_metabolic_acidosis]]

## Cell Roster

- **[[kidney_principal_cell_aqp2]]**（簇 6；`Aqp2`+ `Aqp3`+ `Hsd11b2`+ `Nr3c2`+ `Scnn1b`/`Scnn1g`+；`Notch2`+ `Hes1`+ 受体侧）[r1]
- **[[kidney_intercalated_cell_atp6v1b1]]**（簇 7；`Atp6v1g3`+ `Atp6v1b1`+ `Adgrf5`+；`Jag1`+ 配体侧；A-IC 与 B-IC 子簇）[r1]
- **[[kidney_collecting_duct_transitional_cell]]**（簇 8；**`Aqp2`+ `Atp6v1b1`+ 双阳性**；`Syt7`+ `Parm1`+ `Sec23b`+；本文新命名，7/7 批次均检出）[r1]

## Distinguishing

- **vs [[kidney_tubule_epithelial_cell]]**: 只有**发育来源 + 簇级拓扑**能区分；`Cdh16`/`Epcam` 等泛上皮基因在两者**均阳性，无判别力**。实操上用 `Aqp2`/`Atp6v1b1`/`Hsd11b2`/`Adgrf5` 轴对本谱系定向，`Slc12a3`/`Slc12a1`/`Slc17a3` 轴对肾单位上皮定向[r1]。
- **vs [[kidney_loop_of_henle_slc12a1]] / [[kidney_dct_slc12a3_wnk]]**: 髓袢升支 `Slc12a1`+ 与 DCT `Slc12a3`+ 属后肾间充质来源，`-Aqp2`；本页 `-Slc12a1`/`-Slc12a3`[r1]。
- **PC vs IC 不可用单一基因互斥判定**: 过渡细胞同时携带 `Aqp2` 与 `Atp6v1b1`，故 **`Aqp2`+ 不等于 PC、`Atp6v1b1`+ 不等于 IC**；双阳性必须显式判为过渡态或按连续谱处理[r1]。
- **Notch 方向性不要反向使用**: `Jag1` 高 → IC；`Notch2`/`Hes1` 高 → PC；NICD 增益功能使 IC 转 PC（`Aqp2`+↑、`Atp6v1b1`+/`Adgrf5`+↓）[r1] → [[notch_jag1_hes1_intercalated_to_principal_axis]]。

## References

- [r1] Park, J., Shrestha, R., Qiu, C., Kato, J. A., Xu, L., Lake, B. B., ... & Susztak, K. (2018). Single-cell transcriptomics of the mouse kidney reveals potential cellular targets of kidney disease. Science, 360(6390), 758-763. 10.1126/science.aar2131 | year: 2018 | if: 44.7 | weight: 40.7

## Notes

- **粒度选择**：`granularity: lineage` + `parent: kidney_tubule_epithelial_cell`（上皮大类之下）；`cl_id: CL:0002071` 借用 collecting duct 本体术语，**不表示**本宽板与 CL 术语一一等价。
- **命名去除论文前缀**：簇编号 6–8 为 Park 2018 标签，已收入别名语义；跨论文通用名为「collecting duct epithelium (ureteric bud-derived)」。
- **双来源不得混淆**：把本谱系与 [[kidney_tubule_epithelial_cell]] 合并成单一「肾小管上皮」页会抹掉本文最稳健的拓扑结论（簇 6–8 与 2–5 平行分支）[r1]。
- **疾病态证据的层级**：CKD 侧只有**去卷积**证据（非单细胞），且人 CKD 侧为 `n=91` 高血压/糖尿病活检；不得据此写成「单细胞层面证实 IC→PC 转换」[r1]。
- **本页不复制 marker 表**：亚型门控详见上述三个子页；context 页的先验池与区室划分见 [[park2018_mouse_kidney_scrna_atlas]]。