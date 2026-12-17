---
id: fetal_lung_proximal_basal_tp63_f3
type: cell_identity
granularity: cell_type
title: Fetal Airway Basal Cell (TP63+ F3+; from 9 pcw, proximally enriched; hypothesized to derive from columnar/airway progenitor)
aliases: [Fetal airway basal cell, Fetal basal cell, Basal cell (fetal lung), TP63+ F3+ basal cell, 胎儿气道基底细胞]
cl_id: CL:0002327
parent: basal_cell_proximal_airway
confused_with: [basal_cell_proximal_airway, fetal_lung_airway_progenitor_cytl1_pcp4, airway_hillock_krt13_squamous, fetal_lung_proximal_secretory_goblet_muc5b]
core_signature:
  rna:
    pos: [TP63, F3, KRT5]
    neg: [SCGB1A1, FOXJ1, SFTPC, EPCAM_lo]
---

# Fetal Airway Basal Cell (TP63+ F3+)

> 人类胎儿肺的**气道基底细胞**：**9 pcw 起**出现，**近端富集**；核心门控 `TP63+ F3+` [r1]。
>
> 其**来源假说**：作者推测基底细胞由**柱状/气道祖细胞（columnar / airway progenitor，[[fetal_lung_airway_progenitor_cytl1_pcp4]]）** 产生——与"基底细胞自上而下（basal → luminal）"的经典层级**方向相反** [r1]。scATAC 层见 **`TP63` motif**；器官体中 **ΔNTP63 过表达**产生 basal-like 细胞 [r1]。

## Contexts

### Homo sapiens · Lung (fetal, 9–22 pcw)
- **RNA** (`10x Chromium scRNA-seq`, ~71,752 cells): +TP63[r1], +F3[r1]；`+KRT5`（基底核心角蛋白）[r1]
- **时间学**: **自 9 pcw 出现**（本图谱最早的基底层）；此后贯穿 9–11 / 15–22 pcw 窗口 [r1]
- **空间**: **近端富集**（沿近–远端轴偏向大肠/支气管端）[r1]
- **谱系排除（RNA）**: `-SCGB1A1`（club/secretory）、`-FOXJ1`（ciliated）、`-SFTPC`（AT2）[r1]
- **Chromatin** (`scATAC`, ~100K cells / 67 clusters): **`TP63` motif 富集** → basal 谱系的 TF 层证据 [r1]

### Homo sapiens · Lung (fetal, 15–22 pcw; 器官体扰动)
- **Organoid TF overexpression** (`3 天`, 自更新培养基): **ΔNTP63 过表达 → basal-like 细胞** [r1]
- **同批扰动对照**: `ASCL1` → pulmonary NE 前体；`NEUROD1`/`NEUROG3` → GHRL+ NE 前体（见 NE 页）；`RFX6`/`TFAP2A`/`PAX9`/`PROX1`/`NKX2-2` 过表达**未**见预测性进展 [r1]

### Homo sapiens · Lung (fetal, 5–22 pcw; 近端–远端梯度)
- **梯度位置**: 气道上皮沿 `tip → stalk → airway progenitor → 已分化气道` 组织（[[fetal_lung_proximodistal_space_reflects_time_axis]]）；basal 属**近端已分化端** [r1]
- **CellPhoneDB** (15–22 pcw): 属 **airway niche**（气道成纤维 + airway SMC + 气道上皮）接收侧；上游配体 `TGFβ3/BMP4`、`FGF7/FGF18 → FGFR2/FGFR3`、`WNT5A → FZD/ROR` [r1]
- **功能测试**: 远端芽尖器官体**撤除 canonical WNT 但保留 FGF** → 产生**大量 basal**（+ secretory/ciliated）→ 提示 basal 分化由"WNT 撤除 + FGF 保留"的组合触发 [r1]

## Distinguishing

