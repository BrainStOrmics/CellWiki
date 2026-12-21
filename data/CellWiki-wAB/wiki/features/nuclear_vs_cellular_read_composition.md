---
id: nuclear_vs_cellular_read_composition
type: feature
feature_kind: program
title: Nuclear vs Cellular Read-Composition Signature (Intronic 41.8% vs 9.1%)
modalities: [rna]
aliases: [Nuclear read composition, Intronic read fraction, Nascent transcript enrichment, Exonic/intronic signature, Malat1-Meg3 vs Mt-nd compartment signature]
key_cells: [astrocyte, microglia, oligodendrocyte, forebrain_gabaergic_lineage]
---

# Nuclear vs Cellular Read-Composition Signature

> **文库层级**（非细胞身份）判别轴：单核文库读段以未剪接内含子为主（**46.2% exonic / 41.8% intronic**），全细胞文库以成熟 exonic 为主（**75.2% / 9.1%**）。这是核制备的天然标志，也是 snRNA 与 scRNA 文库的**第一道 QC 判别器**。

## Composition / Mapping

- **Ratio 签名（核 `/` 细胞）**[r1]:
  - 核库：**46.2% exonic · 41.8% intronic**
  - 细胞库：**75.2% exonic · 9.1% intronic`
  - ⟹ 内含子占比 ~4.6× 升高是可量化的核模态指标。
- **空间/区室富集基因对**[r1]:
  - **核富集**：`Malat1`（lncRNA）、`Meg3`（lncRNA）—— 核内滞留的长非编码 RNA
  - **细胞富集**：`Mt-nd1` / `Mt-nd2` / `Mt-nd4`（线粒体基因组转录本）—— 胞浆细胞器来源
- **分子机制**：核内捕获的是**新生（nascent）未剪接前体 mRNA** 与核滞留 lncRNA；胞浆成熟 mRNA 与线粒体转录本在核分离时被洗脱/沉淀去除[r1]。

## Cross-modal Behavior

- **RNA（`DroNc-seq` / [[droncseq_single_nucleus_dropseq]]）**：41.8% intronic —— 本文的核制备基准值；主分析**仅使用 exonic reads**，作者自陈内含子读段是**尚未利用的增益**（内含子计数可显著提高每核基因检出）[r1]。
- **RNA（板式 [[snrna_seq]]）**：同一偏置规律；现代流程以 `--include-introns` 显式计入内含子（见 [[snrna_seq]] Detection Biases）。
- **RNA（全细胞 [[scrna_10x_3p]]）**：9.1% intronic 为对照基线；`Mt-` 读段占比高。同源 3T3 对照在两种模态下分别给出 3,295 genes/nucleus vs 5,134 genes/cell[r1]。
- **Spatial / 蛋白 / 染色质**：本签名**不适用于**固定组织空间 assay 与蛋白层；固定交联会改变 intron/exon 捕获，不可跨模态外推。

## Specificity & Pitfalls

- **不是细胞身份轴**：`Malat1`/`Meg3` 高 + `Mt-` 低说明**这是核库**，**不说明**该核属于哪种细胞；禁止把 `Mt-nd` 低当成"低质量细胞"或某一 lineage 的阴性证据[r1]。
- **QC 用法（推荐）**：文库层级 intronic fraction 可判别① 核裂解中胞浆碎片残留（intronic 比例下降 → 核制备失败）、② 归档样本的核完整度、③ 误把细胞库当核库合并。
- **与线粒体阈值互补**：[[snrna_seq]] 用 MT% 高阈值（<1%–5%）筛核；本签名给出**正面的**核模态判据（intronic 高），两者方向一致但信息独立。
- **intronic 占比受注释版本与比对设置影响**：若比对未保留内含子或 GTF 注释不含 intron 区间，41.8% 不可复现 —— 报告该数值时须同时声明流程。
- **低 RNA 核 ≠ 高 intronic 核**：非神经核（607–1,077 genes/nucleus）的读段构成仍符合核特征；基因数低是**核 RNA 含量**问题，与其是否为核无关，见 [[nuclear_low_rna_non_neuronal_recovery]]。
- **不要用 `Malat1` 丰度做质量分**：`Malat1` 是核内常驻高丰度 lncRNA，在各核中普遍高，缺少判别力；它只适合做"是否核库"的正对照。
- **核↔细胞相关性不受此偏置破坏**：尽管读段构成差异巨大，单核 vs 单细胞平均表达仍达 **Pearson r = 0.87**，见 [[snrna_scrna_identity_concordance_benchmark]]。

## References

- [r1] Habib, N., Avraham-Davidi, I., Basu, A., Burks, T., Shekhar, K., Hofree, M., ... & Regev, A. (2017). Massively parallel single-nucleus RNA-seq with DroNc-seq. Nature Methods, 14(10), 955-958. 10.1038/nmeth.4407 | year: 2017 | if: 36.1 | weight: 31.6

## Notes

- **所属模态判别轴**：本页是 [[droncseq_single_nucleus_dropseq]] / [[snrna_seq]] 与 [[scrna_10x_3p]] 之间的**文库类型 QC 判别器**，也是理解核模态 marker dropout 的物理基础。
- **实践建议**：把 intronic fraction 写入 assay 级 QC 报告表头；若发现同一批次内某子库 intronic fraction 掉到接近细胞水平，优先怀疑核裂解失败或胞浆污染。
- **待补**：Habib 2017 未对 intronic reads 做定量复用；"内含子计数可提升多少基因/核"这一数字需后续 snRNA-seq 流程文献回填。