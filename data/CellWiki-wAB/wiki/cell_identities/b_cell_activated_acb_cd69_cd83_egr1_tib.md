---
id: b_cell_activated_acb_cd69_cd83_egr1_tib
type: cell_identity
granularity: cell_state
title: Activated B Cell (ACB; CD69+ CD83+ — EGR1+ Subset Tumor-Preferring; Contributes 29% of EF-Derived ASCs)
aliases: [ACB, Activated B cell, B_ACB, CD69+ CD83+ B cell, EGR1+ ACB, 活化 B 细胞]
cl_id: CL:0000788
parent: b_cell
confused_with: [atypical_memory_b_cell_tumor_atm, b_cell_naive_tcl1a_fcer2_tib, b_cell_pre_gc_psme2_nme1_transitional, taab_b_abc_fcrl4]
core_signature:
  rna:
    pos: [CD69, CD83, EGR1, FOS, JUN, NR4A1]
    neg: [CD27, SDC1, BCL6, MKI67]
  protein:
    pos: [CD20, CD69, CD83]
  chromatin:
    motifs: [FOS, JUN, BATF, TBX21]
---

# Activated B Cell (ACB; CD69+ CD83+)

> 泛癌 TIB 图谱（Ma 2024）中的 **Activated B Cell** 簇群（**3 个亚簇**，含 `EGR1+` 与 `CD83+` 亚群）：以活化/驻留标志 `CD69+ CD83+` 为门控；其中 **`EGR1+` 亚簇 tumor-preferring**；是 **EF 派生 ASC 谱系的主要 BCR 来源之一，占 29%**；在 EF-dominant 癌种中其染色质状态**模拟 T-bet/BATF 状态**并呈 **AP-1（FOS/JUN）** motif 活性升高[r1]。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +CD69[r1], +CD83[r1], +EGR1[r1]（EGR1+ 亚簇）、+FOS[r1], +JUN[r1], +NR4A1[r1]; -CD27[r1], -SDC1[r1], -BCL6[r1]；未开 MKI67 增殖程序[r1]
- **Protein** (`mIHC`): CD20+ CD69+ CD83+[r1]
- **Subclusters**: **3 个 ACB 亚簇**（含 `EGR1+`、`CD83+`）；**`EGR1+` ACB 为 tumor-preferring**（OR>1）[r1]
- **Chromatin** (`scATAC`, CD19+ 分选，53,428 TIB): ACB 与 naive、Bm 共享 `BCL11A/ELF2/SPIB/STAT6` 可达性[r1]；在 **EF-dominant 癌种**中 ACB/Bm 的 motif 活性偏向 **AP-1（FOS、JUN）**，在 GC-dominant 癌种中偏向 **NF-κB（REL/RELA/RELB）**[r1]；ACB 的染色质状态与 AtM 同向（**T-bet/BATF 状态**）[r1]
- **BCR lineage** (`scBCR-seq`, 166,733 cells): EF 派生 ASC 中 **29%** 与 ACB 共享 BCR（仅次于 AtM 的 47%；高于 IFIT3+ 8%、HSP+ 6%、pre-GC 5%、MT1X+ 3%）（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]
- **Cancer-type contribution**: EF-dominant 癌种中 **RCC、BLCA 经 pre-GC + ACB 引出** EF 臂（对照：LIHC/PAAD/CESC/HNSC 经 AtM，GIST 经 IFIT3+）[r1]
- **Trajectory**: EF 臂上 ACB 与 AtM 为**平行**节点（各自贡献 29% 与 47% 的 EF 派生 ASC BCR），非先后关系[r1]

## Distinguishing

