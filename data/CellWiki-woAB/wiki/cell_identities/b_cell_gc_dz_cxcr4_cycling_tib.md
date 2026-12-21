---
id: b_cell_gc_dz_cxcr4_cycling_tib
type: cell_identity
granularity: cell_state
title: Germinal Center Dark Zone & Cycling GC B Cell (CXCR4+ DZ / MKI67+ Cycling — LN-Metastasis-Predominant)
aliases: [GC DZ, GC cycling, B_GC_DZ_CXCR4, B_GC_cycling_MKI67, CXCR4+ GC B cell, Cycling GC B cell, Dark zone B cell]
cl_id: CL:0000844
parent: germinal_center_b_cell
confused_with: [germinal_center_b_cell, germinal_center_b_lz_dz, b_cell_gc_lz_lmo2_pou2f1_mef2b, b_plasmablast_mki67]
core_signature:
  rna:
    pos: [CXCR4, MKI67, BCL6, AICDA, MEF2B]
    lo: [LMO2, CD27]
    neg: [SDC1, MZB1, CD3E]
  protein:
    pos: [CD20, BCL6, KI67]
    neg: [CD138, CD3]
  chromatin:
    motifs: [POU2F1, MEF2B, BCL6, EBF1]
---

# Germinal Center Dark Zone & Cycling GC B Cell

> Ma 2024 泛癌 TIB 图谱中的两个增殖活跃 GC 亚态：**GC DZ（`CXCR4+`）** 与 **cycling GC（`MKI67+`）**；二者共享 GC 定义染色质可及性（`CTCFL/EBF1/HMGA1/POU2F1`），**LN_Mets 富集**，并分别贡献 GC 来源 ASC 谱系的 **7%** 与 **13%**。

## Contexts

### Homo sapiens · Pan-cancer (tumor / LN_Mets / adjacent normal / blood)
- **RNA** (`10x scRNA`, 474,718 B cells / 477 samples / 269 donors / 20 cancer types): both states +BCL6[r1], +MEF2B[r1], +AICDA[r1]; `MKI67` 在 cycling GC 为 hi[r1]；`CXCR4` 在 GC DZ 为 hi[r1]；lo:LMO2[r1]（LZ 标志低）；-SDC1[r1], -MZB1[r1], -CD3E[r1]
- **Chromatin** (`scATAC-seq`, CD19⁺ sorted, 53,428 TIBs / 9 patients / 5 cancers): GC DZ 与 GC LZ **共享** `motif:CTCFL[r1], motif:EBF1[r1], motif:HMGA1[r1], motif:POU2F1[r1]`；GC 态定义 TF 为 `POU2F1/MEF2B/BCL6`[r1]
- **Tissue preference**: **LN_Mets 富集**（与 GC LZ、MT1X⁺ B 同向）；肿瘤内 GC 态在 GC 主导型癌种（COAD、THCA）最突出[r1]
- **BCR lineage contribution** (`scBCR-seq`, 166,733 cells / 150,949 clonotypes / 61 donors / 15 cancers): GC 来源 ASC 谱系共享 — **cycling GC 13%**、**GC DZ 7%**（其余 Bm 66% / GC LZ 12%）[r1]
- **Spatial** (`mIHC` + 81 spatial transcriptomics 数据集 / 9 癌种): 定位 TLS 中心滤泡；GC 来源通路以 **IGHA1/IGHA2 CSR + 高 SHM + CDR 正向选择**为特征[r1]
- **Cancer-type stratification**: 与 GC LZ 共同支撑 GC 主导型癌种；与 EF 主导型（LIHC、PAAD、CESC、HNSC）形成通路层面二分（见 [[extrafollicular_vs_gc_asc_dichotomy_true]]）[r1]

### Homo sapiens · Pan-cancer (cycling-state aggregation caveat)
- **Proliferation annotation**: `MKI67+` B 簇在该图谱中**不单建细胞类型**，而是按亲本谱系归派；故 cycling GC 与 cycling ASC/cycling T 的区分完全依赖 `+BCL6/+MEF2B/+AICDA` vs `+MZB1/+XBP1` vs `-CD3E` 骨架[r1]

