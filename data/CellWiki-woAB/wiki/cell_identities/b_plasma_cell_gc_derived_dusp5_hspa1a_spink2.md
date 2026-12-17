---
id: b_plasma_cell_gc_derived_dusp5_hspa1a_spink2
type: cell_identity
granularity: cell_state
title: GC-Derived Mature Plasma Cell Clusters (PC03 DUSP5 / PC04 HSPA1A / PC10 SPINK2 — High-SHM, High-Affinity)
aliases: [PC03, PC04, PC10, PC03_DUSP5, PC04_HSPA1A, PC10_SPINK2, GC-derived mature PC]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [b_plasma_cell_cd83_irf8_ef_early_pc, b_plasma_cell_tumor_neat1_slc3a2_ifi6, b_plasmablast_early_mhc2_ms4a1_ltb, plasma_cell, b_cell_memory_itgb1_crip2_tumor]
core_signature:
  rna:
    pos: [DUSP5, HSPA1A, SPINK2, MZB1, XBP1]
    lo: [HLA-DRA, IRF8]
    neg: [MS4A1, CD3E]
  protein:
    pos: [CD38, CD138, RUNX2]
    neg: [CD20]
---

# GC-Derived Mature Plasma Cell Clusters (PC03 DUSP5 / PC04 HSPA1A / PC10 SPINK2)

> Ma 2024 泛癌 TIB 图谱 PC01–PC10 浆细胞亚聚类中**富集 GC 来源 ASC** 的三个成熟簇：**PC03 DUSP5**（LN_Mets 与 tumor）、**PC04 HSPA1A/HSPA1B**（tumor）、**PC10 SPINK2**（adjacent normal）。共同特征：**更高 SHM、CDR 正向选择（IGHA2/IGHG2）、高 Ig 基因表达、糖酵解/OXPHOS/脂肪酸代谢、晚期分化**；蛋白层 **RUNX2⁺ 56.89% vs EF 26.11%（P<0.0001）**[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): 三簇 +MZB1[r1], +XBP1[r1]（分泌程序饱和）; lo:HLA-DRA[r1], lo:IRF8[r1]（终末 PC 表型，与 EF 侧 PC07 相反）; -MS4A1[r1], -CD3E[r1]
- **Cluster-specific**: `PC03` **DUSP5**（LN_Mets 与 tumor）[r1]；`PC04` **HSPA1A/HSPA1B**（tumor）[r1]；`PC10` **SPINK2**（adjacent normal）[r1]
- **BCR lineage assignment** (`scBCR-seq`, 166,733 cells / 150,949 clonotypes / 61 donors / 15 cancers): 归入 **GC 来源 ASC**；GC 侧共享为 Bm 66% / cycling GC 13% / GC LZ 12% / GC DZ 7%（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **SHM / affinity**: GC 侧 **SHM 更高**（IGHA 6.05% vs EF 4.65%，P=2.5e-12；IGHM 4.61% vs 0%，P<2.2e-16），并在 `IGHA2` / `IGHG2` 的 **CDR 显示正向选择**；**多克隆**（top-5 clonotypes 3.20% vs EF 11.51%）[r1]
- **Isotype / Ig output**: **IGHA1/IGHA2 扩张 + CSR**；高 Ig 基因表达；IGHV 使用偏 **IGHV1-8、IGHV1-24**（EF 侧偏 IGHV3-15/3-23/3-33/3-49/4-34/4-59）[r1]
- **Metabolism**: 糖酵解 / OXPHOS / 脂肪酸代谢程序富集（与 EF 侧的谷氨酰胺-αKG 轴相对照）[r1]
- **Differentiation state** (`CytoTRACE`, `scTour`, `Monocle3`): **晚期分化**端（与 PC07 的早期端相对）[r1]
- **Protein / mIHC validation**: **RUNX2⁺ ASC 56.89%（GC）vs 26.11%（EF），P<0.0001**；反向 EF 侧偏高：`IRF8⁺` 13.67% vs 6.58%（P=0.0315）、`HLA-DR⁺` 50% vs 34.09%（P=0.0066）、`IRF4⁺` 55.09% vs 50%（P=0.0416）[r1]
- **Tumor-type enrichment**: GC 主导型癌种（COAD、THCA、GBC、STAD、LC、THYM）体液免疫骨架；肿瘤内 GC-derived ASC 中位频率 **0.45%**（IQR 0.13–2.29%）vs EF-derived **1.52%**（0.35–4.37%）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): ASC = `CD79a+CD27+CD138+`；**ASC 密度在 TLS 各成熟阶段间无差异**[r1]
- **Prognosis / immunotherapy**: GC 侧（Bm）签名对应 favorable OS 与 anti-PD1 应答（SKCM n=26；LC n=21 PFS）（见 [[atmb_regulatory_signature_anti_pd1_resistance]]）[r1]

