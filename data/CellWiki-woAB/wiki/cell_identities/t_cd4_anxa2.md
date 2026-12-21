---
id: t_cd4_anxa2
type: cell_identity
granularity: cell_state
title: ANXA2+ CD4+ T Cell
aliases: [T_CD4_c04-ANXA2, ANXA2+ CD4 T cell]
cl_id: CL:0000624
parent: cd4_t_cell
confused_with: [cd4_t_cell, t_cd8_naive_lef1, t_cd8_proliferative_mki67_gzmk]
core_signature:
  rna:
    pos: [ANXA2, CD4, CD3D]
    neg: [CD8A, CD8B, FOXP3]
---

# ANXA2+ CD4+ T Cell

> `ANXA2+` CD4 常规 T 细胞亚群（`T_CD4_c04-ANXA2`）：**增殖性 CD4 细胞的主要来源**，重症进展期减少，频率存在性别差异。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe progression)
- **RNA** (`10x 5' scRNA`): +ANXA2[r1]；簇标签 `T_CD4_c04-ANXA2`，`CD4+` `CD8-` 且不表现 Treg 程序[r1]
- **Frequency**: COVID-19 中减少，**重症进展期减幅最大**；作者将其列为「增殖性 CD4+ T 细胞的主要来源」，其减少对应重症期增殖性 CD4 状态（`T_CD4_c13-MKI67-CCL5^low` / `c14-MKI67-CCL5^high`）的重新分布[r1]
- **Sex association** (`one-sided Wilcoxon`): 女性显著高于男性——**女性中位 0.47 vs 男性 0.28, p=0.019**[r1]
- **Age association**: 未见与本簇特异关联的年龄-细胞因子报告；年龄相关细胞因子分析主要见于 `Mono_c1`（`CXCL8`）与 [[t_cd8_tnf_ifng]]（`IFNG`）[r1]
- **Not hyper-inflammatory**: 未进入双阳性或 cytokine-score-only 名单；同论文中 CD4 侧的双阳性亚型为 `T_CD4_c08-GZMK-FOS^high`（口径见 [[covid_cytokine_storm_scores]]）[r1]

## Distinguishing

- **vs [[cd4_t_cell]]（基线）**: 保留 `CD4/CD3D` 门控，叠加 `+ANXA2` 且 `-CD8A/-CD8B`[r1]。
- **vs [[t_cd8_naive_lef1]]**: 后者 `CD8+ LEF1+`，本簇 `CD4+ ANXA2+`[r1]。
- **vs [[t_cd8_proliferative_mki67_gzmk]]**: 增殖模块 `MKI67/STMN1/HMGB2` 属于增殖状态簇；本簇本身为静息 `ANXA2+` CD4，是其**来源**而非增殖态本身[r1]。
- **Treg 排除**: 本簇不属 Treg（`-FOXP3`，见 [[cd4_treg]]）。

## Annotation Pitfalls

- **性别分析采用单侧检验**: 性别差异仅用 one-sided Wilcoxon 检验（p=0.019），且未报告多重检验校正；效应量（0.47 vs 0.28）虽明确，但结论强度弱于双侧检验结果[r1]。
- **`ANXA2` 非 CD4 特异**: `ANXA2` 在单核/上皮/鳞状细胞中亦高表达；在 PBMC 短读长数据中，需依赖 `CD4/CD3D` 与 `-CD8A/-CD8B` 先锁定 T 谱系再判读 `ANXA2`[r1]。
- **`CD4` dropout**: 10x 5' 中 `CD4` 转录本缺失率较高，仅凭 `CD4` 计数会低估本簇（见 [[cd4_t_cell]] 的注释建议）[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 谱系共性门控见 [[cd4_t_cell]]。
- 论文另报告的 CD4 侧性别相关簇为 `T_CD4_c08-GZMK-FOS^high`（F 3.8 vs M 3.5, p=0.0465），与本簇的性别差异一并构成「女性 CD4 组成偏高」的模式。