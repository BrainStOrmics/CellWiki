---
id: b_cell_ifit3_interferon_naive_tib
type: cell_identity
granularity: cell_state
title: IFN-Stimulated Naive B Cell (IFIT3+ IFI44L+ ISG15+ — LN-Metastasis-Enriched, Naive-to-AtM Transition)
aliases: [B_02, B_02_IFIT3, IFIT3+ naive B, interferon-stimulated naive B cell, IFN-naive B, 干扰素刺激初始 B 细胞]
cl_id: CL:0000788
parent: b_cell_naive_tcl1a_fcer2_tib
confused_with: [b_cell_naive_tcl1a_fcer2_tib, atypical_memory_b_cell_tumor_atm, b_cell_stressed_hsp_hif_hnfkb_tib]
core_signature:
  rna:
    pos: [IFIT3, IFI44L, ISG15, IFITM1, MX1]
    lo: [TCL1A, FCER2]
    neg: [CD27, ITGAX, PDCD1]
  protein:
    pos: [CD20]
    neg: [CD27]
---

# IFN-Stimulated Naive B Cell (IFIT3+ IFI44L+ ISG15+)

> 泛癌 TIB 图谱（Ma 2024）的 **B_02** 簇：在 **naive 骨架**（`TCL1A-lo FCER2-lo`、`IGHD+`）上叠加 I 型 IFN 刺激程序（`IFIT3+ IFI44L+ ISG15+ IFITM1+`）；与**黏膜愈合/损伤反应**程序相关、**LN_Mets 富集**；在 HNSC、OV、GIST、BRCA、CESC 中与 [[atypical_memory_b_cell_tumor_atm]] **共享 BCR**——位于 **naive → AtM 分支（Monocle3 path 1）上的第一个过渡节点**[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +IFIT3[r1], +IFI44L[r1], +ISG15[r1], +IFITM1[r1], +MX1[r1]; lo:TCL1A[r1], lo:FCER2[r1]; -CD27[r1], -ITGAX[r1], -PDCD1[r1]；保留 +IGHD[r1]
- **Protein** (`mIHC`): CD20+，CD27−[r1]
- **Tissue preference**: **LN_Mets（淋巴结转移）富集**——是本图谱中少数以转移灶为主要富集部位的 B 簇之一[r1]
- **Program**: 与**黏膜愈合 / 损伤反应（mucosal-healing）** 程序相关（`IFITM1`、ISG 模块）[r1]
- **BCR lineage** (`scBCR-seq`, 166,733 cells): 在 **HNSC、OV、GIST、BRCA、CESC** 中与 AtM 共享 BCR；作为 EF 派生 ASC 的 BCR 来源之一占 **8%**（低于 AtM 的 47% 与 ACB 的 29%）（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Trajectory** (`Monocle3`): 位于 **path 1（naive → AtM）** 上，为沿路耗竭评分（`PDCD1/ENTPD1/HAVCR2`）上升的**早期**节点；尚未获 AtM 的检查点程序[r1]
- **Cancer-type contribution**: **GIST 的 EF 路径主要通过 IFIT3+ B 引出**（GIST 属 EF-dominant，但 EF 来源不同于 LIHC/PAAD/CESC/HNSC 的 AtM 引出）[r1]

## Distinguishing

- **vs [[b_cell_naive_tcl1a_fcer2_tib]]（B_01，parent）**: B_01 为 `TCL1A+ FCER2(CD23)+ IGHD+`、`ETS1` motif 活性、**血富集**、`IFIT3−`；本页 B_02 在同骨架上**叠加 ISG 程序**、`TCL1A/FCER2` 下调、**LN_Mets 富集**。二者为**同一 naive 骨架的静息态 vs IFN 刺激态**，不得互替[r1]。
- **vs [[atypical_memory_b_cell_tumor_atm]]（AtM）**: AtM 已获 `DUSP4+ ITGAX+ FCRL5+ PDCD1+` + 整套检查点（`CD274/CTLA4/ENTPD1/LAG3/HAVCR2`）+ `TOX2/ZBED2`；本页为 `ITGAX− PDCD1−` 的早期节点。**共享 BCR 是其亲缘关系的直接证据**，但两者不是同一簇[r1]。
- **vs [[b_cell_stressed_hsp_hif_hnfkb_tib]]（B_03）**: B_03 为 HSP/HIF1A/NFE2L2/NF-κB 应激轴、tumor-preferring、TLS center；本页为 ISG 轴、LN_Mets 富集。**「IFN 诱导」与「应激」是两条正交通路**，且 B_02 `IFITM1` 上调不应读作 HSP 程序[r1]。
- **vs [[b_cell_pre_gc_psme2_nme1_transitional]]（B_10）**: B_10 以 `PSME2/NME1/ENO1` 为过渡门控（naive ↔ GC ↔ PB），LN_Mets 与肿瘤富集；本页以 ISG 为核心门控，位于 **naive → AtM** 而非 GC 臂[r1]。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: Bm 为 `+CD27/+CD38/+IRF8/+SDC1` 成熟记忆；本页 `-CD27`[r1]。

## Annotation Pitfalls

- **ISG 程序在 10x 组织中普遍存在**：`IFIT3/IFI44L/ISG15` 亦可由**组织解离应激、转录本 ambient 或 IFN-γ 由邻近 T/NK 提供**而出现在任何 B 簇；本页身份须靠「ISG-high **且** naive 骨架（`IGHD+ CD27−`）」的**组合**，不能单凭 ISG 阳性判型[r1]。
- **`IFI44L`/`ISG15` 的跨细胞类型共享**：ISG 模块在 T、髓系、内皮中同样高表达；簇归属必须带 B 谱系门（`+CD19/+MS4A1/-CD3E/-CD68`）。
- **LN_Mets 富集的取材偏置**：本页主要富集于淋巴结转移灶；若队列未取 LN_Mets，则 B_02 近乎不可见——**「未检出」不得读作「不存在」**。
- **共享 BCR ≠ 已证实的发育路径**：与 AtM 的 BCR 共享 + Monocle3 定位均为**推断**证据，未做谱系条形码；「naive → IFIT3+ → AtM」应写为 `inferred transition`，不得写成已确立分化轨迹[r1]。
- **5 癌种的 BCR 共享**：共享仅在 HNSC、OV、GIST、BRCA、CESC 中报告；其它癌种（尤其 GC-dominant 的 COAD/THCA）中该节点可能不参与 EF 臂——**癌种特异性**是引用时的必要限定。
- **不要把 B_02 当「IFN 刺激的 B 细胞」全称**：本库另有以 IFN 程序为主的浆细胞簇 PC08 IFI6（[[b_plasma_cell_tumor_neat1_slc3a2_ifi6]]）——**同一通路轴的 B 谱系两端**（naive 端 vs 浆细胞端），不是同一实体的重复页。
- **`TCL1A` 下调是相对 B_01**：本页为 `TCL1A-lo` 而非 `TCL1A−`，低深度下阴性不可靠。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000788`（B cell）作宽带锚点[r2]；Ma 2024 未给 B_02 独立 CL 号。`parent: [[b_cell_naive_tcl1a_fcer2_tib]]`（本页为其 IFN 刺激状态）。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r3]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（8% BCR 共享份额与其在 GIST EF 路径中的主导位置）。
- 本页是该图谱中**唯一以 LN_Mets 为主要富集部位**的 naive 系簇；与 [[atypical_memory_b_cell_tumor_atm]]（血富集）在区室上是相反的。
- 待补：LN_Mets 中 ISG 程序的来源（B 细胞内源性 IFN 应答 vs 邻近细胞提供）；`IFIT3` 蛋白层（IHC/流式）定量；不同癌种中 B_02 → AtM 的 BCR 共享率梯度；I 型 vs II 型 IFN 通路的区分（`IFIT3` 与 `IFI44L` 偏向 I 型）。