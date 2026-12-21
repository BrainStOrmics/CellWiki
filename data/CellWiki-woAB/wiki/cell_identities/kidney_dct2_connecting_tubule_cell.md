---
id: kidney_dct2_connecting_tubule_cell
type: cell_identity
granularity: cell_type
title: Distal Convoluted Tubule Type 2 (DCT2) and Connecting Tubule (CNT) Cells — Post-DCT1 Continuum to Principal Cell
aliases: [DCT2, CNT, Connecting tubule cell, Distal convoluted tubule type 2, Post-DCT1 distal nephron, DCT2/CNT (Muto 2021)]
cl_id: CL:0002305
parent: kidney_dct_slc12a3_wnk
confused_with: [kidney_dct_slc12a3_wnk, kidney_principal_cell_aqp2, kidney_loop_of_henle_slc12a1, kidney_intercalated_cell_atp6v1b1]
core_signature:
  rna:
    pos: [SLC12A3, CALB1, AQP2-lo]
    neg: [SLC12A1, UMOD, AQP2-hi]
  chromatin:
    motifs: [TFAP2B, ZBTB33, CREB3, E2F1]
---

# Distal Convoluted Tubule Type 2 (DCT2) and Connecting Tubule (CNT) Cells

> 远曲小管**后段（DCT2）**与**连接小管（CNT）**：位于 [[kidney_dct_slc12a3_wnk]]（DCT1）下游、[[kidney_principal_cell_aqp2]]（PC）上游的**过渡节段**。在成人人肾配对 snRNA-seq + snATAC-seq 图谱中，Monocle3 伪时序把 **DCT1 → DCT2 → CNT → PC** 排成一条**连续的远端肾单位分化轨迹**，而非彼此离散的类型[r1]。这一「连续谱」读法直接挑战既有小鼠图谱把 DCT 与 PC 记为两个互不相涉的独立簇的做法[r1]。

## Contexts

### Homo sapiens · Kidney (adult, healthy — paired snRNA-seq + snATAC-seq, cortex)
- **RNA** (`snRNA`, 10x 5′ v2, custom pre-mRNA GTF, GRCh38; 19,985 nuclei / 5 donors, ages 50–62): 远端肾单位侧检出 **DCT1、DCT2、CNT、PC** 四个簇，其中 DCT2 与 CNT 为**相邻的过渡簇**[r1]
- **Pseudo-time** (`Monocle3`): **DCT1 → DCT2 → CNT → PC** 作为一条**连续轨迹**重建；作者据此把远端肾单位后段读作**连续分化/过渡**而非离散类型[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 nuclei, 214,890 peaks; same donors): 沿该伪时序轴共检出 **24 个富集基序（motif）**，包括 `motif:TFAP2B`、`motif:ZBTB33`、`motif:CREB3`、`motif:E2F1`，以及 `motif:TFAP2A/C`、`motif:EGR1`、`motif:ZSCAN4`、`motif:STAT1`、`motif:STAT3`、`motif:KLF9`、`motif:NR2F2`、`motif:IRF1`[r1]
- **Shared regulatory feature（跨节段）**: `motif:TFAP2B` 的基序活性与**基因活性（Gene Activity Matrix）**在**髓袢升支（TAL）与 DCT 之间共享**，即 TFAP2B 是远端肾单位的一个**广谱而非节段特异**的调控特征[r1] → 见 [[kidney_tal1_cortical_hnf1b]]
- **Integration**: Harmony 批次校正 + Seurat label transfer（97% 置信阈值）+ Gene Activity Matrix（gene body + TSS 上游 2 kb）[r1] → 见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]
- **IRI/疾病 caveat**: 本图谱为**健康成人皮质、无疾病态 snATAC**；DST2/CNT 在损伤或 CKD 中的丰度变化**未在本文测定**[r1]
- **QC caveat（作者自陈）**: 稀有细胞类型的 peak calling 能力受限 —— DCT2/CNT 作为窄节段，其染色质结论应视为**簇级而非单基因级**证据[r1]

## Distinguishing

