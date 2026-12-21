---
id: t_cd8_naive_lef1
type: cell_identity
granularity: cell_state
title: LEF1+ Naive CD8+ T Cell
aliases:
- T_CD8_c01-LEF1
- Naive CD8 T cell
- LEF1+ CD8 T cell
cl_id: CL:0000900
parent: cd8_t_cell
confused_with:
- cd8_t_cell
- mait_cell_trav1_2_slc4a10_gzmk
- t_cd8_proliferative_mki67_gzmk
core_signature:
  rna:
    pos:
    - LEF1
    - TCF7
    - SELL
    - CCR7
    - CD8A
    neg:
    - GZMK
    - MKI67
    - SLC4A10
---

# LEF1+ Naive CD8+ T Cell

> 初始/中央记忆样 CD8 亚群（`LEF1+ TCF7+ SELL+ CCR7+`）：所有 T 细胞簇中**年龄关联最强**者，COVID-19 中比例下降。

## Contexts

### Homo sapiens · PBMC (COVID-19 / age-associated depletion)
- **RNA** (`10x 5' scRNA`): +LEF1[r1], +TCF7[r1], +SELL[r1], +CCR7[r1]；簇标签 `T_CD8_c01-LEF1`[r1]
- **Frequency**: COVID-19 中减少（naive 态丢失，与整体 T 细胞减少并存）[r1]
- **Age association**: 簇百分比与年龄显著负相关——**Spearman R=−0.52, p=8.678×10⁻¹²**，为 T 细胞簇中最强；对应 TCR 多样性亦随年龄下降（**R=−0.50, p=8.2×10⁻¹¹**）[r1]
- **Covariate handling**: 年龄分析基于校正技术协变量（fresh vs frozen、发病天数）的 ANOVA；采样天数的相关性在校正后大多不显著[r1]
- **Not hyper-inflammatory**: 本簇未进入 cytokine score / `HALLMARK_INFLAMMATORY_RESPONSE` 双阳性或单阳性名单（口径见 [[covid_cytokine_storm_scores]]）[r1]

## Distinguishing

- **vs [[cd8_t_cell]]（基线）**: 保留 `CD8A/CD3D`，叠加 naive 程序 `+LEF1/+TCF7/+SELL/+CCR7` 且 `-GZMK/-MKI67`[r1]。
- **vs [[mait_cell_trav1_2_slc4a10_gzmk]]**: MAIT 样簇 `+SLC4A10/+CD40LG/+LTB` 且 `-LEF1`[r1]。
- **vs [[t_cd8_proliferative_mki67_gzmk]]**: 后者 `+MKI67/+STMN1/+HMGB2/+GZMK` 增殖态，本簇为静息 naive[r1]。
- **vs 中央记忆**: 本数据集将 naive 与中央记忆（`TCF7+ SELL+`）合并于同一簇，无法在本页内区分两者。

## Annotation Pitfalls

- **`LEF1` dropout 高**: `LEF1`/`TCF7` 在 10x 5' 中检出率不稳定，建议联合 `SELL/CCR7` 与 `-GZMK/-MKI67` 反向门控[r1]。
- **年龄是混杂因子**: 重症组中老年患者富集，因此「COVID-19 中该簇减少」与「年龄相关减少」难以完全解耦；论文以协变量校正缓解但未消除[r1]。
- **百分比 ≠ 绝对计数**: 该簇比例的下降部分来自 B 细胞与浆细胞比例膨胀造成的分母效应[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 谱系共性门控见 [[cd8_t_cell]]。
- 年龄–TCR 多样性负相关在多个簇中重复出现（本簇 R=−0.50；[[mait_cell_trav1_2_slc4a10_gzmk]] R=−0.54；`T_CD8_c05-ZNF683` R=−0.31），提示为系统性趋势。