---
id: mycaf_lrrc15_terminal
type: cell_identity
granularity: cell_state
title: LRRC15+ FAP+ Terminal Myofibroblast (c04-LRRC15)
aliases: [c04-LRRC15, LRRC15+ myCAF, LRRC15+ fibroblast, FAP+ LRRC15+ myofibroblast, Universal terminal myofibroblast, myoF]
cl_id: CL:0000057
parent: fibroblast
confused_with: [mycaf_sfrp2_intermediate, mycaf_hopx_pericyte_derived, icaf_mmp1_inflammatory_myof, pericyte, smooth_muscle_cell]
core_signature:
  rna:
    pos: [LRRC15, FAP, COL10A1, MMP11, ADAM12, ITGAV, MCAM]
    neg: [PI16, ADAMDEC1, PRG4, EPCAM, PTPRC, PECAM1]
  protein:
    pos: [LRRC15, FAP, MCAM]
    neg: [CD45, CD31, CD326]
  chromatin:
    motifs: [SOX4, GLIS2, CREB3L1, TEAD1]
---

# LRRC15+ FAP+ Terminal Myofibroblast (c04-LRRC15)

> 人类跨组织**终末分化**肌成纤维细胞（universal myoCAF）；核心门控：`LRRC15+ FAP+ COL10A1+ MMP11+ ADAM12+ ITGAV+ MCAM+`。TGFβ 与 WNT 通路评分沿谱系递增并在本簇达峰；**全癌种预后最差**的成纤维态，且富集于免疫治疗无应答者。

## Contexts

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`10x scRNA-seq`): +LRRC15[r1], +FAP[r1], +COL10A1[r1], +MMP11[r1], +ADAM12[r1], +ITGAV[r1], +ITGB1[r1], +MCAM[r1], -PI16[r1], -ADAMDEC1[r1]
- **Chromatin** (`SCENIC regulon`): motif:SOX4[r1], motif:GLIS2[r1], motif:STAT2[r1], motif:CREB3L1[r1], motif:TEAD1[r1]；复现于 c11 的 motif:LEF1[r1]，另见 TWIST1/TCF12/ETV6/ZNF281[r1]
- **Regulon 靶基因**: `FAP`, `LRRC15`, `COL1A1`, `CDH11`, `INHBA`, `SULF1`, `RUNX1`, `KIF26B`, `AEBP1`[r1]（SOX4 经 SWI/SNF 染色质重塑；CREB3L1 驱动系统性硬化样成熟）
- **Protein** (`mIHC`): +MCAM[r1], +LRRC15[r1]（肿瘤区域，图中白色星号细胞）

### Homo sapiens · Pan-cancer / Tumour core (tumor)
- **RNA** (`10x scRNA-seq`): 比例 **2% (normal) → 15% (tumor)**（****）[r1]；所有组织中最恶性富集的 FC
- **Spatial** (`Visium / Ro/e`): 富集于**肿瘤核心**并呈**免疫排斥（immune-excluded）**格局[r1]
- **Niche** (`NicheNet`): niche:cellular_module_CM6[r1] — 与 SPP1+ 巨噬细胞、[[fibroblast_stmn1_proliferative]]（c17-STMN1）及癌细胞共存；mIHC/ST 显示 `LRRC15+` 细胞**与 `SPP1+` 巨噬细胞物理距离最近**→ 见 [[fibroblast_cellular_module_cm6_immune_excluded]]
- **Ligand input**: `TGFB1`（所有 myCAF 共有，最强）+ `SPP1`（巨噬细胞来源，c04/c11 首位 NicheNet 配体）[r1]
- **Ligand–receptor**: COL1A1–ITGA5、FN1–SDC2、ADAM12–ITGB1/SDC4、SPP1–ITGAV/ITGB1、COMP–CD36、CSF1–CSF3R、GAS6–MERTK、MIF–CD44、RARRES2–CMKLR1、TGFB1/3–TGFBR1/2[r1]

### Homo sapiens · Breast / Lung (tumor)  <!-- progenitor-stream dominant -->
- **RNA** (`10x scRNA-seq`): 主要由 [[fibroblast_pi16_progenitor]] / [[fibroblast_col15a1_progenitor]] 经 [[mycaf_sfrp2_intermediate]] 汇入（progenitor stream 主导）[r1]

