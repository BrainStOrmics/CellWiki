---
id: cd4_t_gzma_th1_like_helper
type: cell_identity
granularity: cell_state
title: GZMA+ Th1-Like Helper CD4+ T Cell (C9_CD4-GZMA; GZMA+ CCL5+ CXCR6+ TBX21+ CXCR3+)
aliases: [C9_CD4-GZMA, C9_CD4_GZMA, CD4-GZMA, GZMA+ CD4 Th1-like helper, Th1-like CD4 helper]
cl_id: CL:0000545
parent: cd4_t_cell
confused_with: [cd4_t_cxcl13_th1_tfh_mixed, cd4_t_temra_gnly, cd4_t_tfh_ifng_th1, cd4_t_naive_ccr7_se11_tcf7, cd8_t_cell]
core_signature:
  rna:
    pos: [GZMA, CCL5, CXCR6, TBX21, CXCR3]
    neg: [CD8A, CD8B, FOXP3]
---

# GZMA+ Th1-Like Helper CD4+ T Cell (C9_CD4-GZMA; GZMA+ CCL5+ CXCR6+ TBX21+ CXCR3+)

> 肝细胞癌（HCC）中的 `GZMA+ CCL5+ CXCR6+ TBX21+ CXCR3+` 常规 CD4 辅助 T 细胞：`CD4` 区室**伪时序骨架（pseudotime backbone）**之一（与 naive `C6` 并列），并且是 `C10_CD4-CXCL13` 与 `C11_CD4-GNLY` 两条分化支的**共同 TCR 上游**节点[r1]。

## Contexts

### Homo sapiens · Liver (HCC / treatment-naive; tumor, adjacent normal liver, peripheral blood)
- **RNA** (`plate-based full-length Smart-Seq2 scRNA + paired TCRαβ`, TraCeR; 4,128 post-QC cells / 6 patients): +GZMA[r1], +CCL5[r1], +CXCR6[r1], +TBX21[r1], +CXCR3[r1], -CD8A[r1], -CD8B[r1], -FOXP3[r1]
- **Cluster label**: `C9_CD4-GZMA`（6 个 CD4 簇之一；12 个 T 细胞簇中的 5 个 CD8 + 6 个 CD4，见各簇页）[r1]
- **分选门**: `CD3+CD4+CD25⁻`（helper，即非 Treg 门）—— 与 `C6`、`C10`、`C11` 同门；`C7`/`C8`（Treg）来自 `CD3+CD4+CD25hi` 门[r1]
- **Pseudotime 位置**: `Monocle 2` 推断的 **CD4 区室骨架**之一（与 naive `C6_CD4-CCR7` 共同构成骨干）；方向性由 `EMBEDDR`/`SCORPIUS`/`TSCAN` 交叉印证[r1]
- **TCR 关系（谱系推断）**: 与 `C10_CD4-CXCL13`（[[cd4_t_cxcl13_th1_tfh_mixed]]）与 `C11_CD4-GNLY`（[[cd4_t_temra_gnly]]）**共享克隆型** → 作为两条分歧支的共同上游候选[r1]
- **分化分歧**: `C10` 与 `C11` 之间**几无共享 TCR** → 二者为**互斥命运**；`C9` 位于分歧之前[r1]
- **效应/趋化模块**: `GZMA`+（细胞毒颗粒）、`CCL5`+（趋化）、`CXCR6`+（组织驻留/肝内趋化轴）、`TBX21`（Th1 主控 TF）+ `CXCR3`（Th1 型趋化轴）—— 为典型 **Th1-like** 程序[r1]
- **克隆扩增**: 辅助性 CD4 群体整体**未显示与 CD8/TTR 可比的克隆富集**；肿瘤内克隆扩增主要见于 CD8 与 Treg（原文：helpers show no comparable enrichment）[r1]
- **区域差异**: 肿瘤/癌旁/血三部位皆有该簇，非严格肿瘤限制（与 `C11`/`C8` 的极性不同）[r1]

## Distinguishing