- **vs [[atypical_memory_b_cell_tumor_atm]]（AtM）**: AtM 以其**检查点/耗竭程序**为轴（`PDCD1/CD274/CTLA4/ENTPD1/LAG3/HAVCR2/TOX2` + `DUSP4/ITGAX/FCRL5`）、`IRF8-lo/SDC1-lo`、immature TLS center；本页 ACB 以 `CD69/CD83/EGR1` 为门控、**无检查点程序**。二者在 EF 臂上**平行**（29% vs 47% BCR 共享），不得互相包含[r1]。
- **vs [[b_cell_naive_tcl1a_fcer2_tib]]**: naive 为 `TCL1A+ FCER2+ IGHD+`、`ETS1` motif；ACB 为 `CD69+ CD83+ EGR1+`[r1]。
- **vs [[b_cell_pre_gc_psme2_nme1_transitional]]（B_10）**: B_10 以 `PSME2/NME1/ENO1` 过渡程序为门控、贡献 EF 的 5%；ACB 无该程序、贡献 29%[r1]。
- **vs [[taab_b_abc_fcrl4]]（TAAB, Yang 2024 c08）**: TAAB 为 `FCRL4-high FCRL5+ ITGAX+ TBX21+`、SHM 高、预后有利；本页 ACB 无 ABC 骨架的同型叙述，且**预后方向由 AtM/Bm 对偶轴定义**（见 [[atmb_regulatory_signature_anti_pd1_resistance]]）。两者不是在库中建立的等量实体[r1,r2]。
- **vs [[germinal_center_b_cell]]**: GC 为 `+BCL6/+AICDA/+MKI67`；ACB 无 GC 与增殖程序[r1]。
- **vs [[plasma_cell]] / [[b_plasma_cell_cd83_irf8_ef_early_pc]]（PC07 CD83）**: ACB 与 PC07 共享 `CD83` 门控基因但**不同身份**——PC07 已 `+IRF8-hi/+HLA-DR/+FOXP1/+IGHM`、属 EF 派生的**早期浆细胞**（CytoTRACE/scTour/Monocle3 均为早期分化态）；ACB 未开分泌程序。**共享基因名 ≠ 共享身份**[r1]。

## Annotation Pitfalls

- **`CD69` 是通用活化/驻留标志**：`CD69` 亦标记组织驻留 T（Trm）、NK 与多种活化免疫细胞；在 TLS 切片上 `CD69+` 信号密集，判 ACB 必须复合 `+CD20/+CD19` 与 `+CD83`。
- **`CD83` 的双身份坑（本页最大的坑）**：`CD83` 既是 ACB 的门控、又是 EF 派生早期浆细胞簇 **PC07 CD83** 的簇名，同时还是 **fDC/成熟 TLS 的成熟标记**（stage III–IV `CD21-long/CD23/CD35+`）。三者在同一张 TLS 切片上可同时存在 —— **仅凭 `CD83+` 无法判 ACB**，须用 `-IRF8-hi/-HLA-DR-hi/-FOXP1`（排除 PC07）与 `+CD20/+CD69`（排除 fDC）[r1]。
- **`EGR1`/`FOS`/`JUN` 是即刻早期基因**：`EGR1/FOS/JUN/NR4A1` 可在**解离与处理应激**后数分钟内被诱导（与 [[b_cell_stressed_hsp_hif_hnfkb_tib]] 的 HSP 簇同类风险，尽管通路轴不同）；「EGR1+ ACB」的 tumor-preferring 结论来自簇级比例，受制备方案影响。
- **AP-1 motif 升高是癌种分层读数**：AP-1（FOS/JUN）在 **EF-dominant** 癌种升高、NF-κB 在 **GC-dominant** 升高 —— 这是**癌种间的染色质差异**，不是 ACB 与其它簇之间的簇内判别指标。
- **"ACB" 缩写与 ABC 碰撞**：本页 ACB = **Activated B Cell**；库内 ABC = **Age-Associated B Cell**（[[age_associated_b_cell_itgax_tbx21]]）。两者**完全不同**，缩写极易混淆，引用时必须写全称。
- **聚类分辨率的敏感点**：ACB 的 3 个亚簇共享 `CD69/CD83` 骨架，亚簇边界（EGR1+ vs CD83+）依赖分辨率；小样本中易被并入 naive 或 Bm。
- **BCR 共享 29% 是份额而非方向**：29% 是「EF 派生 ASC 中有多少与 ACB 共享 BCR」，**不是**「29% 的 ACB 会分化为 ASC」——勿作比例误读。
- **未做谱系示踪**：ACB 与 AtM 的平行关系出自 scBCR-seq 共享 + Monocle3 定位，属**推断**。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20
- [r4] http://pancancer.cn/B/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000788`（B cell）作宽带锚点[r3]；Ma 2024 未给 ACB 独立 CL 号。`parent: [[b_cell]]`；本页 `granularity: cell_state`。
- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；交互查询 http://pancancer.cn/B/[r4]。
- 配套特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（29% BCR 份额、ACB 在 RCC/BLCA EF 臂的引出位置、AP-1 vs NF-κB 癌种分层）。
- 缩写冲突提示：**ACB（Activated B Cell, Ma 2024）≠ ABC（Age-Associated B Cell, [[age_associated_b_cell_itgax_tbx21]]）**。
- 待补：3 个 ACB 亚簇的完整 marker 表；`EGR1+` 亚簇的蛋白层验证（CD69/CD83 流式 + EGR1 IHC）；ACB 与 PC07 CD83 在同一 TLS 中的空间排布；解离方案对 `EGR1+` 亚簇比例的定量影响。