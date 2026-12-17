---
id: b_cell_naive_tcl1a_fcer2_tib
type: cell_identity
granularity: cell_type
title: Naive B Cell (TCL1A+ FCER2/CD23+ IGHD+ ETS1-Activity; TLS-Center Resident)
aliases: [B_01, B_01_naive, naive B cell (TIB), TCL1A+ naive B cell, TLS-center naive B, 初始 B 细胞]
cl_id: CL:0000788
parent: b_cell
confused_with: [b_cell_ifit3_interferon_naive_tib, b_cell_pre_gc_psme2_nme1_transitional, b_cell_memory_itgb1_crip2_tumor, germinal_center_b_cell]
core_signature:
  rna:
    pos: [TCL1A, FCER2, IGHD, IGHD_B, IL4R]
    neg: [CD27, MKI67, AICDA, ITGAX]
  protein:
    pos: [CD20, IgD, CD23]
    neg: [CD27]
  chromatin:
    motifs: [ETS1, BCL11A, SPIB, STAT6]
---

# Naive B Cell (TCL1A+ FCER2/CD23+ IGHD+)

> 泛癌 TIB 图谱（Ma 2024）的 **B_01** 簇：`TCL1A+ FCER2(CD23)+ IGHD+`，染色质层以 **ETS1** motif 活性为 naive 特异标志（与 ACB、Bm 共享 `BCL11A/ELF2/SPIB/STAT6`）；**血富集**，且在 TLS 中**不论成熟阶段始终位于 center**；是 Monocle3 分叉的起点（path 1 → [[atypical_memory_b_cell_tumor_atm]]；path 2 → cycling GC）[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +TCL1A[r1], +FCER2[r1], +IGHD[r1], +IL4R[r1]; -CD27[r1], -MKI67[r1], -AICDA[r1], -ITGAX[r1]
- **Protein** (`mIHC / 流式`): CD20+ IgD+ CD23(FCER2)+；CD27−[r1]
- **Chromatin** (`scATAC`, CD19+ 分选，53,428 TIB): naive-defining motif **ETS1**[r1]；与 ACB、Bm 共享 **BCL11A、ELF2、SPIB、STAT6** 可达性[r1]；lineage TF cascade 起点 `PAX5 → BCL11A → POU2F2 → EBF1 → REL`[r1]
- **Tissue preference**: **peripheral blood 富集**（与 [[atypical_memory_b_cell_tumor_atm]] 同为血中占比最高的两个簇）[r1]
- **Spatial** (`mIHC` 20×20 µm TLS interface shells): **始终位于 TLS center，无论 TLS 处于 immature 还是 mature 阶段**——与 AtM（immature center → mature marginal periphery）形成对照[r1]
- **Trajectory** (`Monocle3`): naive 为分叉起点；**path 1** 经 [[b_cell_ifit3_interferon_naive_tib]] 走向 AtM（耗竭评分渐进升高 + 低亲和力签名 + 无 GC 的 CSR 机器上调）；**path 2** 走向 cycling GC（高亲和力签名 + `CD24/CD38/SELL` 上调）[r1]
- **Trajectory** (`phylogenetic trees`): AtM 与 GC B 的 SHM 谱**各自成树、按起源分离**——AtM 与 GC B 不可互换（IGHV 使用与 CDR3 aa 长度可比，但 SHM 谱不同）[r1]
- **EF 臂贡献**: IFIT3+ 中间态（8% BCR 共享）、pre-GC（5%）、ACB（29%）、AtM（47%）共同构成 EF 派生 ASC 的 BCR 来源；naive 本身不在 BCR 共享列表内（为更上游起点）（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]

## Distinguishing

