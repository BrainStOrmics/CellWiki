---
id: fetal_gut_moving_morphogen_gradient_rspo3_wnt2b
type: feature
feature_kind: spatial_niche
title: Moving Morphogen Gradient Model — RSPO3/WNT2B Delivered Sequentially by Mesothelium → Myofibroblast → Muscularis
aliases: [Moving morphogen gradient, Spatiotemporally shifting morphogen source, RSPO3/WNT2B gradient, Morphogen module atlas]
modalities: [rna, spatial]
key_cells: [fibroblast_col15a1_progenitor, fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche, muscularis_smooth_muscle_progenitor_plpp2]
---

# Moving Morphogen Gradient Model

> 胎儿肠壁的形态素（morphogen）**接力式来源**：`RSPO3`/`WNT2B` 由**间皮 → 肌成纤维细胞 → 肌层**依次递送，且**同一配体的空间来源随发育时间移动**，构成一个**时空移动的梯度模型**。全图谱共 **11 个细胞类型特异 + 13 个空间共定位**的 morphogen 模块（EGFR / FGF / Hedgehog / HIPPO / NOTCH / RTK / TGF-β / WNT）[r1]。

## Composition / Mapping

- **`RSPO3`（WNT 增效剂）**: **12 PCW 前高表达**、随组织**深度衰减**；靶向 `LGR5+` 肠干细胞（ISC）；来源在**间皮 / 肌层**之间接力——WNT 增效信号在隐窝尚未形成时先以**弥漫梯度**形式存在 [r1]
- **`WNT2B` + `RSPO2`（肌成纤维细胞模块）**: 12 PCW 时**弥散**，其后**局部化**；成熟肌成纤维细胞 `RSPO2+`（16 PCW 起）——与 `RSPO3` 构成先后两支的 WNT 增效供给 [r1]
- **间皮 `WNT2B`**: 间皮（2 簇）被指为**前肌成纤维细胞期**的 `WNT2B` 来源 [r1]
- **上皮 Hedgehog 模块**: `+IHH`、`+LRP5`，定位**近管腔**——与深部的 WNT/mural 模块形成**内外方向的对立极性** [r1]
- **空间模块 3（深部）**: EC / 周细胞 / 成纤维共定位，位于**深层** → 对应 [[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]] 与 [[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]] 的血管龛 [r1]
- **模块总数**: 11 个**细胞类型特异**模块 + 13 个**空间共定位**模块；家族覆盖 EGFR、FGF、Hedgehog、HIPPO、NOTCH、RTK、TGF-β、WNT [r1]
- **肌层侧**: 肌层（11 簇，含 [[muscularis_smooth_muscle_progenitor_plpp2]]）与肌成纤维细胞共同承接 `WNT2B`/`RSPO2` 的后期供给；IM/OM 10 PCW 均已在位 [r1]

## Cross-modal Behavior

- **RNA (`10x 3' scRNA-seq`)**: 逐细胞类型的模块评分（**AUC of TF/ligand modules**）给出「哪类细胞携带哪个模块」的结论；**细胞类型特异模块**依赖此层 [r1]
- **Spatial (`ST`, 12/19 PCW + adult)**: **13 个空间共定位模块**需要 ST 才能给出，其中模块 3（EC/周细胞/成纤维）位于**深层**、Hedgehog 模块贴**管腔**——**scRNA 单独无法区分这两层** [r1]
- **时间轴**: 「弥散 → 局部」的转变（`WNT2B`/`RSPO2`）只能由 **12 PCW vs 19 PCW** 的 ST 对比给出；两时点样本量为 n=5 与 n=1（见 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]）[r1]
- **TF 模块**: 464 个 TF 模块中 **306 时间相关 / 44 位置相关**——morphogen 模块的时空位移与 TF 模块的位置轴同源 [r1]

## Specificity & Pitfalls

- **「梯度」是推断，不是测量**: 本文**没有**建立定量的浓度梯度（无空间定量标定、无蛋白层定量），「moving gradient」是对**模块表达分布随时间/深度改变**的**模型化解释**；不得写成已测定的形态素浓度场 [r1]
- **`RSPO3` 的细胞来源依赖去卷积**: ST 层面的 `RSPO3`/`WNT2B` 归属由**成人参考去卷积**决定；胎儿期这些基因的源细胞身份存在系统性不确定度 [r1]
- **`LRP5` 是受体侧**: `IHH`/`LRP5` 同列为上皮 Hedgehog 模块；`LRP5` 是 WNT 共受体，**跨家族**共列属模块归纳而非通路归属证明 [r1]
- **WNT 增效 vs WNT 配体**: `RSPO3`/`RSPO2` 是 R-spondin 类**增效剂**（作用于 LGR4/5/6），`WNT2B` 才是 WNT 配体；把三者混称「WNT 通路配体」会误判受体门控 [r1]
- **非因果**: 模块共定位 与 ISC 上游信号为**空间 + 表达相关性**；无敲除/阻断实验（无器官培养或类器官扰动） [r1]
- **时间点不均**: 19 PCW 与成人各仅 1–2 例；12 PCW 的 5 例为主要支撑，「弥散→局部」的转折点无法精确标定 [r1]
- **深度轴 ≠ 隐窝–绒毛轴**: 胎儿期**无隐窝**，此处的「管腔侧 vs 深层」是**全层肠壁的层位**，不可直接翻译为成人隐窝–绒毛轴 [r1]

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, C., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **主图谱页**: [[fawknercorbett2021_human_fetal_intestine_atlas]]；空间层: [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]。
- **为何建 feature 页**：这是**跨区室（间皮/肌成纤维/肌层/血管）**的形态素接力模型，无法归到任一单个 `cell_identity`。
- **数值锚点**：11 细胞类型特异模块 + 13 空间共定位模块；464 TF 模块（306 时间相关 / 44 位置相关）；`RSPO3` 高表达在 **<12 PCW** 并随深度衰减 [r1]
- **相关页**: [[muscularis_smooth_muscle_progenitor_plpp2]]、[[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]]、[[fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche]]、[[fibroblast_col15a1_progenitor]]。
- **待补**：`RSPO3`/`WNT2B` 的蛋白层定量与空间标定；类器官/器官培养中的阻断实验；19 PCW 与成人样本扩增；跨物种（小鼠肠发育）的同名梯度对照。