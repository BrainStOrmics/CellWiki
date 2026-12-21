---
id: transitional_at2_ager_cav1_krt8_fibrotic
type: cell_identity
granularity: cell_state
title: Transitional AT2 Cell (Residual SFTPC+ AT2 program + AT1 markers AGER/CAV1; KRT8+ aberrant-basaloid-like; fibrosis intermediate)
aliases: [Transitional AT2, Transitional AT2 cell, AT2-to-AT1 transitional state, KRT8+ transitional epithelial cell, aberrant basaloid-like transitional cell, SFTPC+/AGER+ transitional cell]
cl_id: null
parent: at2_quiescent_wif1_hhip
confused_with: [pathologic_krt5neg_krt17pos_aberrant_basaloid_pf, at1_cell_ager_cav1_human_lung, scgb3a2_secretory_cell]
core_signature:
  rna:
    pos: [SFTPC, AGER, CAV1, KRT8, SOX4]
    neg: [KRT17, KRT5]
  protein:
    pos: [SFTPC, AGER]
    neg: [KRT5]
---

# Transitional AT2 Cell (SFTPC+/AGER+; KRT8+)

> **肺泡损伤修复的中间态**：同时保留**残余 AT2 节目（`SFTPC+`）** 与 **AT1 标志（`AGER`/`CAV1`）**，并带 **`KRT8+` 的 aberrant basaloid-like** 特征[r1]。`SFTPC+/AGER+` 双阳性在**对照与 PF 组织**中均由原位杂交（ISH）确认[r1]。Slingshot 伪时序（按 `AT2`、`AT1`、`SCGB3A2+` 标记基因定向）给出**双分支**：`AT2 → AT1` 与 `SCGB3A2+ → transitional AT2 → AT1`，且在 **UMAP / PCA / 线性** 三种空间上**均稳健**；本群是 PF 特有 `KRT5−/KRT17+` 群的**上游来源**[r1]。

## Contexts

### Homo sapiens · Lung (PF / peripheral, fibrotic)
- **RNA** (`10x Chromium 3' scRNA-seq`, 20 PF vs 10 control): +SFTPC[r1]（**残余/下调的 AT2 节目**）, +AGER[r1], +CAV1[r1], +KRT8[r1]；**`SOX4` 富集**[r1]
- **Spatial** (`RNA-ISH`, 组织原位): **`SFTPC+/AGER+` 双阳性细胞在对照与 PF 中均存在**[r1] —— 即本态**不是** PF 独有的新细胞类型，PF 改变的是其**丰度与下游走向**
- **亚群**：一部分本态细胞表达 **`SCGB3A2`**[r1]（提示其亦有 [[scgb3a2_secretory_cell]] 方向的输入）
- **Pseudotime** (`Slingshot`, 仅用 PF 侧) + `TooManyCells` 复现: `AT2`（[[at2_quiescent_wif1_hhip]]）与 `SCGB3A2+`（[[scgb3a2_secretory_cell]]）**汇聚**到本态，再走向 **`KRT5−/KRT17+`**（[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]）[r1] —— 见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]
- **TFBS / motif**: **NR1D1 阻遏（repressor）富集**；`NR1D1` 在 PF 中**近乎不可检出**（连同 `KRT5−/KRT17+` 群一并被记为该 motif 轴的下调）[r1]

### Homo sapiens · Lung (control / non-fibrotic)
- **Spatial** (`ISH`): `SFTPC+/AGER+` 过渡细胞亦可检出[r1]；`SCGB3A2+` 与 `SFTPC` 共表达比例**低于** PF（对照 5.4% vs PF 13.7%）[r1]

## Distinguishing

