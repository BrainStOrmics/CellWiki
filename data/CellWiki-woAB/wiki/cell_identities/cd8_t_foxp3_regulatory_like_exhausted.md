---
id: cd8_t_foxp3_regulatory_like_exhausted
type: cell_identity
granularity: cell_state
title: CD8+FOXP3+ Regulatory-Like Exhausted T Cell (FOXP3+ CTLA4+ TNFRSF18/9+ AND PRF1+ GZMA+ NKG7+; rare; tumor-only)
aliases: [CD8+FOXP3+ T cell, CD8 FOXP3 regulatory-like, FOXP3+ exhausted CD8, CD8 Treg-like cell, FOXP3+ CD8 T cell (Zheng)]
cl_id: CL:0000625
parent: cd8_t_exhausted_layn
confused_with: [cd8_t_exhausted_layn, cd4_treg, cd4_t_treg_ctla4_tumor_enriched, cd8_t_gzmk_tex_transitional]
core_signature:
  rna:
    pos: [FOXP3, CTLA4, TNFRSF18, TNFRSF9, PRF1, GZMA, NKG7]
    neg: [CD4]
---

# CD8+FOXP3+ Regulatory-Like Exhausted T Cell (FOXP3+ CTLA4+ TNFRSF18/9+ AND PRF1+ GZMA+ NKG7+; rare; tumor-only)

> 肝细胞癌（HCC）中一个**罕见、仅见于肿瘤**的 CD8⁺ 亚群：**同时**携带调节性程序（`FOXP3`、`CTLA4`、`TNFRSF18`、`TNFRSF9`）与细胞毒/耗竭程序（`PRF1`、`GZMA`、`NKG7`）；与 `FOXP3⁻` 耗竭 CD8⁺ **共享 TCR 克隆型**，并由 IHC 在 `CD3+CD8+` 细胞中确认 `FOXP3` 蛋白[r1]。

## Contexts

### Homo sapiens · Liver (HCC / treatment-naive; tumor, adjacent normal liver, peripheral blood)
- **RNA** (`plate-based full-length Smart-Seq2 scRNA + paired TCRαβ`, TraCeR; 4,128 post-QC cells / 6 patients): +FOXP3[r1], +CTLA4[r1], +TNFRSF18[r1], +TNFRSF9[r1], +PRF1[r1], +GZMA[r1], +NKG7[r1], -CD4[r1]
- **Subset of the exhausted CD8 compartment**: 原文将其描述为 **exhausted tumor-infiltrating T cell（TTC）中的一个罕见亚群**（`C4_CD8-LAYN` 侧的 exhausted 群体，见 [[cd8_t_exhausted_layn]]）—— 因此 `parent` 挂接 [[cd8_t_exhausted_layn]][r1]
- **组织限制（关键读数）**: **外周血与癌旁正常肝中缺失**，**仅见于肿瘤** → 肿瘤限制性群体[r1]
- **TCR 关系**: 与 **`FOXP3⁻` 的耗竭 CD8⁺ 细胞共享克隆型** → 与耗竭 CD8 同谱系、而非来自 CD4 Treg 的「转类」[r1]
- **IHC 蛋白层确认**: `CD3+CD8+` 细胞内的 `FOXP3` 蛋白由免疫组化确认（`FOXP3` 常规用作 Treg 核染，本文在小汇报道已在 CD8⁺ 细胞中见到）[r1]
- **双程序共表达**: 调节模块（`FOXP3`、`CTLA4`、`TNFRSF18/TNFRSF9` = GITR/4-1BB）+ 细胞毒/耗竭模块（`PRF1`、`GZMA`、`NKG7`）同时高 —— 这一「调节样 + 效应」共表达是该群体的定义性特征[r1]
- **与 22/82 共享基因的关系**: 82 基因耗竭签名与 401 基因肿瘤 Treg 签名交集 **22 个基因**（含 `CTLA4`、`TIGIT`、`LAYN`、`TNFRSF9`）→ 见 [[tumor_treg_exhausted_cd8_shared_gene_program]]；本群体的双程序共表达与这一交集同向[r1]
- **丰度**: 罕见（rare）；具体比例受 QC 门与聚类影响，原文未把它作为独立主簇命名，而是作为 exhausted CD8 的亚群报告[r1]
- **细胞周期亚簇排除**: `C4`/`C8`/`C10` 的 cell-cycle 亚簇（62 细胞）被剔除于 t-SNE/DEG 分析之外[r1]

## Distinguishing

