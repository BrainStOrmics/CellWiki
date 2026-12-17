---
id: nonclassical_monocyte_cx3cr1_homing
type: cell_identity
granularity: cell_type
title: Nonclassical Monocyte (CX3CR1+; predicted homing to CX3CL1+ endothelium and airway epithelium)
aliases: [Nonclassical monocyte, CD16+ monocyte, CX3CR1+ monocyte, Patrolling monocyte]
cl_id: CL:0000850
parent: monocyte
confused_with: [mono_cd14_vcan, mono_cd14_hladpb1, alveolar_macrophage_cd69_resident]
core_signature:
  rna:
    pos: [CX3CR1]
    neg: [EPCAM, PECAM1]
---

# Nonclassical Monocyte (CX3CR1+)

> 肺免疫图谱中的**非经典单核细胞**簇：`CX3CR1+`。作者以**局部配体–受体预测**给出其归巢轴——**`CX3CR1` → `CX3CL1`（fractalkine）**，受体细胞为**内皮与气道上皮**（predicted homing）[r1]。本文以**配对血**为对照，将其作为血液匹配的循环型比对物[r1]。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): +CX3CR1[r1]（非经典单核核心受体）
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证[r1]
- **Homing** (`local ligand–receptor prediction`): `CX3CR1`（本群）→ `CX3CL1`，配体表达于**内皮**与**气道上皮**（预测，非体内趋化实验）[r1]
- **血液对照**: 2 例**配对**血液标本 + 21 类 bulk RNA-seq + ~5,000 血细胞 scRNA 参考；本型为**血-肺均可回收**的循环比对物[r1]
- **Spatial**: 未以 smFISH 做单细胞定位定量（本文 smFISH 主要用于候选疾病基因的 culprit 细胞验证）[r1]

### Homo sapiens · Lung (normal)  <!-- 免疫区室位置 -->
- **图谱归属**: 25 个免疫类型之一；不在 **11 个肺驻留簇**之列（驻留判定要求「仅/几乎仅从肺回收」）→ 见 [[alveolar_macrophage_cd69_resident]] 与本文驻留签名叙述[r1]

## Distinguishing

- **vs [[mono_cd14_vcan]] / [[mono_cd14_hladpb1]]（经典 `CD14+` 单核）**: 非经典以 `CX3CR1+` 为门控、与血液比对更近；经典以 `CD14`（及 `VCAN`/`HLA-DPB1` 语境）为门控[r1]。
- **vs [[alveolar_macrophage_cd69_resident]]**: 后者为肺**驻留**簇（`CD69`-high、仅从肺回收）；本型为**循环/血匹配**单核[r1]。
- **vs [[dendritic_cell]]**: DC 簇（含本文三个 CCR1+ 新 DC 群）以各自 DC 节目界定；`CX3CR1` 不构成 DC 门控[r1]。

## Annotation Pitfalls

- **"predicted homing" 的强度**：`CX3CR1`–`CX3CL1` 归巢完全来自**计算配体–受体预测**（本文数百对互作，Supplementary Table 5），**未做**趋化实验、阻断实验或方向性示踪；不得表述为"已证明归巢到内皮/气道上皮"[r1]。
- **`CX3CR1` 非本型独有**：`CX3CR1` 亦见于其他组织标注的细胞（如 `CX3CR1+` 的细胞毒性淋巴细胞/NK 与单核相关群）；**不得**以单个 `CX3CR1` 跨器官等同非经典单核。
- **单核 vs 巨噬的边界**：本文为**整体转录组簇**划分；`CD14`/`FCGR3A`/`CX3CR1` 在 10x 3' 上存在 dropout 与（`FCGR3A` 的）低捕获，注释应用簇节目而非单基因。
- **解剖学术语**：本文的配体细胞写作「**内皮**」与「**气道上皮**」（未细分肺血管/支气管内皮亚型）；因此本页不把它写成 `[[alveolar_capillary_endothelial_cap_a]]` 或 `[[bronchial_vessel_endothelial]]` 的特异归巢[r1]。
- **血液比对的设计 caveat**：血-组织 DEG 可能部分源于**胶原酶处理**与**循环 RNA**；本型作为血匹配对照时，该 caveat 尤其相关[r1]。
- **无批次校正**：跨供体比例不可合并比较[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；`parent` 挂 [[monocyte]]（谱系归属）。
- **并行归巢轴**：本文另记 `plasma cell` → 上皮黏膜（由 [[serous_cell_airway]] 分泌的 `CCL28`）；`CD4+ T` → 淋巴管（canonical homing）；CCR1+ DC → `CCL23/CCL14/CCL15/CCL5`[r1]。
- **免疫区室**：25 类型（含 11 驻留簇）、含 `MP-p` 与 `NK/T-p` 增殖态；本型非增殖态[r1]。
- 待补：`CX3CR1`/`CX3CL1` 蛋白层与三重共染；`FCGR3A`（CD16）蛋白门控确认"非经典"身份；体内趋化/阻断实验。