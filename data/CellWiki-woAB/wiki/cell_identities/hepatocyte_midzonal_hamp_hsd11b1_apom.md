---
id: hepatocyte_midzonal_hamp_hsd11b1_apom
type: cell_identity
granularity: cell_state
title: Midzonal / Interzonal Hepatocyte — HAMP-high HSD11B1+ GHR+ APOM+ APOC4-APOC2+ G6PC+ AQP9+ (MacParland cluster 1)
aliases: [MacParland cluster 1, cluster 1 hepatocyte, HAMP-high hepatocyte, midzonal hepatocyte, hepcidin-high hepatocyte]
cl_id: CL:0000182
parent: hepatocyte
confused_with: [hepatocyte_periportal_zone1_scd_hmgcs1_cp, hepatocyte_central_venous_zone3_bche_aldh6a1, hepatocyte_interzonal_cyp3a4_adirf_hpr]
core_signature:
  rna:
    pos: [HAMP, HSD11B1, GHR, APOM, G6PC, AQP9]
    neg: [AFP]
---

# Midzonal / Interzonal Hepatocyte

> 人类肝细胞的**中带/中间带**态（MacParland cluster 1）：hallmark 为 **`HAMP`（hepcidin）**，配 `HSD11B1+ GHR+ APOM+ APOC4-APOC2+ G6PC+ AQP9+`；与小鼠 sinusoid 层 **2–3** 相关，因此在 porto-central 轴上**比 cluster 3 更靠门管侧**[r1]。分区归属**仅由跨物种相关性推断**，本文无原位验证 [r1]。

## Contexts

### Homo sapiens · Liver (normal / NDD total liver homogenate)
- **RNA** (`10x 3′ v2`, unsorted TLH, 5 NDD donors): **hi:HAMP**[r1], +HSD11B1[r1], +GHR[r1], +APOM[r1], +APOC4-APOC2[r1], +G6PC[r1], +AQP9[r1]; 附加 +TKFC[r1], +G0S2[r1], +PON3[r1], +C1orf53[r1], +TTC36[r1], +GOLT1A[r1], +RCAN1[r1], +FST[r1], +MCC[r1], +PLIN1[r1], +BCHE[r1]
- **Zonal assignment**: rank correlation 指向**小鼠 sinusoid layer 2–3**，即**比 cluster 3（最 central-venous）更 periportal**，但**比 cluster 5（最 periportal）更靠中央** [r1]
- **HAMP 的跨物种锚点**: `Hamp` 是小鼠**非单调中带（mid-lobule）类**的经典基因，峰值在**中间层**而非两端 —— 本簇的 `HAMP-high` 因此是跨物种一致的 midzonal 判据（本文仅以相关性支撑，小鼠侧见 [[liver_nonmonotonic_midlobule_zonation_program]]）[r1]
- **Cell-cycle read-out**: 按本文的 cell-cycle prediction，本簇的**增殖性低于免疫细胞簇**（肝细胞的共同特征）[r1]
- **Pan-hepatocyte background**: +ALB[r1], +BCHE[r1]；`AFP` 亦表达（除 cluster 14 外所有肝细胞簇均 AFP+）[r1]

## Distinguishing

- **vs [[hepatocyte_periportal_zone1_scd_hmgcs1_cp]]**: periportal (c5) 由 `SCD/HMGCS1/MSMO1/ACAT2` + zone-1 signature `A2M/CHI3L1/HAL` 定义并 `hi:PCK1/hi:CPS1`；本簇以 **`HAMP`** 与之分开（c5 不带 HAMP-high）[r1]
- **vs [[hepatocyte_central_venous_zone3_bche_aldh6a1]]**: central-venous (c3) 为 `BCHE-high G6PC+ GHR+ ALDH6A1+ AR+ LINC00261+` 且富集 P450/药物代谢、Wnt、缺氧；本簇**共表达 G6PC/GHR** 但**缺 `ALDH6A1`/`AR`/`LINC00261`**，并带 `HAMP`+`HSD11B1`+`APOM` —— 即两簇**共享代谢基因，判别靠 zonal 极性与 HAMP**，不能靠 G6PC/GHR 单基因 [r1]
- **vs [[hepatocyte_interzonal_cyp3a4_adirf_hpr]]**: c15（putative interzonal，小鼠 layer 4）带 **`CYP3A4`/`ADIRF`（小鼠 zone-3 LCM 基因）** 且库容最小（2,707 UMI/cell）；本簇不带 CYP3A4/ADIRF，且 `HAMP` 是其独立锚点 [r1]
- **vs [[hepatocyte]]（泛）**: 本页是 `cell_state`；zonation 是**连续轴**，把本簇硬切成独立细胞类型会损失轴向信息 [r1]
- **关于「midzonal」命名**: 本文的层归属由跨物种相关性给（layer 2–3），**不是**人肝原位层测量；同数据集中 **cluster 6/14 呈 periportal 通路签名却无显著层相关**，说明通路层与相关层判定可互相矛盾 [r1] → [[hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation]]

## Annotation Pitfalls

- **`HAMP` 的 reads 天花板**: hepcidin 是短肽前体基因、表达量本身低，在 10x 3′ droplet 数据中易 dropout；不宜用 `HAMP` 单基因做逐细胞门控，须与 `HSD11B1`/`APOM`/`AQP9` 联合 [r1]
- **本批 HAMP 为 midzonal 锚点，非炎症读出的铁代谢结论**：本文**未**做 IL-6/铁负荷扰动，故 `HAMP-high` 不可读作急性期或铁过载状态 [r1]
- **肝细胞解离偏置**：肝细胞被系统性低估，簇大小 ≠ 原位频率 [r1]
- **线粒体阈值 ≤50%、不做 doublet 过滤**：跨数据集套用严格阈值会删掉本簇主体；见 [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]] [r1]
- **NDD 轻度炎症**：脑死亡供体可抬升炎症相关读数 [r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9(1), 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Assay**: 10x Genomics 3′ v2，总肝匀浆不排序，5 NDD 供体（尾状叶，in-situ HTK 灌洗），8,444 cells / 20 clusters；QC ≥1,500 UMI、线粒体 ≤50%、不做 doublet 过滤 [r1]
- **Cluster 归属**：MacParland cluster 1（原始簇标签保留在 aliases）；本簇与 cluster 3 的差别在本文中被明确写作「**trending periportal relative to cluster 3**」[r1]
- **identity 粒度**：`cell_state` —— [[hepatocyte]] 沿 porto-central 轴的位置态 [r1]
- **相关 context**：[[macparland2018_human_liver_scrna_atlas]]；对比 [[aizarani2019_human_liver_atlas]]（midzonal 极记 `CYP1A2`/`CYP2E1`，与本文以 `HAMP` 标中带的**面板不重合**）与 [[halpern2017_mouse_liver_zonation_spatial_reconstruction]] [r1]
- **相关特征页**：[[hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation]]、[[hepatocyte_lsec_cozonation_scavenger_module]]、[[liver_nonmonotonic_midlobule_zonation_program]]
- **Conflict status**：单篇本文入库，无既有 `[r1]..[rK]` 冲突，未登记 `contradictions.md` [r1]