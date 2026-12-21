---
id: megakaryocyte
type: cell_identity
granularity: cell_type
title: Megakaryocyte
aliases: [Mega, PBMC megakaryocyte, Platelet-producing megakaryocyte, Megakaryocytic cell]
cl_id: CL:0000556
parent: myeloid_cell
confused_with: [monocyte, platelet, plasma_cell]
core_signature:
  rna:
    pos: [PPBP, PF4, PF4V1, TGFB1, TNFSF4, PDGFA, FTH1, IL1B]
    neg: [CD3E, MS4A1]
  protein:
    pos: [CD41, CD42B]
    neg: [CD3]
---

# Megakaryocyte

> 骨髓谱系多倍体巨核细胞，在外周血 scRNA-seq 中以 `PPBP/PF4` 血小板 α 颗粒基因为标志；在重症 COVID-19 中作为 `IL1B` 细胞因子风暴供体显著扩增。

## Contexts

### Homo sapiens · PBMC (healthy control)
- **RNA** (`scRNA`): +PPBP[r1], +PF4[r1], +PF4V1[r1], +PDGFA[r1], +TGFB1[r1], +TNFSF4[r1], +FTH1[r1], -CD3E[r1], -MS4A1[r1]
- **基线**: 健康/对照样本中 `PPBP` 表达水平高于 COVID-19 患者（见下方 Δ）[r1]

### Homo sapiens · PBMC (COVID-19 / severe progression)
- **RNA** (`scRNA`): *inherits PBMC (healthy control)* + lo:PPBP[r1], +IL1B[r1]
- **Δ abundance**: 重症进展期升高，中位数约 2%，最高约 15%[r1]
- **Δ expression polarity**: `PPBP` 相对健康对照 **DECREASED**（作者解释为活化后功能丧失 / loss of function after activation），且与年龄无关（p > 0.7）[r1]
- **Module score** (`Seurat AddModuleScore`): prog:cytokine_score+[r1], prog:inflammatory_score+[r1]（双阳性，p < 0.0001；见 [[covid_cytokine_storm_scores]]）[r1]
- **Interaction** (`CSOmap` 2D 伪空间): `IL1B` → 单核/巨噬 `IL1R2` 评分 **9.2–25.0**，为 PBMC 内部最高区间（PBMC 内部相互作用整体远低于 BALF，本轴为唯一例外）[r1]
- **患者分层**: 与 `Mono_c1` 联合分层（>0.5 标度化富集比）：neither 42.1%、Mono 34.2%、both 15.8%、Mega 7.9%；Mega 或 Mono_c1 富集者的细胞因子/炎症评分显著更高[r1]

### Homo sapiens · PBMC (COVID-19 / convalescence)
- **Δ abundance**: 恢复期重度中 Mega 富集比例回落到低水平（进展期-重度为高、恢复期-重度为低）[r1]

## Distinguishing

- **vs [[monocyte]]**：两者在 PBMC 中均可高表达 `S100A8/S100A9` 并同为双炎症评分阳性，但 Mega 以 `+PPBP/PF4/PF4V1` 定义，且 `-C1QA`、`-CD14`（相对低）[r1]。
- **vs [[plasma_cell]]**：均有强分泌/内质网程序，但 Mega 为 `PPBP/PF4/TGFB1/TNFSF4` 血小板 α 颗粒轴，非 Ig 转录轴[r1]。
- **vs 血小板（platelet）**：PBMC 制备中的血小板污染通常仅带 `PPBP/PF4` 而无核转录组复杂度；本簇为完整细胞（含 `TGFB1/TNFSF4/PDGFA` 与 `IL1B` 调控表达），不宜按污染剔除[r1]。

## Annotation Pitfalls

- **`PPBP` 下降 ≠ 簇缺失**：重症期该簇**比例上升**但 `PPBP` 表达**下降**；若按 `PPBP` 阈值做簇筛选，会把活化后低表达 `PPBP` 的 Mega 错判为血小板碎片或杂质[r1]。
- **不可用年龄解释功能丧失**：`PPBP` 下降与年龄无关（p > 0.7），与 `Mono_c1`/`Mono_c2`/`Mono_c3` 的年龄相关比例变化需区分开[r1]。
- **血小板–白细胞黏附污染**：Mega 相关 `PPBP/PF4` 可造成 [[ambient_rna_contamination]]，反向污染其他 PBMC 簇的 `PPBP` 计数[r1]。
- **新鲜/冷冻与处理批次**：簇比例受新鲜 vs 冷冻处理影响，须同批比较（Fig S3D–G）[r1]。

## References

- [r1] Ren, X., Wen, W., Fan, X., Hou, W., Su, B., Cai, P., ... & Cao, Z. (2021). COVID-19 immune features revealed by a large-scale single-cell transcriptome atlas. Cell, 184(7), 1895-1913. 10.1016/j.cell.2021.01.053 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **系统性炎症贡献**：`S100A8/S100A9` 在重症进展期几乎所有 BALF/PBMC 簇中升高，作者主要归因于 **Mega 与单核细胞**（含 [[mono_cd14_il1b_cytokine_storm]]）[r1]。
- **肺–血串扰**：Mega 侧输出 `TGFB1 / TNFSF4 / PF4 / FTH1`，并表达 `KCNA3` 作为 `IL16` 受体侧（来自 [[mono_cd14_hladpb1]]）[r1]。
- **系统性验证**：配对血浆中 `IL-6`、`TNF`、`IL1B`、`CCL3` 在重度组升高，与 Mega/单核来源细胞因子一致[r1]。
- 本页 `granularity` 记为 `cell_type`：`CL:0000556` 在健康外周血亦可检出，非疾病诱导专属状态。