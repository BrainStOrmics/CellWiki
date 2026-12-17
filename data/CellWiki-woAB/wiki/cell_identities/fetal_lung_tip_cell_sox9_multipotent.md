---
id: fetal_lung_tip_cell_sox9_multipotent
type: cell_identity
granularity: cell_type
title: Fetal Lung Tip Cell — Multipotent Bud-Tip Progenitor (SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+; early 5–6 / mid 9–11 / late 15–22 pcw states)
aliases: [Tip cell, Lung tip cell, Bud tip progenitor, Distal tip cell, BTP, Tip (early), Tip (mid), Tip (late), Early tip, Mid tip, Late tip]
cl_id: null
parent: epithelial_cell
confused_with: [fetal_lung_stalk_cell_sox9_low_pdpn, fetal_lung_airway_progenitor_cytl1_pcp4, at2_quiescent_wif1_hhip]
core_signature:
  rna:
    pos: [SOX9, ID2, ETV5, TESC, TPPP3, STC1]
    lo: [SFTPC, SFTPA1, SFTPA2]
    neg: [SCGB1A1, FOXJ1, TP63]
  chromatin:
    motifs: [HNF1B, ZBTB7A]
  spatial:
    niche: distal_bud_tip
---

# Fetal Lung Tip Cell — Multipotent Bud-Tip Progenitor

> **远端芽尖（bud tip）多能上皮祖细胞**，为 fetal lung 气道上皮分化梯度（**tip → stalk → airway progenitor → 分化气道上皮/肺泡**）的起点。核心门控：`SOX9+ ID2+ ETV5+ TESC+ TPPP3+ STC1+`[r1]。在 5–22 pcw 窗口内可分辨 **early（5–6 pcw）/ mid（9–11 pcw）/ late（15–22 pcw）** 三个状态[r1]。

## Contexts

### Homo sapiens · Lung (fetal / early 5–6 pcw)  <!-- Primary: distal bud tip -->
- **RNA** (`10x 3′ scRNA-seq`, intact whole lung, 5–6 pcw): +SOX9[r1], +ID2[r1], +ETV5[r1], +TESC[r1], +TPPP3[r1], +STC1[r1]
- **Chromatin** (`scATAC-seq`): motif:ZBTB7A 在 early tip / stalk / airway progenitor 共享富集[r1]
- **状态定位**：early tip 是最早的远端上皮群；同窗口 PNS（肺神经内分泌）与软骨细胞仅见于 5–6 pcw 样本[r1]

### Homo sapiens · Lung (fetal / mid 9–11 pcw)  <!-- Substate: mid tip -->
- **RNA** (`10x 3′ scRNA-seq`): *inherits Lung (fetal / early 5–6 pcw)* + 保留 `+SOX9`、`+ID2`、`+ETV5`[r1]
- **谱系走向（推断轨迹）**：mid-tip → mid-stalk → mid-airway progenitor → secretory 或 NE[r1]
- **Chromatin** (`scATAC-seq`): motif:HNF1B 富集于 **late-tip**（非 mid），motif:TEAD（Yap）富集于 **mid-stalk**，构成 tip→stalk 过渡的 TF 分化轴[r1]