- **vs [[b_cell_ifit3_interferon_naive_tib]]（B_02）**: B_02 为本页的 **IFN 刺激版本**——`IFIT3+ IFI44L+ ISG15+`、LN_Mets 富集、与 AtM 共享 BCR；本页 B_01 为 `IFIT3−` 的静息 naive 主体、血富集。**同属 naive 骨架，但 B_02 已是 path 1 上的第一个过渡节点**[r1]。
- **vs [[b_cell_pre_gc_psme2_nme1_transitional]]（B_10）**: B_10 以 `PSME2/NME1/ENO1` 为门控、转录组上介于 naive ↔ GC ↔ PB 之间、LN_Mets 与肿瘤富集；B_01 无该过渡程序[r1]。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: Bm 为 `+CD27/+CD38/+IRF8/+SDC1` 且已 CSR（`IGHA1/IGHA2/IGHG2`）；B_01 停留于 `IGHD+ CD27−`[r1]。
- **vs [[atypical_memory_b_cell_tumor_atm]]（AtM）**: AtM 保留 `IGHD/IGHM` 但获 `DUSP4+ ITGAX+ FCRL5+ PDCD1+` + 检查点程序；B_01 为 `ITGAX− PDCD1−`[r1]。
- **vs [[germinal_center_b_cell]]（GC）**: GC 为 `+BCL6/+AICDA/+MKI67/+PCLAF/+RRM2`；B_01 无增殖与 AID 程序[r1]。
- **vs [[plasma_cell]]**: 浆细胞 `+MZB1/+SDC1/+XBP1/+PRDM1`、`-MS4A1/-PAX5`；B_01 为其相反端[r1]。

## Annotation Pitfalls

- **`TCL1A` 不是 naive 专有**：`TCL1A` 亦在 T 细胞（T-PLL 相关）与其他 B 状态中表达；簇身份须复合 `+FCER2(CD23)/+IGHD/-CD27/-MKI67`，且 mIHC 以 `IgD+ CD27−` 为准。
- **`FCER2`(CD23) 的双语境**：CD23 亦是 **fDC 的成熟 TLS 标记**（stage III–IV `CD21-long/CD23/CD35+`）；在 TLS 切片上 `CD23+` 信号可来自 fDC 而非 naive B——须与 `CD20/IgD` 共染区分。
- **`ETS1` 是 motif 活性而非表达量**：naive 的 ETS1 证据来自 scATAC 的 motif deviation（cisbp），**不能**在 scRNA 层用 `ETS1` 表达判型。
- **"naive" 在肿瘤中不等于未接触抗原**：本图谱明确给出 naive → AtM（path 1）与 naive → GC（path 2）两条分支，**path 1 上的 naive 表型细胞已在执行无 GC 的 CSR**（`AICDA/APEX1/APEX2/XRCC5/XRCC6/POLD2` 上调）——「静息 naive」与「待转换前体」在同一门控下重叠。
- **血富集偏置**：B_01 血中占比最高，tumor-only 取样系统性低估；跨区室比较须三分区（tumor / LN_Mets / adjacent / blood）一致采样。
- **TLS 中心定位的分期不变性**：本页「始终 center」是相对 AtM「分期依赖迁移」而言的特例结论；不要把该空间规律外推到其它 B 状态。
- **`IGHD` 在 3′ scRNA 中的低深度不可靠**：IG 转录本受 ambient RNA 与低深度影响，`IGHD−` 不足以排除 naive。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000788`（B cell）作宽带锚点[r2]；Ma 2024 未给 B_01 独立 CL 号。`parent: [[b_cell]]`。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r3]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（两条分岔的 BCR/SHM/癌种分层）。
- 本页与 Yang 2024 的 `c01_Bn_TCL1A` 共享 `TCL1A` 门控与关键 marker 集合——两篇图谱的 naive 定义在此处**方向一致**；但簇编号体系不同（B_01 vs c01），引用须带论文前缀。
- 待补：naive 在 TLS center 与 fDC 网络的空间邻接定量；`ETS1` motif 的跨癌种可复现性；naive → path 1 首步（IFIT3+）的体内谱系示踪。