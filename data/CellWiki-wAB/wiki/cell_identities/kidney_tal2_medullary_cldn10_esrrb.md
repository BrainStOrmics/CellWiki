---
id: kidney_tal2_medullary_cldn10_esrrb
type: cell_identity
granularity: cell_type
title: TAL2 — Medullary-Type Thick Ascending Limb Cell (CLDN10+; ESRRB motif-enriched)
aliases: [TAL2, Medullary thick ascending limb, mTAL, TAL2 medullary type, CLDN10-high TAL, ESRRB-enriched TAL]
cl_id: CL:0002306
parent: kidney_loop_of_henle_slc12a1
confused_with: [kidney_tal1_cortical_hnf1b, kidney_ascending_thin_limb_atl, kidney_dct_slc12a3_wnk]
core_signature:
  rna:
    pos: [CLDN10, UMOD, SLC12A1]
    neg: [SLC12A3, AQP2, SLC17A3]
  chromatin:
    motifs: [ESRRB]
---

# TAL2 — Medullary-Type Thick Ascending Limb Cell (CLDN10+; ESRRB motif-enriched)

> 髓袢升支粗段（TAL）的**髓质型**亚群：以 `CLDN10` 高表达为表达层标志，与 [[kidney_tal1_cortical_hnf1b]] 共用 `UMOD`/`SLC12A1` 泛 TAL 门控[r1]。染色质层判别轴为 **`ESRRB`（孤儿核受体）motif 富集**，与 TAL1 的 `HNF1B` motif 富集形成对照 —— 即 **TAL 异质性由两条不同的 TF motif 轴分层解析**（hierarchical resolution）[r1]。

## Contexts

### Homo sapiens · Kidney (healthy adult cortex)
- **RNA** (`snRNA`, 10x 5′ v2 + pre-mRNA GTF; 5 健康供体, 19,985 核): +CLDN10[r1]（本亚群表达层判别基因）; 泛 TAL 保留 +UMOD[r1], +SLC12A1[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 核, 214,890 peaks; chromVAR JASPAR2018): **`ESRRB`（orphan nuclear receptor）motif 富集**为本亚群的可及性判别轴，与 TAL1 的 `HNF1B` motif 相对[r1]
- **Hierarchical resolution** (`snATAC` + `snRNA` 联合): TAL 区室分为 TAL1（皮质型，`HNF1B` motif）/ TAL2（髓质型，`ESRRB` motif）两支[r1] → 见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]
- **Sampling caveat（关键）**: 本图谱**仅取皮质**（无髓质）—— TAL2 的「髓质型」定性建立在**皮质内/皮质邻接取样**回收到的信号之上；**髓质本体未被独立采样**，故不得把本页的 `CLDN10` 阳性率或细胞比例读作「髓质 TAL 的真实构成」[r1]
- **Validation gap** (`ChIP`): 无可用 TAL 细胞系（啮齿类 mTAL 系在培养中丢失成熟特征），`ESRRB` motif 结论仅为 chromVAR 层证据，无 ChIP[r1]

## Distinguishing

- **vs [[kidney_tal1_cortical_hnf1b]]**: 判别轴是**染色质 motif** —— 本页 `ESRRB` motif 富集，TAL1 为 `HNF1B` motif 富集[r1]；表达层辅助轴为 `CLDN10`（本页高）与 TAL1 侧的 `KCNJ10`/`PTH1R`。**`UMOD`/`SLC12A1` 为共有门控，不可用于区分**。
- **vs [[kidney_ascending_thin_limb_atl]]**: ATL 为**细段**升支（thin limb），不携带粗段的 `UMOD`/`SLC12A1` 程序[r1]。
- **vs [[kidney_dct_slc12a3_wnk]]**: 相邻节段，`SLC12A1`⁺/`SLC12A3`⁻ 对 DCT 反相[r1]。
- **`CLDN10` 的旁系陷阱**: `CLDN10` 与 TAL1 页的 `CLDN16` 同属 claudin 家族、条目名相近；二者**不是**可互换的节段门控 —— `CLDN16` 在本图谱用于 TAL1 侧，`CLDN10` 用于 TAL2 侧[r1]。跨页引用时须写全基因名，禁止简写为「claudin」。
- **mTAL/cTAL 术语不可直接搬运**: 「medullary type」为本图谱在人源皮质样本中的标注，不等同于小鼠/啮齿类解剖学 mTAL 界定的细胞类型；跨物种搬运 `CLDN10` 门控前须回到各自物种的原始定义。

## References

- [r1] Muto, Y., Wilson, P. C., Wu, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **命名去除论文前缀**：原论文簇标签 `TAL2` 已收入 `aliases`；跨论文通用名取「medullary thick ascending limb (mTAL)」。
- **`core_signature` 忠实度**：`CLDN10`、`UMOD`、`SLC12A1` 与 `ESRRB` motif 均在正文 [r1] 有引用支撑；`neg` 项来自节段 marker 互斥。
- **粒度**：`granularity: cell_type`（作者以独立簇发布）；`cl_id: CL:0002306` 为**本体层级借用**，不表示 TAL2 专属 CL 术语。
- **技术 caveat（作者自陈）**：① **皮质仅取** —— 本页「髓质型」为皮质内推断，是最需要谨慎的一条；② 无 TAL 细胞系 ⇒ 无 ChIP；③ 稀有细胞类型开峰功效受限；④ 供体 n=5、无病态 snATAC。
- **相关页**：[[muto2021_adult_human_kidney_snrna_snatac]]（图谱 context）· [[kidney_tal1_cortical_hnf1b]]（对侧亚型）· [[kidney_loop_of_henle_slc12a1]]（小鼠 TAL 上级页）