---
id: hepatocyte_central_venous_zone3_bche_aldh6a1
type: cell_identity
granularity: cell_state
title: Central-Venous (Zone 3) Hepatocyte — BCHE-high G6PC+ GHR+ ALDH6A1+ AR+ LINC00261+; P450 / Drug Metabolism / Wnt / Hypoxia Program (MacParland cluster 3)
aliases: [MacParland cluster 3, cluster 3 hepatocyte, central-venous hepatocyte, pericentral hepatocyte, Zone 3 hepatocyte, BCHE-high hepatocyte]
cl_id: CL:0000182
parent: hepatocyte
confused_with: [hepatocyte_midzonal_hamp_hsd11b1_apom, hepatocyte_periportal_zone1_scd_hmgcs1_cp, hepatocyte_interzonal_cyp3a4_adirf_hpr]
core_signature:
  rna:
    pos: [BCHE, G6PC, GHR, ALDH6A1, AR, LINC00261]
    neg: [HAMP]
---

# Central-Venous (Zone 3) Hepatocyte

> 人类肝细胞中**最 central-venous** 的转录簇（MacParland cluster 3）：`BCHE-high G6PC+ GHR+ ALDH6A1+ AR+ LINC00261+`，富集 **P450 / 药物代谢、Wnt 激活、缺氧、氨基酸生物合成、糖酵解**；分区归属由与**小鼠最 central-venous sinusoid 层的相关性**得出，本文**无 smFISH/IHC 确认**[r1]。

## Contexts

### Homo sapiens · Liver (normal / NDD total liver homogenate)
- **RNA** (`10x 3′ v2`, unsorted TLH, 5 NDD donors): **hi:BCHE**[r1], +G6PC[r1], +GHR[r1], +ALDH6A1[r1], +AR[r1], +LINC00261[r1]; 附加 +PLIN1[r1], +RP4-710M16.2[r1], +RP11-390F4.3[r1], +ALB[r1]
- **Program enrichment**: **P450 / 药物代谢**（本簇最强的 program 层信号）、**Wnt 激活**、**缺氧**、氨基酸生物合成、糖酵解 —— 与小鼠 pericentral 极（外源物代谢、谷胱甘肽代谢）方向一致（见 [[liver_pathway_level_zonation_kegg]]）[r1]
- **Zonal assignment**: rank correlation 指向**小鼠 central-venous sinusoid 层**（最强相关），即 zone 3 / pericentral；本簇是本文六个肝细胞簇中**最 central** 者 [r1]
- **mRNA 层「缺氧 + Wnt」两读法**: 二者在本图谱中均为**通路富集**（非上游信号实测），与小鼠侧「pericentral Wnt 由中央静脉内皮供体」的机制推论相符但**不是同一样本内的证据** [r1]
- **Pan-hepatocyte background**: +ALB[r1], +BCHE[r1]（BCHE 为泛肝细胞，但本簇为 **BCHE-highest**）；`AFP` 亦表达 [r1]

## Distinguishing

- **vs [[hepatocyte_periportal_zone1_scd_hmgcs1_cp]]**: periportal (c5) 富集固醇生物合成 + 尿素循环 `hi:PCK1/hi:CPS1/hi:ARG1` + zone-1 signature `A2M/CHI3L1/HAL`；本簇反向富集 P450/药物代谢与糖酵解。用 `+ALDH6A1/+AR/+LINC00261` ↔ `+A2M/+CHI3L1/+HAL/+SCD` 的反向组合判定，不可单基因 [r1]
- **vs [[hepatocyte_midzonal_hamp_hsd11b1_apom]]**: midzonal (c1) 与本簇**共享 `G6PC`/`GHR`**（两簇都带），判别靠 **`HAMP`/`HSD11B1`/`APOM`** 的有无与 `ALDH6A1`/`AR`/`LINC00261` 的落差 —— 即 `G6PC`/`GHR` **不是**这两簇的分界基因 [r1]
- **vs [[hepatocyte_interzonal_cyp3a4_adirf_hpr]]**: c15（putative interzonal，小鼠 layer 4）带 **`CYP3A4`/`ADIRF`（小鼠 zone-3 LCM 基因）**，库容最小（2,707 UMI/cell）—— 即 zone-3 型基因并不专属于本簇，两簇在 P450 轴上部分重叠 [r1]
- **vs [[hepatocyte]]（泛）**: 本页是 `cell_state`；zonation 是**连续轴**而非离散亚型 [r1]
- **跨图谱极性冲突提示**: 在 [[aizarani2019_human_liver_atlas]] 的 mCEL-Seq2 图谱中，midzonal/central 极记作 `CYP1A2`/`CYP2E1`（中央限定 `GLUL`）；本文未把 `GLUL` 作为 c3 的判别特征 —— 两图谱的 zonal 面板**不重合**，不可互替 [r1]

## Annotation Pitfalls

- **zonation 为推断**：无 smFISH、无肝细胞 zonal marker 的 IHC；「central-venous」是**相关性标签** [r1]
- **缺氧/Wnt 为通路富集，不是上游信号实测**：本文无 Wnt 配体或 HIF 活性读数 [r1]
- **`BCHE-high` 非分簇门控**：`BCHE` 是**泛肝细胞**标记，故不能靠 `BCHE` 判 zone 3（需 `ALDH6A1`/`AR`/`LINC00261`）[r1]
- **肝细胞被系统性低估**：解离敏感 → 簇大小 ≠ 原位频率 [r1]
- **线粒体 ≤50% 阈值 + 无 doublet 过滤**：跨数据集套用严格 QC 会删掉肝细胞主体；见 [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]] [r1]
- **NDD 供体轻度炎症** [r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9(1), 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Assay**: 10x Genomics 3′ v2，总肝匀浆不排序，5 NDD 供体（尾状叶，in-situ HTK 灌洗），8,444 cells / 20 clusters；QC ≥1,500 UMI、线粒体 ≤50%、不做 doublet 过滤 [r1]
- **Cluster 归属**：MacParland cluster 3（原始簇标签保留在 aliases）[r1]
- **identity 粒度**：`cell_state` —— [[hepatocyte]] 沿 porto-central 轴的**中央极位置态**，不是独立细胞类型 [r1]
- **相关 context**：[[macparland2018_human_liver_scrna_atlas]]；对比 [[aizarani2019_human_liver_atlas]] 与 [[halpern2017_mouse_liver_zonation_spatial_reconstruction]] [r1]
- **相关特征页**：[[hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation]]（**cluster 6/14 呈 periportal 通路签名却无显著层相关**，证明通路层与相关层判定可互相矛盾）、[[hepatocyte_lsec_cozonation_scavenger_module]]、[[liver_zonation_regulatory_axes_wnt_hypoxia_ras_pituitary]]
- **上游 Wnt 场的细胞来源**（小鼠侧推论）：pericentral/central-vein EC → [[liver_pericentral_wnt_morphogen_field_ec_source]]；本文的人肝对应内皮态为 [[lsec_central_venous_cd32b_fcgr2b_stab2_clec4g_tolerogenic]]（**CD32B IHC 证实中央静脉富集**），是本文少数获原位验证的 zonated 状态 [r1]
- **Conflict status**：单篇本文入库，无既有 `[r1]..[rK]` 冲突，未登记 `contradictions.md` [r1]