### Homo sapiens · Pancreas / Liver (tumor)  <!-- pericyte-stream dominant -->
- **RNA** (`10x scRNA-seq`): 主要由 [[pericyte]]（c08-RGS5）经 c09-CTNNB1 与 [[mycaf_hopx_pericyte_derived]]（c11-HOPX）汇入（pericyte stream 主导）[r1]
- **Protein** (`mIHC`): `MCAM+ PDGFRβ+` 血管周外周细胞 → `MCAM+ LRRC15+` 肿瘤成纤维细胞的原位影像证据[r1]

## Distinguishing

- **vs [[mycaf_sfrp2_intermediate]]（c16-SFRP2）**: c16 为**proto-myofibroblast**（`+SFRP1/SFRP2/SFRP4`、`+IGF1/2`、肌成纤维评分中等）；c04 为终末态（`+LRRC15 +FAP +COL10A1 +MMP11`），TGFβ/WNT 评分最高[r1]。
- **vs [[mycaf_hopx_pericyte_derived]]（c11-HOPX）**: c11 保持 `+HOPX +COL4A1 +TCF21`，共享 `LEF1`/`CREB3L1` regulon，被视为外周细胞来源的中间态；c04 丢失 `HOPX` 并获得 `LRRC15/FAP`[r1]。
- **vs [[icaf_mmp1_inflammatory_myof]]（c19-MMP1）**: c19 为炎症杂合态（`+MMP1 +CXCL1 +ICAM1 +ISG15`，IFN/TNF 驱动）；c04 为 `-MMP1 -CXCL1`、以 TGFβ/WNT 为主[r1]。
- **vs [[pericyte]] / [[smooth_muscle_cell]]**: 二者以 `RGS5/MYH11/ACTA2` 为主且 `-LRRC15 -FAP`；注意 `ACTA2` 在 c04 中亦可表达，**不可单用 ACTA2 划分肌成纤维 vs 壁细胞**[r1]。
- **vs 其它 myCAF 亚型（c09-CTNNB1）**: c09 为 `CTNNB1+` 的 myofibroblast-like 外周细胞来源候选，肝内高表达；终末标志 `LRRC15/FAP/COL10A1` 缺失[r1]。

## References

- [r1] Gao, Y., Li, J., Cheng, W., Duan, T., Wang, X., Feng, C., ... & Zhang, Z. (2024). Cross-tissue human fibroblast atlas reveals myofibroblast subtypes with distinct roles in immune modulation. Cancer Cell, 42(10), 1764-1783.e10. 10.1016/j.ccell.2024.08.020 | year: 2024 | if: 48.8 | weight: 47.8
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **预后（TCGA Cox）**：c04-LRRC15 签名 pan-cancer **HR 1.46**（1.25–1.71, p<0.0001）；MESO HR 3.0、KIRC 1.8、LUSC 1.5、BRCA/HNSC/LUAD 1.5；**LIHC 方向相反（HR 0.6）**——见下方矛盾台账 → [[progenitor_vs_myofibroblast_proportion_prognosis]]。
- **免疫治疗**：c04 签名（与 c19-MMP1 一并）富集于**免疫治疗无应答者**[r1]。
- **跨模态解耦**：`LRRC15` 抗体特异性好，mIHC 与 scRNA 一致；`FAP` 在 snRNA-seq 中因核内转录本少而偏低，勿据此做阴性排除[r1]。`COL10A1` 高度特异但短读长计数稀疏，建议与 `MMP11`/`ADAM12` 联合[r1]。
- **谱系（计算推断）**：双前体汇流（progenitor stream + pericyte stream）→ 见 [[myofibroblast_terminal_differentiation_convergence]]。**未做体内谱系示踪**，pericyte 来源仅由 mIHC 共表达与外周位置支持[r1]。
- **命名坑点**：c04 在本研究为 "universal myCAF"；与文献中 "LRRC15+ CAF"（如泛癌基质亚群）等价，但 `FAP+` 亚群定义在各数据集阈值差异大[r2]。
- **LIHC 方向冲突**：肝细胞癌中 c04 高表达与较好生存相关（HR 0.6），提示组织背景依赖；须与 [r1] 的总体 pan-cancer HR 1.46 **并行保留**（见 `contradictions.md`）。