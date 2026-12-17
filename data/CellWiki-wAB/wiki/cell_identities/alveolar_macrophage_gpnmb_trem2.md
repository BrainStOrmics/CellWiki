---
id: alveolar_macrophage_gpnmb_trem2
type: cell_identity
granularity: cell_state
title: Alveolar Macrophage (GPNMB+ TREM2+ Lung-Resident State)
aliases: [Alveolar macrophage, Alv_Mac, GPNMB+ TREM2+ AM, Lung-resident alveolar macrophage, GPNMB+ macrophage, 肺泡巨噬细胞]
cl_id: CL:0000583
parent: alveolar_macrophage_cd69_resident
confused_with: [macrophage, dc_trem2_ccr1_lung, intermediate_macrophage_tnip3_ccn2, monocyte]
core_signature:
  rna:
    pos: [GPNMB, TREM2, FABP4, INHBA, APOC1]
    lo: [S100A8, FCGR3A]
    neg: [EPCAM, CD3E]
---

# Alveolar Macrophage (GPNMB+ TREM2+ Lung-Resident State)

> 人类肺巨噬细胞池的**绝对主体**：以 **`GPNMB+ TREM2+`** 为门控的肺驻留态（alveolar macrophage），代表单核–巨噬细胞连续谱的**驻留端**（lung-resident end）[r1]。`granularity: cell_state` —— 跨组织图谱把它锚定在肺泡巨噬细胞（`CL:0000583`）上、以驻留态加密记录，不构成新的 `cell_type`。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x 5' v1/v2 scRNA-seq`, 12  deceased organ donors, 跨 16 组织): +GPNMB[r1], +TREM2[r1]；**占据人肺巨噬细胞池的多数（majority）**[r1]
- **Program** (`lipid-handling / alveolar identity`): +FABP4[r1], +APOC1[r1], +INHBA[r1]（肺泡/脂质处理程序，与组织驻留一致）[r1]
- **分谱系锚定**: 归属单核–巨噬**连续谱**（monocyte–macrophage continuum）的**驻留端**，与髓系单核端（`S100A8/A9/FCN1`）两端对立[r1]
- **跨组织参照**: 在 16 组织 / 12 供体的跨组织共嵌入中，本型被CellTypist参考集收录为一个跨组织免疫类型[r1]

### Homo sapiens · Lung (normal) <!-- 与 Travaglini 2020 肺图谱的驻留签名交叉 -->
- **RNA** (`10x 3' scRNA-seq`, 3 donors): `CD69`-high 作为**肺驻留签名核心**（与小鼠 CD8+ T 驻留签名重叠序列）；肺泡巨噬细胞簇为**仅从肺回收**的 11 个簇之一[r2]
- **Spatial** (`multiplexed smFISH`): 肺泡区室定位；≥2 名与测序不同供体、≥10 视野[r2]

## Distinguishing

- **vs [[intermediate_macrophage_tnip3_ccn2]]**: 后者为**中间态**（`+CCL2` 招募形态、`+TNIP3` 单供体态），本型为驻留端；`GPNMB/TREM2` 高而招募/炎性程序低[r1]。
- **vs [[dc_trem2_ccr1_lung]]**: 两者共享 `TREM2`；后者为 CCR1+ **新 DC** 群并携 `APOC1/APOE/CYP27A1` 脂质机器，本型为肺驻留**巨噬**。**`TREM2+` 不足以判巨噬**，须联合 `+CD68/+C1QA` 与 `-FLT3/-HLA-DRA` 类 DC 门控[r1,r2]。
- **vs [[erythrophagocytic_macrophage_cd5l_slc40a1_spic]]**: 后者为 `CD5L+ SLC40A1+ SPIC+` 铁循环节目（脾/肝），本型为肺特异 `GPNMB+ TREM2+`[r1]。
- **vs [[gut_macrophage_cd209_igf1]]**: 后者为 `CD209(DC-SIGN)+ IGF1+` 肠型；两型在同一跨组织体系中互为**组织限制性**的对照[r1]。
- **vs [[macrophage]] 泛类**: 本页 `granularity: cell_state`；泛类以 `C1QA/B/C + APOE + MRC1` 为门控，本型以 `GPNMB/TREM2` 加密[r1]。

## Annotation Pitfalls

- **`GPNMB`/`TREM2` 非肺特异**：两者亦见于其他组织的脂质相关巨噬（LAM）与肿瘤相关巨噬；**不得**仅凭 `GPNMB+ TREM2+` 判为肺来源，须联合**肺回收**（tissue-of-origin）与肺泡区室定位[r1,r2]。
- **供体健康状态 confounding**：12 名供体为**已故器官捐献者**，部分呈急性危重病（如 multitrauma，供体 A29）；肺巨噬状态易受吸烟/炎症/危重期影响，解释时须说明。且 **6 名供体用统一协议、6 名用组织适配协议**——属standing confound[r1]。
- **`CD69` caveat（Travaglini 侧自陈）**：肺内 `CD69` 上调可能是"离体（egress）诱导"表达而非真正驻留，**`CD69`-high 不得单独**作驻留判据[r2]。
- **无批次校正下的比例不可合并比较**：跨供体簇大小/比例只能在同一供体内比较[r2]。
- **`TREM2` 在 3' scRNA 中 dropout 偏高**：低深度 3' 数据中 `TREM2` 阴性不应直接作排除，辅助用 `GPNMB/FABP4/APOC1`[r1]。

## References

- [r1] Domínguez Conde, C., Xu, C., Jarvis, L. B., Rainbow, D. B., Wells, S., Gomes, T., ... & Teichmann, S. A. (2022). Cross-tissue immune cell analysis reveals tissue-specific features in humans. Science, 376(6594), eabl5197. 10.1126/science.abl5197 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Canonical Cell Ontology anchor: `CL:0000583` (alveolar macrophage)[r3]；本页以 `parent: [[alveolar_macrophage_cd69_resident]]` 挂接，表示同一肺泡巨噬细胞身份的**驻留态加密**。
- 主 context 页：[[dominguezconde2022_cross_tissue_immune_cell_atlas]]；肺图谱参照：[[human_lung_cell_atlas_travaglini2020]]。
- 与 CellTypist 的关系：本型是 [[celltypist_logistic_regression_annotation]] 参考集（101 labels）中的跨组织免疫类型之一[r1]。
- 待补：`GPNMB`/`TREM2` 蛋白层（流式/IF）定量；肺 vs 血单核的定量比例；吸烟/危重供体分层后本型占比。