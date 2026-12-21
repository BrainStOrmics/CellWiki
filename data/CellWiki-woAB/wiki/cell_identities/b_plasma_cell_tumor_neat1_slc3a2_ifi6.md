---
id: b_plasma_cell_tumor_neat1_slc3a2_ifi6
type: cell_identity
granularity: cell_state
title: Tumor-Associated Plasma Cell Clusters PC05 NEAT1 / PC06 SLC3A2 / PC08 IFI6
aliases: [PC05, PC06, PC08, PC05_NEAT1, PC06_SLC3A2, PC08_IFI6, tumor-associated PC clusters]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [b_plasma_cell_gc_derived_dusp5_hspa1a_spink2, b_plasma_cell_cd83_irf8_ef_early_pc, b_plasmablast_txndc5_tumor, plasma_cell, b_plasmablast_early_mhc2_ms4a1_ltb]
core_signature:
  rna:
    pos: [NEAT1, SLC3A2, IFI6, MZB1, XBP1]
    neg: [MS4A1, CD3E]
  protein:
    pos: [CD38, CD138]
    neg: [CD20]
---

# Tumor-Associated Plasma Cell Clusters PC05 NEAT1 / PC06 SLC3A2 / PC08 IFI6

> Ma 2024 泛癌 TIB 图谱 PC01–PC10 浆细胞亚聚类中的 **肿瘤富集簇**：**PC05 NEAT1**（tumor）、**PC06 SLC3A2**（tumor 与 adjacent normal）、**PC08 IFI6**（tumor，**IFN 诱导型**）。同批的其它簇为 PC01 NME2（LN_Mets 与 blood，带 pre-GC 签名 PSME2/ENO1）、PC02/PC09 RGS13（LN_Mets / adjacent normal）。**ASC 区室的表达异质性（ROGUE）在 15 个 B 亚群中最高**[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): 三簇 +MZB1[r1], +XBP1[r1]（分泌程序）; -MS4A1[r1], -CD3E[r1]
- **Cluster-specific**:
  - `PC05` **NEAT1** — **tumor-enriched**；`NEAT1` 为核内长非编码 RNA，属核内应激/旁斑（paraspeckle）相关转录本[r1]
  - `PC06` **SLC3A2** — **tumor 与 adjacent normal**；`SLC3A2`（CD98hc）为氨基酸转运重链，提示营养摄取程序[r1]
  - `PC08` **IFI6** — **tumor-enriched**，**IFN 诱导型**（interferon-inducible）[r1]
