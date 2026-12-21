---
id: scgb3a2_secretory_cell
type: cell_identity
granularity: cell_type
title: SCGB3A2+ Secretory Epithelial Cell (SCGB3A2-only; alveolar-transcriptional input NKX2-1 HOPX CAV1 surfactant MHC-II; expanded in PF)
aliases: [SCGB3A2+ secretory cell, SCGB3A2-only secretory cell, SCGB3A2+/SCGB1A1− secretory cell, SCGB3A2+ club-like cell]
cl_id: CL:0000152
parent: epithelial_cell
confused_with: [muc5b_secretory_cell_airway, transitional_at2_ager_cav1_krt8_fibrotic, at2_quiescent_wif1_hhip]
core_signature:
  rna:
    pos: [SCGB3A2, NKX2-1, HOPX, CAV1]
    neg: [SCGB1A1, MUC5AC, MUC5B]
  protein:
    pos: [SCGB3A2]
---

# SCGB3A2+ Secretory Epithelial Cell (SCGB3A2-only)

> 分泌谱系的 **SCGB3A2-only** 亚群：`SCGB3A2+` 而**不**共表达 `SCGB1A1`（与经典 club 区分），却携带一套**肺泡转录输入** —— `NKX2-1`、`HOPX`、`CAV1`、表面活性物质基因与 **MHC-II** 基因[r1]。在 PF 中其**比例升高（expanded）**，且其中共表达 `SCGB1A1`/`MUC5B` 的比例**下降**（即 PF 中更「纯」的 SCGB3A2-only 形态）[r1]。原位杂交显示 `SCGB3A2+` 细胞中 `SFTPC` 共表达比例从**对照 5.4% → PF 13.7%**[r1]，使其成为过渡态 AT2 **候选上游**之一。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x Chromium 3' scRNA-seq`, 10 control lungs): +SCGB3A2[r1]；**-SCGB1A1**（不共表达，构成「SCGB3A2-only」）[r1]；携带肺泡节目 `NKX2-1`, `HOPX`, `CAV1`, 表面活性物质基因, MHC-II[r1]
- **分泌谱系四分**（本文解析结果）：`SCGB1A1+`（伴 `MUC5AC` 和/或 `MUC5B`，气道黏液型）、`SCGB1A1+ SCGB3A2+`（经典 club）、**`SCGB3A2+`-only（本页）**、以及 [[muc5b_secretory_cell_airway]]（MUC5B 主导）[r1]
- **Spatial** (`RNA-ISH`): 对照肺 `SCGB3A2+` 细胞中 **5.4%** 共表达 `SFTPC`[r1]

### Homo sapiens · Lung (PF / peripheral fibrotic)
- **RNA** (`10x 3' scRNA-seq`, 20 PF vs 10 control): **比例升高（expanded）**[r1]；与 `SCGB1A1`/`MUC5B` 的共表达比例**变小**（更接近纯 SCGB3A2-only）[r1]
- **Spatial** (`RNA-ISH`): PF 肺 `SCGB3A2+` 细胞中 **13.7%** 共表达 `SFTPC`[r1] —— 与对照 5.4% 相比提示**肺泡–分泌身份融合加剧**
- **空间关系**：PF 中本页与 `SFTPC+` 细胞**邻接** `KRT5−/KRT17+` 群（该群紧贴高胶原灶）[r1] —— 见 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]
- **Pseudotime** (`Slingshot`): 本页是 **`SCGB3A2+ → transitional AT2 → AT1`** 分支的**起点**之一[r1] —— 见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]

## Distinguishing

