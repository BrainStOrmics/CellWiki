---
id: cs7_endoderm_de1_proliferative_caudal
type: cell_identity
granularity: cell_type
title: Definitive Endoderm 1 (DE1) — More Proliferative, Caudal-Enriched CS7 Definitive Endoderm
aliases: [DE1, Definitive endoderm 1, CS7 DE1, DE1 (Tyser 2021)]
cl_id: CL:0002323
parent: definitive_endoderm_mixl1_primitive_streak
confused_with: [cs7_endoderm_de2_anterior_hhex_otx2_cer1, cs7_yolk_sac_endoderm_gjb1, cs7_hypoblast_endoderm]
core_signature:
  rna:
    pos: [TBXT, CDH1]
    neg: [HHEX, OTX2, CER1, SHISA2]
---

# Definitive Endoderm 1 (DE1)

> CS7 人类胚胎**四段内胚层分割（Hypoblast · YSE · DE1 · DE2）**中的 **DE1**：与 DE2 的判别轴是**细胞周期相位分布（更高增殖）**与**caudal 来源**，而非一组 anterior 标记。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): 内胚层簇；与 DE2 的判别**主要沿细胞周期相位分布**（DE1 **更增殖**）[r1]
- **解剖区来源**: DE1 与 DE2 **大部分来自 caudal 区** → 「caudal 来源」是本文全部空间推断的前提（区域标签为单细胞元数据）[r1]
- **无 anterior 高端标记**: `HHEX`/`OTX2`/`SHISA2`/`CER1` 的升高是 **DE2** 的定义特征，DE1 侧不以此为门控（见 [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]]）[r1]
- **Isoform 层差异**: 内胚层簇之间存在**isoform 级差异**（例：`APOA2`、`TTR`）——Smart-seq2 全长数据的独有读出[r1]
- **肠内胚层标记**: 该阶段 gut endoderm markers 仅**有限表达** → 不能用成熟肠内胚层 panel 判 DE1/DE2[r1]
- **跨物种**: 与 **小鼠 E7.25 DE** 参考比对；小鼠 E7.0 HCR 验证了 `Gjb1`（YSE）与 `Cer1`/`Hhex`（anterior embryonic endoderm），n=4[r1]
- **Spatial** (`regional metadata`, 非原位成像): caudal-enriched[r1]

## Distinguishing

- **vs [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]]**（核心对照）: DE2 = **anterior definitive endoderm**，`HHEX+ OTX2+ SHISA2+ CER1+` 升高；DE1 与该 panel 不呈升高，判别靠**增殖度（细胞周期相位）+ caudal 来源**[r1]。**注意**：两群**均为 caudal 盘来源**——「anterior 身份」不是靠取材位置，而是靠转录组，这是一个**空间元数据依赖**的判定[r1]。
- **vs [[cs7_yolk_sac_endoderm_gjb1]]**: YSE 为**胚外**内胚层，`Gjb1`（小鼠 E7.0 HCR 验证）；DE1/DE2 为**胚胎**内胚层[r1]。
- **vs [[cs7_hypoblast_endoderm]]**: Hypoblast 为**原始**胚外内胚层亚簇，属同一四分割的另一段[r1]。
- **vs 下游 gut 内胚层**: 本阶段 gut endoderm 标记仅有限表达，不得以 mature gut panel 反推 DE1[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **门控的非 marker 性（重要陷阱）**: 本文对 DE1 vs DE2 的判别**部分依赖细胞周期相位分布与区域来源**，而非纯转录 marker 极性 → 在只有表达矩阵、没有区域标签的外部数据上，**无法**照搬 DE1/DE2 划分。
- **`parent` 说明**: 挂接 [[definitive_endoderm_mixl1_primitive_streak]]（`CL:0002323` 的既有人类内胚层锚点）；本页为 CS7 该锚点的**增殖型/caudal 偏倚子状态**，两者非等价。
- **Isoform 层的价值**: `APOA2`/`TTR` 的 isoform 差异是 droplet 平台无法看到的读出；引用时须标明其层（isoform，非基因级）[r1]。
- **n = 1 caveat**: 单枚 CS7 胚胎；作者自陈泛化受限[r1]。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无冲突，未登记 `contradictions.md`。
- Related: [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]], [[cs7_yolk_sac_endoderm_gjb1]], [[cs7_hypoblast_endoderm]], [[cs7_primitive_streak_tbxt_snai1]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]