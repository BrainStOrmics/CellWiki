---
id: b_cell_pre_gc_psme2_nme1_transitional
type: cell_identity
granularity: cell_state
title: Pre-GC Transitional B Cell (PSME2+ NME1+ ENO1+ — Naive/GC/PB Intermediate)
aliases: [B_10, B_10_pre-GC, pre-GC B cell, PSME2+ NME1+ transitional B cell, PGC B cell, GC 前过渡 B 细胞]
cl_id: CL:0000818
parent: b_cell
confused_with: [b_cell_naive_tcl1a_fcer2_tib, germinal_center_b_cell, b_plasmablast_txndc5_tumor, b_cell_activated_acb_cd69_cd83_egr1_tib]
core_signature:
  rna:
    pos: [PSME2, NME1, ENO1, MKI67_lo, TCL1A_lo]
    neg: [BCL6, AICDA, CD27, SDC1]
  protein:
    pos: [CD20]
---

# Pre-GC Transitional B Cell (PSME2+ NME1+ ENO1+)

> 泛癌 TIB 图谱（Ma 2024）的 **B_10** 簇：以 `PSME2+ NME1+ ENO1+` 为定义，转录组上**介于 naive ↔ GC ↔ plasmablast 之间**（无任一端的终末门控）；**LN_Mets 与肿瘤**双双富集；是 EF 路径的**次要贡献者**（在 RCC/BLCA 等 EF-dominant 癌种中与 EF 派生 ASC 共享 BCR 约 5%）[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +PSME2[r1], +NME1[r1], +ENO1[r1]; lo:TCL1A[r1]; -BCL6[r1], -AICDA[r1], -CD27[r1], -SDC1[r1]
- **Protein** (`mIHC`): CD20+；无 GC/LZ/DZ 蛋白标志[r1]
- **Tissue preference**: **LN_Mets 与 tumor 双富集**（adjacent 与 blood 中占比低）[r1]
- **Trajectory / positional identity**: 转录组**中间态**——既不携带 naive 的完整 `TCL1A/FCER2/IGHD` 程序，亦未开 `BCL6/AICDA`（GC）或 `MZB1/SDC1/XBP1`（PB/PC）分泌程序[r1]
- **BCR lineage** (`scBCR-seq`): EF 派生 ASC 的 BCR 来源中占 **5%**（对照：AtM 47%、ACB 29%、IFIT3+ 8%、HSP+ 6%、MT1X+ 3%）；在 **RCC、BLCA** 这两个 EF-dominant 癌种中被报告为 EF 臂的引出节点之一（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Cancer-type stratification**: GC-dominant 癌种从 GC DZ/LZ/cycling（COAD、THCA）或 Bm（GBC、STAD、LC、THYM）引出 EF/GC 路径；EF-dominant 癌种 LIHC/PAAD/CESC/HNSC 经 AtM，**RCC/BLCA 经 pre-GC + ACB**，GIST 经 IFIT3+[r1]

## Distinguishing

- **vs [[b_cell_naive_tcl1a_fcer2_tib]]（B_01）**: naive 以 `TCL1A+ FCER2(CD23)+ IGHD+` 为门控、`ETS1` motif 活性、血富集、TLS center；本页为 `TCL1A-lo` 且获 `PSME2/NME1/ENO1` 过渡程序、LN_Mets 富集[r1]。
- **vs [[germinal_center_b_cell]] / [[b_cell_gc_lz_lmo2_pou2f1_mef2b]] / [[b_cell_gc_dz_cxcr4_cycling_tib]]**: GC 簇为 `+BCL6/+AICDA` / `LMO2+POU2F1+MEF2B` / `CXCR4+` 或 `MKI67+`；本页**无 GC 程序**——「pre-GC」是**位置描述**（GC 之前的过渡），不是「GC 的早期阶段」[r1]。
- **vs [[b_plasmablast_txndc5_tumor]] / [[plasma_cell]]**: PB 为 `TXNDC5+`、median 0.13% of TIBs、tumor-enriched；PC 为 `MZB1+ SDC1+ XBP1+ PRDM1+`。本页 `-SDC1/-MZB1`，未开分泌程序[r1]。
- **vs [[b_cell_activated_acb_cd69_cd83_egr1_tib]]（ACB）**: ACB 以 `CD69/CD83` 为门控、贡献 EF 派生 ASC 的 29%；本页无该活化程序，占比 5%[r1]。
- **vs [[b_cell_mt1x_metallothionein_lnmet]]（MT1X+）**: 二者同为 LN_Mets 富集的小簇，但 MT1X+ 以金属硫蛋白为唯一门控、贡献 EF 的 3%；本页以 `PSME2/NME1/ENO1` 为门控[r1]。

## Annotation Pitfalls

- **`ENO1`/`NME1` 是广谱代谢基因，非 B 谱系特异**：`ENO1`（烯醇化酶 1）在多种肿瘤细胞与免疫细胞中高表达；跨模态环境下（尤其肿瘤细胞污染的肿瘤样本）易误纳。簇身份须靠 B 骨架（`+CD19/+MS4A1/-CD3E`）与**转录中间态**的双重证据[r1]。
- **`PSME2` 是蛋白酶体激活因子**，在增殖/应激的多种细胞中升高；不要单基因判型。
- **"pre-GC" 是位置而非谱系**：本页**未**做谱系示踪证明其为 GC 的直接前体；它在 BCR 共享上更多出现在 EF 臂（5%）而非 GC 臂 —— 命名易误导为「GC 前体」。
- **`cl_id: CL:0000818` 的借用**：该 CL 号为 transitional stage B cell（过渡期 B 细胞）锚点[r2]；本页为**肿瘤语境下的过渡簇**，其与 CL 定义的过渡性 B 细胞（骨髓/脾的 T1–T3 过渡期）**不等同**，仅作宽带锚点，不得据此等同。
- **中间态 = 低可分性**：该簇在所有 B 状态中处于转录连续谱中段，聚类边界对分辨率与参数敏感；小样本或不含 LN_Mets 的队列易将其并入 naive 或 GC。
- **LN_Mets 取材依赖**：LN_Mets 与 tumor 双富集意味着取样矩阵必须同时含 LN_Mets；tumor-only 会系统性低估。
- **BCR 共享的癌种限定**：5% 的份额与 RCC/BLCA 的归属均为**癌种特异**读数，不得外推为泛癌通例。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r3] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点借用 `CL:0000818`（transitional stage B cell）[r2]；Ma 2024 未给 B_10 独立 CL 号，且与 CL 定义的骨髓/脾过渡期 B 细胞**不等同**，仅作宽带锚点。
- `parent: [[b_cell]]`；本页 `granularity: cell_state`（肿瘤语境下的过渡状态）。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r3]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（EF/GC 分岔的癌种分层与 BCR 共享份额）。
- 待补：`PSME2/NME1/ENO1` 的蛋白层验证；B_10 与真正骨髓 transitional B（T1/T2）的跨图谱对齐；RCC/BLCA 中 B_10 → EF ASC 的 BCR 谱系树；与 GC 谱系的排除性检验。