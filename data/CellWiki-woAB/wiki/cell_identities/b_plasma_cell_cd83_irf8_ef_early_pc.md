---
id: b_plasma_cell_cd83_irf8_ef_early_pc
type: cell_identity
granularity: cell_state
title: EF-Derived Early Plasma Cell PC07 (CD83+ HLA-DR+ FOXP1+ IRF8+ IGHM+ — Extrafollicular Pathway ASC)
aliases: [PC07, PC07_CD83, PC07 CD83 plasma cell, EF-derived early PC, CD83+ early plasma cell]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [b_plasmablast_early_mhc2_ms4a1_ltb, b_plasma_cell_gc_derived_dusp5_hspa1a_spink2, b_plasmablast_txndc5_tumor, plasma_cell, b_cell_memory_itgb1_crip2_tumor]
core_signature:
  rna:
    pos: [CD83, HLA-DRA, FOXP1, IRF8, IGHM]
    neg: [MKI67, CD3E]
  protein:
    pos: [CD83, HLA-DR, IRF8, IRF4, CD38]
    neg: [CD20]
---

# EF-Derived Early Plasma Cell PC07 (CD83+)

> Ma 2024 泛癌 TIB 图谱 PC01–PC10 浆细胞亚聚类中的 **PC07 CD83** 簇；**extrafollicular（EF）来源 ASC 的经典簇**——早期免疫应答型浆细胞表型：`CD83+ HLA-DR+ FOXP1+ IRF8-hi IGHM+`，分化时相**偏早**（CytoTRACE / scTour / Monocle3）。分布以 **LN_Mets 与外周血**为主[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +CD83[r1], +HLA-DRA[r1], +FOXP1[r1], hi:IRF8[r1], +IGHM[r1]（未转换型别骨架）; -MKI67[r1], -CD3E[r1]
- **Tissue preference**: **LN_Mets 与外周血**（与 PC01 NME2 的血/LN_Mets 偏向同侧；tumor-enriched 簇为 PC05/PC06/PC08）[r1]
- **BCR lineage assignment** (`scBCR-seq`, 166,733 cells / 61 donors / 15 cancers): PC07 归入 **EF 来源 ASC**；EF 侧 BCR 共享为 AtM 47% / ACB 29% / IFIT3⁺ 8% / HSP⁺ 6% / pre-GC 5% / MT1X⁺ 3%（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Differentiation state** (`CytoTRACE`, `scTour`, `Monocle3`): PC07 位于**早期分化**端（与 PC03/PC04/PC10 等 GC 来源成熟 PC 的晚期端对照）[r1]
- **Protein / mIHC validation** (`EF vs GC`, 组织微阵列): **IRF8⁺ ASC 13.67% vs 6.58%（P=0.0315）**；**HLA-DR⁺ 50% vs 34.09%（P=0.0066）**；**IRF4⁺ 55.09% vs 50%（P=0.0416）**；反向：**RUNX2⁺ 26.11% vs 56.89%（P<0.0001）**（EF vs GC）[r1]
- **SHM / clonality**: EF 侧整体 **SHM 更低**（IGHA 4.65% vs 6.05%，P=2.5e-12；IGHM 0% vs 4.61%，P<2.2e-16）、**寡克隆**（top-5 clonotypes 11.51% vs 3.20%）；PC07 属该组[r1]
- **Mesenchymal/metabolic context**: EF 主导型癌种（LIHC、PAAD、CESC、HNSC）的体液免疫骨架上调 EF 通路；AtM 侧上调谷氨酰胺/鞘脂代谢（`GLS`、`GLA`、`PTGES3`），EF 相关肿瘤的谷氨酰胺高于 GC 主导型（见 [[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): ASC = `CD79a+CD27+CD138+`；**ASC 密度在 TLS 各成熟阶段间无差异**（与 AtM 的 immature-TLS-center 富集不同）[r1]
- **Prognosis / immunotherapy**: EF 通路肿瘤与免疫抑制微环境及更差结局相关；Bm/GC 侧签名对应 favorable OS 与 anti-PD1 应答（见 [[atmb_regulatory_signature_anti_pd1_resistance]]）[r1]

## Distinguishing

- **vs [[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]（PC03 / PC04 / PC10）**: GC 来源成熟 PC 为**高 SHM、高亲和、CDR 正向选择（IGHA2/IGHG2）、高 Ig 输出、晚期分化**，mIHC **RUNX2⁺ 56.89% vs EF 26.11%（P<0.0001）**；本页 PC07 为早期分化、`HLA-DR+/IRF8-hi/RUNX2-lo`[r1]。
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]]（Yang 2024 c18/c19/c20）**: 该页 early-PC 为 `XBP1/PRDM1/MZB1 + MHC-II` 保留、并保留中等 `MS4A1`（c19/c20）；本页 PC07 属 Ma 2024 编号体系、`CD83+/FOXP1+/IRF8-hi/IGHM+`。**两套 early-PC 门控不重合**（`CD83/FOXP1/IRF8` vs `LTB/RGS13`），不得互标。
- **vs [[b_plasmablast_txndc5_tumor]]**: TXNDC5⁺ PB 为 plasmablast 层、未入 PC01–PC10 亚聚类、`-MS4A1`、无 `CD83/HLA-DR` 骨架；本页为 PC 层成员[r1]。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: Bm 为 GC 侧记忆 B（`CRIP2+ ITGB1+ CD27-hi CD38-hi SDC1-hi`），不属 ASC 分泌层；Bm 提供 GC 来源 ASC 谱系的 66%，与 PC07 的 EF 归属相反[r1]。
- **vs [[plasma_cell]] 终末门**: 泛浆细胞为 `+SDC1/+MZB1/+JCHAIN/+PRDM1`、`-MS4A1/-PAX5`；PC07 保留 `HLA-DR/IGHM` 与 **`IRF8-hi`**（终末 PC 为 `IRF8-lo`）[r1]。

## Annotation Pitfalls

- **`IRF8` 与 `IRF4` 的相反极性是 EF/GC 分层的核心**：EF 侧 `IRF8-hi`（mIHC 13.67% vs 6.58%），GC 侧 `RUNX2-hi`；不可把 `IRF4+` 当作通路归属判据（两侧 IRF4 均高，55.09% vs 50%，差异虽显著但效应量小）[r1]。
- **mIHC 的百分比是区域比例，不是细胞频率**：13.67%/50%/55.09%/26.11% 等为 EF 与 GC 复合群内的阳性细胞百分比（组织微阵列），不能与 scRNA 的簇频率直接互换。
- **EF 归属来自 BCR 共享而非谱系追踪**：EF/GC 通路二分基于 scBCR-seq 克隆共享（166,733 cells）与 IGHV/SHM 特征，**非**谱系条形码；PC07 的 EF 归属是统计推断。
- **`IGHM+` 不等于「未转换」的绝对证据**：IGHM 在 EF 侧 SHM 为 0%（vs GC 4.61%）是该组的群体读数；单个 PC07 细胞的 isotype/CSR 状态须以 BCR 数据判定。
- **PC 编号本地化**：`PC07` 属 Ma 2024 的 PC01–PC10 编号体系，不与 Yang 2024 的 `c16/c17` 浆细胞、或其它文献的 PC01–PC10 互换。
- **ASC 区室异质性最高**：ASC 的 `ROGUE` 异质性在 15 个 B 亚群中最高，tumor 内 ASC 多样性最高（Shannon P<0.01）；单一 PC 簇的 marker 不宜外推为全 ASC 区室。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[plasma_cell]]（`CL:0000786`）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（EF vs GC 二分：SHM/克隆性/IGHV/isotype/癌种分层）、[[atmb_regulatory_signature_anti_pd1_resistance]]。
- 相关页：[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]、[[b_plasma_cell_tumor_neat1_slc3a2_ifi6]]。
- 体外证据：LIHC 分选 naive/Bm/AtM 经 R848 + IL-2 + IL-10 + IL-21 分化 11 天，效率 **Bm > AtM > naive**（AtM vs naive P=0.035；AtM vs Bm P=0.0027），与 EF 侧 eff. 较低一致[r1]。
- 待补：PC07 的 TCR-independent 空间定位（是否位于 TLS 外围 vs 滤泡内）；蛋白层 CD83/HLA-DR/IRF8 在同一队列的共染定量[r1]。