### Homo sapiens · Lung (fetal / late 15–22 pcw)  <!-- Substate: late tip -->
- **RNA** (`10x 3′ scRNA-seq`, deep-dissected proximal vs distal, 15/18/20/22 pcw): +SOX9 保留，**同时共表达 SFTPC/SFTPA**，tip marker（`ID2/TESC/TPPP3/STC1`）相对下降[r1]
- **人类特异**：**SOX9⁺ 与 SFTPC/SFTPA 共表达的 late-tip 状态在小鼠中未见**（小鼠 tip→AT2 分化不出现同等的 tip-proximal AT2 过渡）[r1]
- **功能（类器官）**：late-tip 类器官在分化条件下**优先产出成熟 AT2**（而非 airway 命运）[r1]
- **Chromatin** (`scATAC-seq`): motif:HNF1B 富集[r1]
- **Spatial** (`10x Visium` / `HCR`): 定位于**发育中气腔（developing air sacs）周边**的远端上皮；与 [[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]（WNT2⁺ 肺泡成纤维）在空间上共处远端生态位[r1]

## Distinguishing

- **vs [[fetal_lung_stalk_cell_sox9_low_pdpn]]**: stalk 已 `lo/-SOX9`、`lo:HOPX`、`+PDPN`、`+AGER`（后期 `+AQP5`），即 tip 特异的 `ID2/TESC/TPPP3/STC1` 程序熄灭；本页须保留 `+SOX9` 且 tip 程序高[r1]。
- **vs [[fetal_lung_airway_progenitor_cytl1_pcp4]]**: airway progenitor 为 `+CYTL1`、`+PCP4`、`+CLDN4`、`SCGB3A+/LO`；本页 `SOX9` 高、无近端 airway 程序。注意**远端 SCGB3A2-GFP⁺ 亚群为 `SOX9-LO`**，应判为 airway progenitor 而非 tip[r1]。
- **vs [[at2_quiescent_wif1_hhip]]**: AT2 为 `SFTPC+ SFTPA+ NASPA+ ETV5+ SOX9−`（SOX9 **阴性**）；本页 late-tip 可 `+SFTPC` 但 **`+SOX9` 保留**——因此 `SOX9` 极性（而非 `SFTPC`）是 late-tip 与 AT2 的判别轴[r1]。
- **vs 小鼠 tip**：不得以小鼠 tip 图谱的 `Sox9+/Sftpc−` 二极硬套人胎肺；人 late-tip 的 `SOX9+/SFTPC+` 共表达是本文强调的人特有位点[r1]。

## Annotation Pitfalls

- **年龄是主导聚类轴**：本文 144 个 cell type/state 的第一驱动因子是**出生后周龄**（early 5–6 / mid 9–11 / late 15–22 pcw），空间轴（近端 vs 远端）在**同一时间窗内**才可读出；跨年龄直接比较 tip 簇会混淆"状态"与"时间点"[r1]。
- **late-tip 的 `SFTPC` 阳性不构成 AT2 注释**：若只看 `SFTPC` 会把 late-tip 系统性误注为 AT2；必须加 `+SOX9`、且 tip marker 尚未完全熄灭[r1]。
- **深度取材的窗口限制**：proximal/distal 拆分只在 15/18/20/22 pcw 做（5/6/9/11 pcw 为整肺），故「tip 的远端占比」不能跨窗口比较[r1]。
- **`niche:distal_bud_tip` 的旁证来自 WNT2 依赖**：在 distal tip 类器官中**撤去 canonical WNT 而保留 FGF** 会得到 robust 的 basal/secretory/ciliated 分化，说明 WNT2（[[fetal_lung_alveolar_fibroblast_wnt2_fgfr4]]）是维持 tip 命运的生态位信号——即 tip 身份判读需同时记录其 WNT 微环境[r1]。
- **modality 敏感性**：稀有气道类型（ionocyte、tuft）在 scRNA-seq 中缺失、仅由 HCR 在 21–22 pcw 近端软骨气道检出；tip 侧无同类补救，但提示「scRNA 缺席 ≠ 不存在」[r1]。

## References

- [r1] He, P., Lim, K., Sun, D., Pett, J. P., Jeng, Q., Polanski, K., Dong, Z., Bolt, L., Richardson, L., Mamanova, L., Madissoon, E., Dwaraka, N. E., Williams, S., Lawrence, J. E. G., Wendisch, D., Du, P., Huang, N., Zhou, J., Rawlins, E. L., ... & Meyer, K. B. (2022). A human fetal lung cell atlas uncovers proximal-distal gradients of differentiation and key regulators of epithelial fates. Cell, 185(25), 4841-4860. 10.1016/j.cell.2022.11.005 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **主干 context**：[[human_fetal_lung_multiomic_atlas_he2022]]；梯度原则见 [[fetal_lung_proximodistal_space_reflects_time_axis]]。
- **状态轴而非新类型**：本页把 early/mid/late 三态作为**同一 tip 身份的时间轴**记录（`granularity: cell_type`）；若后续文献给出独立证据，可按 `cell_state` 拆页并以 `parent: fetal_lung_tip_cell_sox9_multipotent` 挂接[r1]。
- **`parent` 语义**：`epithelial_cell` 为谱系祖先（本文未做 tip 的直接母细胞谱系追踪，故不指定更上级的胎儿特异性祖先）[r1]。
- **无 `cl_id`**：本文未给该簇指定 Cell Ontology 锚点，故 `cl_id: null`；`EPCAM+` 上皮门控与 `-PTPRC/-PECAM1/-COL1A1` 的通用排除逻辑沿用 [[epithelial_cell]]。
- **下一步待补**：late-tip `SOX9+/SFTPC+` 的**蛋白层**（SOX9 + pro-SFTPC 共染）确认，以及 `HNF1B` motif 的功能扰动（类器官敲低）以检验其作为 late-tip 主控因子的因果性。