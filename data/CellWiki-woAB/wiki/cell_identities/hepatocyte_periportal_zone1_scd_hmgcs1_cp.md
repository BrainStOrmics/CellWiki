---
id: hepatocyte_periportal_zone1_scd_hmgcs1_cp
type: cell_identity
granularity: cell_state
title: Periportal (Zone 1) Hepatocyte — SCD+ HMGCS1+ CP+ CRP+ A2M+ CHI3L1+ HAL+; PCK1/CPS1/ARG1 Urea-Cycle High (MacParland cluster 5)
aliases: [MacParland cluster 5, cluster 5 hepatocyte, periportal hepatocyte, Zone 1 hepatocyte, SCD+ hepatocyte, HMGCS1+ hepatocyte]
cl_id: CL:0000182
parent: hepatocyte
confused_with: [hepatocyte_midzonal_hamp_hsd11b1_apom, hepatocyte_central_venous_zone3_bche_aldh6a1, hepatocyte_interzonal_cyp3a4_adirf_hpr]
core_signature:
  rna:
    pos: [SCD, HMGCS1, CP, CRP, A2M, CHI3L1, HAL]
    lo: [CYP3A4]
    neg: [AFP]
---

# Periportal (Zone 1) Hepatocyte

> 人类肝细胞中**最 periportal** 的转录簇（MacParland cluster 5）：`SCD+ HMGCS1+ CP+ CRP+ A2M+ CHI3L1+ HAL+`，尿素循环 `PCK1/CPS1/ARG1` 高；**分区归属仅由与小鼠最 periportal sinusoid 层的 rank correlation 得出，本文无 smFISH/IHC 确认**[r1]。

## Contexts

### Homo sapiens · Liver (normal / NDD total liver homogenate)
- **RNA** (`10x 3′ v2`, unsorted TLH, 5 NDD donors): +SCD[r1], +HMGCS1[r1], +CP[r1], +CRP[r1], +SLPI[r1], +ACAT2[r1], +MSMO1[r1], +LEPR[r1]; **zone-1 signature** +A2M[r1], +CHI3L1[r1], +HAL[r1]; urea-cycle high `hi:PCK1`, `hi:CPS1`, `hi:ARG1`[r1]; pan-hepatocyte +ALB[r1], +BCHE[r1]; +ACSS2[r1], +TM7SF2[r1], +TMEM97[r1]
- **Program enrichment**: 胆固醇/固醇生物合成（`SCD`, `HMGCS1`, `MSMO1`, `ACAT2`, `TM7SF2`, `TMEM97`）、β-氧化、糖异生；**免疫通路活跃**（本文对该簇报告的 pathway enrichment）[r1]
- **Zonal assignment**: 与 **Halpern 2017 小鼠 lobule sinusoid 层**（nine layers）的**最强相关性指向最 periportal 层**；这是本簇归属 zone 1 的**唯一证据** [r1]
- **Shared identity with the other hepatocyte clusters**: `ALB`/`BCHE` 为**泛肝细胞**门控，故本簇不能靠 `ALB` 与兄弟簇区分 [r1]
- **Not AFP-negative**: `AFP` 在**除 cluster 14 外的每一个肝细胞簇**都表达，故 cluster 5 亦带 AFP（见 [[hepatocyte_afp_pos_progenitor_il6_il7_signaling]]）[r1]

## Distinguishing

- **vs [[hepatocyte_central_venous_zone3_bche_aldh6a1]]**: central-venous (c3) 是 `BCHE-high G6PC+ GHR+ ALDH6A1+ AR+ LINC00261+` 且富集 P450/药物代谢、Wnt、缺氧；periportal (c5) 反之富集**固醇生物合成 + 尿素循环 + zone-1 分泌基因（A2M/CHI3L1/HAL）**。用 `+A2M/+CHI3L1/+HAL/+SCD` ↔ `+ALDH6A1/+AR/+LINC00261` 的**反向组合**判定两端，不可单基因 [r1]
- **vs [[hepatocyte_midzonal_hamp_hsd11b1_apom]]**: midzonal (c1) 的 hallmark 是 **`HAMP`（hepcidin，小鼠中带经典基因）** 与 `HSD11B1`/`APOM`/`APOC4-APOC2`；c1 与 c5 相比**更靠中央**，两者的分界是 `HAMP` 的有无，不是 `ALB` 水平 [r1]
- **vs [[hepatocyte_interzonal_cyp3a4_adirf_hpr]]**: c15 是 putative interzonal（小鼠 layer 4），库容最小（2,707 UMI/cell）且带 **zone-3 LCM 基因 CYP3A4/ADIRF** —— 与本簇的 `hi:PCK1/hi:CPS1` 极性相反 [r1]
- **vs [[hepatocyte]]（泛）**: 本页是 `cell_state`，**不是独立 cell_type**；porto-central 梯度是**连续轴**而非离散亚型，任何把本簇硬切成「periportal 细胞类型」的注释都会损失 zonation 信息 [r1]
- **矛盾的方法学提示**: 本数据集中 **cluster 6 也呈 periportal 型通路签名却无显著小鼠层相关**，cluster 14 亦然 —— 即「通路层判定」与「跨物种相关层判定」可互相矛盾，故 c5 的 zone-1 归属**强度有限** [r1]
  - 详见 [[hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation]]