- **vs `SCGB1A1+ SCGB3A2+`（经典 club 态）**: 经典 club 同时携带 `SCGB1A1` 与 `SCGB3A2`；本页为 **`SCGB3A2` 单阳、`SCGB1A1−`**[r1] —— `SCGB1A1` 的**阴性**才是本页的分水岭。
- **vs [[muc5b_secretory_cell_airway]]**: 后者是**独立的 `SCGB1A1+` 群**、以 `MUC5B` 主导，且**不限于** `SPDEF-hi`/`MUC5AC+` 的 goblet-like 身份；本页 **`SCGB1A1−`** 且 **`MUC5B` 低/不共表达**（PF 中共表达比例更小）[r1]。
- **vs [[at2_quiescent_wif1_hhip]]（AT2）**: 本页虽携带 `NKX2-1`、表面活性物质基因等**肺泡节目**，但**不表达 `SFTPC` 作为身份门控**（仅少数细胞共表达，ISH 5.4%/13.7%）；AT2 以 `hi:SFTPA1/hi:SFTPC` + `ETV5` + `WIF1/HHIP` 为核心[r1]。
- **vs [[transitional_at2_ager_cav1_krt8_fibrotic]]**: 过渡态 AT2 以 **`SFTPC+AGER+` 双阳 + `KRT8+`** 定义；本页以 `SCGB3A2+SCGB1A1−` 定义。**部分过渡态细胞 `SCGB3A2+`**，故两者存在重叠区，须以 `AGER`/`KRT8` 与 `SCGB1A1` 阴性来区分[r1]。

## Annotation Pitfalls

- **「SCGB3A2+」不等于 club cell**：本文把分泌谱系拆成四个亚型，其中**只有** `SCGB1A1+SCGB3A2+` 是经典 club；调用 `SCGB3A2+` 时**必须**同时检查 `SCGB1A1` 与 `MUC5B` 才能定位到本页[r1]。
- **`HOPX`/`CAV1` 在本页阳性 → 不能反过来用它们判 AT1**：本页携带 `HOPX`/`CAV1`；而作者明确指出 **`HOPX` 在疾病肺中对 AT1 的特异性差**[r1] —— 见 [[diseased_lung_marker_specificity_caveat]]。判 AT1（[[at1_cell_ager_cav1_human_lung]]）须靠 `AGER`/`CAV1` 与形态，不得靠 `HOPX`。
- **`NKX2-1` 不是肺腺癌/AT2 专属判别**：`NKX2-1` 在肺上皮谱系（含分泌细胞）中广泛；本页的「肺泡转录输入」是**节目层面**（`HOPX CAV1` + 表面活性物质 + MHC-II）的互补证据，不可只引 `NKX2-1`[r1]。
- **ISH 百分比 ≠ 单细胞簇内比例**：5.4% / 13.7% 是**原位杂交的共表达率**（组织层面，切片计数），与 10x 簇内共表达率**不可直接换算**[r1]。
- **PF 中「扩张」的方向要限定**：本页比例升高、但其 `SCGB1A1`/`MUC5B` 共表达**下降** —— 两者同时成立，**不得**只引其一（既不是「分泌细胞整体增多」，也不是「SCGB3A2 消失」）[r1]。
- **采样边界**：数据为**外周（≤2 cm 胸膜）** 组织；大气道分泌细胞组成可能不同（见 [[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]）[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shrestha, R., Boger, M., Sherrill, T. P., Sun, K. H., Zhang, J., Kropski, J. A., Blackwell, T. S., Walsh, S., Blackwell, T. S., & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- 主图谱 context：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；平台：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **本体**：`CL:0000152`（secretory cell / club cell 类）**仅作谱系层级借用** —— 本文的 `SCGB3A2-only` 亚群与该本体的经典 club 定义**不**等同[r1]。
- **在轨迹中的角色**：[[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]] 的**起点之一**（与 `AT2` 汇聚于 [[transitional_at2_ager_cav1_krt8_fibrotic]]）[r1]。
- **PF 扩张的伴生上皮**：[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]、[[muc5b_secretory_cell_airway]]；**下降**：[[at1_cell_ager_cav1_human_lung]]。
- 待补：`SCGB3A2` 蛋白（IHC/IF）在人肺的原位分布与气道–肺泡轴向定位；本页与 `SFTPC+` 共表达细胞的**单细胞多组学**（含蛋白/ATAC）确认；`SCGB3A2` 在本页是否具**功能**（抗炎/抗纤维化候选）——本文仅给出转录层定性。