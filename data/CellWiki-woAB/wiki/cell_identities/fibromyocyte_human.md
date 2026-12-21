---
id: fibromyocyte_human
type: cell_identity
granularity: cell_type
title: Fibromyocyte (ACTA2+ MYH11+ CNN1+ TAGLN+; novel contractile stromal type)
aliases: [Fibromyocyte, Fibromyocytes, FM, Human fibromyocyte]
cl_id: null
parent: smooth_muscle_cell
confused_with: [smooth_muscle_cell, myofibroblast_alveolar_duct_human, pericyte_tbx5_human_lung, alveolar_fibroblast_spint2_gpc3]
core_signature:
  rna:
    pos: [ACTA2, MYH11, CNN1, TAGLN]
    neg: [EPCAM, PTPRC, PECAM1]
---

# Fibromyocyte (ACTA2+ MYH11+ CNN1+ TAGLN+)

> **新颖（novel）**人肺基质类型：同时具备成纤维细胞样基质身份与**高度收缩**机器（`ACTA2+ MYH11+ CNN1+ TAGLN+`）。**优先出现在近端**气道，与气道平滑肌**混杂（intermingled）**，亦见于肺泡[r1]。14 个新类型之一、9 个基质类型之一。

## Contexts

### Homo sapiens · Lung (normal, proximal-weighted)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): +ACTA2[r1], +MYH11[r1], +CNN1[r1], +TAGLN[r1]；作者归纳为「**highly contractile**」[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证（同供体同分选）[r1]
- **Spatial** (`multiplexed smFISH`): 定位**近端气道壁**（与气道平滑肌同层、形态上可分离但转录上混杂），并散见于**肺泡**；≥2 名与测序不同供体、≥10 视野[r1]
- **丰度/分布**: **偏好近端**；为 9 个基质类型之一，纳入 58 个总类型[r1]
- **分选区室**: `EPCAM− CD31− CD45−` 三阴基质组分[r1]

### Homo sapiens · Lung (normal)  <!-- 与收缩型邻居的分界 -->
- **邻居关系**：与 [[smooth_muscle_cell]]（气道平滑肌）在同一切片层混杂；与 [[myofibroblast_alveolar_duct_human]]（`ACTA2+ ASPN+ FGF18+ WIF1+`）在肺泡管区相邻；与 [[pericyte_tbx5_human_lung]]（`TBX5+` 毛细血管周）在血管周相邻[r1]
- **共享收缩节目**：`ACTA2/MYH11/CNN1/TAGLN` 与平滑肌共享，判别须联合**位置**与**基质其他节目**[r1]

### Mus musculus · Lung (normal)  <!-- 缺失对照 -->
- **RNA** (`cross-species comparison`): 小鼠缺 58 型中 17 型（29%），其中 **12/14 新类型（86%）**无鼠对应；本型为 14 个新类型之一 → 见 [[human_lung_types_mouse_evolution_divergence]] [r1]

## Distinguishing

- **vs [[smooth_muscle_cell]]（气道/血管平滑肌）**: 二者共享 `ACTA2+ MYH11+ CNN1+ TAGLN+`；本型被作者单列为**独立类型**而非平滑肌亚群，依据是**整体转录组**分离（本文无 batch correction、以同供体内聚类界定）与**近端气道/肺泡的混杂定位**。**不得**仅凭 `MYH11+` 判为平滑肌[r1]。
- **vs [[myofibroblast_alveolar_duct_human]]**: 肌成纤维细胞以 `ACTA2+ ASPN+ FGF18+ WIF1+` 且定位于**肺泡管**为特征；本型以 `MYH11/CNN1/TAGLN` 收缩三联为判别增量[r1]。
- **vs [[pericyte_tbx5_human_lung]]**: 周细胞以 `TBX5+` 为候选主调控、位于毛细血管周；本型不以 `TBX5` 为门控[r1]。
- **vs [[alveolar_fibroblast_spint2_gpc3]]**: 后者 `SPINT2+ FGFR4+ GPC3+`、`-MYH11`，定位于肺泡间质[r1]。
- **vs [[lipofibroblast_human_lung]]**: 后者 `PLIN2+ APOE+` 脂质节目，非收缩表型[r1]。

## Annotation Pitfalls

- **"fibro-myocyte" 是复合命名，不是两个细胞的混合物**：作者将其列为**novel type**；不可因 `ACTA2/MYH11` 阳性就把它改注为平滑肌，也不可因"成纤维"前缀把它并入 [[fibroblast]][r1]。
- **与平滑肌的混杂是真实的注释难点**：簇在**近端气道**与气道平滑肌交错，若用粗粒度聚类或未做 subclustering 会把二者合并；本文以**逐供体、逐区室迭代聚类**分辨[r1]。
- **`-MYH11` 不可作唯一排除**：10x 3' 短读长对 `MYH11`/`CNN1` 类收缩基因检出稳健，但**平滑肌自身**亦阳性；判别须联合位置（近端 vs 肺泡管 vs 毛细血管周）[r1]。
- **无批次校正的后果**：跨供体簇比例不可直接比较；本型的"近端偏好"是**同一供体内**的空间/区室陈述[r1]。
- **本体空缺**：`cl_id: null` —— 本文未给可出现成细胞本体映射；`parent` 挂 [[smooth_muscle_cell]] 只表示**收缩节目谱系借用**，不表示二者分子等价。
- **smFISH 验证的边界**：验证覆盖 ≥2 供体、≥10 视野，但**未做谱系示踪**，故"成纤维向收缩态转分化"这类发育/转分化解读尚无直接证据[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；跨物种：[[human_lung_types_mouse_evolution_divergence]]。
- **新颖性计数**：全图谱 58 型 = 15 上皮 + 9 内皮 + 9 基质 + 25 免疫；其中 **14 个新类型**，本型为其中之一，且属「12/14 在鼠中无对应」者[r1]。
- **图谱规模**：10x 3' 65,662 cells + Smart-seq2 9,404 cells，3 名供体，采样覆盖**近端支气管 / 中段细支气管 / 远端肺泡**，含 2 例配对**外周血**[r1]。
- 待补：平滑肌 vs 纤维肌细胞的定量判别面板（如 `MYH11` 蛋白 + `DES`/`TAGLN` 共染 + 形态测量）；是否在疾病（哮喘/纤维化）中扩张。