---
id: fetal_lung_aerocyte_ca4_low_s100a3
type: cell_identity
granularity: cell_type
title: Fetal Lung Aerocyte (CA4-LO S100A3+; alveolar capillary specialized EC; appears 20–22 pcw; ALPN ligand to ALPNR on capillary)
aliases: [Fetal aerocyte, Aerocyte, Aerocyte (fetal lung), CA4-LO aerocyte, S100A3+ aerocyte, Alveolar capillary aerocyte, 胎儿肺气细胞]
cl_id: CL:0000115
parent: endothelial_cell
confused_with: [alveolar_capillary_endothelial_cap_a, fetal_arterial_ec_gria2_omd_dkk2, pericyte_tbx5_human_lung]
core_signature:
  rna:
    pos: [S100A3, ALPN, EDNRB]
    neg: [CA4_hi, GRIA2, GJA5, PROX1, EPCAM, PTPRC]
---

# Fetal Lung Aerocyte (CA4-LO S100A3+)

> 人类胎儿肺**肺泡毛细血管**的特化内皮细胞（aerocyte），**20–22 pcw 才出现**——与本图谱中微血管/气腔的成熟同期 [r1]。核心门控：**`CA4-LO` + `S100A3+`**。
>
> 在 **alveolar niche**（15–22 pcw）中，aerocyte 是 **`ALPN`（aerocyte 侧配体）→ `ALPNR`（毛细血管侧）** 配对的**配体方**，并与 late capillary EC 共处 `VEGFA–FLT1/FLT4/KDR` 轴上 [r1]。见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。

## Contexts

### Homo sapiens · Lung (fetal, 5–22 pcw)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells): +S100A3[r1]; **`lo:CA4`**（CA4 阴性/低表达——注意成人 aerocyte 亦以 CA4-LO 为特征）[r1]
- **时间学（关键）**: aerocyte 与**微血管**均在 **20–22 pcw** 出现；此前无该簇 → **晚期特化事件** [r1]
- **Space**: 分布于**发育中的气腔（developing air sacs）**旁的毛细血管带；与 [[fetal_alveolar_type1_spock2_transitional]]（AT1，18–22 pcw）在时间上耦联 [r1]
- **谱系排除（RNA）**: -EPCAM（上皮）、-PTPRC（CD45）[r1]
- **动脉排斥**: -GRIA2、-GJA5（[[fetal_arterial_ec_gria2_omd_dkk2]] 门控）；-PROX1（淋巴）[r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; alveolar niche 配体侧)
- **Niche 归属** (`CellPhoneDB`, 15–22 pcw): **alveolar niche** = [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] + **aerocyte** + late capillary EC + [[fetal_lung_tip_cell_sox9_multipotent]]（late-tip）+ AT1 + AT2 [r1]
- **配体**: **`ALPN`** → 毛细血管/EC 侧 **`ALPNR`** [r1]
- **共轴信号**: `VEGFA–FLT1/FLT4/KDR`（肺泡 niche 高）[r1]
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): 本型的开放染色质与晚期（带内源 `15–22 pcw`）毛细血管程序一致 [r1]

### Homo sapiens · Lung (fetal)  <!-- 同时期其他内皮亚型 -->
- **早期（5–6 pcw）**: 毛细血管 `THY1+ CD24+`；**`GRIA2+` 动脉（`GJA5+`）已先于静脉被指定**；淋巴 `PROX1+ STAB1+ UCP2-LO` [r1]
- **动脉谱（同页对照）**: `GRIA2+` 与 `DKK2+ SSUH2+`（伪时序轴）；`OMD+` 动脉 EC（`GJA5+ PTGIS+`，**近端**肺）[r1]
- **静脉**: `PLVAP+ ACKR3+ HDAC9+`（无清晰亚簇）[r1]
- **淋巴**: `PROX1+ STAB1+ UCP2-LO`；另有 `SCG3+` 淋巴 EC（瓣膜样）[r1]
- **未检出**: **体循环/肺循环 EC 未被检出**（作者明确记）[r1]

