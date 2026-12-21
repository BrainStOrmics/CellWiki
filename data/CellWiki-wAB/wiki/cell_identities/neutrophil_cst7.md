---
id: neutrophil_cst7
type: cell_identity
granularity: cell_state
title: CST7+ Neutrophil
aliases: [Neu_c3-CST7, CST7+ PMN, COVID-19 neutrophil cluster 3]
cl_id: CL:0000775
parent: neutrophil
confused_with: [neutrophil, mono_cd14_il1b_cytokine_storm, macrophage]
core_signature:
  rna:
    pos: [CST7, CXCL8, TNFSF13B, FTH1, CXCL16, OSM, VEGFA]
    neg: [HLA-DRA]
---

# CST7+ Neutrophil

> COVID-19 队列中最大的 PBMC 中性粒细胞簇；`CST7+`，在肺部呈促炎表型（`CXCL8/TNFSF13B/OSM/VEGFA` 高），并与年龄、严重度及病程阶段相关。

## Contexts

### Homo sapiens · PBMC (COVID-19 / age- and severity-associated)
- **RNA** (`10x 5' scRNA`): +CST7[r1]；簇标签 `Neu_c3-CST7`，为 PBMC 中性粒细胞中**细胞数最多**的簇[r1]
- **Frequency** (`ANOVA, 协变量校正`): 重症进展期升高；**校正技术协变量（fresh vs frozen、发病天数）后仍与年龄、严重度、疾病阶段显著相关**[r1]
- **Systemic inflammation**: 重症进展期细胞内部 `S100A8`/`S100A9` 显著上调（系统性信号，作者归因于巨核细胞/单核细胞来源）[r1]

### Homo sapiens · BALF (COVID-19 / severe)
- **RNA** (`10x 5' scRNA`): 肺部中性粒细胞为 BALF 中**唯一**双阳性（cytokine score + `HALLMARK_INFLAMMATORY_RESPONSE`，单尾 Mann-Whitney p<0.0001）的粒细胞群；特异上调 `TNFSF13B`、`CXCL8`、`FTH1`、`CXCL16`、`OSM`、`VEGFA`[r1]（评分口径见 [[covid_cytokine_storm_scores]]）
- **Viral RNA**: BALF 中性粒细胞中可检出 SARS-CoV-2 病毒 RNA，且病毒负荷与 `BSG`(CD147) 表达正相关（R≈0.2）[r1]（检测口径见 [[covid_viral_rna_cell_detection]]）
- **Spatial niche** (`CSOmap`): 病毒阳性鳞状上皮细胞在重症中与中性粒细胞互作增强——`ANXA1–FPR1` 占病毒+鳞状–中性粒细胞互作对的 30.69%，`S100A9–TLR4` 24.45%，`S100A8–TLR4` 6.41%[r1]
- **Reciprocal enrichment**: 与病毒+鳞状细胞互作潜能最高的免疫细胞本身也更常为病毒 RNA+（病毒+ 中性粒细胞互作评分中位 29 vs 2）[r1]

## Distinguishing

- **vs [[neutrophil]]（基线）**: 保留 `CSF3R/FCGR3B/CXCR2/S100A8/S100A9` 门控，额外高表达 `CST7` 与呼吸道炎性细胞因子模块[r1]。
- **vs [[mono_cd14_il1b_cytokine_storm]]**: 单核细胞簇为 `+CD14/+LYZ/+CCL3`，中性粒细胞为 `+CST7/+CXCL8/+FCGR3B` 且 `HLA-DRA-`[r1]。
- **vs [[macrophage]]**: 肺泡巨噬细胞 `+C1QA/+MARCO/+CD163`；中性粒细胞缺如且 `FCGR3B+`[r1]。

## Annotation Pitfalls

- **PBMC 中的中性粒细胞易漏检**: 中性粒细胞 RNA 含量低、RNase 活性高，严格 `min_genes` 过滤会删除该簇[r1]；`Neu_c3-CST7` 之所以为「最大簇」，与数据集采用较宽松的 UMI/基因阈值有关。
- **病毒 RNA 阴性不能排除感染**: 本数据集病毒 RNA 检出率极低（`N` 基因最高约 6%），且 5' 与 3' 文库检出率不同[r1]。
- **不要用比例下降反推绝对数量**: 重症 PBMC 总体细胞组成剧变（B 细胞升、T/DC 降），簇比例需结合总细胞数解读[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 本页为该簇特异的跨模态记录；谱系共性门控见 [[neutrophil]]。
- `BSG`(CD147)/`TFRC` 与病毒负荷的相关为跨细胞类型趋势，相关系数中等（R≈0.2–0.66），不宜作单细胞水平的感染判据。