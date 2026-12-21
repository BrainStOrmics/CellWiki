---
id: macro_c1qa_apoe_trem2_slc40a1_gpnmb_tam_like
type: cell_identity
granularity: cell_state
title: M4-c2-C1QA TAM-Like Macrophage (APOE+ C1QA+ TREM2+ SLC40A1+ GPNMB+)
aliases: [M4-c2-C1QA, C1QA macrophage, TAM-like macrophage (Zhang 2019), APOE+ TREM2+ TAM, M4-c2]
cl_id: CL:0000235
parent: macrophage
confused_with: [macro_thbs1_s100a_vcan_mdsc_like, macro_vcan_marco_ascites_pole, monocyte]
core_signature:
  rna:
    pos: [TREM2, GPNMB, SLC40A1, APOE, C1QA, C1QB]
    neg: [S100A8, FCN1]
---

# M4-c2-C1QA TAM-Like Macrophage

> Tumor-associated macrophage state co-expressing `C1QA/C1QB`, `APOE`, `TREM2`, `SLC40A1` (ferroportin) and `GPNMB`; co-possesses M1-, M2- and TAM-like transcriptional signatures simultaneously, and its signature is **prognostic for poor overall survival** in HCC.

## Contexts

### Homo sapiens · Liver (HCC, treatment-naive / TAM-like)  <!-- Primary: HCC; Substate: TAM-like (M4-c2-C1QA) -->
- **RNA** (`10x 3' scRNA + SMART-seq2`, Harmony-integrated): +C1QA[r1], +C1QB[r1], +APOE[r1], +TREM2[r1], +SLC40A1[r1], +GPNMB[r1], -S100A8[r1], -FCN1[r1]
- **RNA** (regulon / TF layer): motif:ID3[r1], motif:MITF[r1], motif:RUNX2[r1], motif:MAF[r1]
- **Tissue preference** (`Ro/e`, tumor vs adjacent liver / LN / blood / ascites): **tumor-persistent**, p<0.001, **OR=0.38**[r1]
- **Program overlap**: 同一簇同时呈现 **M1**、**M2** 与 **TAM** signature —— 不可用单一 M1/M2 二分法注释[r1]
- **Protein / in situ** (`multicolor IHC`): 肿瘤切片中 `CD68+ SLC40A1+` 细胞与 `CD68+ S100A8+` 细胞**互斥分布**（mutual exclusivity）[r1]
- **Survival** (`TCGA LIHC`, Cox): 该 state signature 与**总生存期差**显著相关 (p=0.01)；单基因层面 `SLC40A1` (p=0.033) 与 `GPNMB` (p=0.006) 分别为独立预后指标[r1]

## Distinguishing

- **vs [[macro_thbs1_s100a_vcan_mdsc_like]]**: 二者同属 M4 macrophage 分支并在 **diffusion-map 连续谱**上相连，但 M4-c2-C1QA 为 `+C1QA/+C1QB/+APOE/+TREM2/+SLC40A1/+GPNMB`、`-S100A8/-FCN1/-VCAN`，属 **TAM-like**；M4-c1-THBS1 为 `+S100A8/A9/A12 +FCN1 +VCAN`、**HLA-low**，属 **MDSC-like**[r1]。IHC 上 `CD68+ SLC40A1+` 与 `CD68+ S100A8+` 细胞在肿瘤内**互不重叠**，是二者作为**空间互斥状态**的直接原位证据[r1]。
- **vs [[macro_vcan_marco_ascites_pole]]**: M4-c5-VCAN / M4-c6-MARCO 是**腹水富集极**（p=0.046 / p<0.001）且以 `VCAN` / `MARCO` 为标志；本状态为**肿瘤驻留（tumor-persistent）**、`VCAN−/MARCO−`[r1]。
- **vs [[monocyte]]**: 本状态 `-S100A8/-FCN1` 且 `+C1QA/+APOE/+TREM2`，属组织巨噬而非循环单核；注意 `VCAN`/`S100A8` 是**单核–MDSC 侧**的标志，不能用于本状态阳性门控[r1]。
- **M1/M2 二分法陷阱**: 本状态的 `GPNMB`/`SLC40A1`/`TREM2` 与炎症性 signature 共表达，**不得**因 `+GPNMB`/`+TREM2` 单基因就判为 M2 极化；判定须以 `+C1QA/+APOE/+SLC40A1` 组合 + `-S100A8` 排除 MDSC-like 侧[r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and Dynamics of Single Immune Cells in Hepatocellular Carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **状态粒度**: 本页按 `cell_state` 记账 —— 它是 HCC 肿瘤内 M4 macrophage 的一个**状态位置**（diffusion-map 连续谱的 C1QA 端），不是独立谱系；`parent: macrophage`。
- **功能锚点**: `GPNMB` 与 `SLC40A1` 的 CRISPR-KO 细胞因子读出见 [[gpnmb_slc40a1_tam_functional_axis_cytokine_control]]（GPNMB-KO → TNFα 降低；SLC40A1-KO → IL-23/IL-6/IL-12p40 降低、IL-1β 升高）—— 该功能层证据来自 **THP-1 体外模型**，非本状态的体内因果验证[r1]。
- **与 MDSC-like 侧的关系**: 二者构成同一连续谱的两端（见 [[macro_thbs1_s100a_vcan_mdsc_like]]），PAGA 亦提示 M4-c1-THBS1 → 腹水极 M4-c5-VCAN[r1]；**禁止**把两端当作可互替的 marker 集。
- **跨平台注意**: `C1QA`/`APOE`/`GPNMB` 在 [[scrna_10x_3p]] 中受低丰度 dropout 影响，`TREM2` 相对稳健；SMART-seq2 侧基因检出数远高于 10x（20 SMART-seq2 ≈ 1,000 个 10x 细胞的基因捕获），故「10x 内某 marker 未检出」不构成阴性证据[r1]。
- **注释坑点**: 该簇原名 `M4-c2-C1QA`（Zhang 2019 聚类标签），检索时应与 [[macro_thbs1_s100a_vcan_mdsc_like]]（`M4-c1-THBS1`）成对处理，勿与本文中 monocyte 簇混淆。