## Annotation Pitfalls

- **zonation 为推断**：本文**无 smFISH、无 zone-1 marker 的 IHC**；`A2M`/`CHI3L1`/`HAL` 的 zone-1 属性来自小鼠层相关性，不是人类原位测量 [r1]
- **肝脏解离偏置**：肝细胞大而脆弱、**被系统性低估**，故 cluster 5 的细胞数**不是原位频率** [r1]
- **线粒体阈值 ≤50%**：本文为容纳肝细胞而放宽 mito cut-off，故本簇的「高线粒体」细胞未必是濒死细胞；跨数据集套用 10% 阈值会删掉本簇主体 [r1]
- **NDD 供体轻度炎症**：脑死亡供体的 baseline 炎症张力可抬升本簇报告的「免疫通路活跃」读数 [r1]
- **不做 doublet 过滤**：双核肝细胞（**cluster 14，AFP 阴性**）会被 99.9%-UMI 代理过滤 preferential 删除 —— 见 [[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]] [r1]
- **`LEPR` 不是门控**：本簇 `+LEPR`，但小鼠 zonation 亦以 `Lepr` 标 periportal 侧的 MSC/CAR 群，跨物种同名列**不可混用**（不同细胞类型）[r1]

## References

- [r1] MacParland, S. A., Liu, J. C., Ma, X.-Z., Innes, B. T., Bartczak, A. M., Gage, B. K., ... & McGilvray, I. D. (2018). Single cell RNA sequencing of human liver reveals distinct intrahepatic macrophage populations. Nature Communications, 9(1), 4383. 10.1038/s41467-018-06318-7 | year: 2018 | if: 14.7 | weight: 10.7

## Notes

- **Assay**: 10x Genomics 3′ v2，总肝匀浆不排序，5 NDD 供体（尾状叶，in-situ HTK 灌洗），8,444 cells / 20 clusters；平均 5,227 UMI、1,313 基因/细胞；QC ≥1,500 UMI、线粒体 ≤50%、**不做 doublet 过滤** [r1]
- **Cluster 归属**：MacParland cluster 5（原始簇标签保留在 aliases）[r1]
- **identity 粒度**：`cell_state` —— 本簇是 [[hepatocyte]] 沿 porto-central 轴的**一个位置态**，不是独立细胞类型 [r1]
- **相关 context**：[[macparland2018_human_liver_scrna_atlas]]；对比图谱 [[aizarani2019_human_liver_atlas]]（mCEL-Seq2、periportal 极 `ALB/PCK1/CPS1`）与 [[halpern2017_mouse_liver_zonation_spatial_reconstruction]]（9 层小鼠坐标）——**三者口径不同，不可合并计数** [r1]
- **相关特征页**：[[hepatocyte_zonation_cross_species_correlation_only_no_insitu_validation]]、[[scrnaseq_doublet_filter_as_cellbiology_filter_binucleate_plasmablast]]、[[hepatocyte_lsec_cozonation_scavenger_module]]
- **Conflict status**：单篇本文入库；本文的 periportal 极 marker（`SCD/HMGCS1/A2M/CHI3L1/HAL`）与 Aizarani 图谱的 periportal 极 marker（`ALB/PCK1/CPS1`）**部分不重合**，但属**不同平台/不同统计口径**（10x 3′ + 小鼠相关性 vs mCEL-Seq2 + BH-ANOVA zonation），非直接矛盾，未在 `contradictions.md` 登记 [r1]