- **vs [[cd4_t_cxcl13_th1_tfh_mixed]]（`C10_CD4-CXCL13`）**: `C10` 以 `CXCL13`+ `PDCD1`+ `CTLA4`+ `TIGIT`+ 定义（本队列为耗竭型 CD4）；本页以 `GZMA/CCL5/CXCR6/TBX21/CXCR3` 的 Th1-like 模块定义，**不以 CXCL13/PDCD1 为锚**。二者**共享 TCR**（同一上游）但状态不同[r1]。
- **vs [[cd4_t_temra_gnly]]（`C11_CD4-GNLY`）**: `C11` 以 `NKG7/GNLY/GZMB` 细胞毒模块定义；与本页共享 TCR 但**与 `C10` 几无共享** → `C9 → C11` 与 `C9 → C10` 为两条独立分支。`GZMA` 在两簇都可能有信号，判别靠 `GNLY/NKG7/GZMB` 与 `CXCR6/TBX21/CXCR3` 的组合[r1]。
- **vs [[cd4_t_tfh_ifng_th1]]（`CD4_C07-GZMK`，CRC 队列）**: 该页是 `GZMK/IFNG/EOMES/RUNX3/TBX21` 的 Th1-like **TEM**、肿瘤富集；本页以 `GZMA/CCL5/CXCR6/CXCR3` 定义且以 `TBX21` 为核心 —— **不同队列、不同锚定基因**的 Th1-like CD4 状态，不可互认簇名[r1]。
- **vs [[cd4_t_naive_ccr7_se11_tcf7]]（`C6_CD4-CCR7`）**: naive 为 `SELL/TCF7/CCR7`+、无效应模块；本页为其效应/分化方向，伪时序上位于骨干的另一极[r1]。
- **vs [[cd4_treg]] / [[cd4_t_treg_ctla4_tumor_enriched]]**: Treg 为 `+FOXP3/+IL2RA`；本页来自 `CD25⁻` helper 门且 `FOXP3⁻`[r1]。
- **vs [[cd8_t_cell]] 效应群**: 细胞毒转录本（`GZMA/CCL5`）在 CD8 中丰度更高，须以 `-CD8A/-CD8B` 排除[r1]。

## Annotation Pitfalls

- **`GZMA`/`CCL5` 不是 CD4 特有**: 两者在 CD8 效应/耗竭群中表达更高，**ambient RNA 与双细胞**都会把 CD8 信号漏进 CD4 簇；判读必须以 `-CD8A/-CD8B`（本队列为全长测序、`CD8A` 检出较好）+ `CD3D/CD3E` 确认[r1]。
- **`GZMA` 阳性 ≠ 细胞毒功能**: 本队列为**转录组层**证据，未做杀伤或脱颗粒实验；不要把 `GZMA+` CD4 直接写成「具有杀伤功能的 CD4 CTL」（与 `C11_GNLY` 页同一 caveat）[r1]。
- **Th1-like 无 IFNG 单细胞功能验证**: `TBX21`/`CXCR3` 是 Th1 程序转录证据；本文未做细胞内 IFNG 染色或体外极化验证[r1]。
- **「伪时序骨架」是计算推断**: `Monocle 2` 的 CD4 轨迹由转录相似度排序（并以 `EMBEDDR/SCORPIUS/TSCAN` 交叉印证），**非谱系追踪**；细胞周期亚簇（`C4`/`C8`/`C10`，共 62 细胞）已被剔除于该分析[m][r1]。
- **TCR 共享是相关性**: `C9 ↔ C10` / `C9 ↔ C11` 的「上游」关系由配对 α–β 克隆共享推断，作者自陈为 correlative，非直接 lineage tracing[r1]。
- **「无克隆富集」是群体级陈述**: 「helpers show no comparable enrichment」是 `CD25⁻` helper 群体整体 vs CD8/TTR 的比较；不能据此断言 `C9` 绝对无扩增（扩增定义：同一 TCRα–β 对 ≥3 细胞）[r1]。
- **`CXCR6`/`CXCR3` 为低拷贝转录本**: 全长 Smart-Seq2 检出优于 10x 3′/5′；套用本页门控到 droplet 数据时需以 `CCL5`/`TBX21` 辅助[r1]。
- **簇名内嵌 marker**: `C9_CD4-GZMA` 的簇编号/基因名不得写进 `id`（本页已剥离，原标签收于 `aliases`）[r1]。
- **小样本**: 6 例 treatment-naive HCC（5/6 HBV⁺）；TCR 分析仅 5 例 HBV⁺ 患者；簇比例受采样式差异影响[r1]。

## References

- [r1] Zheng, C., Zhang, X., Guo, X., Wu, J., Ren, L., Zhang, Y., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 谱系挂接：[[cd4_t_cell]]；队列语境 [[hcc_infiltrating_t_cell_smartseq2_zheng2017]]。
- CD4 区室伙伴（同队列）：[[cd4_t_naive_ccr7_se11_tcf7]]、[[cd4_t_treg_ctla4_tumor_enriched]]、[[cd4_t_peripheral_treg_ccr7_foxp3]]、[[cd4_t_cxcl13_th1_tfh_mixed]]、[[cd4_t_temra_gnly]]。
- CD8 区室对照（同队列）：[[cd8_t_exhausted_layn]]（`C4_CD8-LAYN`）、[[cd8_t_gzmk_tex_transitional]]（`C5_CD8-GZMK`）、[[cd8_t_emra_cx3cr1_blood_restricted]]（`C2_CD8-CX3CR1`）、[[cd8_t_mait_klrb1]]（`C3_CD8-SLC4A10`）、[[t_cd8_naive_lef1]]（`C1_CD8-LEF1`）、[[cd8_t_foxp3_regulatory_like_exhausted]]。
- 相关特征页：[[tumor_treg_exhausted_cd8_shared_gene_program]]。