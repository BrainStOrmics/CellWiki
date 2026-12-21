---
id: pathologic_krt5neg_krt17pos_aberrant_basaloid_pf
type: cell_identity
granularity: cell_state
title: KRT5−/KRT17+ Pathologic Epithelial Cell (PF-exclusive; SOX9hi MMP7hi ITGB6 αVβ6 CDKN2A CDH2; aberrant basaloid-like)
aliases: [KRT5-/KRT17+ cell, KRT5−/KRT17+, KRT17+ pathologic epithelial cell, aberrant basaloid cell, aberrant basaloid-like cell, PAS-positive epithelial cell]
cl_id: null
parent: epithelial_cell
confused_with: [basal_cell_proximal_airway, transitional_at2_ager_cav1_krt8_fibrotic, scgb3a2_secretory_cell, myofibroblast_acta2_subepithelial_pf_lung]
core_signature:
  rna:
    pos: [KRT17, TP63, SOX9, SOX4, MMP7, ITGB6, CDKN2A, CDH2]
    neg: [KRT5, ACTA2, PDGFRA, S100A4]
  protein:
    pos: [KRT17, EPCAM]
    neg: [KRT5, αSMA]
---

# KRT5−/KRT17+ Pathologic Epithelial Cell (PF-exclusive)

> 肺纤维化中**近乎 PF 独有**的病理性上皮群：`KRT17+ EPCAM+ TP63+ SOX9-hi SOX4+ MMP7-hi ITGB6+ CDKN2A-hi CDH2+`，且**明确 `KRT5−`** —— 因此**不是**基底细胞，而被作者称作 **aberrant basaloid（异常基底样）** 状态[r1]。该群是 PF 中 **integrin αVβ6 的主要来源**，空间上**紧贴高胶原灶**并毗邻 `SFTPC+`/`SCGB3A2+` 上皮[r1]；在一名**无症状家族性 IPF 亲属**（仅有轻度 CT 改变）中亦被检出，提示其为**早期疾病标志**[r1]。

## Contexts

### Homo sapiens · Lung (PF / end-stage, peripheral)
- **RNA** (`10x Chromium 3' scRNA-seq`, 20 PF vs 10 control): +KRT17[r1], +EPCAM[r1], +TP63[r1], hi:SOX9[r1], +SOX4[r1], hi:MMP7[r1], +ITGB6[r1], hi:CDKN2A[r1], +CDH2[r1]；同时保留 `NKX2-1` 与细胞角蛋白（角蛋白阳性上皮），并表达远端上皮基因 `SOX9/NAPSA/ITGB6` 与基质基因 `COL1A1/FN1`（ECM collagen）[r1]
- **阴性排除**：-KRT5[r1], -ACTA2[r1], -PDGFRA[r1], -S100A4[r1]（**排除基底细胞与成纤维/肌成纤维身份**[r1]）
- **疾病分布**：几乎只见于 PF 肺（NSIP 中极罕见）；横跨**全部组织病理学类型**（IPF / cHP / NSIP / sarcoidosis / unclassifiable ILD 的 PF 组内均可检出）[r1]
- **早期疾病**：在一名**无症状的家族性 IPF 亲属**（仅轻微 CT 改变）肺中亦可检出该群[r1]
- **Spatial** (`RNA-ISH`, 组织原位): `KRT17/SOX9` 共定位在 PF 组织中确认[r1]；该群**紧贴高胶原（high-collagen）灶上方**，并**邻接 `SFTPC+` 与 `SCGB3A2+` 上皮细胞**（对照肺中无此毗邻格局）[r1]
- **通路 / 节目** (`DE + pathway enrichment`): 细胞黏附与运动（cell adhesion/motility）、p53 信号、整合素（integrin）信号、MAPK / GSK3β / PKC-α 下游靶基因[r1]
- **TFBS** (`chromVAR`-类 motif 分析): SOX 家族富集 + **NR1D1 阻遏（repressor）**；`SOX4`/`SOX9` 与 `CDKN1A`（衰老）相关[r1]
- **推测来源（伪时序）**: Slingshot（**仅用 PF 细胞**）指向 [[transitional_at2_ager_cav1_krt8_fibrotic]] →（`AT2` 或 [[scgb3a2_secretory_cell]]）；结论被 **TooManyCells** 独立复现[r1] —— 见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]

### Homo sapiens · Lung (control / non-fibrotic)
- **RNA**: 该群在 10 名非纤维化对照肺中**基本缺失**（作者将其列为 PF-exclusive 新群）[r1]

## Distinguishing

