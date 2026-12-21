---
id: b_cell_mt1x_metallothionein_lnmet
type: cell_identity
granularity: cell_state
title: MT1X+ Metallothionein-High B Cell (LN-Metastasis-Enriched, Minor TIB Subset)
aliases: [MT1X+ B, MT1X+ B cell, B_MT1X, MT1X-high B cell, Metallothionein-high B cell]
cl_id: CL:0000788
parent: b_cell
confused_with: [b_cell_ifit3_interferon_naive_tib, b_cell_stressed_hsp_hif_hnfkb_tib, b_cell_naive_tcl1a_fcer2_tib, taab_b_abc_fcrl4]
core_signature:
  rna:
    pos: [MT1X, MT1G, MT2A]
    neg: [SDC1, MZB1, CD3E]
---

# MT1X+ Metallothionein-High B Cell

> Ma 2024 泛癌 TIB 图谱中一个**minor B 亚群**，以 **MT1X（metallothionein 1X）** 高表达定义；**LN_Mets（淋巴结转移灶）富集**；在 EF 来源 ASC 的 BCR 谱系共享中占 **3%**。该态为转录组态（`cell_state`），不是一个已定型的独立谱系。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): hi:MT1X[r1]（定义标志）；金属硫蛋白家族（`MT1G`/`MT2A` 等）随 `MT1X` 共变[r1]；-SDC1[r1], -MZB1[r1], -CD3E[r1]（保留 B 谱系骨架）
- **Tissue preference**: **LN_Mets 富集**（与 GC LZ/DZ/cycling GC 同向富集于淋巴结转移灶）[r1]
- **BCR lineage contribution** (`scBCR-seq`, 166,733 cells / 150,949 clonotypes / 61 donors / 15 cancers): EF 来源 ASC 的共享谱系中 **MT1X⁺ B 占 3%**（EF 侧：AtM 47% / ACB 29% / IFIT3⁺ 8% / HSP⁺ 6% / pre-GC 5% / MT1X⁺ 3%）[r1]
- **Δ abundance**: 少数群体（minor subset）；本文未给出单一中位频率，但属 15 个 B 亚群中丰度最低的一组（与 TXNDC5⁺ PB 的 median 0.13% 同量级）[r1]
- **Pathway assignment**: 与 pre-GC、ACB、AtM、IFIT3⁺、HSP⁺ 同归 **EF 侧**（BCR 共享指向 EF 来源 ASC），与 GC 主导型癌种无关（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): 该态未做专属 mIHC 门；本文空间层以 AtM / Bm / GC / ASC 四类为主[r1]

## Distinguishing

- **vs [[b_cell_ifit3_interferon_naive_tib]]（IFIT3⁺ naive）**: 后者为 IFN-stimulated naive（`+IFIT3/+IFI44L/+ISG15`）且 LN_Mets 富集；本页以 `MT1X` 金属硫蛋白程序定义、无 ISG 高表达骨架；二者均属 EF 侧但**门控基因集不重合**（IFIT3⁺ 8% vs MT1X⁺ 3% 谱系贡献）[r1]。
- **vs [[b_cell_stressed_hsp_hif_hnfkb_tib]]（Stressed B）**: Stressed B 为 `HSP`-hi + `HIF1A/NFE2L2/NFKB1/2`、**tumor-preferring**；本页为 `MT1X`-hi、**LN_Mets 富集**，方向相反。注意 **金属硫蛋白与应激金属/氧化还原程序部分重叠**，两项共判时须显式列出各自 TF/通路骨架[r1]。
- **vs [[b_cell_naive_tcl1a_fcer2_tib]]**: naive 为 `+TCL1A/+FCER2/+IGHD`、`ETS1` 可及性、blood 富集；本页无 naive 骨架。
- **vs [[taab_b_abc_fcrl4]] / AtM**: 非典型/AtM 为 `+ITGAX/+TBX21/+FCRL5/+PDCD1`；本页无 ABC 程序（AtM 才是 EF 侧 47% 的主导贡献者）。
- **vs GC 侧（[[b_cell_gc_lz_lmo2_pou2f1_mef2b]]）**: GC 侧 `+BCL6/+MEF2B/+AICDA`；本页无 GC 程序。

## Annotation Pitfalls

- **`MT1X` 不是 B 谱系或状态特异门控**：金属硫蛋白基因在多种应激/金属负荷状态的下多种细胞类型中均可高表达（T、髓系、上皮）；判定须以 B 谱系骨架（`+MS4A1/+CD19/+CD79A`、`-CD3E`）+ `MT1X-hi` 共判[r1]。
- **金属硫蛋白家族的共线性混杂**：`MT1X/MT1G/MT2A/MT1E` 等高度同源且常同步上调，3′ 数据下多基因同时 dropout/high；不要用某一 `MT1` 家族成员单独判读为不同亚群[r1]。
- **minor 簇的稳定性风险**：低丰度（minor）亚群在小样本中易被并入 naive/AtM 或与 ambient 污染簇混合；per-cancer 频率比较须谨慎。
- **与消化诱导应激态的区分**：本文已验证 "stressed B cell" 部分由 37 °C collagenase 消化诱导（4 °C 机械解离 + mIHC 复核）；本页 `MT1X⁺` 的 LN_Mets 富集不能被读作「解离伪影」，但该态本身的**金属应激来源**未在蛋白层验证[r1]。
- **簇编号本地化**：`B_MT1X` 属 Ma 2024 的 15-subset 编号体系（B_01–B_15），不与其它文献编号互换。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[b_cell]]（`CL:0000788` 借用作宽带锚点）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（MT1X⁺ B 提供 EF 来源 ASC 谱系的 3%）。
- 待补：`MT1X⁺` 簇的蛋白层（金属硫蛋白 IHC）与代谢层（金属离子负荷）验证；LN_Mets vs tumor 的定量频率；与主要细胞周期/应激通路评分的关系[r1]。