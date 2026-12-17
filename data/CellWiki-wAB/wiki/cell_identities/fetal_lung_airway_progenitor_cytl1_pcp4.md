---
id: fetal_lung_airway_progenitor_cytl1_pcp4
type: cell_identity
granularity: cell_type
title: Fetal Lung Airway Progenitor (CYTL1-LO/+ PCP4+ SCGB3A+/LO CLDN4+; differentiates into basal, ciliated, secretory in FGF medium)
aliases: [Airway progenitor, Fetal airway progenitor, AP, Distal airway progenitor, Airway progenitor (S2), SCGB3A2-GFP+ airway progenitor]
cl_id: null
parent: epithelial_cell
confused_with: [fetal_lung_stalk_cell_sox9_low_pdpn, fetal_lung_proximal_secretory_goblet_muc5b, fetal_lung_proximal_basal_tp63_f3]
core_signature:
  rna:
    pos: [PCP4, CLDN4, SCGB3A2, CYTL1]
    lo: [CYTL1, SOX9, SCGB3A1, SCGB1A1]
    neg: [TP63, FOXJ1, MUC5B]
  chromatin:
    motifs: [ZBTB7A]
  spatial:
    niche: proximal_airway_epithelium
---

# Fetal Lung Airway Progenitor (CYTL1-LO/+ PCP4+ SCGB3A+/LO CLDN4+)

> **近端气道上皮的多能祖细胞**：`CYTL1-LO/+`、`PCP4+`、`SCGB3A+/LO`、`CLDN4+`；在 **FGF 培养基**中可分化为 **basal、ciliated、secretory** 三系[r1]。是 tip→stalk→**airway progenitor**→分化气道 梯度中的第三段（[[fetal_lung_proximodistal_space_reflects_time_axis]]）。

## Contexts

### Homo sapiens · Lung (fetal / 9–11 pcw, proximal airway)  <!-- Primary -->
- **RNA** (`10x 3′ scRNA-seq`, intact whole lung): +PCP4[r1], +CLDN4[r1], SCGB3A+/LO（`SCGB3A1`/`SCGB3A2` 低–中）[r1], CYTL1-LO/+[r1]
- **分化潜能（类器官）**：在 **FGF 培养基**中产出 **basal + ciliated + secretory** 三系 —— 直接支持其为多能 airway progenitor[r1]
- **Chromatin** (`scATAC-seq`): motif:ZBTB7A 在 early-tip / stalk / **airway progenitor** 共享富集[r1]
- **谱系走向（推断轨迹）**：mid-tip → mid-stalk → **mid-airway progenitor** → secretory 或 NE；late: late airway progenitor → club[r1]

### Homo sapiens · Lung (fetal / distal subset, SCGB3A2-GFP⁺)
- **RNA** (`scRNA` + GFP 报告分选): 远端 **SCGB3A2-GFP⁺** 亚群为 `SOX9-LO`、`CYTL1-HI`、`SCGB1A1-LO`[r1]
- **身份判定**：该亚群虽在**远端**取材，但分子极性落在 **airway progenitor**（`CYTL1-HI`、`SCGB3A2+`）而非 tip；不得因解剖位置偏远而判为 [[fetal_lung_tip_cell_sox9_multipotent]][r1]

### Homo sapiens · Lung (fetal / 11–15 pcw, proximal airways)  <!-- 下游承诺 -->
- **近端 secretory progenitor**（9 pcw 出现、**11 pcw 峰值**）：`SCGB3A2+`、`SCGB1A1−`、`SCGB3A1-LO/−`、`CYTL1+` —— 与本页共享 `CYTL1`/`SCGB3A2`，是其向 secretory 承诺的第一站[r1]
- **Spatial** (`10x Visium` / `HCR`): 近端气道上皮，沿 proximodistal 轴位于 stalk 之上游[r1]

## Distinguishing