- **其他同批簇（对照）**: `PC01` **NME2**（LN_Mets 与 blood，携带 pre-GC 签名 `PSME2`/`ENO1`）[r1]；`PC02`/`PC09` **RGS13**（分别 LN_Mets / adjacent normal）[r1]
- **Heterogeneity & diversity** (`ROGUE`; Shannon): **ASC 区室在 15 个 B 亚群中基因表达异质性最高**；**ASC 多样性在 tumor 中最高（Shannon P<0.01）**；tumor ASC 携带**更高 clonotype 多样性**与**更多低克隆频率的扩增克隆**[r1]
- **Abundance**: `MZB1⁺` PC 中位占 TIB 的 **12.52%**（范围 1.85% CHOL → 70.18% COAD）；PC 亚簇在此总量之内分层[r1]
- **BCR lineage assignment** (`scBCR-seq`, 166,733 cells / 61 donors / 15 cancers): 本文的 EF vs GC 通路分层主要在 PC 簇间的 SHM/克隆性/isotype 轴上给出（EF 侧到 PC07，GC 侧到 PC03/PC04/PC10）；**PC05/PC06/PC08 未被列为任一侧的主要归属簇**（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Tissue preference**: tumor（PC05、PC08）与 tumor+adjacent normal（PC06）；与 LN_Mets/blood 偏向的 PC01、LN_Mets 的 PC02 形成对照[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): ASC = `CD79a+CD27+CD138+`；**ASC 密度在 TLS 各成熟阶段间无差异**（与 AtM 的 immature-TLS-center 富集不同）[r1]
- **Metabolic context** (`MS metabolomics`, `13C-glutamine`, `Seahorse OCR`): AtM 侧上调谷氨酰胺/鞘脂代谢（`GLS`、`GLA`、`PTGES3`）；GC 来源 PC 侧富集糖酵解/OXPHOS/脂肪酸代谢；PC06 的 `SLC3A2` 指向氨基酸转运侧（见 [[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]）[r1]
- **Prognosis / immunotherapy**: EF 通路肿瘤与免疫抑制微环境及更差结局相关；Bm/GC 侧签名对应 favorable OS 与 anti-PD1 应答（见 [[atmb_regulatory_signature_anti_pd1_resistance]]）[r1]

## Distinguishing

- **vs [[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]（PC03/PC04/PC10）**: 该页为 **GC 来源**成熟 PC（高 SHM、IGHA1/2 CSR、CDR 正向选择、`RUNX2⁺` 56.89%）；本页三簇以**肿瘤富集/IFN 诱导**为分层轴，未列入 GC 侧归属[r1]。
- **vs [[b_plasma_cell_cd83_irf8_ef_early_pc]]（PC07）**: PC07 为 **EF 来源早期 PC**（`CD83+ HLA-DR+ FOXP1+ IRF8-hi IGHM+`、`RUNX2-lo`）；本页三簇无 `CD83`/`FOXP1` 骨架[r1]。
- **vs [[b_plasmablast_txndc5_tumor]]（TXNDC5⁺ PB）**: 该 PB 层**不入 PC01–PC10 亚聚类**（中位 0.13% of TIBs）；本页为 PC 层成员。
- **vs [[b_plasmablast_early_mhc2_ms4a1_ltb]]（Yang 2024 c18/c19/c20）**: 该页为 MHC-II 保留、部分保留 `MS4A1` 的早期 PC；本页为 PC 层簇、`-MS4A1`。
- **vs [[plasma_cell]] 泛类**: 继承泛浆细胞骨架（`+MZB1/+SDC1/+XBP1/+PRDM1`、`-MS4A1/-PAX5`）；本页为在泛 PC 之上的组织偏好层拆分。
- **vs [[b_cell_stressed_hsp_hif_hnfkb_tib]]**: 应激 B 态（HSP-hi / HIF1A / NFE2L2 / NFKB）为 B（非 ASC）态，且 tumor-preferring；本页 PC05 的 `NEAT1-hi` 属 ASC 层的核内 lncRNA 特征，二者层级不同[r1]。

## Annotation Pitfalls

- **`NEAT1` 是核内 lncRNA 且为 snRNA/核测序偏好信号**：在 snRNA-seq 中核内 lncRNA（`MALAT1`、`NEAT1`）系统性偏高；PC05 的 `NEAT1-hi` 可能部分反映**核内 RNA 富集与平台偏置**，跨平台比较须校正（见 [[snrna_seq]] 类的胞浆/核谱差异讨论）[r1]。
- **`IFI6` 的 IFN 诱导性 ≠ 细胞类型**：IFN 刺激程序在整个免疫区室都可上调；PC08 的 `IFI6-hi` 判读须以 ASC 骨架（`+MZB1/+XBP1/+SDC1`）为前提，不可只凭 `IFI6` 判定簇身份。
- **`SLC3A2` 泛表达**：`SLC3A2`(CD98hc) 广泛表达于增殖/活化细胞与多种上皮；PC06 的归属依赖 ASC 骨架 + tumor/normal 混合分布。
- **三簇打包**：本页合并 PC05/PC06/PC08（`granularity: cell_state`）；三者组织分布不同（tumor / tumor+adjacent / tumor），单簇引用须分别注明。
- **ASC 区室异质性最高**：`ROGUE` 异质性在 15 个 B 亚群中最高、tumor 内 ASC 多样性最高（Shannon P<0.01）；不可把某一 PC 簇的 marker 外推为全 ASC 区室特征。
- **PC 编号本地化**：`PC05/PC06/PC08` 属 Ma 2024 的 PC01–PC10 编号体系，不与其它文献的 PC 编号互换。
- **Ig 高表达的 ambient 混杂**：强 Ig 转录造成 [[ambient_rna_contamination]]，非 ASC 簇 Ig 计数虚高。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[plasma_cell]]（`CL:0000786`）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]、[[atmb_regulatory_signature_anti_pd1_resistance]]、[[glutamine_alpha_kg_tbx21_batf_atm_epigenetic_axis]]。
- 相关页：[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]、[[b_plasma_cell_cd83_irf8_ef_early_pc]]、[[b_plasmablast_txndc5_tumor]]。
- 待补：PC05/PC06/PC08 的 EF/GC 谱系归属（本文未给出）；`NEAT1` 高表达的核内/平台偏置定量；PC08 的 IFN 通路打分与 ISG 共变[r1]。