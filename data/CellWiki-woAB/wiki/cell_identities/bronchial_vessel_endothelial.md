---
id: bronchial_vessel_endothelial
type: cell_identity
granularity: cell_type
title: Bronchial Vessel Endothelial Cell (Bro1/Bro2; PLVAP+ VWA1+ HSPG2+)
aliases: [Bro1, Bro2, Bronchial vessel EC, Bronchial endothelium, Bro-EC, Peribronchial vessel endothelial cell]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [alveolar_capillary_endothelial_cap_a, endothelial_vein_sele_proinflammatory, saendo1_profibrogenic_plvap_vwa1_scar]
core_signature:
  rna:
    pos: [PLVAP, VWA1, HSPG2, CCL14, MYC, HBEGF]
    neg: [EPCAM, PTPRC]
  protein:
    pos: [CD31, PLVAP]
    neg: [CD45, CD326]
---

# Bronchial Vessel Endothelial Cell (Bro1/Bro2; PLVAP+ VWA1+ HSPG2+)

> 人类肺**全新的内皮类型**：**Bro1 / Bro2** 两态，**定位在支气管周围**（peribronchial），表达**基质基因**（`VWA1`、`HSPG2`）、**窗孔化基因**（`PLVAP`）与**细胞周期/生长因子**（`MYC`、`HBEGF`），并携带新发现的**支气管血管标志物**组合；同时是 `CCL14` 的来源，用于招募 `CCR1+` DC[r1]。属本图谱 **14 个新类型**之一[r1]。

## Contexts

### Homo sapiens · Lung (normal, peribronchial vessels)
- **RNA** (`10x 3′ scRNA` + `Smart-seq2`): +PLVAP[r1], +VWA1[r1], +HSPG2[r1], +CCL14[r1], +MYC[r1], +HBEGF[r1]
- **两个亚态**：**Bro1 / Bro2** —— 同一新类型的两个转录群[r1]
- **基质程序**：`VWA1`（von Willebrand factor A 域蛋白）、`HSPG2`（perlecan）——细胞外基质/基膜相关[r1]
- **窗孔化程序**：`PLVAP`（窗孔膜蛋白）——提示**高通透/窗孔化**内皮表型[r1]
- **细胞周期 / 生长因子程序**：`MYC`、`HBEGF`[r1]
- **新标志物**：本图谱为该群**新定义了支气管血管标志物**（此前无高质量 scRNA 谱），并做**多重 smFISH 空间验证**以把该群锚定到**支气管周围**血管[r1]
- **配体**：`CCL14` 来源 → 招募 `CCR1+` DC（同为「三个新 DC 群」的归巢轴之一；平行轴：`CCL23`←静脉、`CCL15`←ciliated、`CCL5`←淋巴细胞）—— 见 [[dc_igsf21_ccr1_asthma]] [r1]

### Homo sapiens · Lung (compartment census)
- **内皮九型之一**：全肺 9 个内皮类型之一（与 [[alveolar_capillary_endothelial_cap_a]]、动脉/静脉/淋巴管内皮并列）；本页两类（Bro1/Bro2）为其中**新报**者[r1]

## Distinguishing

- **vs [[alveolar_capillary_endothelial_cap_a]]**: 肺泡毛细血管内皮（Cap-a/Cap，最丰度 ~23%）位于**肺泡实质**，本页位于**支气管周围血管**；判别轴是**解剖定位 + `VWA1/HSPG2` 基质与 `CCL14`** ，而非 `PLVAP` 单基因（`PLVAP` 亦见于其他窗孔化内皮）[r1]。
- **vs 静脉内皮 (`CCL23+`)**: `CCR1+` DC 的配体–受体轴在两类内皮上**分工**：`CCL23` 属静脉、`CCL14` 属支气管血管 —— 两轴不可互换[r1]。
- **与纤维化瘢痕内皮的概念区别（跨器官，谨防同名合并）**: 肝硬化中的 [[saendo1_profibrogenic_plvap_vwa1_scar]] 也以 `PLVAP+ VWA1+` 定义，但那是**肝脏瘢痕**语境；`PLVAP/VWA1` 属**窗孔化 + 基质**的共通过滤型程序，**不得**把肝 SAEndo 与本页合并为同一实体[r1]。
- **vs 上皮/免疫**: 属 `EPCAM− CD31+ CD45+` 分选管的内皮臂；`EPCAM+` 上皮与 `CD45+` 白细胞为排除门控[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., Chang, S., Conley, S. D., Mori, Y., Seita, J., Berry, G. J., Shrager, J. B., Metzger, R. J., Kuo, C. S., Neff, N., & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- **「新类型」的可信度来源**：本群在测序前无既有高质量 scRNA 谱；作者以**新支气管血管标志物**定义，并用**≥2 名与测序不同供体**的多重 smFISH（≥10 视野/定量）把其位置锚定到支气管周围 —— 见 [[human_lung_cell_atlas_travaglini2020]] [r1]。
- **`PLVAP+ VWA1+` 不是唯一门控**：该组合同时出现在其他窗孔化/瘢痕内皮语境（如肝脏 SAEndo1）；本页的身份依赖**支气管周围的定位 + `CCL14` + `HSPG2`/`MYC`/`HBEGF`** 的多基因组合[r1]。
- **平台**：10x Chromium 3′ + Smart-seq2；本图谱**故意不做批次校正**（跨供体比较限同一供体内）；解离诱导基因、核糖体/线粒体基因与 ambient RNA 在簇分辨率中被**屏蔽** —— 见 [[scrna_10x_3p]] [r1]。
- **跨物种**：小鼠**缺失 58 个人类类型中的 17 个（含 14 个新类型的 12 个）**；本页属新类型，注释时**不得**在鼠图谱中强行寻找同名对应簇 —— 见 [[human_lung_types_mouse_evolution_divergence]] [r1]
- **本体**：`CL:0000115`（endothelial cell），`parent: endothelial_cell`[r1]。