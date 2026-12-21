---
id: pdc_lilra4
type: cell_identity
granularity: cell_state
title: LILRA4+ Plasmacytoid Dendritic Cell
aliases: [DC_c4-LILRA4, pDC, LILRA4+ pDC, Plasmacytoid dendritic cell]
cl_id: CL:0000784
parent: dendritic_cell
confused_with: [dendritic_cell, b_plasma_mzb1_xbp1, mono_cd14_hladpb1]
core_signature:
  rna:
    pos: [LILRA4, IL3RA, GZMB, TCF4, IRF7]
    neg: [CD1C, CLEC9A, MS4A1]
---

# LILRA4+ Plasmacytoid Dendritic Cell

> 浆细胞样树突状细胞（pDC）：`LILRA4+ IL3RA(CD123)+ GZMB+ TCF4+`，冠状病毒感染中 I 型干扰素的主要来源，重症 COVID-19 中显著耗竭。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe progression & convalescence)
- **RNA** (`10x 5' scRNA`): +LILRA4[r1], +GZMB[r1], -CD1C[r1], -CLEC9A[r1]；簇标签为 `DC_c4-LILRA4`（64 簇方案中的 DC 簇之一）[r1]
- **Frequency** (`ANOVA, 协变量校正`): 在**重症进展期与重症恢复期均显著下降**，是 8 个 DC 簇中唯一稳定下调的簇；DC 整体在重症中减少（与 T 细胞共同构成淋巴细胞减少的一部分）[r1]
- **Robustness**: 下调方向不受样本处理方式（fresh vs frozen）与采样天数影响，校正技术协变量后仍成立[r1]
- **Systemic inflammation**: 与其他 PBMC 簇一致，重症进展期 `S100A8`/`S100A9` 在本簇内显著上调，作者归因于巨核细胞与单核细胞的系统性贡献而非 pDC 自身[r1]

### Homo sapiens · Multi-tissue Reference (normal)
- **RNA** (`scRNA/snRNA`): +LILRA4, +IL3RA, +GZMB, +TCF4, +IRF7; -CD1C, -CLEC9A（见 [[dendritic_cell]] 的 pDC 门控）

## Distinguishing

- **vs [[dendritic_cell]]（cDC2）**: cDC2 为 `+CD1C/+FCER1A/+CLEC10A`，pDC 为 `+LILRA4/+IL3RA/+GZMB/+TCF4` 且 `-CD1C`[r1]。
- **vs [[b_plasma_mzb1_xbp1]]**: 二者共享高 `GZMB`/ER 分泌程序，且在 `10x 3'` 中 Ig 转录本可造成 pDC 簇被浆细胞拖曳；用 `-MS4A1/-JCHAIN/-SDC1` 与 `+LILRA4/+IL3RA` 区分[r1]。
- **vs [[mono_cd14_hladpb1]]**: 单核细胞 `+CD14/+LYZ/+S100A8` 且 `LILRA4-`[r1]。

## Annotation Pitfalls

- **低频 + 高缺失**: pDC 在 PBMC 中占比本已极低（常 <1%），重症中进一步耗竭，簇水平统计量（ANOVA）容易受少量细胞的 UMIs 影响；比例下降不等价于绝对计数下降[r1]。
- **不建议与 cDC 合并**: 论文中 DC 被分为 4 个大簇，仅 `DC_c4-LILRA4` 呈稳定下调；合并为「DC 总体」会掩盖这一选择性耗竭信号[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Zhang, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. | year: 2021 | if: 45.5 | weight: 43

## Notes

- 平台：10x Genomics 5'（GEX + TCR/BCR）；数据编号 HRA001149；本页只承接肾外 PBMC 与呼吸道的 pDC 观察。
- 本页仅记录该簇在 COVID-19 队列中的行为与门控，不描述其抗病毒 I 型干扰素功能机制（文献未在本数据集中直接测量）。