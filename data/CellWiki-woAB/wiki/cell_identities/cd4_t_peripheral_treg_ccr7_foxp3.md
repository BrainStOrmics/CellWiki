---
id: cd4_t_peripheral_treg_ccr7_foxp3
type: cell_identity
granularity: cell_state
title: Peripheral/Blood Treg (C7_CD4-FOXP3; mainly CD4+CD25hi-sorted circulating Treg; little clonal enrichment)
aliases: [C7_CD4-FOXP3, C7_CD4_FOXP3, PTR, peripheral Treg, peripheral blood Treg, resting circulating Treg, blood Treg]
cl_id: CL:0000899
parent: cd4_treg
confused_with: [cd4_treg, cd4_t_treg_ctla4_tumor_enriched, cd4_treg_klrb1, cd4_treg_tnfrsf9, cd4_t_treg_proliferating]
core_signature:
  rna:
    pos: [FOXP3, IL2RA, CTLA4, TIGIT, IKZF2]
    lo: [TNFRSF9, CCR8, LAYN]
    neg: [CD8A, CD8B]
---

# Peripheral/Blood Treg (C7_CD4-FOXP3; mainly CD4+CD25hi-sorted circulating Treg; little clonal enrichment)

> 肝细胞癌（HCC）外周血中的 `FOXP3+` 常规 Treg：与肿瘤内 [[cd4_t_treg_ctla4_tumor_enriched]] 同源于 `FOXP3` 门控，但**激活分子低、克隆扩增弱**，且主要来自 `CD3+CD4+CD25hi`（top 4%）分选门 —— 即「**循环/外周 Treg（PTR）**」而非肿瘤驻留 Treg[r1]。

## Contexts

### Homo sapiens · Liver (HCC / treatment-naive; peripheral blood, tumor, adjacent normal liver)
- **RNA** (`plate-based full-length Smart-Seq2 scRNA + paired TCRαβ`, TraCeR; 6 treatment-naive HCC patients, 5,063 sequenced → 4,128 post-QC cells): +FOXP3[r1], +IL2RA[r1], +CTLA4[r1], +TIGIT[r1], +IKZF2[r1], lo:TNFRSF9[r1], lo:CCR8[r1], lo:LAYN[r1], -CD8A[r1], -CD8B[r1]
- **Cluster label**: `C7_CD4-FOXP3`（11 个 T 细胞簇的 6 个 CD4 簇之一）[r1]
- **Naming in the source**: 原文把 `C7` 称为 **PTR（peripheral Treg）**，与肿瘤内 `C8_CD4-CTLA4`（下文 [[cd4_t_treg_ctla4_tumor_enriched]]）成对；本页 `id` 去掉簇编号前缀，原簇名收入 `aliases`[r1]
- **分选来源（关键 caveat）**: 该队列分选三路 `CD3+CD8+` / `CD3+CD4+CD25⁻`（helper）/ `CD3+CD4+CD25hi`（**top 4% gate**）；`C7` 细胞**主要来自 CD25hi 门**，即外周血循环 Treg 富集门 —— 因此「C7 = 血 Treg」既是生物学读数也是**分选门的人工放大**[r1]
- **组织分布**: 以**外周血**为主，肿瘤/癌旁占比低；与肿瘤内 `C8_CD4-CTLA4` 的肿瘤富集形成极性对照[r1]
- **Clonality** (`scTCR-seq`, TraCeR): **克隆扩增弱**（`little clonal enrichment`）；与 `C8` 的克隆富集（肿瘤特异 Treg 克隆 71/87 = 82% 为唯一克隆）形成对照[r1]
- **TCR 关系**: `C7` 与 `C8` 之间共享克隆有限；`C8` 中少数与 `C10_CD4-CXCL13` 共享的克隆提示「耗竭 CD4 → iTreg」的次要转化路径，而非外周→肿瘤的大规模迁移[r1]
- **激活状态**: `FOXP3+` 但 `TNFRSF9/TNFRSF4/TNFRSF18/CCR8/LAYN` 等**肿瘤 Treg 激活模块低**（见 [[cd4_t_treg_ctla4_tumor_enriched]] 与本页 Distinguishing）[r1]
- **与耗竭 CD8 的共享程序**: 该队列中 **肿瘤 Treg 签名 401 基因**由 `C8` vs 非 Treg 定义；`C7` 并未被用于定义该签名 —— 不要把肿瘤签名直接套用到本页[r1]
- **Treg 定义方式**: 因 `CD25hi` 分选不纯，原作者是**转录组层面（signature-based）事后定义** Treg，`C7`/`C8` 的边界依赖 `FOXP3` 与激活模块的组合，而非分选门本身[r1]

## Distinguishing

