---
id: macro_c1qc_phagocytic
type: cell_identity
granularity: cell_state
title: C1QC+ Tumor-Associated Macrophage (High Phagocytosis, Low M2)
aliases: [C1QC+ TAM, C1QC hi TAM, C1QC macrophage, Phagocytic TAM]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_vcan_angiogenic, macro_isg15_interferon, macro_inhba_angiogenic]
core_signature:
  rna:
    pos: [C1QC, C1QA, C1QB, APOE, AXL]
    neg: [SPP1, VCAN, INHBA, FN1]
  protein:
    pos: [CD68]
  chromatin:
    motifs: [SPI1, MAFB]
---

# C1QC+ Tumor-Associated Macrophage (High Phagocytosis, Low M2)

> 泛癌广泛存在的补体 C1q 高表达 TAM 状态；功能定位为**吞噬活性高、经典 M2 签名意外偏低**，与 SPP1⁺ 血管生成型 TAM 构成互补轴（见 [[tam_angiogenesis_vs_phagocytosis_axis]]）[r1]。

## Contexts

### Human · Pan-cancer (tumor, treatment-naive)
- **RNA** (`10x 5' scRNA-seq`): +C1QC[r1], +C1QA[r1], +C1QB[r1], +APOE[r1], +AXL[r1]; `SPP1` 阴性（CRC/BRCA 中与 SPP1⁺ TAM **互相排斥**）[r1]
- **RNA (GSVA)**: 吞噬相关签名**高**（在 LUNG 中验证），而经典 M2 签名**低于预期** — M1/M2 双签名在同一簇内共表达，见 [[m1_m2_coexpression_caveat]] [r1]
- **Distribution**：在 15 种癌型中**广泛检出**，非单一癌型限制性簇；癌型间比例差异显著 [r1]
- **Trajectory** (`PAGA`): 与 LYVE1⁺ 组织驻留巨噬细胞（RTM-like）的连通性**强于**与 CD14⁺ 单核细胞的连通性 → 提示组织驻留起源/原位扩增而非循环单核补充 [r1]
- **Chromatin / Regulon** (`SCENIC`): motif:SPI1[r1], motif:MAFB[r1]（泛巨噬核心调控，非亚型特异）[r1]
- **Spatial**：本图谱未对该 TAM 簇单独行原位验证（IHC 仅用于 CD68/SPP1/CD52 三色）[r1]

### Human · Pan-cancer (adjacent non-cancer tissue)
- **RNA** (`10x 5' scRNA-seq`): *inherits Pan-cancer (tumor, treatment-naive)* + 该簇在非癌组织中亦有分布；同源转录组与 HCC 的 FOLR2⁺ TAM 及胎肝巨噬细胞相近（onco-fetal FOLR2⁺ 假说）[r1]

### Human · Pan-cancer (MEL, post-ICI reanalysis)
- **Abundance** (`SciBet` deconvolution of Sade-Feldman cohort): 在**免疫检查点治疗应答者中比例不变**（对比 [[macro_vcan_angiogenic]] 在应答者中下降）[r1]

### Homo sapiens · Colorectum (CRLM / primary tumour + liver metastasis, treatment-naive)
- **RNA** (`10x 5' GEX + VDJ CD45+ scRNA`, 323,444 cells / 101 samples / 17 patients): 对应簇 `c53_Mph-C1QC` — +C1QA[r2], +C1QB[r2], +C1QC[r2], +APOE[r2], +TREM2[r2], +MS4A4A[r2], +CXCL9[r2], +CXCL10[r2]
- **PhenoAligner 分型**: **M-type**（表型对齐原发肿瘤 Pri.CT）[r2]
- **功能评分**: **吞噬评分最高**的巨噬细胞簇，且 **`CXCL9`/`CXCL10` 最高** —— ICB-favorable 的 T 细胞招募极化[r2]
- **解剖分布**: 在**原发灶与肝转移灶中均富集**（本队列中 14 个巨噬簇多划为 N/C 型，本簇与 [[spp1_macrophage]]、`c55_Mph-MKI67` 是少数 M-type）[r2]
- **Trajectory** (`RNA velocity`): `c55_Mph-MKI67`（增殖型 TAM）→ **本簇**的方向性流向，提示原位由增殖池补充[r2]
- **与 SPP1+ TAM 的关系**: 同为 M-type，本簇是 TAM 二元（[[tam_angiogenesis_vs_phagocytosis_axis]]）的 **phagocytosis-high / angiogenesis-low** 极，与 [[spp1_macrophage]]（`c54_Mph-SPP1`，angiogenesis 最高）互补；CRLM 图谱中两者 `SPP1`/`C1QC` 互斥[r2]
- **Cohort**: [[crc_liver_metastasis_multiregion_liu2022]]（17 treatment-naive CRLM；6 个解剖部位配对）

