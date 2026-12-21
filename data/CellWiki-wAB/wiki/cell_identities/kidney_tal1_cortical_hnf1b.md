---
id: kidney_tal1_cortical_hnf1b
type: cell_identity
granularity: cell_type
title: TAL1 — Cortical-Type Thick Ascending Limb Cell (UMOD+ SLC12A1+ CLDN16+ KCNJ10+ PTH1R+; HNF1B motif-enriched)
aliases: [TAL1, Cortical thick ascending limb, cTAL, TAL1 cortical type, Macula-densa-associated TAL, HNF1B-enriched TAL]
cl_id: CL:0002306
parent: kidney_loop_of_henle_slc12a1
confused_with: [kidney_tal2_medullary_cldn10_esrrb, kidney_dct_slc12a3_wnk, kidney_ascending_thin_limb_atl]
core_signature:
  rna:
    pos: [UMOD, SLC12A1, CLDN16, KCNJ10, PTH1R]
    neg: [SLC12A3, AQP2, SLC17A3]
  chromatin:
    motifs: [HNF1B]
---

# TAL1 — Cortical-Type Thick Ascending Limb Cell (HNF1B motif-enriched)

> 髓袢升支粗段（TAL）的**皮质型**亚群：`UMOD`⁺ `SLC12A1`⁺ `CLDN16`⁺，并携带 `KCNJ10`⁺ 与 `PTH1R`⁺[r1]。与**髓质型**的 [[kidney_tal2_medullary_cldn10_esrrb]] 构成 TAL 内部的节段二分；其染色质层判别轴是 **`HNF1B` motif 富集**（对侧 TAL2 为 `ESRRB` motif 富集）[r1]。`KCNJ10`/`PTH1R` 在 `UMOD`⁺ 细胞内部呈**镶嵌（mosaic）**表达，由免疫组化确认，与**致密斑相关**的异质性一致[r1]。

## Contexts

### Homo sapiens · Kidney (healthy adult cortex)
- **RNA** (`snRNA`, 10x 5′ v2 + pre-mRNA GTF; 5 健康供体, 19,985 核): +UMOD[r1], +SLC12A1[r1], +CLDN16[r1], +KCNJ10[r1], +PTH1R[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 核, 214,890 peaks; chromVAR JASPAR2018): **`HNF1B` motif 富集**为本亚群的可及性判别轴[r1] —— 对侧 TAL2 为 `ESRRB` motif 富集
- **Protein / 原位** (`IHC`): `UMOD`⁺ 细胞中 `KCNJ10` 与 `PTH1R` 呈**镶嵌阳性**（非全群阳性），提示 TAL1 内部仍存在致密斑相关异质性[r1]
- **Hierarchical resolution** (`snATAC` + `snRNA` 联合): TAL 区室被分为 **TAL1（皮质型）** 与 **TAL2（髓质型）** 两支，二者共用 `UMOD`/`SLC12A1` 泛 TAL 门控而由染色质 motif 轴分开[r1] → 见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]
- **Validation gap** (`ChIP`): 无可用的 TAL 细胞系（啮齿类 mTAL 系在培养中丢失成熟特征），故本页 motif 层结论**未经 ChIP 验证**，仅有 chromVAR motif 活性[r1]
- **Sample scope**: 仅**皮质**（5 例健康供体 50–62 岁）；TAL1 的「皮质型」定性基于其皮质内回收[r1]

## Distinguishing

- **vs [[kidney_tal2_medullary_cldn10_esrrb]]**: 决定性判别轴是**染色质 motif** —— 本页 `HNF1B` motif 富集，TAL2 为 `ESRRB`（孤儿核受体）motif 富集[r1]；表达层辅助轴为 `CLDN10`（TAL2 高）与本页的 `KCNJ10`/`PTH1R` 组合。**不得**仅凭 `UMOD`/`SLC12A1` 区分（两者共有）。
- **vs [[kidney_loop_of_henle_slc12a1]]**: 上级页源自小鼠全肾 scRNA-seq（`Slc12a1` 单一门控），**未**做皮质型/髓质型拆分；本页是同一解剖节段在人源中由 snATAC 解析出的亚型。跨物种对齐未做，不得把 TAL1 当作小鼠 TAL 的同义名[r1]。
- **vs [[kidney_dct_slc12a3_wnk]]**: 相邻节段但判别轴互斥 —— TAL `SLC12A1`⁺/`SLC12A3`⁻，DCT `SLC12A3`⁺/`SLC12A1`⁻[r1]。
- **vs [[kidney_ascending_thin_limb_atl]]**: ATL 为**细段**升支，不表达 `UMOD`/`SLC12A1` 的粗段程序；两者在髓袢内解剖相邻但分子门控不同[r1]。
- **`KCNJ10`/`PTH1R` 不能作全群门控**: IHC 显示二者在 `UMOD`⁺ 中为**镶嵌**分布[r1] ⇒ 单细胞数据里的 `KCNJ10-`/`PTH1R-` 细胞**不可**据此排除 TAL1。

## References

- [r1] Muto, Y., Wilson, P. C., Wu, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **命名去除论文前缀**：原论文簇标签 `TAL1` 已收入 `aliases`；跨论文通用名取「cortical thick ascending limb (cTAL)」。
- **`core_signature` 忠实度**：5 个 `pos` 项与 `HNF1B` motif 均在正文 [r1] 有引用支撑；`neg` 项来自节段 marker 互斥（邻段 DCT/集合管/PT）。
- **粒度**：`granularity: cell_type`（作者以独立簇发布 TAL1/TAL2，而非簇内亚聚类）；`cl_id: CL:0002306` 为**本体层级借用**（thick ascending limb），不表示存在 TAL1 专属 CL 术语。
- **技术 caveat（作者自陈）**：① 无 TAL 细胞系可做 ChIP，mRNA 层 motif 结论仅由 chromVAR 支撑；② **仅皮质取材** ⇒ TAL1 的「皮质型」是取样范围内的观察，髓质 TAL 未被独立采样；③ 稀有细胞类型的开峰功效受限；④ 供体 n=5。
- **相关页**：[[muto2021_adult_human_kidney_snrna_snatac]]（图谱 context）· [[kidney_tal2_medullary_cldn10_esrrb]]（对侧亚型）· [[steroid_receptor_motif_activity_discordance_nr3c1_nr3c2]]（motif–表达解耦的同类陷阱）