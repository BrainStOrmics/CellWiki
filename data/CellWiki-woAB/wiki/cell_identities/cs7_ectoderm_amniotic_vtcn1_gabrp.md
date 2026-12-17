---
id: cs7_ectoderm_amniotic_vtcn1_gabrp
type: cell_identity
granularity: cell_type
title: CS7 Amniotic Ectoderm — VTCN1-hi GABRP-hi (DLX5+ TFAP2A+ GATA3+ rostral boundary/amnion program)
aliases: [Amniotic ectoderm, CS7 amniotic ectoderm, amniotic ectoderm (Tyser 2021), VTCN1-hi GABRP-hi ectoderm]
cl_id: CL:0000066
parent: epithelial_cell
confused_with: [cs7_non_neural_ectoderm_embryonic, cs7_epiblast_primed_pluripotent, cs7_primitive_streak_tbxt_snai1]
core_signature:
  rna:
    pos: [VTCN1, GABRP, DLX5, TFAP2A, GATA3]
    neg: [SOX1, SOX3, PAX6, TUBB3, OLIG2, NEUROD1]
---

# CS7 Amniotic Ectoderm — VTCN1-hi GABRP-hi

> CS7 人类胚胎 ectoderm 的**两个亚簇之一**：共享 `DLX5+ TFAP2A+ GATA3+`  rostral boundary/amnion 程序，并以 **`VTCN1-hi`、`GABRP-hi`** 区别于 embryonic non-neural ectoderm。

## Contexts

### Homo sapiens · Embryonic disc / amnion (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): hi:VTCN1[r1], hi:GABRP[r1], +DLX5[r1], +TFAP2A[r1], +GATA3[r1]
- **神经规范阴性（关键硬边界）**: `SOX1`、`SOX3`、`PAX6`、`TUBB3`、`OLIG2`、`NEUROD1` 不可检出或极低；**整篇数据中不存在 `SOX3/PAX6/TUBB3` 组合阳性细胞** → **CS7 时人类神经规范尚未启动**[r1]
- **解剖区来源**: 胚胎盘显微切割为 yolk sac / rostral / caudal 三区；ectoderm 簇与 **rostral** 区（神经板边界/羊膜）关联[r1]
- **Spatial** (`regional metadata`, 非原位成像): rostral-enriched；本文无原位成像验证[r1]

## Distinguishing

- **vs [[cs7_non_neural_ectoderm_embryonic]]**（核心对照）: 两簇**共用** `DLX5/TFAP2A/GATA3`；本页靠 **`VTCN1-hi` + `GABRP-hi`** 与 embryonic NNE 区分；NNE 则被读作「rostral 神经板边界的 embryonic NNE，或**未成熟**羊膜」[r1]。**不得**仅凭 `DLX5+ TFAP2A+ GATA3+` 判羊膜来源。
- **vs [[cs7_epiblast_primed_pluripotent]]**: epiblast 为 `POU5F1/NANOG/SOX2` 多能模块阳性，本页为多能模块退出后的 ectoderm[r1]。
- **vs 神经外胚层 / [[neuroepithelial_early_embryo]]**: 本页 `-SOX1 -SOX3 -PAX6 -TUBB3 -OLIG2 -NEUROD1`；把 `DLX5+` 读成「神经板」是过度解读——`DLX5/TFAP2A/GATA3` 在本文被读作 rostral boundary **或** amnion 的共同程序[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **命名注意**: `VTCN1`（B7-H4）与 `GABRP` 在本文是**羊膜 ectoderm 的判别基因**；不要把 `GABRP` 的肿瘤/导管语境（如胰腺 NI 中间态）搬作本页注释[r1]。
- **神经规范的阴性结果的价值**: 「不存在 `SOX3/PAX6/TUBB3` 三联阳性细胞」是人类 neurulation 时程建模的**硬边界条件**——CS7 之前不应期许神经规范[r1]。
- **n = 1 caveat**: 单枚 CS7 胚胎；作者提示泛化受限，且盘状几何 vs 小鼠 egg cylinder 差异是混杂[r1]。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无冲突，未登记 `contradictions.md`。
- Related: [[cs7_non_neural_ectoderm_embryonic]], [[cs7_epiblast_primed_pluripotent]], [[cs7_primitive_streak_tbxt_snai1]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]