## Distinguishing

- **vs [[germinal_center_b_cell]]（c44_GCB_MKI67）**: c44 的 `+MKI67/+PCLAF/+RRM2/+AICDA/+BCL6` 表型最接近本页 cycling GC / GC DZ；本页为把该表型进一步拆为 `CXCR4+` DZ 与 `MKI67+` cycling 两支的图谱口径[r1]。
- **vs [[b_cell_gc_lz_lmo2_pou2f1_mef2b]]（GC LZ）**: LZ 为 `LMO2+ POU2F1+ MEF2B+`、`MKI67-lo / CXCR4-lo`；本页 `CXCR4-hi`（DZ）或 `hi:MKI67`（cycling）[r1]。
- **vs [[germinal_center_b_lz_dz]]（Yang 2024 c13_Bgc_DZ-like）**: Yang 侧的 DZ-like 以 proliferation 程序富集命名，与 Ma 侧 `CXCR4+` DZ 属同一生物学语义的两套门控；**`CXCR4` 与 `MKI67` 不是等价门**（DZ 可增殖，但不以 `MKI67` 界定）。
- **vs [[b_plasmablast_mki67]]**: 后者为 ASC 谱系增殖态（`+MZB1/+XBP1`、`-MS4A1`）；本页仍 `+MS4A1(CD20)/+BCL6`、`-SDC1/-MZB1`[r1]。
- **vs [[taab_b_abc_fcrl4]] / AtM**: 非典型/AtM 无 `BCL6/MEF2B` GC 程序、位于 TLS 外围；GC DZ/cycling 位于 TLS 中心[r1]。

## Annotation Pitfalls

- **`MKI67` 高表达不是 GC 身份**：TLS 内 `MKI67+` 亦见于增殖 T、增殖 ASC；必须联合 `+BCL6/+AICDA/+MEF2B/+MS4A1` 与 `-SDC1/-MZB1/-CD3E` 判定[r1]。
- **"DZ" 不是空间坐标**：scRNA-seq 无配对 TLS 空间注释，DZ/cycling 命名来自转录组相似性；不得据此声称细胞位于滤泡解剖 DZ[r1]。
- **`CXCR4` 泛表达**：`CXCR4` 亦广泛表达于 T/髓系与多种 B 态；`CXCR4-hi` 仅在有 GC 骨架（`BCL6/MEF2B/AICDA`）时具判别力。
- **两态打包**：本页合并 DZ 与 cycling 两个亚态（`granularity: cell_state`）；若需单独引用（如 GC DZ 的 7% vs cycling 13% 谱系贡献）须显式区分，必要时拆为独立子页。
- **GC 低丰度 + 双细胞风险**：GC 态在 TIB 中占比低；`MKI67+` 与 `BCL6+` 双高簇易混入双细胞/同源二聚体，需 doublet 评分（ArchR）复核[r1]。
- **scATAC 为独立样本臂**（9 患者 / 5 癌种），非同细胞配对多组学[r1]。

## References

- [r1] Ma, J., et al. (2024). A blueprint for tumor-infiltrating B cells across human cancers. Science. 10.1126/science.adj4857 | year: 2024 | if: 44.7 | weight: 43.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_tumor_infiltrating_b_cell_atlas_ma2024]]；上位页：[[germinal_center_b_cell]]（`CL:0000844`）[r2]。
- 相关特征页：[[extrafollicular_vs_gc_asc_dichotomy_true]]（cycling GC 13% + GC DZ 7% 的 GC 来源 ASC 谱系贡献）。
- 相关谱系伙伴：[[b_cell_gc_lz_lmo2_pou2f1_mef2b]]、[[b_cell_memory_itgb1_crip2_tumor]]、[[b_plasma_cell_gc_derived_dusp5_hspa1a_spink2]]。
- 待补：DZ↔LZ 迭代往返的谱系树验证；cycling GC 的 per-cancer 频率定量（本页仅记 LN_Mets 富集）[r1]。