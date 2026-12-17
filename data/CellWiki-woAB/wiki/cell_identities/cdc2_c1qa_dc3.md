---
id: cdc2_c1qa_dc3
type: cell_identity
granularity: cell_type
title: DC3 (C1QA/B/C+ CD14+ CD163+ cDC2-Like Dendritic Cell, c38_cDC2-C1QC)
aliases: [DC3, c38_cDC2-C1QC, cDC2-C1QC, C1QC+ cDC2, CD1C+ CD14+ CD163+ DC, DC-C1-CD1C]
cl_id: CL:0000990
parent: dendritic_cell
confused_with: [cdc2_timp1_antiinflammatory, macro_c1qc_phagocytic, classical_monocyte, cdc2_cd1c]
core_signature:
  rna:
    pos: [C1QA, C1QB, C1QC, CD68, CD163, CD14, VSIG4, MAFB, CCL3, TREM2]
    neg: [CLEC9A, FLT3, LAMP3]
  protein:
    pos: [CD1C, CD14]
    neg: [CD163, CD3]
---

# DC3 (C1QA/B/C+ CD14+ CD163+ cDC2-Like Dendritic Cell, c38_cDC2-C1QC)

> `C1QA/B/C` 高表达、同时携带 `CD14/CD163/CD68/VSIG4` 的 **cDC2 样树突状细胞状态**（人类 DC3 对应物）；PhenoAligner 划为 **M-type（恶性相关）**，pro-inflammatory 评分最高，且其在 cDC2 中的占比与结直肠癌**更差 OS/RFS** 相关 [r1]。

## Contexts

### Homo sapiens · Colorectum (CRLM primary tumour, treatment-naive)
- **RNA** (`10x 5' GEX CD45+ scRNA`, 323,444 cells / 101 samples): +C1QA[r1], +C1QB[r1], +C1QC[r1], +CD68[r1], +CD163[r1], +CD14[r1], +VSIG4[r1], +MAFB[r1], +CCL3[r1], +TREM2[r1], +GPNMB[r1], +SLC40A1[r1], +PDK4[r1]
- **Cluster**: `c38_cDC2-C1QC`（本文 10 个 DC 簇之一）[r1]
- **PhenoAligner 分型**: **M-type** —— 比对 **Pri.CT 指数 ≈ 0.28（permutation `p` < 0.001）**，对 Adj.Liv ≈ 0.7；与 DC 区室整体倾向（N-type）相反，属**亚簇分辨后才显现**的种子相关信号（见 [[phenoaligner]]）[r1]
- **功能评分**: **pro-inflammatory 评分最高**的 DC 簇[r1]
- **解剖分布**: **Pri.CT 富集**，高于配对 Liv.Mets；并 **高于非转移性 CRC**（FACS 验证）[r1]
- **DC3 命名依据**: 与已报道的人类/小鼠 DC3 表型一致（`C1Q+ CD14+ CD163+` 的 cDC2 样细胞）[r1]
- **Prognosis**: DC3 占 cDC2 的比例 → **TCGA COAD/READ 更差 OS**；**GSE39583 更差 RFS** —— 见 [[dc3_prognostic_axis]][r1]
- **In situ 验证** (`multicolor IHC`, CRLM05 Liv.Mets): `CD1C+ CD14+ CD163-` 细胞（DC3 样）与 `CD163+` TAM 明确区分；FACS 亦确认[r1]
- **跨数据集映射**: 与非转移性 CRC 的 `DC-C1-CD1C` 相关（SciBet 整合，201 samples / 51 patients）[r1]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]（17 treatment-naive CRLM；6 个解剖部位）

### Homo sapiens · Liver (adjacent liver, normal) — 对照参考
- **RNA**: 本簇对 Adj.Liv 亦有中等比对（指数 ≈ 0.7），但显著性归属仍为 Pri.CT —— 提示**既有恶性信号也带有部分肝髓系背景**，判读时不得单凭"存在肝信号"改判为 N-type[r1]

## Distinguishing

- **vs [[cdc2_timp1_antiinflammatory]]（c40_cDC2-TIMP1）**: 两者同为 cDC2，但极性相反 —— 本页 pro-inflammatory 评分最高、M-type、Pri.CT 富集；TIMP1+ cDC2 为 anti-inflammatory 最高、C-type（对齐 Adj.Liv ~0.8 / MLN ~0.18）、**Liv.Mets 中最丰富的 DC**[r1]。
- **vs [[macro_c1qc_phagocytic]]（c53_Mph-C1QC）**: 两者共享 `C1QA/B/C/APOE/TREM2` —— 这是本页最大的注释陷阱；本页保留 **`CD14/CD163/VSIG4/MAFB/CCL3` 且为 DC 侧（CD1C+）、`-CD68` 单阳性归类为 DC**，而 C1QC+ TAM 属巨噬区室（吞噬评分为其主特征）[r1]。
- **vs [[classical_monocyte]]**: 单核细胞 `S100A8/A9 FCN1`-high 且无 `C1Q`；本页 `C1QA/B/C^hi` + `CD1C`[r1]。
- **vs [[cdc2_cd1c]]（c37_cDC2-CD1C）**: 常规 CD1C+ cDC2 为血源性/非炎性，无 `C1Q/CD163/VSIG4`；本页为其携带 C1Q 的 M-type 极化态[r1]。
- **vs [[lamp3_dendritic_cell]]（c33_cDC-LAMP3）**: mregDC 保留 `+LAMP3/+CCR7/+FSCN1` 且富集 Pri.CT + MLN；本页 `-LAMP3`[r1]。

## Annotation Pitfalls

- **DC3 vs C1QC+ TAM 的边界**：`C1QA/B/C` 在两群均高，必须用 **`CD1C+`（DC 侧）/`CD163+ CD68+`（TAM 侧）与 `-VSIG4/-MAFB` 组合**拆分；本队列以 IHC `CD1C+ CD14+ CD163-` 三元组作为判别标准（注意与 scRNA 期望的 "CD163+" 表型存在**面板口径差异**，原文即以此三元组区分 TAM）[r1]。
- **DC3 不是独立谱系**：作者将其表述为 cDC2 的一个**状态**（"cDC2-C1QC"），而 DC3 命名来自跨物种表型比对；`CD1C+CD14+` 细胞在人类组织中也见于炎症性 DC —— 判读应结合组织与炎症背景[r1]。
- **PhenoAligner 指数是表型相似度**：`~0.28` 对 Pri.CT 的绝对值不高，且本簇对 Adj.Liv ~0.7 同样存在；"M-type" 归属是**相对比较 + 置换检验**的结论，不代表克隆起源（见 [[phenoaligner]]）[r1]。
- **生存关联来自 bulk 去卷积**（DC3 fraction of cDC2），并非单细胞水平生存模型；且 cDC2 亚群拆分比例依赖聚类分辨率[r1]。
- **跨数据集映射不完全**：仅与非转移性 CRC 的 `DC-C1-CD1C` **部分相关**（SciBet 转移概率而非一对一对应）[r1]。
- **FACS/组化验证为少数病例**（如 CRLM05）——"FACS confirmed" 应读作技术验证，而非队列级频率估计[r1]。

## References

- [r1] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- 父级：[[dendritic_cell]]（cDC2 样分支）；prognostic 轴见 [[dc3_prognostic_axis]]；恶性相关免疫模块见 [[seed_soil_malignant_associated_immune_module]]。
- 与 [[spp1_macrophage]]、[[cd4_treg_tnfrsf9]]、[[cd8_t_exhausted_layn]] 同属 M-type（恶性驱动）一侧，构成 CRLM 的 seed 相关免疫模块[r1]。