## Distinguishing

- **vs [[macro_vcan_angiogenic]] / [[macro_inhba_angiogenic]] / [[macro_fn1_angiogenic]]**：三者均为 angiogenesis-high / phagocytosis-low 型（`VCAN`/`INHBA`/`FN1`），本簇为 **phagocytosis-high** 且 `SPP1/VCAN/INHBA/FN1` 阴性 [r1]。
- **vs [[macro_isg15_interferon]]**：ISG15⁺ TAM 由 `ISG15/IFIT1/IFITM1/CXCL10` 定义、经典 M1 签名高；本簇以 `C1QC/C1QA/C1QB/APOE` 为主且 ISG 低 [r1]。
- **vs [[monocyte]]**：本簇 `C1QA/B/C^hi APOE^hi`，`S100A8/A9 FCN1` 低，且 PAGA 显示与 CD14⁺ 单核连接弱 [r1]。
- **SPP1 互斥陷阱**：CRC 与 BRCA 中 `SPP1` 与 `C1QC` 互斥（UCEC 存在少数共表达细胞）；不可据此在 UCEC 套用"必为两群"的二分假设 [r1]。
- **vs [[spp1_macrophage]]（`c54_Mph-SPP1`）**: CRLM 图谱中的 TAM 对极 —— 本簇 `+C1QA/B/C/+TREM2/+MS4A4A/+CXCL9/+CXCL10`、吞噬评分最高；SPP1+ TAM 为 `+SPP1/+FN1/+CLEC5A/+OLR1`、angiogenesis 评分最高；两者在 CRC 中互斥，且两者**同为 M-type**（即"恶性相关"并不区分这对极性）[r1,r2]。
- **vs [[cdc2_c1qa_dc3]]（`c38_cDC2-C1QC` = DC3）**: 最大混淆对 —— 两者共享 `C1QA/B/C/APOE/TREM2`；DC3 为 DC 侧（`+CD1C/+CD14/+CD163/+VSIG4/+MAFB`、`CD68` 弱），本簇为巨噬侧（`+CD68/+CD163`）。判读须以 `CD1C` 与 `VSIG4/MAFB` 拆分，勿只凭 `C1Q` 高表达归类[r2]。

## References

- [r1] Cheng, S., Li, Z., Gao, R., Xing, B., Gao, Y., Yang, Y., ... & Zhang, Z. (2021). A pan-cancer single-cell transcriptional atlas of tumor infiltrating myeloid cells. Cell, 184(3), 792-809. | year: 2021 | if: 45.5 | weight: 43
- [r2] Liu, Y., et al. (2022). Immune phenotypic linkage between colorectal cancer and liver metastasis. Cancer Cell. 10.1016/j.ccell.2022.02.013 | year: 2022 | if: 48.8 | weight: 46.8

## Notes

- **命名陷阱**：`C1QC^hi` 常被默认等同"免疫抑制型 M2 TAM"，本图谱数据**不支持**该等号 — 其经典 M2 签名低于假设值，而吞噬签名高 [r1]。
- **泛癌共性**：在无跨癌通用 TAM 簇的前提下（癌型限制性热图 1F），C1QC⁺ 是最接近"广泛可检出"的巨噬状态之一 [r1]。
- **AXL 关联**：`AXL` 优先在 cDC2 与 C1QC⁺ TAM 中表达；inflammatory-response 通路突变与 LAMP3⁺ cDC 比例相关（关联性，非因果）[r1]。
- **上游语境**：见 [[pan_cancer_myeloid_atlas_cheng2021]]。