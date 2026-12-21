---
id: b_cell_gc_lz_lmo2_pou2f1_mef2b
type: cell_identity
granularity: cell_state
title: Germinal Center Light Zone B Cell (LMO2+ POU2F1+ MEF2B+ BCL6+ — LN-Metastasis-Predominant)
aliases: [GC LZ, GC-LZ, B_GC_LZ_LMO2, Germinal center light zone B cell, LZ B cell, LMO2+ GC B cell]
cl_id: CL:0000844
parent: germinal_center_b_cell
confused_with: [germinal_center_b_cell, germinal_center_b_lz_dz, b_cell_gc_dz_cxcr4_cycling_tib, b_cell_memory_itgb1_crip2_tumor]
core_signature:
  rna:
    pos: [LMO2, POU2F1, MEF2B, BCL6]
    lo: [MKI67, CXCR4]
    neg: [SDC1, MZB1, CD3E]
  protein:
    pos: [CD20, BCL6]
    neg: [CD138, CD3]
  chromatin:
    motifs: [POU2F1, MEF2B, BCL6]
---

# Germinal Center Light Zone B Cell (LMO2+ POU2F1+ MEF2B+ BCL6+)

> Tumor-infiltrating germinal-center B cell in the **light-zone (LZ) state**: `LMO2+ POU2F1(Oct-1)+ MEF2B+ BCL6+`, `MKI67-lo`, `CXCR4-lo`。在 Ma 2024 泛癌 TIB 图谱中，该态以 **LMO2** 为标志，**淋巴结转移灶（LN_Mets）富集**，并在 **GC 主导型癌种**（COAD、THCA）中扩张；对 GC 来源 ASC 的 BCR 谱系贡献约 **12%**。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): +LMO2[r1], +POU2F1[r1], +MEF2B[r1], +BCL6[r1]; lo:MKI67[r1], lo:CXCR4[r1]; -SDC1[r1], -MZB1[r1], -CD3E[r1]
- **Chromatin** (`scATAC-seq`, CD19⁺ sorted, 53,428 TIBs / 9 patients / 5 cancers): GC-shared accessibility **motif:CTCFL[r1], motif:EBF1[r1], motif:HMGA1[r1], motif:POU2F1[r1]**（GC DZ 与 GC LZ 共用这组 TF 可及性）；GC 定义 TF **motif:POU2F1[r1], motif:MEF2B[r1], motif:BCL6[r1]**（与 naïve 的 `ETS1`、AtM 的 `TBX21/FOSL2/BATF`、PC 的 `IRF2–8/PRDM1/ZNF652` 相区分）[r1]
- **Tissue preference**: **LN_Mets 富集**（与 GC DZ、cycling GC、MT1X⁺ B 同向）；肿瘤内 GC 态在 **GC 主导型癌种**（COAD、THCA）最突出[r1]
- **BCR lineage contribution** (`scBCR-seq`, 166,733 cells / 150,949 clonotypes / 61 donors / 15 cancers): GC 来源 ASC 的共享谱系中 **GC LZ 占 12%**（其余为 Bm 66% / cycling GC 13% / GC DZ 7%）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): GC 态细胞定位于 **TLS 中心**（滤泡内）；GC 免疫球蛋白类别转换（CSR）导向 **IGHA1/IGHA2 扩张**，SHM 更高并在 `IGHA2/IGHG2` CDR 显示正向选择[r1]
- **Cancer-type stratification**: 该态与 GC DZ / cycling GC 共同构成 **GC 主导型癌种**（COAD、THCA、GBC、STAD、LC、THYM）的体液免疫骨架，与 EF 主导型（LIHC、PAAD、CESC、HNSC）形成对照（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]

### Homo sapiens · Pan-cancer (Stressed-B caveat batch)
- **Sample handling** (`37 °C collagenase` vs `4 °C mechanical dissociation`): 消化方式影响 B 态比例读数；本文以 4 °C 机械解离 + mIHC 复核 "stressed B cell" 簇，GC 态（LZ/DZ）未受该伪影主导[r1]

## Distinguishing