- **vs [[fetal_lung_stalk_cell_sox9_low_pdpn]]**: stalk 以 `PDPN`/`AGER`（后期 `AQP5`）的获得为标志且 `lo:HOPX`；本页以 `+PCP4`、`+CLDN4`、`SCGB3A+/LO` 的**近端气道程序**为标志，不表达 `PDPN/AGER`[r1]。
- **vs [[fetal_lung_proximal_secretory_goblet_muc5b]]**: proximal secretory 1/2 为 `SPDEF+ MUC5B+ SERPINA1+ MUC16+ SCGB3A1+`（自 11 pcw，软骨气道）；proximal secretory 3 为 `SCGB1A1+ CYP2F1+ MUC4+ KRT4+ SPDEF−`（自 15 pcw）。本页为**其上游**：`SPDEF` 尚未开启、不表达 `MUC5B`/`MUC16`[r1]。
- **vs [[fetal_lung_proximal_basal_tp63_f3]]**: basal 为 `TP63+ F3+`，自 9 pcw 出现并**近端富集**；作者**假说其来源于 columnar/airway progenitor**（即本页），故 basal 是本页的下游而非同一群[r1]。
- **vs club cell（`SCGB1A1+ SCGB3A2+ SCGB3A1− SPDEF− MUC16−`）**: club 自 15 pcw 在 scRNA 出现（组织层 12 pcw），为**已承诺**的终末分泌细胞，本页 `SCGB1A1` 仍低/阴性[r1]。
- **vs [[fetal_lung_tip_cell_sox9_multipotent]]**: tip 为 `SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+`；本页 `SOX9-lO` 且不携带 tip 程序[r1]。

## Annotation Pitfalls

- **`CYTL1` 的极性是 U 形而非开关**：本页记 `CYTL1-LO/+`，而远端 GFP⁺ 亚群为 `CYTL1-HI`、下游 secretory progenitor 亦 `CYTL1+` —— 判型不可用单一 `CYTL1` 阈值，须与 `SOX9`（低）、`SCGB1A1`（低）联合[r1]。
- **「远端 ≠ tip」**：远端取材的 `SCGB3A2-GFP⁺` 细胞是 airway progenitor（`SOX9-LO`），这与 tip 的远端定位重叠但分子上互斥；空间坐标必须与 marker 联用，不能单靠解剖位置[r1]。
- **`ZBTB7A` motif 共享**：early-tip / stalk / airway progenitor 三者共享 `ZBTB7A` 富集，故它**不能**用作本页的专属判据，只支持「早期梯度段共有的调控程序」[r1]。
- **WNT 撤退实验的解释边界**：distal tip 类器官中**撤去 canonical WNT 而保留 FGF** 得到 basal/secretory/ciliated 分化——该结果同时说明 tip 命运的维持需要 WNT2（[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]）与 airway 命运需 FGF；但它**不是**本页细胞的身份证据，只是生态位依赖的旁证[r1]。
- **modality 敏感性**：ionocyte 与 tuft cell 在 scRNA-seq 中**缺失**、仅由 HCR 在 21–22 pcw 近端软骨气道检出（`FOXI1+` 4/4 肺、`POU2F3+` 2/4）；若 airway progenitor 的下游包含这些稀有谱系，10x 层面会系统性低估[r1]。
- **无 `cl_id`**：本页为发育阶段特异的祖细胞，无 Cell Ontology 锚点；`EPCAM+` 门控沿用 [[epithelial_cell]]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Jeng, Q., Polanski, K., Dong, Z., Bolt, L., Richardson, L., Mamanova, L., Madissoon, E., Dwaraka, N. E., Williams, S., Lawrence, J. E. G., Wendisch, D., Du, P., Huang, N., Zhou, J., Rawlins, E. L., ... & Meyer, K. B. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主干 context**：[[human_fetal_lung_multiomic_atlas_he2022]]；梯度原则见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。
- **下游索引**：→ [[fetal_lung_proximal_basal_tp63_f3]]（basal）、[[fetal_lung_proximal_secretory_goblet_muc5b]]（secretory/goblet）、ciliated（`FOXJ1+ ALOX15+`，自 11 pcw；另含 deuterosomal `FOXJ1+ CDC20B+` 与近端 patch 限制的 `MUC16+ ciliated`）[r1]。
- **`parent` 语义**：`epithelial_cell`（谱系祖先）[r1]。
- **待补**：`PCP4`/`CLDN4` 的蛋白层确认；FGF 依赖的受体层证据（`FGFR2/3` 在 airway 上皮的互作来自 CellPhoneDB 预测，见 context 页 signaling niche 一节）；ZBTB7A 的功能扰动以检验其对 airway progenitor 命运的因果性。