- **vs [[cd8_t_exhausted_layn]]（`C4_CD8-LAYN`）**: 后者是 `CTLA4/PDCD1/HAVCR2/LAYN/ENTPD1/TIGIT/TNFRSF9`-high 的**主耗竭簇**（肿瘤 CD8 平均 **42.6%**），`FOXP3` 为阴性；本群体是其中 `FOXP3+` 的罕见亚群。二者**共享 TCR**，故为同一谱系的旁支而非独立谱系[r1]。
- **vs [[cd4_treg]] / [[cd4_t_treg_ctla4_tumor_enriched]]（`C8_CD4-CTLA4`）**: Treg 的 `FOXP3/CTLA4/TNFRSF18/9` 程序与本页共享，但本页为 `+CD8A/+CD8B`、`-CD4`，且额外带 `PRF1/GZMA/NKG7` 细胞毒模块；Treg 来自 `CD25hi` 分选门而本群体来自 `CD3+CD8+` 门[r1]。
- **vs [[cd8_t_gzmk_tex_transitional]]（`C5_CD8-GZMK`）**: `C5` 是 `GZMK` 保留的过渡态（`GZMB/GNLY/KLRG1` 低于效应群），无 `FOXP3`；本页为 `FOXP3+` + 细胞毒基因高[r1]。
- **vs [[cd4_t_gzma_th1_like_helper]]（`C9_CD4-GZMA`）**: 两者都 `GZMA+`，但本页 `+CD8A/+CD8B/-CD4` 且带 `FOXP3`；`C9` 为 `FOXP3⁻` 常规 helper[r1]。
- **「regulatory-like」是描述性标签**: 原文以共表达命名（FOXP3⁺CTLA4⁺ 的「调节样」+ 耗竭），**未做免疫抑制功能实验**（无抑制性共培养），不得读成「具备抑制功能的 CD8 Treg」[r1]。

## Annotation Pitfalls

- **`FOXP3` 在 CD8⁺ 中易被误归为 Treg**: 常规 Treg 门控（`FOXP3+` 即 Treg）会把本群体全部吸走；必须**先做 CD4/CD8 谱系门**（`+CD8A/+CD8B` 且 `-CD4`）再判 `FOXP3`[r1]。
- **双细胞/`FOXP3` 污染风险（核心 caveat）**: `FOXP3` 也在 Treg 中极高表达，`FOXP3` 转录本在 CD8 簇中的检出须先排除 **CD8–CD4 双细胞**与 ambient RNA；本文以 **IHC 蛋白层（`CD3+CD8+` 内 `FOXP3`）** 与 **TCR 共享 `FOXP3⁻` 耗竭 CD8** 两条独立证据支撑其真实性，判读时应同时引用这两条[r1]。
- **IHC 判读本身有陷阱**: 常规 `CD3/CD8/FOXP3` IHC 的核染信号弱、切片厚度与抗原修复影响大；`CD3+CD8+FOXP3+` 三参数阳性必须在同一细胞上同时确认（本文以多重 IHC 报告，样本量小）[r1]。
- **罕见群体的比例不可信**: 作为极小的 exhausted-CD8 亚群，其**频率估计**对聚类分辨率、QC 门（本文 4,128/5,063 post-QC）与患者构成高度敏感；不要跨队列比较其百分比[r1]。
- **「仅肿瘤」是采样陈述**: 「血与癌旁正常肝中缺失」受**取材部位与分选门**限制（P1202/P0205 仅取肿瘤+血；P0508 另取肿瘤–癌旁边界），非严格证明该状态在血中不存在[r1]。
- **`TNFRSF9`/`TNFRSF18` 非调节性特异**: 二者是活化/共刺激分子，也见于 4-1BB⁺ Treg 与活化 CD8；`FOXP3`+ 才是本页的分辨点[r1]。
- **`LAYN` 与 `LAG3` 互斥的蛋白读数**: 该队列报告诱导的 LAYN 仅见于 `LAG-3⁻` 细胞（FACS 蛋白层，健康供者 PBMC）；不要用转录本层面的 `LAG3` 检出推翻该互斥，反之亦然[r1]。
- **平台差异**: Smart-Seq2 全长测序（~1.29×10⁶ uniquely mapped read pairs/cell）对 `FOXP3`/`CTLA4` 等低丰度转录本灵敏度高于 10x 3′/5′；在 droplet 数据中 `FOXP3` 在本群体的检出会显著更低[r1]。
- **不要移植簇名**: 本文未给该亚群独立簇号（它是 exhausted CD8 内的亚群）；其他队列的 `FOXP3+ CD8` 命名不得与之互认[r1]。
- **功能未定论**: 无体外抑制试验、无杀伤试验、无抗原特异性验证；「regulatory-like」与「exhausted」都只是表达程序的描述[r1]。

## References

- [r1] Zheng, C., Zhang, X., Guo, X., Wu, J., Ren, L., Zhang, Y., ... & Zhang, Z. (2017). Landscape of infiltrating T cells in liver cancer revealed by single-cell sequencing. Cell. 10.1016/j.cell.2017.05.035 | year: 2017 | if: 45.5 | weight: 41

## Notes

- 谱系挂接：[[cd8_t_exhausted_layn]]（本群体为其 `FOXP3+` 罕见亚群，共享 TCR）；上级谱系 [[cd8_t_cell]]。
- 队列语境：[[hcc_infiltrating_t_cell_smartseq2_zheng2017]]（6 treatment-naive HCC；血/肿瘤/癌旁；4,032 cells with assembled TCRs）。
- 同队列 CD8 伙伴：[[cd8_t_gzmk_tex_transitional]]（`C5_CD8-GZMK`，过渡枢纽）、[[cd8_t_emra_cx3cr1_blood_restricted]]（`C2_CD8-CX3CR1`）、[[cd8_t_mait_klrb1]]（`C3_CD8-SLC4A10`）、[[t_cd8_naive_lef1]]（`C1_CD8-LEF1`）。
- 相关特征页：[[tumor_treg_exhausted_cd8_shared_gene_program]]（22/82 共享基因）、[[layn_layilin_immunosuppressive_axis_hcc]]。
- 同队列 CD4 对照（`FOXP3+` 的真 Treg）：[[cd4_t_treg_ctla4_tumor_enriched]]。