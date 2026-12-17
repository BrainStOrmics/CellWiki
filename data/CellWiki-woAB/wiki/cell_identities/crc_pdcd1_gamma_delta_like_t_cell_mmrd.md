---
id: crc_pdcd1_gamma_delta_like_t_cell_mmrd
type: cell_identity
granularity: cell_state
title: PDCD1+ γδ-Like T Cell — MMRd-Enriched CRC Tumor-Infiltrating Population
aliases: [PDCD1+ gamma-delta-like T cell, γδ-like T cell CRC, TCRγδ-like T cell (Pelka 2021), PDCD1+ γδ-like T, c-TNI γδ-like cluster]
cl_id: CL:0000798
parent: t_cell
confused_with: [crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center, crc_plzf_zbtb16_innate_like_t_nk_ilc3, cd8_t_cxcl13_exhausted_effector, nk_cell]
core_signature:
  rna:
    pos: [PDCD1, TOX, LAG3, HAVCR2, GNLY, GZMB, PRF1]
    neg: [CD4, CD8A, CD8B]
---

# PDCD1+ γδ-Like T Cell — MMRd-Enriched CRC Tumor-Infiltrating Population

> 结直肠癌肿瘤浸润的 **γδ-like T 细胞（TCRγδ 样转录本表型）**：**MMRd 富集**簇，携带活化/耗竭分子（`PDCD1`, `TOX`, `LAG3`, `HAVCR2`），并与 CD8+、PLZF+/ZBTB16+ T 及 NK 细胞**共享 pTNI16 细胞毒程序**（`GNLY`/`GZMB`/`PRF1`）。注意其**占 normal colon 的分数对比下为 tumor-depleted** —— 「MMRd 富集」与「相对正常黏膜减少」是两个不同对照轴[r1]。

## Contexts