## Distinguishing

- **vs [[alveolar_capillary_endothelial_cap_a]]（成人肺泡毛细血管 EC）**: 该页为**成人**肺图谱的通用肺泡毛细血管 EC（`CAP-a` 型）；本页是**胎儿**晚期出现的 **aerocyte**，以 `CA4-LO S100A3+` 为门控。二者是否等价需跨发育期整合验证——**不得**把 `S100A3` 读作 CAP-a 的成人门控，也不得把 CAP-a 的成人 marker 直接套到胎儿 [r1]。
- **vs late capillary EC（同图谱）**: 同一 alveolar niche 内的**另一独立群体**，经 **`ALPN–ALPNR`** 与本页配对（**aerocyte 为 ALPN 配体侧**）；不能因同属肺泡毛细血管而合并 [r1]。
- **vs [[fetal_arterial_ec_gria2_omd_dkk2]]**: 动脉 EC 为 `GRIA2+/GJA5+`、`DKK2+/SSUH2+` 或 `OMD+PTGIS+`（近端）；本页 `-GRIA2/-GJA5`、位于远端气腔毛细血管 [r1]。
- **vs 静脉 EC**: `PLVAP+ ACKR3+ HDAC9+`；本页不以该组为门控 [r1]。
- **vs 淋巴 EC**: `PROX1+ STAB1+ UCP2-LO`；本页 `-PROX1` [r1]。
- **vs [[pericyte_tbx5_human_lung]]**: 壁细胞 `RGS5/PDGFRB/MCAM+` 且 `-PECAM1`；本页为 `PECAM1+` 内皮侧 [r1]。

## Annotation Pitfalls

- **`CA4-LO` 不是"CA4 缺陷"**：aerocyte 以 **CA4 低/阴**为特征（与通用 capillary 的 CA4 高相反）；注意与成人文献的 CA4 高低极性一致——但**不要**把 `CA4` 高读作 aerocyte 判据 [r1]。
- **时间学陷阱（最重要）**：**20–22 pcw 之前不会有 aerocyte**；在 5–11 pcw 样本中找不到该簇是**发育时间**的正常结果，不是"物种差异"或"技术失败" [r1]。
- **`S100A3` 的肺外语义**：本页 `S100A3` 是 fetal 肺 aerocyte 的富集基因；S100 家族在其他组织（毛囊/上皮）有不同语义 → 跨器官搬运需注明语境 [r1]。
- **`ALPN–ALPNR` 方向性**：**aerocyte 是 ALPN 配体侧**、毛细血管是 `ALPNR` 侧；写反会误读信号流。且该配对为 **CellPhoneDB 预测**（15–22 pcw），非阻断实验 [r1]。
- **"未检出体循环/肺循环 EC"**：作者明确记本图谱**未检出** systemic/pulmonary circulation EC → **阴性不等于不存在**，属采样/annotation 限制 [r1]。
- **no lipofibroblast / 无 systemic EC**：本图谱两个显著阴性发现（另见 [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]] Notes）[r1]。
- **`cl_id` 借用**：`CL:0000115`（endothelial cell）为宽带锚点；`parent` = [[endothelial_cell]] 表谱系归属，非本型特异。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **时间–空间耦合**：aerocyte（20–22 pcw）+ AT1（18–20 起分化、21–22 pcw 显著）+ 微血管 → 三者共同标志**晚期气腔成熟**；这是"空间反映时间"轴（[[fetal_lung_proximodistal_space_reflects_time_axis]]）的**终点状态**之一。
- **待补**：`S100A3` 蛋白层（IF 共标 `PECAM1`/`CA4`）以固定 aerocyte；`CA4` 的**蛋白定量**（当前为 RNA 的 LO 表述）；`ALPN`/`ALPNR` 的蛋白–蛋白互作验证；aerocyte 与 late capillary 的**跨期 CCA**（胎儿 vs 成人 CAP-a 是否同一类型）。