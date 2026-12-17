---
id: kidney_ascending_thin_limb_atl
type: cell_identity
granularity: cell_type
title: Ascending Thin Limb Cell (ATL) — Thin-Limb Ascending Segment of Loop of Henle
aliases: [Ascending thin limb, ATL, Thin ascending limb cell, Thin limb of Henle ascending segment, kidney ATL (Muto 2021), type 2 thin limb cell]
cl_id: CL:1001106
parent: kidney_tubule_epithelial_cell
confused_with: [kidney_loop_of_henle_slc12a1, kidney_tal1_cortical_hnf1b, kidney_tal2_medullary_cldn10_esrrb, kidney_proximal_tubule_s1_s2_s3]
core_signature:
  rna:
    pos: [CLDN10, SLC12A1-lo, AQP1]
    neg: [UMOD, SLC12A1-hi, LRP2, AQP2]
---

# Ascending Thin Limb Cell (ATL)

> 髓袢**细段升支**（thin ascending limb, ATL）上皮：位于降支细段与髓袢升支粗段（[[kidney_loop_of_henle_slc12a1]]）之间的短节段，在成人人肾皮质 snRNA-seq + snATAC-seq 图谱中被**单独解析**为一个与 TAL1/TAL2 并列的簇[r1]。本页是对既有 `Slc12a1+` 髓袢升支实体（[[kidney_loop_of_henle_slc12a1]]）的**上游节段补充**，而非其替代。

## Contexts

### Homo sapiens · Kidney (adult, healthy — paired snRNA-seq + snATAC-seq, cortex)
- **RNA** (`snRNA`, 10x 5′ v2, custom pre-mRNA GTF, GRCh38; 19,985 nuclei / 5 donors, ages 50–62): ATL 被注释为与 TAL1、TAL2 并列的**独立簇**，共同构成髓袢升支侧的节段连续谱[r1]
- **Chromatin** (`snATAC`, 10x v1; 27,034 nuclei, 214,890 peaks, same donors): snATAC 侧以 Harmonised 整合 + Seurat label transfer（97% 置信阈值）承接 snRNA 的 ATL 注释，说明该节段的**染色质可及性签名足以独立成簇**[r1] → 见 [[paired_snrna_snatac_label_transfer_harmony_kidney]]
- **Integration**: Harmony + Gene Activity Matrix（gene body + TSS 上游 2 kb）用于把 ATL 与邻近 TAL 簇在染色质层上分开[r1]
- **Sampling caveat（作者自陈）**: 本图谱取材为**皮质只取（cortex only，无髓质）**；髓袢细段的主体位于髓质，故 ATL 在本数据中为**皮质-近髓区采样所得的低丰度簇**，丰度不可按比例外推，且作者将**稀有细胞类型的 peak-calling 能力**列为局限[r1]
- **Anatomical caveat**: ATL 为薄壁短节段，与直小血管（vasa recta）及降支细段在解离时紧密缠绕，跨平台注释时易与内表型/降支簇混并（参见既有髓袢页对 DLH 亚聚类归属差异的记载，[[kidney_loop_of_henle_slc12a1]]）[r1]

## Distinguishing

- **vs [[kidney_loop_of_henle_slc12a1]]（TAL 总体 / 升支粗段）**: 判别轴是**节段**而非谱系 —— TAL 以 `SLC12A1`(NKCC2) + `UMOD` 为门控；ATL 位于其**上游（髓质→皮质方向上更早的节段）**，`SLC12A1` 为低/无（不得因同属「髓袢升支」而把 `SLC12A1-hi` 当作 ATL 门控）[r1]。
- **vs [[kidney_tal1_cortical_hnf1b]]**: TAL1 为皮质型 TAL，门控 `UMOD+ SLC12A1+ CLDN16+ KCNJ10+ PTH1R+`，开染色质富集 `motif:HNF1B`[r1]；ATL 不带 `UMOD`，亦不在 TAL1 的 HNF1B 轴上。
- **vs [[kidney_tal2_medullary_cldn10_esrrb]]**: **`CLDN10` 是本节段最危险的共享标记** —— TAL2（髓质型 TAL）同样以 `CLDN10` 高表达判别，ATL 亦为 `CLDN10+`（细段上皮的经典 claudin 组成）[r1]。因此**`CLDN10+` 单独不得判定 TAL2**；须联合 `UMOD`/`SLC12A1-hi`（TAL2 侧）vs `-UMOD`（ATL 侧）与 ESRRB 基序富集（TAL2 侧）区分[r1]。
- **vs [[kidney_proximal_tubule_s1_s2_s3]]（尤其 PST/S3）**: 近端小管以 `LRP2+ SLC34A1+` 门控，`-CLDN10`；ATL 为 `-LRP2`[r1]。
- **vs [[kidney_principal_cell_aqp2]] / 降支细段**: `AQP2+` 为集合管主细胞；降支细段为 `AQP1+` 高而 `CLDN10-lo` 的节段。**`AQP1` 在髓袢相关节段广泛阳性，不作 ATL 专有门控**。
- **注释陷阱（皮质-only 采样）**: 在本图谱中「髓袢升支侧只有 TAL1/TAL2 两类」是不完整的——ATL 的存在本身即由皮质样本中检出，但其**真实丰度与髓质占比无法由本数据得到**[r1]。

## References

- [r1] Muto, Y., Wilson, P. C., Ledru, N., Wu, H., Dimke, H., Waikar, S. S., & Humphreys, B. D. (2021). Single cell transcriptional and chromatin accessibility profiling redefine cellular heterogeneity in the adult human kidney. Nature Communications, 12(1), 2190. 10.1038/s41467-021-22368-w | year: 2021 | if: 14.7 | weight: 12.2

## Notes

- **命名去除论文前缀**：Muto 2021 的簇标签（`ATL`）已收入 `aliases`；跨论文通用名取「ascending thin limb / thin limb ascending segment」，本体术语借用 `CL:1001106`。
- **粒度选择**：`granularity: cell_type` + `parent: kidney_tubule_epithelial_cell`。未建 `cell_state` 子页 —— 本文图谱**未**对 ATL 做亚聚类，亦未报告其在损伤/疾病中扩增或耗竭。
- **与其他 Muto 2021 页面的关系**：ATL 与 [[kidney_tal1_cortical_hnf1b]]、[[kidney_tal2_medullary_cldn10_esrrb]] 同批产出，三者共享「髓袢升支」语义但分属**三个不同节段/亚型**；引用时必须写全限定名，**禁止**裸用「髓袢升支」统称三者。
- **分子层忠告**：本页 `core_signature` 的 `CLDN10`/`AQP1` 属**领域通用 augment**（细段上皮经典组成），`SLC12A1-lo`/`-UMOD` 为排除门控；本文仅提供**簇级分离**证据，未逐基因给出 ATL 特异性定量[r1]。凡引用 `CLDN10+` 必须连带说明与 TAL2 的共享陷阱。
- **跨物种搬运警告**：既有小鼠图谱（Park 2018，[[park2018_mouse_kidney_scrna_atlas]]）把髓袢**降支**（DLH）并入基质/血管亚聚类、且**未**单独回收 ATL；小鼠页的「髓袢」语义不得直接搬到本页。
- **未覆盖内容**：本文无 ATL 的蛋白层（IHC/IF）验证；无 ATL 在 IRI / CKD / 糖尿病肾病中的丰度变化数据；亦无 ATL 的转录因子基序富集结论。