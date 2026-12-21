---
id: b_plasmablast_mki67
type: cell_identity
granularity: cell_state
title: MKI67+ Plasmablast
aliases: [B_c06-MKI67, B_c06, MKI67 plasmablast, Proliferative plasmablast]
cl_id: CL:0000980
parent: plasma_cell
confused_with: [b_plasma_mzb1_xbp1, b_memory_cd27_aim2, plasma_cell]
core_signature:
  rna:
    pos: [MKI67, STMN1, HMGB2, MZB1, XBP1]
    neg: [MS4A1, CD27]
  protein:
    pos: [CD38, CD27]
    neg: [CD20]
---

# MKI67+ Plasmablast

> 增殖态抗体分泌细胞（plasmablast），以 `MKI67` 高表达与细胞周期基因为核心门控；在重症 COVID-19 外周血中比例升高，与成熟浆细胞共享多数 BCR 克隆型。

## Contexts

### Homo sapiens · PBMC (COVID-19 / severe)
- **RNA** (`scRNA`): hi:MKI67[r1], +STMN1[r1], +HMGB2[r1], +MZB1[r1], +XBP1[r1], -MS4A1[r1]
- **Δ abundance**: 重症 PBMC 中升高（elevated）[r1]
- **Clonal relation** (`BCR`): 与 [[b_plasma_mzb1_xbp1]] 共享**大部分 BCR 克隆型**，支持同一克隆的增殖态→终末分泌态连续体[r1]

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **Δ abundance**: *inherits PBMC (COVID-19 / severe)*；B 区室整体扩张（见 Notes 中 B 细胞整体方向）[r1]

## Distinguishing

- **vs [[b_plasma_mzb1_xbp1]]**：本状态 `hi:MKI67/+STMN1/+HMGB2` 处于细胞周期；成熟浆细胞 `-MKI67` 且 `hi:XBP1/hi:PRDM1/hi:IRF4` 分泌程序更饱和[r1]。
- **vs [[b_memory_cd27_aim2]]**：记忆 B 保留 `+CD27/+CD80/+AIM2` 与 `MS4A1`；本状态已下调 `MS4A1` 并获得分泌/增殖程序[r1]。
- **vs 增殖性 T 细胞**：`MKI67` 为共享增殖标志，须联合 `MZB1/XBP1` 与 `-CD3E` 排除增殖 T 簇（如 `T_CD8_c10-MKI67-GZMK`、`T_CD4_c13-MKI67-CCL5^low`）[r1]。
- **CL 锚点差异**：本页用 `CL:0000980`（plasmablast），父级 `plasma_cell`（`CL:0000786`）为更通用的抗体分泌细胞锚点[r1]。

## Annotation Pitfalls

- **增殖簇普遍性混淆**：`MKI67` 高表达簇在 B、CD4、CD8 三系中均存在（`B_c06`、`T_CD4_c13/c14`、`T_CD8_c10/c11/c12`），注释必须结合谱系门控[r1]。
- **克隆阈值效应**：STARTRAC 状态转换仅在 >5 细胞的克隆中展示，小克隆的连续性与多样性结果有偏，不可外推到全 repertoire[r1]。
- **新鲜/冷冻处理**：处理方式影响簇基线比例，簇频率须同批内比较[r1]。
- **环境 Ig RNA**：强 Ig 转录造成 [[ambient_rna_contamination]]，非 B 簇的 Ig 计数虚高[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **BCR  repertoire 全局特征**：患者间克隆型共享极少（4 个克隆型 / 2 患者）；VDJ 使用与健康对照偏倚，随机森林 AUC 最高 0.85，top-20 判别组合含 14 个已验证中和抗体，偏向 `IGHV3-53`、`IGHV1`[r1]。
- **B 区室整体方向**：COVID-19 中 B 细胞整体比例升高，而 T 细胞与 DC 下降（lymphopenia）；NK 无显著变化[r1]。
- 本页 `granularity` 记为 `cell_state`：`parent: plasma_cell`；为同一分泌谱系的细胞周期活跃状态。