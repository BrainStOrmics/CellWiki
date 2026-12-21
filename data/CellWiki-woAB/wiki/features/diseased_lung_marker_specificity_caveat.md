---
id: diseased_lung_marker_specificity_caveat
type: feature
feature_kind: program
title: Marker Specificity Caveats in Diseased Lung (HOPX poor for AT1; VIM/S100A4 poor for mesenchymal)
aliases: [病肺 marker 特异性陷阱, HOPX caveat diseased lung, VIM S100A4 caveat, marker specificity in PF]
modalities: [rna, spatial]
key_cells: [at1_cell_ager_cav1_human_lung, pathologic_krt5neg_krt17pos_aberrant_basaloid_pf, lipofibroblast_human_lung]
---

# Marker Specificity Caveats in Diseased Lung

> **在病肺中失效的三个常用标记**：`HOPX`（常被称作 AT1 marker）**特异性差**；`VIM` 与 `S100A4` 在**间充质 vs 免疫**之间**区分力差**。它们同时污染**基于组织学的共定位判读**与**基于 marker 的簇注释**[r1]。本页作为「病肺注释的排除清单」，被多个 PF 页面引用。

## Composition / Mapping

- **`HOPX` — 拟 AT1 marker，病肺特异性差**
  - 在**病肺**中 `HOPX` 不由 AT1 独占（AT2 及异常上皮亦可表达）→ **不能**单独用于 AT1 判定[r1]
  - 推荐正交替代：**`AGER` + `CAV1`**（本队列即以二者定义 [[at1_cell_ager_cav1_human_lung]]，并在 ISH 层面以 `SFTPC+/AGER+` 判读 transitional 态）[r1]
  - 相关既存记录：正常肺图谱即已指出人 `HOPX` 在 AT1 与 AT2 中均表达、**不能**用于人肺 AT1/AT2 拆分 —— 见 [[at2_quiescent_wif1_hhip]]（[r1] 处）；本条把它扩到**病肺语境**并提供正交标记[r1]
- **`VIM` — 间充质标记，病肺特异性差**
  - `VIM`（vimentin）在**免疫细胞**与多种非间充质细胞中亦阳性 → 不足以把细胞判为间充质[r1]
  - 推荐正交替代：**`PDGFRA` / `DCN`**（并结合 `-EPCAM -PECAM1 -PTPRC`）[r1]
- **`S100A4` — 间充质标记，病肺特异性差**
  - `S100A4`（FSP1）在**免疫细胞**（尤其髓系）中广泛表达 → **间充质 vs 免疫**判别不可用[r1]
  - 关键用途受限示例：[[pathologic_krt5neg_krt17pos_aberrant_basaloid_pf]] 的排除门控写作 `S100A4−` 之一环 —— 因该基因在免疫侧亦阳性，须以 `-PTPRC`/`-ACTA2`/`-PDGFRA` + 上皮身份（`EPCAM+ TP63+ NKX2-1+`）共同限定，不得单凭 `S100A4` 判「非间充质」[r1]

## Cross-modal Behavior

- **组织学共定位（IHC/ISH/mIF 单标）**：单标 `HOPX`、`VIM`、`S100A4` 的「共定位」结论在病肺中**不可靠** —— 这正是作者点名的混淆来源[r1]。
- **scRNA-seq（10x 3′ + SCTransform）**：这些基因作为**注释门控**同样不稳；需 **组合门控 + 簇级签名**（而非单基因阈值）[r1]。
- **正交验证路径**：`AGER`/`CAV1` 判 AT1（见 [[at1_cell_ager_cav1_human_lung]]）；`PDGFRA`/`DCN` 判间充质（见 [[lipofibroblast_human_lung]] 的基质门控语境；通用基质身份见 [[fibroblast]]）[r1]。

## Specificity & Pitfalls

- **不要把本页读成「这些基因无用」**：它们是**弱特异性**而非无信息 —— `HOPX` 仍是 AT1 程序的一部分；只是**不可单凭其定身份**[r1]。
- **病肺 ≠ 正常肺**：在正常肺中可用的单基因判据，在病肺中可能因细胞状态混杂（transitional AT2 同时携带 AT1 与 AT2 程序、`KRT5−/KRT17+` 携带 ECM 基因）而失效 —— 见 [[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]] [r1]。
- **异常上皮带 ECM/间充质基因**：`COL1A1`、`FN1`、`CDH2` 在 `KRT5−/KRT17+` **上皮**细胞中表达 → 「胶原阳性 = 成纤维细胞」「`CDH2`(N-cadherin) 阳性 = EMT 间充质」等推断在病肺中不成立；须先确认上皮身份[r1]。
- **`-S100A4` 作为排除门控的局限**：见上；以 `-PTPRC` 补足[r1]。
- **共定位 ≠ 共表达**：组织学相邻（如 `KRT5−/KRT17+` 紧贴高胶原灶）是**空间**关系，不足以支撑「该细胞自身表达胶原」的结论（尽管后者亦有转录证据）[r1]。

## References

- [r1] Habermann, A. C., Gutierrez, A. J., Bui, L. T., Yahn, S. L., Winters, N. I., Calvi, C. L., ... & Banovich, N. E. (2020). Single-cell RNA sequencing reveals profibrotic roles of distinct epithelial and mesenchymal lineages in pulmonary fibrosis. Science Advances, 6(28), eaba1972. 10.1126/sciadv.aba1972 | year: 2020 | if: 11.7 | weight: 8.7

## Notes

- **队列页**：[[habermann2020_pulmonary_fibrosis_scrna_peripheral_lung]]；**assay**：[[scrna_10x_3p_peripheral_lung_dissociation_habermann2020]]。
- **被本页约束的下游页面**：[[pf_epithelial_trajectory_at2_scgb3a2_to_krt17]]（`HOPX` 不作轴上的判别标记）、[[pf_fibroblast_subtype_spatial_zoning]]（`VIM`/`S100A4` 不作分区分区判据）、[[pf_matrix_epithelial_integrin_axis_itgb6]]（细胞身份校验）。
- **相关正常肺记录**：[[at2_quiescent_wif1_hhip]] 已记「人 `HOPX` 不能用于 AT1/AT2 拆分」；本页为**病肺**语境的补充，两处结论**方向一致**（非冲突）。
- 待补：以多重 IF（`AGER`+`HOPX`+`SFTPC`；`PDGFRA`+`VIM`+`PTPRC`）在病肺组织上做**定量特异性**对照。