- **vs [[basal_cell_proximal_airway]]（`KRT5+ TP63+` 基底细胞）**: 两者同为 `TP63+` 且基底细胞比例在 PF 中**显著升高**，但基底细胞是 **`KRT5+`**；本页为 **`KRT5−`** —— `KRT5` 阴性是本页与基底细胞的分水岭[r1]。**不可**把 `KRT17+TP63+` 直接读作基底细胞。
- **vs [[transitional_at2_ager_cav1_krt8_fibrotic]]**: 过渡态 AT2 保留 `SFTPC+` 残余 AT2 节目并共表达 **AT1 标志 `AGER`/`CAV1`**（`KRT8+` 样），本页则以 `hi:SOX9`、`hi:MMP7`、`hi:CDKN2A`、`KRT17+` 与**已脱离 AT2 节目**为特征；伪时序上本页是过渡态 AT2 的**下游**[r1]。
- **vs [[scgb3a2_secretory_cell]]**: 后者 `SCGB3A2+`（仅 SCGB3A2），携带 `NKX2-1/HOPX/CAV1`+表面活性物质+MHC-II 的**肺泡转录输入**，无 `KRT17`；本页为其伪时序下游[r1]。
- **vs [[myofibroblast_acta2_subepithelial_pf_lung]]**: 本页虽表达 `COL1A1`/`FN1` 等 ECM 基因，但 **`EPCAM+`、`ACTA2−`、`PDGFRA−`、`S100A4−`** —— 是**上皮身份**（也正因如此才须显式列出基质基因陷阱）[r1]。
- **vs 小鼠 LNEP（lineage-negative epithelial progenitor）**: 作者明确指出本群与小鼠 LNEP **不同**[r1]；**禁止**用小鼠 LNEP 的 marker 组合（如 `ΔNp63`/`Krt5−Krt8+` 损伤群）跨物种等同本页。

## Annotation Pitfalls

- **`KRT17` 单基因不足以定身份**：`KRT17` 亦见于其他上皮活化态与部分肿瘤；本页必须与 **`KRT5−`** + `TP63+` + `hi:SOX9` + `hi:MMP7` 组合使用[r1]。
- **基质基因共表达 ≠ 间充质身份**：本页表达 `COL1A1`、`FN1`、ECM collagen —— 这是**上皮–间充质对话（iTALK 的 matrix-driven integrin 轴）**的读数，**不能**据此把该群并入成纤维细胞；必须保留 `EPCAM+`/`KRT17+` 上皮门控与 `-PDGFRA`、`-ACTA2`[r1] —— 见 [[pf_matrix_epithelial_integrin_axis_itgb6]]。
- **`S100A4`/`VIM` 不能用于本页判别**：在**疾病肺**中 `VIM`、`S100A4` 对间充质/免疫的区分度差，作者列为通用 caveat[r1] —— 见 [[diseased_lung_marker_specificity_caveat]]。故此处用 `-PDGFRA`/`-ACTA2` 而非 `-VIM`。
- **伪时序分辨力不足**：Slingshot 的分辨率**不足以给单个细胞定路径**；本页「来源于过渡态 AT2」是**群体层面**的推断，不得写成单细胞级别的确定性谱系证据[r1]。
- **`CDKN2A`-hi 与 `CDKN1A` 并用需分清**：本页 `CDKN2A`(p16)-hi 为 DE 读数，而 `SOX4/SOX9`–`CDKN1A` 相关来自 motif/通路层面推理[r1]；两者不是同一基因，勿互换。
- **与「PF 独有」的边界条件**：本页「PF-exclusive」限于**该 20 PF vs 10 control 外周肺队列**；采样限于距胸膜约 2 cm 内的外周组织，且对照供体 8/10 有吸烟史（见 [[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]）。**不得**外推为「本群可作 IPF 的病理学诊断依据」[r1]。
- **`cl_id: null`**：本文未给该群可用的本体映射；`parent: epithelial_cell` 仅作**谱系归属**，不表示它等于任何既有的基底细胞本体。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Alcorn, L. T., Yang, Y., Shrestha, R., Boger, M., Sherrill, T. P., Sun, K. H., Zhang, J., Kropski, J. A., Blackwell, T. S., Walsh, S., Blackwell, T. S., & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- 主图谱 context：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；测序平台：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **与 [[feature]] 页的挂接**：[[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]（伪时序）、[[pf_matrix_epithelial_integrin_axis_itgb6]]（αVβ6–ECM 轴，本页为**主要 ITGB6 来源**）、[[pf_fibroblast_subtype_spatial_zoning]]（空间对照：基质侧三分）。
- **PF 中显著扩张的伴生上皮群**：[[scgb3a2_secretory_cell]]、[[muc5b_secretory_cell_airway]]；**比例下降**：[[at1_cell_ager_cav1_human_lung]]；AT2 经 ISH 定量在 PF 中下降[r1]。
- **交互组学剔除说明**：本页与 [[lipofibroblast_human_lung]] 因**对照侧细胞数不足**被排除在 iTALK DE 富集分析之外[r1] —— 该排除属**统计功效**问题，不是「本页不参与信号对话」的结论。
- 作者定性：本群被描述为 **aberrant basaloid**（异常基底样）；「basaloid」是**形态/转录样貌**的类比，不是**基底细胞谱系**的判定[r1]。
- 待补：`MMP7` 蛋白原位（MMP7 亦为 IPF 经典血标志，本页为其细胞来源候选）；`ITGB6`/αVβ6 蛋白与 ECM 胶原的共染；本群是否**衰老**（`CDKN2A`-hi + `CDKN1A`）的蛋白层面（p16/p21）确认；与小鼠 LNEP 的单细胞跨物种比对。