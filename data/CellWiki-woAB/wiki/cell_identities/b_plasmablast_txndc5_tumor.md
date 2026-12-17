---
id: b_plasmablast_txndc5_tumor
type: cell_identity
granularity: cell_state
title: TXNDC5+ Plasmablast (Tumor-Enriched; Median 0.13% of TIBs — Separated from PC Subclusters)
aliases: [TXNDC5+ PB, TXNDC5 plasmablast, B_TXNDC5_PB, TXNDC5+ plasmablast]
cl_id: CL:0000980
parent: plasma_cell
confused_with: [b_plasmablast_mki67, b_plasmablast_early_mhc2_ms4a1_ltb, b_plasma_cell_cd83_irf8_ef_early_pc, plasma_cell, b_plasma_cell_tumor_neat1_slc3a2_ifi6]
core_signature:
  rna:
    pos: [TXNDC5, MZB1, XBP1]
    lo: [SDC1]
    neg: [MS4A1, CD3E]
  protein:
    pos: [CD38, CD27]
    neg: [CD20]
---

# TXNDC5+ Plasmablast (Tumor-Enriched)

> Ma 2024 泛癌 TIB 图谱中的 **plasmablast（PB）** 亚群，以 **TXNDC5**（ER 氧化折叠相关硫氧还蛋白域蛋白）为定义标志；**肿瘤富集**，**中位仅占 TIB 的 0.13%**。该态在本文被**排除在 PC01–PC10 浆细胞亚聚类之外**，即与 MZB1⁺ 浆细胞（中位 12.52% of TIBs，1.85% CHOL → 70.18% COAD）分属两套分析单元[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +TXNDC5[r1]（定义标志）; +MZB1[r1], +XBP1[r1]（分泌程序启动）; lo:SDC1[r1]; **-MS4A1**[r1], -CD3E[r1]
- **Δ abundance**: **肿瘤富集**（tumor-enriched）；中位占 TIB 的 **0.13%**[r1]
- **Analysis-unit separation**: 本文把 `MZB1⁺` 浆细胞单独做 **PC01–PC10** 亚聚类（中位 12.52% of TIBs；范围 1.85% CHOL → 70.18% COAD），**TXNDC5⁺ PB 不入该亚聚类**——即 PB 与 PC 是两个独立分析层，不可把 PB 频率与 PC 频率直接相加比较[r1]
- **ASC compartment heterogeneity** (`ROGUE`): 浆细胞/ASC 区室在 15 个 B 亚群中**基因表达异质性最高**；ASC 多样性在 tumor 中最高（Shannon P<0.01），并携带更高 clonotype 多样性与更多低克隆频率的扩增克隆[r1]
- **BCR lineage contribution** (`scBCR-seq`, 166,733 cells / 150,949 clonotypes / 61 donors / 15 cancers): 本文的 ASC 来源谱系二分（GC vs EF）在 PC01–PC10 层给出；TXNDC5⁺ PB 未被列为任一通路的主要贡献簇（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): ASC 空间定位以 `CD79a+CD27+CD138+` 计，本文未给 TXNDC5⁺ PB 专属 mIHC 门；ASC 密度在 TLS 各成熟阶段间**无差异**[r1]
- **Tissue preference**: tumor 富集；GC 主导型 vs EF 主导型癌种的分层在 PC 层定义，PB 层未单独分层[r1]

## Distinguishing

- **vs [[b_plasmablast_mki67]]**: 后者为**增殖态** PB（`+MKI67/+STMN1/+HMGB2`）；本页以 `TXNDC5` 定义、增殖模块未作门控。二者互补（一个细胞周期轴，一个 ER 折叠/分泌轴）。
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]]**: 该页三态（c18/c19/c20）为 **MHC-II 保留 + 中等 `MS4A1`** 的 early-PC；本页 **`-MS4A1`**、以 `TXNDC5` 为标志。两套门控基因集不重合。
- **vs [[b_plasma_cell_cd83_irf8_ef_early_pc]]（PC07）**: PC07 为 `CD83+ HLA-DR+ FOXP1+ IRF8+ IGHM+` 的 **EF 来源**早期 PC 簇；本页为 PB 层、未入 PC 亚聚类，且无 `CD83/HLA-DR` FOXP1 骨架[r1]。
- **vs [[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]（PC03/PC04/PC10）**: 成熟 GC 来源 PC 为高 SHM、高 Ig 输出、晚期分化；本页为 PB 层。
- **vs [[plasma_cell]] 泛类的 SDC1 门**: 本页 `lo:SDC1`（PB 未达 PC 的 `SDC1-hi` 终末态），与 `plasma_cell` 页的 `+SDC1` 终末门形成分化阶段差异。

## Annotation Pitfalls

- **PB ≠ PC 的分析层错配**：本文的中位频率（PB 0.13% vs PC 12.52%）来自两套不同聚类，**不可把 PB 频率当作 PC 频率的低估/子集**；引用频率时必须带簇定义层[r1]。
- **`TXNDC5` 非 B 特异**：`TXNDC5` 为内质网蛋白二硫键异构酶家族成员，在多种高分泌/ER 负荷细胞（浆细胞、上皮、成纤维）中表达；判定须以 B/ASC 骨架（`+CD79A/+MZB1/+XBP1`、`-CD3E`）共判，并联合 `-MS4A1` 与 `+SDC1` 相对量判断 PB→PC 分化位置。
- **Ig 高表达造成 ambient 混杂**：ASC/PB 的强 Ig 转录会造成 [[ambient_rna_contamination]]，其它簇的 Ig 计数虚高；注释时须查同簇的 Ig 比例异常[r1]。
- **低丰度统计不稳**：中位 0.13% 使 per-cancer 估计极易受抽样与门槛（如每癌种 ≥某细胞数）影响。
- **簇编号本地化**：`B_TXNDC5_PB` 属 Ma 2024 的 15-subset 编号体系，与 PC01–PC10 编号不属同一层。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[plasma_cell]]（`CL:0000786`）；CL 锚点用 plasmablast（`CL:0000980`）[r2]。
- 相关页：[[b_plasma_cell_cd83_irf8_ef_early_pc]]、[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]、[[b_plasma_cell_tumor_neat1_slc3a2_ifi6]]。
- 待补：TXNDC5⁺ PB 的 BCR 谱系归属（GC vs EF 侧）未在本文单独给出；其与 `b_plasmablast_mki67` 的细胞周期重叠需重新定量[r1]。