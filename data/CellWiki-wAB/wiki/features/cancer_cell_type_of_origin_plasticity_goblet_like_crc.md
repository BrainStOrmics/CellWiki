---
id: cancer_cell_type_of_origin_plasticity_goblet_like_crc
type: feature
feature_kind: program
title: Cancer-Cell Types of Origin and Chromatin-Level Lineage Re-Annotation (CESC→CEAD, CRFS, squamous PDAC metastasis)
aliases: [cancer cell type of origin, chromatin lineage re-annotation, CEAD, CRFS, CESC-to-CEAD re-annotation, AT2-like CRC, OV-type CRC cells]
modalities: [chromatin, rna]
key_cells: [intestinal_stem_cell_lgr5, pancreatic_ductal_cell]
---

# Cancer-Cell Types of Origin and Chromatin-Level Lineage Re-Annotation

> 染色质层可以**修正由转录组/病理给出的谱系标签**：启动子 DACR 聚类把「CESC 非鳞状」样本与腺癌类群聚到一起，从而把部分宫颈癌**重注释为 CEAD（宫颈腺癌）**。本页记录该谱系重注释逻辑，以及 PDAC CRFS 亚态、鳞状表型的 PDAC 转移、CRC basal-like AT2 与「OV 型 CRC 细胞」等**起源/可塑性判定**。

## Composition / Mapping

### ① 谱系重注释（CESC → CEAD）

- **判据**：CESC 中**非鳞状的样本**在染色质层面聚到腺癌类群，并表达**腺癌 marker** → 重注释为 **CEAD / cervical adenocarcinoma** [r1]
- **张力点**：原病理/转录组标签为 CESC；本次重注释由**启动子 DACR 聚类 + gene score**驱动，而非病理复核 —— 引用时须写「chromatin-level re-annotation」[r1]
- **同源信号**：鳞状程序由 `KRT6A` 启动子定义，HNSCC 与 CESC 共享（见 [[closest_normal_cell_cnc_dacr_baseline_assignment]]）[r1]

### ② PDAC CRFS 亚态

- **CRFS** = chromatin-remodelling / fibrosis / squamous 型 PDAC 癌细胞；以 **`MPC2`** 定义 [r1]
- 与「鳞状」表型相关联，故亦见于鳞状轴向的 PDAC 亚群 [r1]

### ③ 鳞状表型的 PDAC 转移

- 一例 **PDAC 转移灶表达鳞状 marker 而缺失腺癌 marker** —— 说明「同一原发肿瘤的转移灶」不必然复现原发的分化程序 [r1]

### ④ CRC basal-like / AT2 样态

- CRC 中检出 **basal-like AT2 样** 癌细胞态（AT2 = alveolar type 2 样，非肺来源解释）[r1]

### ⑤ 「OV 型」CRC 细胞

- 部分 CRC 细胞被读作 **OV 型**（可能为 **CRC 转移至卵巢** 的混入样本或真实亚态）：判据为 **WNT + mucin-enriched chromatin**（pooled FRiP 层）[r1]

## Cross-modal Behavior

- **Chromatin (`snATAC`)**: 重注释与谱系判定建立在**启动子 DACR 聚类 + gene score**；`PAX8` 标 OV/UCEC（亦标 CEAD / ccRCC）[r1]
- **RNA (`snRNA`, 配对 206 样本)**: 鳞状 vs 腺癌的表达程序用于**验证**染色质层的重注释；两侧方向一致才定为重注释 [r1]
- **GeneScoreMatrix activity comparison**: CRC 与 OV-type 细胞的程序活性对比用 gene score matrix 完成（pooled FRiP 作对照）[r1]

## Specificity & Pitfalls

- **重注释 ≠ 病理重新诊断**：CEAD 归属来自**染色质聚类 + 表达 marker**，未经病理医生复核；误注释样本的替代解释是**取样/转移混入** [r1]
- **「OV 型 CRC 细胞」有两种解释未定**：① CRC 转移至卵巢；② CRC 内部的卵巢-likestate。本页两者并列，**不得**单取一种 [r1]
- **AT2 样 ≠ 肺来源**：basal-like AT2 是 CRC 内态，不可读成「肺转移」[r1]
- **CRFS 由单指标 `MPC2` 定义**：`MPC2` 单独不足以判 CRFS 全程序；引用时必须写 CRFS 全称三要素（chromatin-remodelling / fibrosis / squamous）[r1]
- **鳞状 PDAC 转移为 n=1 样本**：方向性证据，不可作频率陈述 [r1]
- **pooled FRiP 是样本层指标**：不足以给出细胞级判据；引用「WNT + mucin-enriched」时须标明是集合层 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- 队列层见 [[terekhanova2023_pancancer_snatac_11_tumor_atlas]]；CNC 参照见 [[closest_normal_cell_cnc_dacr_baseline_assignment]]。
- 「为何启动子 DACR 足以重新标注谱系」的论证背景见 [[distal_enhancer_dominance_cancer_dacr_architecture]]（启动子只占 8.6%，但承担身份判别）。
- metastasis 层染色质重塑（ITGA4 / GNA13 / LAMA5）另见 [[tumour_metastasis_chromatin_dacr_itga4_vs_oe9_1_fib_axis]]。