- **vs [[kidney_dct_slc12a3_wnk]]（DCT1 / DCT 总体）**: 同属 `SLC12A3+` 远端小管谱系，本页是其**下游过渡段**。区分轴为**伪时序位置**（DCT1 为轴起点）与远端程序的渐入（向 `AQP2-lo` 过渡）[r1]。**不得**把小鼠标本页的 `Slc12a3` 单一门控直接当作 DCT2/CNT 的判别依据 —— 小鼠图谱未做 DCT 亚聚类[r1]。
- **vs [[kidney_principal_cell_aqp2]]**: PC 为轨迹终点，`AQP2+`/`AQP3+` 高表达；CNT 为**其直接上游**，`AQP2-lo`（本页不得用 `AQP2-hi` 门控）[r1]。**关键读法**：小鼠图谱把 PC 与 IC 归为**输尿管芽来源**集合管、与后肾间充质来源的 DCT 平行分支；本文的连续谱读法与「DCT = 间充质 / PC = 输尿管芽」的发育来源划分构成张力 —— 引用时须标明这是**转录组/染色质轨迹的连续性**，不等于发育谱系证明[r1] → 见 [[kidney_tubule_epithelial_cell]]
- **vs [[kidney_loop_of_henle_slc12a1]]**: TAL 以 `SLC12A1+ UMOD+` 门控，本页 `-SLC12A1`/`-UMOD`[r1]。**但共享 TFAP2B** —— TFAP2B 基序/基因活性不能在 TAL 与 DCT 之间作判别，仅可作**远端肾单位广谱**标记[r1]。
- **vs [[kidney_intercalated_cell_atp6v1b1]]**: IC（A/B 型）以 `ATP6V1B1`/`ATP6V1G3` 轴定义，`-SLC12A3`[r1]；本页不在该轴上。
- **`E2F1`/`STAT1`/`IRF1` 基序的陷阱**: 这 24 个基序是**沿伪时序轴**富集的多轴混合集合（含增殖轴 `E2F1`、干扰素/STAT 轴 `STAT1/IRF1`、以及 `TFAP2A/B/C` 与 `NR2F2` 等发育 TF）[r1]；**不得**把整组 24 个当作本细胞类型的「核心签名」，亦不得据 `STAT1`/`IRF1` 推断本簇为炎症态。

## References

- [r1] Muto, Y., Wilson, P. C., Ledru, N., Wu, H., Dimke, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **命名去除论文前缀**：Muto 2021 的簇标签（`DCT2`、`CNT`）已收入 `aliases`；跨论文通用名取「distal convoluted tubule type 2 / connecting tubule cell」，本体术语借用 `CL:0002305`（DCT 类目）。
- **粒度选择**：`granularity: cell_type` + `parent: kidney_dct_slc12a3_wnk`。**DCT2 与 CNT 合并为一页** —— 理由是本文以 Monocle3 伪时序证明二者构成**连续过渡**（无离散边界），强行拆两页会人为引入边界；若后续文献给出可分离的 marker panel，再拆 `cell_state` 子页。
- **忠实度声明**：本页 `core_signature` 的**唯一直接来自本文的是染色质基序组**（TFAP2B/ZBTB33/CREB3/E2F1，正文 24 个基序的子集）[r1]；`SLC12A3`/`CALB1`/`AQP2-lo` 等是**领域通用 augment + 位序推断**（本文未逐一给出 DCT2/CNT 的 RNA marker 表），故不作本文证据引用；凡引用须另立文献。
- **与小鼠图谱的冲突**：Park 2018（[[kidney_dct_slc12a3_wnk]]）明确「**未**对 DCT 做节段亚聚类」、且把 DCT 与集合管分列两条发育来源分支；本页的 DCT2/CNT 存在性与连续谱读法**与之并存但粒度不同**。差异已登记 → 见 `contradictions.md`。
- **未覆盖内容**：无 DCT2/CNT 的 IHC/ChIP 验证（本文的 ChIP-qPCR 集中在 RPTEC/PT 的 HNF4A 与 RELA）；无疾病态（CKD / 糖尿病肾病 / IRI）丰度变化；无跨供体比例统计。