- **vs [[basal_cell_proximal_airway]]（成人气道基底细胞）**: 该页为**成人**肺图谱的 basal（`Bas-px` / `Bas` / 增殖态 `Bas-p_` / 分化中 `Bas-d`，`KRT5+ KRT15+ TP63+`，含近端激素节目 `ALOX15/ADH7/SNCA`）；本页为**胎儿**对应物（`TP63+ F3+`，无上述近端激素节目记录）。`parent` 挂成人页**仅表谱系借用**，**不表示分子等价**；成人 `KRT15`/`ALOX15` 不得直接套到胎儿页[r1]。
- **vs [[fetal_lung_airway_progenitor_cytl1_pcp4]]**: 后者 `CYTL1-LO/+ PCP4+ SCGB3A+/LO CLDN4+`；本页 `TP63+ F3+`。**假说方向**：airway progenitor → basal（本页），**不是** basal → 柱状细胞 [r1]。
- **vs [[fetal_lung_proximal_secretory_goblet_muc5b]]**: 近端分泌 1/2（`SPDEF+ MUC5B+ SERPINA1+ MUC16+`）与近端分泌 3（`SCGB1A1+ CYP2F1+ MUC4+ KRT4+ SPDEF−`）；本页以 `TP63/F3` 判别、不表达分泌程序 [r1]。
- **vs [[airway_hillock_krt13_squamous]]（鳞状 hillock 模块）**: hillock 以 `KRT4+ KRT13+` 鳞状模块定义；本页以 `TP63/F3` 判别，未见该鳞状模块记录 [r1]。
- **vs ciliated / club**: 分别为 `FOXJ1+ ALOX15+`（11 pcw 起）与 `SCGB3A2+ SCGB1A1+`（scRNA 15 pcw 起）；本页 `-FOXJ1 -SCGB1A1` [r1]。
- **vs 近端瞬时 MUC5AC+ ASCL1+ 细胞（9–11 pcw）**: 该群被记为**孤立的类基底非柱状细胞**，**预测的瞬态祖细胞**，与本页不同（`MUC5AC+ ASCL1+`）[r1]。

## Annotation Pitfalls

- **"basal 是最上游"在人类胎儿肺中未被证实**：本页的**来源假说方向**是 columnar/airway progenitor → basal；引用时**不得**写成"basal 是胎儿肺的近端祖细胞"，也不得与成人 basal 直接多能性结论等同 [r1]。
- **`F3`（CD142 / Tissue Factor）是胎儿页门控**：`F3` 是 He 2022 的 fetal basal 门控基因；成人页（[[basal_cell_proximal_airway]]）的门控是 `KRT5/KRT15/TP63` → **两套 panel 不可互换** [r1]。
- **`TP63` motif 只证染色质开放**：scATAC 的 `TP63` motif 属**可及性**证据，非蛋白层或功能验证；器官体 ΔNTP63 过表达证明 **ΔNP63 足以诱导 basal-like**，但那是在**已分化气道细胞**背景下的过表达，不等于生理分化路径 [r1]。
- **ΔNTP63 是截短异构体**：与全长 `TP63`（p63α）不同；把它读作"TP63 功能验证"需注明异构体语境 [r1]。
- **9 pcw 之前找不到 basal 是时间学结果**：5–6 pcw 样本仅有 tip/stalk 与最早分化的上皮 → 生殖窗口决定，不是技术失败 [r1]。
- **"近端富集"不是"近端唯一"**：本页为近端富集型；远端小气道的 basal（成人 `Bas` 型）在胎儿数据中的对应状态未被单独报告 [r1]。
- **罕见上皮的模态敏感性**：ionocyte / tuft 在本图谱 scRNA-seq 中**未回收**（需 HCR 在 21–22 pcw 近端含软骨气道中验证）→ basal 的存在不能用于推断其它稀有气道上皮的存在 [r1]。
- **`cl_id` 借用**：`CL:0002327`（airway basal cell）为宽带锚点；`parent` = [[basal_cell_proximal_airway]]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Zhang, Q., Sun, J., ... & Rawlins, E. L. / Teichmann, S. A. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860.e25. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主 context**: [[human_fetal_lung_multiomic_atlas_he2022]]（5–22 pcw；71,752 scRNA cells + ~100K scATAC cells/67 clusters + Visium + HCR；144 细胞类型）。
- **与"空间反映时间"的关系**：basal 的**近端富集 + 9 pcw 起**与近端气道先成熟的时间学一致；但**假说来向**（columnar → basal）与经典 basal → luminal 层级相反，是 He 2022 的一个**未解决**的方向性问题（见 [[fetal_lung_proximodistal_space_reflects_time_axis]] 的讨论）。
- **待补**：`F3` 蛋白层（CD142 IF）共标 `TP63`；胎儿 vs 成人 basal 的**跨期 CCA/标签迁移**；气道祖细胞 → basal 的**谱系追踪**（当前为轨迹假说）；`TP63` 的**全长 vs ΔN`TP63** 异构体定量。