- **vs [[at2_quiescent_wif1_hhip]]（静息 AT2）**: 静息 AT2 以 `WIF1+ HHIP+ CA2+ CDKN1A+` + `hi:SFTPA1/hi:SFTPC` 为核心；本页 **`AGER+ CAV1+`** 阳性而 AT2 节目**残余/下调**[r1]。判型时**先**确认 `AGER`/`CAV1`，再看 `SFTPC` 是否仍有。
- **vs [[at1_cell_ager_cav1_human_lung]]（AT1）**: AT1 为**成熟扁平型**（`AGER+ CAV1+ HOPX+`）且 **`SFTPC−`**；本页**仍带 `SFTPC+` AT2 节目**，是两者之间的中间态[r1]。注意 **`HOPX` 在疾病肺中对 AT1 的特异性差**（见 [[diseased_lung_marker_specificity_caveat]]），故**不可**用 `HOPX` 来把本页与 AT1 分开，只能靠 `SFTPC`/`AGER` 的组合[r1]。
- **vs [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]**: 后者 `KRT17+`、`hi:SOX9`、`hi:MMP7`、`hi:CDKN2A`、`KRT5−`，且**已脱离 AT2 节目**；本页为 `KRT8+` 但仍 `SFTPC+`，且位于伪时序**上游**[r1]。
- **vs [[scgb3a2_secretory_cell]]**: 后者 `SCGB3A2+`（仅 SCGB3A2，无 `SCGB1A1`）并携带肺泡转录输入（`NKX2-1 HOPX CAV1` 表面活性物质 MHC-II）；本页以 `SFTPC+AGER+` 双阳性与 `KRT8+` 为判别。**部分本态细胞 `SCGB3A2+`**，故两者在数据上**有重叠区**，须以 `AGER` 与 `KRT8` 区分[r1]。

## Annotation Pitfalls

- **「过渡态」不是「新细胞类型」**：`SFTPC+/AGER+` 在**对照肺**中也存在[r1]，本页是**状态（cell_state）**而非 PF 新生类型。任何「PF 特有细胞」的表述都只适用于 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]，**不**适用于本页。
- **单细胞轨迹不可当谱系证明**：Slingshot 分辨率**不足以对单个细胞定路径**；`AT2 → transitional → AT1` 的分支是**群体层级**推断，且伪时序仅在 **PF 侧细胞**上运行[r1]。
- **`KRT8+` 不是本页独有**：`KRT8` 是通用单层上皮角蛋白；此处 `KRT8+` 只在与 `SFTPC+/AGER+` 共读时才具「aberrant basaloid-like」语义。**不可**单凭 `KRT8` 判过渡态[r1]。
- **`AGER` 检测受平台限制**：`AGER` 在 `10x 3'` 中呈中等偏低检出，核内/低深度数据更易 dropout（见 [[scrna_10x_3p]]）；原位 ISH 已给出 `SFTPC+/AGER+` 的**独立确认**，是跨模态对齐的锚点[r1]。
- **本文未做的**：本文**未**给出本态的 `KRT8` 蛋白免疫染色、也未做 single-cell RNA velocity；「transitional」的定性来自**伪时序 + 双标志共表达**两类证据[r1]。
- **`cl_id: null`**：本文未给本态可用的本体映射；`parent` 指向 [[at2_quiescent_wif1_hhip]]（AT2 谱系）仅表示**谱系归属**，不表示本页与静息 AT2 分子等价。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shrestha, R., Boger, M., Sherrill, T. P., Sun, K. H., Zhang, J., Kropski, J. A., Blackwell, T. S., Walsh, S., Blackwell, T. S., & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- 主图谱 context：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；平台：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **在轨迹中的位置**：[[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]] 的**中段**；上游为 [[at2_quiescent_wif1_hhip]] / [[scgb3a2_secretory_cell]]，下游为 [[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]]，终点为 [[at1_cell_ager_cav1_human_lung]]。
- **`SOX4` 富集**与本页的「过渡/去分化」定性一致；`SOX4`/`SOX9` 亦被作者与 `CDKN1A`（衰老）联系起来[r1]。
- **物种边界**：本页依据为**人**外周肺 explant 数据；小鼠肺损伤中的 `Krt8+` 过渡态（DAD 相关文献）**不在**本文证据范围内，不得跨物种直接等同[r1]。
- 待补：`KRT8` 蛋白（IHC）确认；本态的**迁移/可塑性**功能实验；`NR1D1`（钟基因）在 PF 中近不可检出的**机制**归属（是细胞组成变化所致还是细胞内调控，本文未区分）。