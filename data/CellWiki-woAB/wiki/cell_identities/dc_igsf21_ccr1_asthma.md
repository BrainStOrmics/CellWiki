---
id: dc_igsf21_ccr1_asthma
type: cell_identity
granularity: cell_type
title: IGSF21+ CCR1+ Lung Dendritic Cell (asthma-associated; CCL2+/CCL13+)
aliases: [IGSF21+ DC, CCR1+ DC, IGSF21+ lung DC, Asthma-associated DC]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [dc_ereg_ccr1_lung, dc_trem2_ccr1_lung, cdc2_c1qa_dc3, macrophage]
core_signature:
  rna:
    pos: [IGSF21, CCR1, CCL2, CCL13]
    neg: [EPCAM, PECAM1]
---

# IGSF21+ CCR1+ Lung Dendritic Cell

> 本文**三个新颖 CCR1+ 肺 DC 群**之一（另两群为 `EREG+` 与 `TREM2+`）：`CCR1+`、**定位于近端血管旁**，并携带**哮喘相关基因**（`CCL2`、`CCL13`、`IGSF21`）[r1]。属 25 个免疫类型中的新发现 DC 亚群。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): +IGSF21[r1], +CCR1[r1], +CCL2[r1], +CCL13[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证[r1]
- **Spatial** (`multiplexed smFISH`): 定位**近端血管旁**（proximal vessels）；≥2 名与测序不同供体、≥10 视野[r1]
- **分选区室**: `CD31+ CD45+`（内皮+免疫分选）；随后按免疫谱系分辨[r1]
- **Homing / ligand–receptor** (`local LR prediction`): `CCR1`（本群受体）预测对应配体：**`CCL23`（静脉）**、**`CCL14`（支气管血管）**、**`CCL15`（纤毛细胞）**、**`CCL5`（淋巴细胞）**[r1] → 见 [[bronchial_vessel_endothelial]]（`CCL14` 来源）
- **血液仲裁**: 以 21 类 bulk RNA-seq + ~5,000 血细胞 scRNA 参考 + 2 例配对**外周血**界定「组织 vs 血」身份；本型为组织型 DC[r1]

### Homo sapiens · Lung (asthma-associated genes)
- **Disease mapping**: `CCL2`/`CCL13`/`IGSF21` 属本文映射的 **233 个现存肺病基因**集合中的**哮喘相关**条目；本型被读作这些基因的**候选表达细胞**[r1]

## Distinguishing

- **vs 另两个 CCR1+ DC 群（`EREG+` / `TREM2+`）**: 三者**共享 `CCR1+`**，判别靠各自增量：`IGSF21+`（本型，近端血管旁）；`EREG+` 携带发育信号 `EREG/VEGFA/AREG`；`TREM2+` 携脂质机器 `APOC1/APOE/CYP27A1` 且见于血管与肺泡[r1]。
- **vs [[cdc2_c1qa_dc3]] / cDC2 层**: 本文的 CCR1+ DC 群是**新发现簇**，不以经典 cDC2 门控（`CD1C`/`C1QA`）界定；`CCR1` 是它们的共同表面标志[r1]。
- **vs [[macrophage]]**: 巨噬细胞在 25 个免疫类型中另有独立簇（含 CD69-high 的肺驻留肺泡巨噬细胞，见 [[alveolar_macrophage_cd69_resident]]）；本型的 DC 身份由簇整体节目决定，不以单一 `CCR1` 或 `CCL2` 判[r1]。

## Annotation Pitfalls

- **`CCR1+` 不足以判型**：三个新 DC 群**都是 `CCR1+`**；若只用 `CCR1` 门控会三群混同。必须用 `IGSF21`（本型）/`EREG`/`TREM2` 三分[r1]。
- **`CCL2`/`CCL13` 是哮喘关联的**基因归属**，不是功能证据**：这些基因曾关联哮喘；本型被记为它们的候选来源细胞，但**无**功能/扰动实验[r1]。
- **`IGSF21` 同名的跨组织陷阱**：`IGSF21` 亦见于其他组织（如肝内 `IGSF21+` 低丰度单核相关群）的注释语境；**不得**据 `IGSF21` 单个基因跨器官等同两类细胞。
- **Homing 方向是预测**：`CCR1` → `CCL23/CCL14/CCL15/CCL5` 来自**局部配体–受体预测**（本文数百对互作，Supplementary Table 5），**未做体内趋化实验**；且配体来自**不同区域/细胞**，方向性（哪条轴主导）未定[r1]。
- **`CD45+` 分选与"DC"边界**：免疫区室与内皮共用 `CD31+ CD45+` 分选，簇分辨依赖后续聚类；`CD31` 阴性/阳性在 10x 上可 dropout，不宜作单基因排除[r1]。
- **无批次校正**：跨供体簇比例不可比较[r1]。
- **`cl_id` 借用**：`CL:0000990`（conventional DC）为宽带锚点，本型为本文新簇、无专用本体。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；配体来源：[[bronchial_vessel_endothelial]]（`CCL14`）、纤毛细胞（`CCL15`）。
- **免疫区室总览**：25 个免疫类型，其中 **11 个肺驻留簇**（几乎只从肺回收）与**肺驻留核心签名**（与小鼠脾/肠/肝 CD8 T 驻留签名重叠）+ 髓系特异子节目[r1]。
- **增殖态**：免疫区室含增殖状态（`MP-p` 增殖巨噬、`NK/T-p` 增殖 NK/T）；本型不在增殖态之列[r1]。
- 待补：`IGSF21` 蛋白层（膜蛋白）共染；三群 CCR1+ DC 的 `CCR1` 蛋白定量；配对血/组织比较的定量比例。