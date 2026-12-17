---
id: muc5b_secretory_cell_airway
type: cell_identity
granularity: cell_state
title: MUC5B-Predominant Secretory Cell (SCGB1A1+ population, not restricted to SPDEFhi/MUC5AC+ goblet-like; expanded in PF)
aliases: [MUC5B-predominant secretory cell, MUC5B+ secretory cell, MUC5B-high secretory cell, SCGB1A1+ MUC5B+ secretory, MUC5B secretory (PF)]
cl_id: CL:0000160
parent: epithelial_cell
confused_with: [airway_club_cell, airway_goblet1_tff2_muc5b, scgb3a2_secretory_cell, serous_cell_airway]
core_signature:
  rna:
    pos: [SCGB1A1, MUC5B]
    neg: [SCGB3A2, FOXJ1, CHGA, SFTPC]
---

# MUC5B-Predominant Secretory Cell (SCGB1A1+; expanded in PF)

> 人气道分泌上皮中的**以 `MUC5B` 为主导的独立分泌细胞群体**：核心门控 `SCGB1A1+ MUC5Bhi`[r1]。Habermann 2020 的关键结论是 —— **`MUC5B` 主要由这一独立的 `SCGB1A1+` 分泌群体承载**，而**不限于** `SPDEFhi/MUC5AC+` 的 goblet-like 身份[r1]。`MUC5B+` 细胞**在 PF 中扩张**，且在 **scRNA-seq 与 in situ hybridization（ISH）两个模态上一致**[r1]。

## Contexts

### Homo sapiens · Lung (PF / pulmonary fibrosis)  <!-- 纤维化肺；本状态扩张 -->
- **RNA** (`10x Chromium 3′ scRNA-seq`, 114,396 cells, 20 PF + 10 control; 上皮 37,325 EPCAM+ cells → 12 types/states): +SCGB1A1[r1], +MUC5B[r1]
- **丰度方向**：**MUC5B+ 细胞在 PF 中扩张**（`scRNA-seq` 比例 + `ISH` 原位定量**双向一致**）[r1]
- **在分泌异质性中的位置**：本文把分泌区室拆为 4 个亚型 —— ① `SCGB1A1+` 伴 `MUC5AC` 和/或 `MUC5B`（气道黏蛋白型）、② `SCGB1A1+ SCGB3A2+`（经典 club）、③ [[scgb3a2_secretory_cell]]（`SCGB3A2`-only，PF 中比例 ↑）、④ **`MUC5B`-predominant secretory（本页）**[r1]
- **与 goblet 的边界**：本群体**不是一个 `SPDEFhi/MUC5AC+` goblet-like 群体** —— `MUC5B` 被**从 goblet-like 身份中"解耦"出来**，落到 `SCGB1A1+` 分泌细胞上[r1]

### Homo sapiens · Lung (nonfibrotic control)  <!-- 对照侧 -->
- **RNA** (`10x 3′ scRNA-seq`) / **Spatial** (`ISH`): 对照肺中存在同一 `SCGB1A1+ MUC5B+` 群体；PF 中的变化是**比例扩张**而非新群体出现[r1]

## Distinguishing

- **vs [[airway_club_cell]]（`SCGB1A1+` 经典 club）**: 二者共享 `SCGB1A1`；本页以 **`MUC5Bhi` 为主导**判别，club 侧以 `SCGB1A1+ SCGB3A2+`（经典 club）身份出现，二者在本文中作为**不同分泌亚型**被拆开[r1]。
- **vs [[scgb3a2_secretory_cell]]（`SCGB3A2`-only）**: 后者 `SCGB3A2+ SCGB1A1−/lo MUC5B−`、携带**肺泡转录输入**（`NKX2-1`、`HOPX`、`CAV1`、表面活性物质基因、MHC-II）；本页 `SCGB1A1+ MUC5Bhi`。**在 PF 中 `SCGB3A2`-only 群体失去对 `SCGB1A1`/`MUC5B` 的共表达**，故两者在 PF 中分得更开[r1]。
- **vs `SPDEFhi/MUC5AC+` goblet-like**（见 [[airway_goblet1_tff2_muc5b]]）: 本页**不落在**该身份内 —— 这是本文与「MUC5B = goblet 标记」默认读法之间的核心分歧[r1]。
- **vs [[serous_cell_airway]]**: 后者 `LTF+ LYZ+ BPIFB1+ CCL28+` 抗菌酶型，非黏蛋白主导[r1]。
- **`MUC5B` 不是单一归属标记**：`MUC5B` 在本文中同时出现在「`SCGB1A1+` 伴 `MUC5AC`/`MUC5B`」与「`MUC5B`-predominant」两类描述里，且在小鼠侧 `Muc5b` 也是**远端 club 的富集基因**（见 [[airway_club_cell]]）—— 引用 `MUC5B` 须写明细胞语境与物种[r1]。

## Annotation Pitfalls

- **不要把 `MUC5B+` 直接读作 goblet/mucous metaplasia**：本文的结论恰是 `MUC5B` 主要落在独立 `SCGB1A1+` 分泌群体上，**不等同于** `SPDEFhi MUC5AC+` goblet-like 细胞。沿用旧默认会把本群体系统性误注[r1]。
- **「predominant」的门控语义**：本页是 **`MUC5B`-predominant**（以 MUC5B 为主导的分泌表型），而非所有 `MUC5B` 低表达的分泌细胞；阈值化的相对丰度判读必须保留[r1]。
- **重塑区上皮是斑片状**：重塑/囊性上皮在 PF 中呈现**斑片、近乎单一分泌表型**的区域 —— 某视野内只见单一分泌表型不能读作全肺统一表型[r1]。
- **对照供体有吸烟暴露**：对照为 10 例 declined donor，**8/10 有烟草使用**；气道黏蛋白分泌对吸烟敏感，故 PF vs 对照的 `MUC5B` 差异须与吸烟史分层来看[r1]。
- **`ISH` 与 `scRNA` 的差异**：`MUC5B` 是大转录本/高表达基因，**ambient RNA** 与捕获偏置可能抬高其 scRNA 阳性率；本文以 ISH 正交确认，正是为规避这一点 —— 只用 scRNA 判断时须记此限制[r1]。
- **`cl_id: CL:0000160`** 为 secreting 气道上皮提供的本体锚（goblet/secretory 类）；`parent: epithelial_cell` 表示本文在分泌上皮亚型内划分[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shih, A. R., Miller, R., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **主图谱 context**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]（GEO GSE135893；上皮 12 types/states）。
- **同组分泌亚型**：[[scgb3a2_secretory_cell]]（`SCGB3A2`-only，PF ↑）、经典 `SCGB1A1+ SCGB3A2+` club（见 [[airway_club_cell]]）。
- **与过渡态的关系**：本页**不**进入 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]（该轨迹的起点为 AT2 与 [[scgb3a2_secretory_cell]]，经 transitional AT2 指向 `KRT5−/KRT17+`）；把本页写入该轨迹需额外的 pseudotime 证据[r1]。
- **assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **待补**：`MUC5B` 蛋白层（IHC）与 `SCGB1A1` 共标的双阳性定量；PF 中扩张幅度的统计（比例 vs 绝对计数）；与 `MUC5AC` 双阳群体的比例边界。