---
id: cdc2_timp1_antiinflammatory
type: cell_identity
granularity: cell_state
title: TIMP1+ Anti-Inflammatory cDC2 (c40_cDC2-TIMP1, Liver Metastasis-Enriched)
aliases: [c40_cDC2-TIMP1, cDC2-TIMP1, TIMP1+ cDC2, TIMP1+ DUSP4+ cDC2, anti-inflammatory cDC2]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_c1qa_dc3, cdc2_cd1c, cdc2_fcn1, lamp3_dendritic_cell]
core_signature:
  rna:
    pos: [TIMP1, DUSP4, EREG, CREM, VEGFA, IL1R2, CCL22, CCR7, IFI30, HBEGF]
    neg: [C1QA, C1QB, C1QC, LAMP3, CLEC9A]
---

# TIMP1+ Anti-Inflammatory cDC2 (c40_cDC2-TIMP1, Liver Metastasis-Enriched)

> `TIMP1/DUSP4/EREG/CREM/VEGFA` 高表达的 cDC2 状态；PhenoAligner 划为 **C-type**（对齐邻近肝与淋巴结），**anti-inflammatory 评分最高**，是肝转移灶中**最丰富的 DC 群体** —— 提示肝转移生态位相关的促转移 ATI 型 DC 状态 [r1]。

## Contexts

### Homo sapiens · Liver (CRLM liver metastasis, treatment-naive)
- **RNA** (`10x 5' GEX CD45+ scRNA`, 323,444 cells / 101 samples): +TIMP1[r1], +DUSP4[r1], +EREG[r1], +CREM[r1], +VEGFA[r1], +IL1R2[r1], +CCL22[r1], +CCR7[r1], +IFI30[r1], +HBEGF[r1]
- **Cluster**: `c40_cDC2-TIMP1`（本文 10 个 DC 簇之一）[r1]
- **PhenoAligner 分型**: **C-type** —— 对齐 **Adj.Liv ≈ 0.8**、**MLN ≈ 0.18**（即"肝生态位 + 淋巴组织"混合信号，而非 Pri.CT）[r1]
- **功能评分**: **anti-inflammatory 评分最高**的 DC 簇（与 [[cdc2_c1qa_dc3]] 的 pro-inflammatory 最高形成镜像）[r1]
- **解剖分布**: **Liv.Mets 中最丰富的 DC 群体**[r1]
- **跨数据集映射**: 与非转移性 CRC 的 `DC-C1-CD1C` **部分映射**（SciBet 整合，201 samples / 51 patients）[r1]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]（17 treatment-naive CRLM；Pri.CT / Adj.Col / MLN / Liv.Mets / Adj.Liv / 外周血 6 部位配对）

### Homo sapiens · Liver (adjacent liver, normal) — 参考对齐
- **RNA**: 该簇表型与 **Adj.Liv** 参考最接近（~0.8），支持"肝生态位程序"判读；同时保留 ~0.18 的 MLN 信号，属 C-type 的判定依据[r1]

## Distinguishing

- **vs [[cdc2_c1qa_dc3]]（c38_cDC2-C1QC = DC3）**: 同一 cDC2 区室的两个相反极化态 —— 本页 anti-inflammatory 最高、`+TIMP1/+DUSP4/+EREG/-C1Q`、C-type、Liv.Mets 最丰富；DC3 为 pro-inflammatory 最高、`+C1QA/B/C/+CD163/+VSIG4`、M-type、Pri.CT 富集[r1]。
- **vs [[cdc2_cd1c]]（c37_cDC2-CD1C）**: 常规 CD1C+ cDC2 为血源性/非炎症；本页 `+TIMP1/+CCL22/+EREG` 且带 `CCR7` 的成熟/迁移样特征，富集于转移灶[r1]。
- **vs [[lamp3_dendritic_cell]]（c33_cDC-LAMP3）**: mregDC 为 `+LAMP3/+FSCN1` 的成熟 DC，富集 **Pri.CT + MLN**；本页 `-LAMP3`，以 `TIMP1/VEGFA/HBEGF` 的组织重塑/血管生成相关基因定义[r1]。
- **vs [[cdc2_fcn1]]（c39_cDC2-FCN1）**: 血富集、炎症性 cDC2 以 `+FCN1/+S100A8` 定义；本页为 `-FCN1` 的组织驻留样状态[r1]。
- **vs [[spp1_macrophage]]**: 两者共享 `VEGFA` 与"血管生成倾向"，且同为肿瘤/转移灶富集；但本页为 DC 侧（`CD1C+`、`-CD68/-CD163/-C1QA`）[r1]。

## Annotation Pitfalls

- **C-type ≠ "肝细胞来源"**：C-type 只是 PhenoAligner 的**表型对齐**结论（Adj.Liv 高 + MLN 中），不是谱系追踪证据；来源推断需要 TCR 或遗传谱系证据（作者自陈 caveat，见 [[phenoaligner]]）[r1]。
- **`TIMP1` 是高度普遍的表达基因**：`TIMP1` 在单核细胞、巨噬细胞、中性粒细胞、成纤维细胞与内皮细胞中均高表达，存在 **ambient RNA 混淆**（见 [[ambient_rna_contamination]]）；必须以 `+DUSP4/+EREG/+IL1R2/+CCR7` 与 DC 门控（`-CD68/-CD163`）共控[r1]。
- **`CCR7` + `IFI30` 并非 mregDC 专属**：本簇带 `CCR7` 但 `-LAMP3`，不得套用 [[lamp3_dendritic_cell]] 的成熟 DC 判据[r1]。
- **anti-inflammatory 评分来自基因签名打分（GSVA 类程序）**，非功能实验；本队列未对该簇做蛋白/原位验证（IHC 面板仅 CD1C/CD14/CD163）[r1]。
- **"Liv.Mets 最丰富"依赖 10x 5′ 捕获**；不同 DC 簇的核/浆转录组捕获效率差异会影响 DC 内部比例估计[r1]。
- **与非转移性 CRC 的 `DC-C1-CD1C` 映射为部分相关**，不能视为同一状态跨队列复现[r1]。

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- 父级：[[dendritic_cell]]；与之镜像的 M-type 对应物见 [[cdc2_c1qa_dc3]]。
- 生态位归属（C-type，肝转移富集）见 [[seed_soil_malignant_associated_immune_module]]；上游语境 [[crc_liver_metastasis_multiregion_liu2022]]。