- **vs [[cd4_t_treg_ctla4_tumor_enriched]]（`C8_CD4-CTLA4`）**: 本页是**循环 Treg 极**（`FOXP3+` 但激活分子低、克隆扩增弱、血富集）；`C8` 是**肿瘤 Treg 极**（`CTLA4`-high、`TNFRSF9/18/4+`、`TIGIT+`、`CCR8+`、`LAYN+`、`RGS1+`、`STAT3+`、`PTPN22+`，克隆富集且在肿瘤核心被 Opal IHC 保留）。二者**同队列、同平台、同一 `FOXP3` 门控**，是同一谱系的两极[r1]。
- **vs [[cd4_treg]]（谱系基线）**: 谱系基线以 `FOXP3/IL2RA(CD25)/CTLA4/TIGIT/IKZF2` + `lo:IL7R` 定义；本页继承该核心，判别增量是**「激活模块缺失 + 血富集 + 克隆静息」**，而不是新的阳性 marker[r1]。
- **vs [[cd4_treg_klrb1]]（resting / 正常组织 Treg）**: `KLRB1+` 静息 Treg 的锚点是 `KLRB1` 与正常组织分布；本页的锚点是**血循环 + `CD25hi` 分选来源**，两页在「静息」语义上重叠但队列不同，不可互认簇名[r1]。
- **vs [[cd4_treg_tnfrsf9]] / [[cd4_t_ccr8_treg]]（激活肿瘤 Treg 极）**: 那两个状态以 `TNFRSF9`(4-1BB) 或 `CCR8` 为锚点且为**肿瘤富集**；本页为这两个激活模块的低表达极性[r1]。
- **vs 常规 `CD25+` 活化 CD4**: `CD25` 分选门（top 4%）本身不纯 —— 活化常规 CD4 亦可 `IL2RA+`；本页以 `FOXP3` + 克隆静息确认 Treg 身份，而不是仅凭 `CD25`[r1]。
- **「PTR = 前体/来源」不可过度解读**: 原文将其命名为 PTR（peripheral Treg）主要是**组织位置标签**；两者间克隆共享有限，不能读成「外周 Treg 是肿瘤 Treg 的前体」的已证迁移路径[r1]。

## Annotation Pitfalls

- **`CD25hi` 分选门的人工效应**: `C7_CD4-FOXP3` 的「血 Treg」身份有相当部分来自 `CD3+CD4+CD25hi`（top 4%）分选门；把 C7 的 `FOXP3/IL2RA` 高表达当作「外周血 Treg 天然最多、最激活」会与分选偏置混淆[r1]。
- **分选不纯 → Treg 是事后转录组定义**: 作者自陈 `CD25hi` 门**并非纯 Treg**，因此 `FOXP3+` 与 `FOXP3⁻` `CD25hi` 细胞都可出现在该门内；用小规模簇（如 `C7`）作参考时须注意其并非「分选即真」[r1]。
- **`FOXP3` 在 Smart-Seq2 与 10x 的可比性**: 本文为 plate-based 全长测序（~1.29×10⁶ uniquely mapped read pairs/cell），低丰度转录本（`FOXP3`/`CCR8`/`TNFRSF9`）检出高于 10x 3′/5′；跨平台比较激活模块的「低表达」结论前须做平台校正[r1]。
- **「克隆扩增弱」是相对同一队列而言**: 扩增定义 = 同一 TCRα–β 对在某一群体中出现 ≥3 个细胞；弱克隆富集是**相对于 `C8` 与肿瘤 CD8** 的陈述，不等于绝对无扩增[r1]。
- **TCR 推断为相关性**: 本文的谱系/迁移关系全部由配对 α–β 共享推算（TraCeR），作者自陈为 correlative，非谱系追踪[r1]。
- **样本量小**: 6 例患者（TCR 分析仅 5 例 HBV⁺）；`C7` 作为**血源/低扩增**簇，其簇大小受每位患者采血量与分选门影响，比例不可作为人群 Treg 频率估计[r1]。
- **不要用肿瘤 Treg 签名（401 基因）反向注释本页**: 该签名由 `C8` 定义（limma moderated t, adj p<0.01, FC≥2），把它当作 Treg 通用门控会系统性把 `C7` 排除[r1]。
- **`CD4` 在 Treg 亦易 dropout**: 本队列以 `CD3+CD4+CD25hi` 分选 + 全长测序，故 `CD4` 检出较好；在 droplet 数据上判读须以 `-CD8A/-CD8B` 反向排除[r1]。

## References

- [r1] Zheng, C., Zhang, X., Guo, X., Wu, J., Ren, L., Zhang, Y., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 谱系挂接：[[cd4_treg]]；同队列肿瘤极对照：[[cd4_t_treg_ctla4_tumor_enriched]]。
- 队列语境：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]（4,128 post-QC cells / 6 treatment-naive HCC / 血–肿瘤–癌旁三部位 / 4,032 cells with assembled TCRs）。
- 相关特征页：[[tumor_treg_exhausted_cd8_shared_gene_program]]、[[layn_layilin_immunosuppressive_axis_hcc]]（两页的签名与表达极性均由肿瘤 Treg `C8` 定义，本页 PTR 为阴性/低表达侧）。
- 同一 CD4 区室的其他簇：[[cd4_t_naive_ccr7_se11_tcf7]]、[[cd4_t_gzma_th1_like_helper]]、[[cd4_t_cxcl13_th1_tfh_mixed]]、[[cd4_t_temra_gnly]]。