## Distinguishing

- **vs [[b_plasma_cell_cd83_irf8_ef_early_pc]]（PC07）**: EF 侧早期 PC 为 `CD83+ HLA-DR+ FOXP1+ IRF8-hi IGHM+`、`RUNX2-lo`、低 SHM、寡克隆；本页为 `HLA-DR-lo / IRF8-lo / RUNX2-hi`、高 SHM、多克隆[r1]。
- **vs [[b_plasma_cell_tumor_neat1_slc3a2_ifi6]]（PC05/PC06/PC08）**: 该页为 tumor-enriched 簇（含 IFN-inducible PC08 IFI6）；本页三簇以 **GC 来源归属**为分层轴（PC03 LN_Mets+tumor、PC04 tumor、PC10 adjacent normal）。
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]]（Yang 2024 early-PC c18/c19/c20）**: 该页为 MHC-II 保留早期 PC、部分保留 `MS4A1`、并 c20 与 Bgc 共享克隆（支持 GC 起源）；本页为**MHC-II-low 终末 PC**、`-MS4A1`。
- **vs [[plasma_cell]] 泛类**: 继承泛浆细胞骨架（`+MZB1/+SDC1/+XBP1/+PRDM1`、`-MS4A1/-PAX5`）；本页为在泛 PC 之上的通路归属层拆分。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: Bm 非分泌层，但提供 GC 来源 ASC 谱系共享的 66%；本页是其在 ASC 层的下游簇[r1]。

## Annotation Pitfalls

- **三簇打包**：本页合并 PC03/PC04/PC10 三个簇（`granularity: cell_state`）；三者的组织分布不同（LN_Mets+tumor / tumor / adjacent normal），若需单簇引用须分别注明。
- **`HSPA1A/HSPA1B`（PC04 定义基因）可受解离诱导**：本文已验证 "stressed B cell" 簇部分由 37 °C collagenase 消化诱导；PC04 的 HSP 高表达是否含解离应激成分**未被单独验证**，跨数据集比较须同批内对照[r1]。
- **`SPINK2` 的 adjacent-normal 偏向需要谨慎**：PC10 主要来自 adjacent normal，若队列以 tumor-only 采样将系统性低估。
- **`IGHA2/IGHG2` CDR 正向选择是群体层结论**：单克隆层的亲和力判断须有 BCR-seq（本文 166,733 cells 配对 scBCR-seq）。
- **EF/GC 归属为 BCR 共享推断**，非谱系示踪；SHM 档位仅在特定测序化学下可比。
- **PC 编号本地化**：`PC03/PC04/PC10` 属 Ma 2024 的 PC01–PC10 编号体系，不与其它文献的 PC 编号互换。
- **mIHC 百分比为区域比例**：56.89%/26.11% 等为复合群内阳性细胞百分比，不可与 scRNA 簇频率互换。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[plasma_cell]]（`CL:0000786`）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]、[[atmb_regulatory_signature_anti_pd1_resistance]]。
- 相关页：[[b_plasma_cell_cd83_irf8_ef_early_pc]]、[[b_plasma_cell_tumor_neat1_slc3a2_ifi6]]、[[b_cell_gc_lz_lmo2_pou2f1_mef2b]]、[[b_cell_gc_dz_cxcr4_cycling_tib]]。
- ASC 区室在 15 个 B 亚群中异质性最高（ROGUE）；tumor 内 ASC 多样性最高（Shannon P<0.01），携带更高 clonotype 多样性与更多低克隆频率扩增克隆[r1]。
- 待补：PC03/PC04/PC10 的逐簇 mIHC（RUNX2 + CD138 + Ig 亚型）；HSP 高表达的解离应激成分定量[r1]。