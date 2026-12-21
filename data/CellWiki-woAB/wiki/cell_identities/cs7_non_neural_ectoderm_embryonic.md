---
id: cs7_non_neural_ectoderm_embryonic
type: cell_identity
granularity: cell_type
title: CS7 Non-Neural Ectoderm (NNE) — Embryonic NNE at Rostral Neural-Plate Boundary or Immature Amnion (DLX5+ TFAP2A+ GATA3+)
aliases: [Non-neural ectoderm, NNE, CS7 NNE, embryonic non-neural ectoderm, non-neural ectoderm (Tyser 2021)]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [cs7_ectoderm_amniotic_vtcn1_gabrp, cs7_epiblast_primed_pluripotent, neuroepithelial_early_embryo]
core_signature:
  rna:
    pos: [DLX5, TFAP2A, GATA3]
    neg: [VTCN1, GABRP, SOX1, SOX3, PAX6, TUBB3, NEUROD1]
---

# CS7 Non-Neural Ectoderm (NNE)

> CS7 人类胚胎 ectoderm 的**第二个亚簇**：`DLX5+ TFAP2A+ GATA3+` 的**胚胎源 non-neural ectoderm**，定位在**rostral 神经板边界**，或被读作**未成熟羊膜**；与 `VTCN1/GABRP-hi` 的 [[cs7_ectoderm_amniotic_vtcn1_gabrp]] 并列。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): +DLX5[r1], +TFAP2A[r1], +GATA3[r1]; `VTCN1`/`GABRP` 不呈 hi（与羊膜 ectoderm 的判别轴）[r1]
- **神经标记（阴性）**: `SOX1`、`SOX3`、`PAX6`、`TUBB3`、`OLIG2`、`NEUROD1` 不可检出或极低；**CS7 数据中无 `SOX3/PAX6/TUBB3` 组合阳性细胞**[r1]
- **解剖区来源**: 三区显微切割（yolk sac / rostral / caudal）中与 **rostral** 盘关联 → 支持「rostral 神经板边界」的定位读法[r1]
- **Spatial** (`regional metadata`, 非原位成像): rostral-enriched；本文无原位成像验证[r1]

## Distinguishing

- **vs [[cs7_ectoderm_amniotic_vtcn1_gabrp]]**（核心对照）: 两簇共用 `DLX5/TFAP2A/GATA3`；羊膜侧为 **`VTCN1-hi GABRP-hi`**，本页为 `VTCN1/GABRP` 不高。**禁止**只用 `DLX5+ TFAP2A+ GATA3+` 判羊膜 vs 胚胎 NNE[r1]。
- **vs [[cs7_epiblast_primed_pluripotent]]**: epiblast 保留 `POU5F1/NANOG/SOX2` 多能模块；本页为多能模块退出后的 ectoderm[r1]。
- **vs [[neuroepithelial_early_embryo]]**: 后者的门控是 `Fez1+ Sox3+ Pax6+ Pdzph1+`（神经上皮 stem 模块）；本页**全阴性**，即 CS7 尚不存在神经规范[r1]。
- **身份不确定性（作者自陈）**: 本簇既可能是**胚胎源 NNE（rostral 神经板边界）**，也可能是**未成熟羊膜**；本文未用原位证据在二者间定论[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **注释陷阱 — 「`DLX5+` = 神经板」不成立**: `DLX5/TFAP2A/GATA3` 在本文被明确读作 **rostral boundary 或 amnion 的共同程序**，而非神经板标志；把本簇当神经外胚层会与「CS7 无神经规范」的硬边界冲突[r1]。
- **`GATA3`/`TFAP2A` 不是羊膜专属**: 二者与 `DLX5` 在两簇间共享 → 判别须依赖 `VTCN1`/`GABRP` 极性[r1]。
- **n = 1 caveat**: 单枚 CS7 胚胎；盘状 vs egg cylinder 几何差异为混杂[r1]。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无冲突，未登记 `contradictions.md`。
- Related: [[cs7_ectoderm_amniotic_vtcn1_gabrp]], [[cs7_epiblast_primed_pluripotent]], [[cs7_primitive_streak_tbxt_snai1]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]