- **vs [[germinal_center_b_cell]]（c44_GCB_MKI67，CRC 图谱）**: 后者以 `+MKI67/+PCLAF/+RRM2` 为核心门控，最接近本图谱的 **cycling GC / GC DZ**；本页为 **`MKI67-lo` 的 LZ 态**（`LMO2+ POU2F1+ MEF2B+`）[r1]。页面间为上下位关系（`parent: germinal_center_b_cell`），不得视为平行细胞类型。
- **vs [[germinal_center_b_lz_dz]]（Yang 2024 c12_Bgc_LZ-like）**: 同一 LZ 生物学语义的两套图谱口径；Yang 侧以 `AICDA/BCL6/MEF2B/RGS13` + `MKI67-lo` 判 LZ-like、并报告 LZ↔DZ 迭代往返；Ma 侧以 **LMO2/POU2F1** 定义 LZ、以 **CXCR4** 定义 DZ。**两套门控不可互替**（`LMO2` 与 `RGS13` 无互换关系）[r1]。
- **vs [[b_cell_gc_dz_cxcr4_cycling_tib]]**: 同一图谱内的 DZ/cycling 分支——`CXCR4+`（DZ）与 `MKI67+`（cycling）；本页 `MKI67-lo / CXCR4-lo`[r1]。
- **vs [[b_cell_memory_itgb1_crip2_tumor]]（Bm）**: Bm 为 `CRIP2+ ITGB1+ CD27-hi CD38-hi IRF8-hi SDC1-hi`，已脱离 GC 程序；本页保留 `+BCL6/+MEF2B`、`CD27/CD38` 不呈 hi[r1]。
- **vs [[b_cell_bfoc]]**: BFOC 为 `CD83+ MFGE8+` 活化滤泡 B 态、非 `BCL6+MEF2B+` GC 程序细胞。
- **vs [[taab_b_abc_fcrl4]] / AtM**: 非典型/AtM 为 `+ITGAX/+TBX21/+FCRL5`、TLS 外围；GC LZ 为 `BCL6+` 且位于 TLS 中心[r1]。

## Annotation Pitfalls

- **`MKI67` 不是 DZ 专属、也不能用来判 LZ**：TLS 内增殖模块跨谱系共享；LZ 判定须以 `LMO2/POU2F1/MEF2B/BCL6` 骨架 + `MKI67-lo` 共判，不可单靠某单一基因[r1]。
- **"LZ" 是转录组态而非空间坐标**：scRNA-seq 无配对 TLS 空间注释，LZ/DZ 命名来自转录组相似性；不得据此声称细胞位于滤泡解剖 LZ[r1]。
- **`LMO2` 与 `POU2F1` (`OCT1`) 非 GC 专属性**：`LMO2` 在造血/内皮亦高表达，`POU2F1` 泛表达；须联合 `BCL6/MEF2B` 与 B 谱系门控（`+MS4A1/+CD19/-CD3E`）[r1]。
- **GC 态低丰度**：GC 相关簇在 TIB 中占比低，per-cancer 统计不稳；低比例样本易把 LZ 与 DZ/cycling 混簇。
- **簇名本地化**：`B_GC_LZ_LMO2` 属 Ma 2024 的 15-subset 编号体系（B_01–B_15），不与 Yang 2024 的 `c12/c13`、CRC 图谱的 `c44` 编号互换。
- **scATAC 为独立样本臂**：可及性证据来自额外的 scATAC 样本臂（9 患者 / 5 癌种，CD19⁺ 分选），非同细胞 RNA+ATAC 配对，跨模态结论属迁移而非配对测量[r1]。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[germinal_center_b_cell]]（`CL:0000844`）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（GC LZ 提供 GC 来源 ASC 谱系的 12%）。
- 相关谱系伙伴：[[b_cell_memory_itgb1_crip2_tumor]]、[[b_cell_gc_dz_cxcr4_cycling_tib]]、[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]。
- 未决：LZ↔DZ 的真实迭代方向需谱系树/空间验证；本图谱仅由 BCR 共享与伪时间给出候选方向[r1]。