### Homo sapiens · Colorectum (CRC / treatment-naive; MMRd-enriched)
- **RNA** (`10x 3′ droplet scRNA-seq`, 371,223 high-quality cells; 34 MMRd + 28 MMRp patients, fresh untreated primary CRC + adjacent normal): +PDCD1[r1], +TOX[r1], +LAG3[r1], +HAVCR2[r1], +GNLY[r1], +GZMB[r1], +PRF1[r1]
- **Enrichment (MMRd arm)**: **MMRd-enriched cluster**，与 [[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]] 同为 MMRd 侧；MMRp 侧富集的是 [[crc_il17_t_cell_mmrp_enriched]][r1]
- **Cytotoxicity program pTNI16**: MMRd 侧 T/NK 获得细胞毒基因（`GNLY`, `GZMB`, `PRF1`）；**pTNI16 为共享程序** —— 由 CD8+、**γδ-like**、PLZF+/ZBTB16+ T 与 NK 四群共载（见 [[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]）[r1]
- **Exhaustion/activation module**: `PDCD1`, `TOX`, `LAG3`, `HAVCR2` 上调（MMRd 侧 T/NK 的共性获得）[r1]
- **pTNI18 activity is moderate here**: `CXCL13`/`PDCD1`/`TOX` 程序在 **TCRαβ 中 high、在本 γδ-like 臂中 moderate** —— 即本簇**不是** pTNI18 的最高活性载体[r1]
- **Abundance, fraction axis**: 作为**占免疫细胞的比例**，γδ-like T 细胞在**肿瘤 vs 正常结肠为 tumor-depleted**（37/43 immune clusters 在肿瘤 vs 正常间比例改变；tumor-depleted 侧含 IgA plasma cells、B cells、`IL7R+` T cells、**γδ-like T cells**）[r1]
- **Compartment**: 肿瘤浸润免疫室（187,094 immune cells）；与 TCRαβ 常规臂并列而非嵌套[r1]

### Homo sapiens · Colorectum (adjacent normal colon; comparator)
- **RNA** (`10x 3′ droplet scRNA-seq`): 正常结肠中亦检出；作为**比例对照**，肿瘤内 γδ-like T 的分数低于正常黏膜[r1]

## Distinguishing

- **vs [[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]**: 二者同为 MMRd 富集并共载 `PDCD1/TOX/LAG3/HAVCR2` 与 pTNI18/pTNI16 相关程序；判别轴是 **TCR 类型臂**：本页为 γδ-like（且 pTNI18 活性**中等**），该页为**常规 TCRαβ CD4+/CD8+**（pTNI18 high）[r1]。
- **vs [[cd8_t_cxcl13_exhausted_effector]] / [[cd8_t_cell]]**: γδ-like T 不以 `+CD8A/+CD8B` 常规 αβ 共受体定义；用 `CD8A/CD8B` 阳性作 CD8 αβ T 门控会把本簇误纳或排除不当[r1]。
- **vs [[nk_cell]]**: 两者共享 pTNI16 细胞毒（`GNLY/GZMB/PRF1`），但 NK 为 `-CD3D/-CD3E/-TRAC`；本簇属 T 谱系（`parent: t_cell`）[r1]。
- **vs [[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]**: PLZF+/ZBTB16+ 群载 **pTNI08 固有 T 程序**（在 MMRd 与 MMRp **两侧均减少**），且其模块并跨 NK/ILC3；本簇载 pTNI16 细胞毒程序且为 **MMRd 富集**。pTNI08 与 pTNI16 是**互作对照的程序对**，不得互换[r1]。
- **「MMRd-enriched」≠「tumor-enriched」**: 本簇是 **MMRd (vs MMRp) 富集**，同时在 **tumor (vs normal) 分数上是 depleted** —— 两条对照轴方向相反，须并列写明[r1]。

## Annotation Pitfalls

- **两个对照轴必须分开记账**: ① MMRd vs MMRp（簇比例方向 = 富集）；② tumor vs adjacent normal（免疫细胞分数 = 减少）。写「γδ-like T 在肿瘤富集」是把 ① 与 ② 混读的错误结论[r1]。
- **γδ-like 是转录本表型，不是 TCR 序列验证**: 「γδ-like」由**转录组相似性**判读；本队列未做 TCRγδ 恒定区/蛋白层（TCRγδ 抗体）验证，也无 γδ T 功能（磷酸化抗原反应）实验[r1]。
- **`CD4`/`CD8A`/`CD8B` 的阴性不能单独定身份**: 10x 3′ droplet 中这些转录本 dropout 高；须以 `+CD3D/+CD3E/+TRAC` + γδ-like 程序复合判定，避免把 dropout 读成「双阴性」[r1]。
- **共享程序 ≠ 同一细胞类型**: pTNI16 跨四群共享、pTNI18 跨 TCRαβ 与 γδ-like 共享；程序活性高低**不能**用来替代簇身份[r1]。
- **`PDCD1` 命名与蛋白层**: 转录本层 `PDCD1` 阳性不等于 PD-1 蛋白的表面表达定量（本队列未做流式/IF 的 PD-1 定量）[r1]。
- **簇级比例 vs 患者级**: 免疫簇比例差异来自 37/43 clusters 的跨患者汇总；单患者层面的 γδ-like 比例波动大，不宜以单例判方向[r1]。
- **肿瘤浸润白细胞的取材偏置**: 该队列从新鲜未治疗原发灶取样，且 **scRNA 未取侵袭边界**；边界信息由成像补足[r1]。

## References

- [r1] Pelka, K., Hofree, M., Chen, J. H., Sarkizova, S., Pirl, J. D., Jorgji, V., Bejnood, A., Dionne, D., Ge, W. H., Xu, K., Chao, S. X., Zollinger, D. R., Lieb, D. J., Reeves, J. W., Fuhrman, C. A., Hoang, M. L., Brais, L. K., Exner, T., Fong, J., ... & Regev, A. (2021). Spatially organized multicellular immune hubs in human colorectal cancer. Cell, 184(18), 4734-4752. 10.1016/j.cell.2021.08.003 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **谱系挂接**：`parent: t_cell`（TCRγδ 样表型，非经典 `CD4`/`CD8` αβ 分支；`cl_id` 借用 `CL:0000798` γδ T 细胞本体锚点）。
- **队列语境**：[[pelka2021_crc_spatial_immune_hubs_atlas]]。
- **程序锚点**：pTNI16（细胞毒，共享）；pTNI18（`CXCL13`/`PDCD1`/`TOX`，本臂 moderate）；pTNI08（固有 T 程序，本簇**不**携带）。
- **相关页面**：[[crc_cxcl13_exhausted_cd4_cd8_t_cell_tumor_center]]、[[crc_il17_t_cell_mmrp_enriched]]、[[crc_plzf_zbtb16_innate_like_t_nk_ilc3]]、[[crc_multicellular_hub6_ifng_cxcr3_positive_feedback]]。
- **尺度语境**：本簇属 88 subsets 之一，程序活性由 204 consensus-NMF programs 给出。