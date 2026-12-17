---
id: pericyte_tbx5_human_lung
type: cell_identity
granularity: cell_type
title: Lung Pericyte (TBX5+ putative master regulator; hormonal target; pulmonary hypertension candidate)
aliases: [Lung pericyte, TBX5+ pericyte, Pulmonary pericyte, 肺周细胞]
cl_id: CL:0000669
parent: pericyte
confused_with: [fibromyocyte_human, smooth_muscle_cell, alveolar_fibroblast_spint2_gpc3, endothelial_cell]
core_signature:
  rna:
    pos: [TBX5, RGS5, PDGFRB, MCAM, ACTA2]
    neg: [EPCAM, PTPRC, PECAM1]
---

# Lung Pericyte (TBX5+)

> 肺**特有**壁细胞（mural）群：以 **`TBX5`** 为**候选主调控因子**（putative master regulator），并被预测为**激素靶细胞**（预测的激素靶基因调控收缩机器与肺泡灌注）。本文提名其为**肺动脉高压（pulmonary hypertension, PH）的新候选责任细胞**，并由 smFISH 空间验证[r1]。

## Contexts

### Homo sapiens · Lung (normal)
- **RNA** (`10x Chromium 3' scRNA-seq`, 3 donors): +TBX5[r1]（预测的主调控 TF；~400 个 cell-type-enriched TF 清单中本型的候选 master regulator）[r1]; 壁细胞常规节目 `+RGS5`, `+PDGFRB`, `+MCAM`, `+ACTA2`[r1]
- **RNA** (`Smart-seq2` 全长板式): 与 10x 簇互证[r1]
- **Regulon / TF 层**: motif:TBX5[r1]（SCENIC 类 TF 富集分析，作者列为 candidate master regulator）
- **Spatial** (`multiplexed smFISH`): 定位于**毛细血管/微血管周**（壁细胞位置）；≥2 名与测序不同供体、≥10 视野定量[r1]
- **激素受体层**: 预测的激素靶基因**调控收缩机器与肺泡灌注**；作者报告周细胞收到**广泛的激素靶向**（broad hormonal targeting），且指出**约一半激素受体在全图谱中未检出**[r1]
- **分选区室**: `EPCAM− CD31− CD45−` 三阴基质组分（基质 9 型之一）[r1]

### Homo sapiens · Lung (pulmonary hypertension candidate)
- **Disease mapping**: 233 个现存肺病基因映射中，本文**提名**本型为 **pulmonary hypertension** 的**新候选责任细胞**（21 个新候选 culprit 基因 / 15 个疾病之一类）[r1]
- **Evidence**: smFISH 确认候选基因在周细胞的**定位**；**非**功能扰动或遗传学因果证据[r1]

### Homo sapiens · Lung (normal)  <!-- 与收缩型邻居分界 -->
- **邻居关系**: 与 [[fibromyocyte_human]]（`ACTA2+ MYH11+ CNN1+ TAGLN+`，近端优先）在血管周/气道壁相邻；与 [[smooth_muscle_cell]] 共享收缩节目；与 [[alveolar_fibroblast_spint2_gpc3]]（`SPINT2+ GPC3+`，肺泡间质）分属不同基质型[r1]

## Distinguishing

- **vs [[fibromyocyte_human]]**: 纤维肌细胞以 `MYH11+ CNN1+ TAGLN+` 收缩三联 + **近端气道**定位为特征；本型以 `TBX5+` + **毛细血管周**定位为判别[r1]。
- **vs [[smooth_muscle_cell]]**: 平滑肌为大气道/血管壁层，本型为微血管壁细胞；`TBX5` 在本型被列为主调控候选，不为平滑肌门控[r1]。
- **vs [[alveolar_fibroblast_spint2_gpc3]]**: 后者 `SPINT2+ FGFR4+ GPC3+`，`-ACTA2`（非收缩）[r1]。
- **vs [[endothelial_cell]]**: 三重排除 `-PECAM1`（CD31）；本型为 `CD31−` 壁细胞[r1]。

## Annotation Pitfalls

- **`TBX5` 是候选主调控，不是已验证身份 marker**：本文的 TF 清单来自**转录因子富集**（~400 个 cell-type-enriched TF），`TBX5` 为**计算提名**；尚无 TBX5 蛋白层共染或扰动验证[r1]。
- **`TBX5` 的器官语境**：`TBX5` 在心脏/肢体发育中为经典 TF；把它当作**肺周细胞**判据必须限定在**肺基质**语境内，不得跨器官搬运。
- **激素靶向是预测**：激素靶向来自**受体–配体/靶基因**的转录层映射，且作者自陈**约一半激素受体未检出** → 阴性不可读作"不受激素调控"[r1]。
- **PH 候选 ≠ PH 致病细胞**：本条为**疾病基因×细胞类型映射**（233 疾病基因 + 80 病毒受体基因）下的提名，仅 smFISH 定位支持；不得表述为"周细胞驱动肺动脉高压"[r1]。
- **"肺特有"的范围**：指在本文跨物种对照中该**转录组类型**无小鼠对应（58 型中 17 型缺于鼠，12/14 新类型缺于鼠）；**不等于**小鼠没有周细胞[r1] → 见 [[human_lung_types_mouse_evolution_divergence]]。
- **无批次校正**：跨供体比例/簇大小不可合并比较[r1]。
- **去解离偏置**：作者刻意遮蔽**解离诱导基因**、核糖体/线粒体基因与 ambient RNA（如 RBC 来源）以稳定簇分辨率 → 本型节目亦受该掩蔽影响[r1]。

## References

- [r1] Travaglini, K. J., Nabhan, A. N., Penland, L., Sinha, R., Gillich, A., Sit, R. V., ... & Krasnow, M. A. (2020). A molecular cell atlas of the human lung from single-cell RNA sequencing. Nature, 587(7835), 619-625. 10.1038/s41586-020-2922-4 | year: 2020 | if: 50.5 | weight: 47.5

## Notes

- 主图谱 context：[[human_lung_cell_atlas_travaglini2020]]；`parent` 挂 [[pericyte]]（泛壁细胞）表示**谱系归属**，非分子等价。
- **图谱规模**：58 populations（15 epithelial / 9 endothelial / 9 stromal / 25 immune），41 of 45 classical types 回收（91%），11 型首次获高质量 scRNA 谱，**14 型为新发现**[r1]。
- **master regulator 提名同批**：`MYRF`（AT1，跨物种 AT1 选择）与 `TBX5`（本型）为文中给出的两个示例[r1]。
- 待补：`TBX5` 蛋白（IHC/IF）+ `PDGFRB`/`MCAM` 共染；PH 患者肺中本型定量；激素受体（如广谱激素靶向的具体受体）蛋白层确认。