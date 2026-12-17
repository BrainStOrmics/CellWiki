---
id: germinal_center_b_lz_dz
type: cell_identity
granularity: cell_state
title: Germinal Center B Cell (LZ-like / DZ-like)
aliases:
- c12_Bgc_LZ-like
- c13_Bgc_DZ-like
- Bgc_LZ
- Bgc_DZ
- LZ-like Bgc
- DZ-like Bgc
- GCB pan-cancer
cl_id: CL:0000844
parent: germinal_center_b_cell
confused_with:
- germinal_center_b_cell
- b_memory_pre_gc
- b_cell
- taab_b_abc_fcrl4
core_signature:
  rna:
    pos:
    - AICDA
    - BCL6
    - MEF2B
    - RGS13
    - MKI67
    - PCLAF
    lo:
    - FCRL4
    - ITGAX
    neg:
    - SDC1
    - MZB1
    - CD3E
  protein:
    pos:
    - CD20
    - BCL6
    neg:
    - CD138
    - CD3
---

# Germinal Center B Cell (LZ-like / DZ-like)

> Pan-cancer resolution of the germinal center B (Bgc) compartment into a **light-zone–like** state (`c12_Bgc_LZ-like`: T-cell activation regulation, antigen processing/presentation) and a **dark-zone–like** proliferative state (`c13_Bgc_DZ-like`); the two states cycle iteratively (LZ↔DZ) with stepwise SHM accumulation and share BCR clones [r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / ANT)
- **RNA** (`10x scRNA, 511,847 B cells`): **both** states +BCL6[r1], +AICDA[r1], +MEF2B[r1], +RGS13[r1], +CD20(MS4A1)[r1], lo:FCRL4[r1], lo:ITGAX[r1], -SDC1[r1], -MZB1[r1], -CD3E[r1]
- **State split**:
  - `c12_Bgc_LZ-like`: T-cell activation regulation 与 **antigen processing/presentation** 程序富集（对应 LZ 的 Tfh 互作与抗原提呈功能）[r1]
  - `c13_Bgc_DZ-like`: **proliferation** 程序富集（+MKI67[r1], +PCLAF[r1]）
- **Abundance**: Bgc 仅占 TIB 的 **<5%**；两态丰度**跨癌种显著相关**（在同一癌种内部同步波动）[r1]
- **Spatial** (`mIHC`, 4 panels / 12 tumors): Bgc = `CD20+ Bcl-6+`，位于 **TLS 中心**（TLS 定义为 organized B and T zones）；同滤泡内 Bn（`CD20+IgD+`）与 Bm（`CD20+CD27+Bcl-6-`）共存，ASC（`CD79a+CD27+CD138+`）位于 TLS **perimeter** 并最富集于邻近癌细胞处[r1]
- **Niche coupling**: **CD4 Tfh 丰度与 Bgc 频率的相关性最强**（强于其它 CD4 T 状态）；含 Bgc 的肿瘤中 Bn 与 Bm 比例亦更高，而 PC 不变 —— 提示 GC 是 TLS 完整性的枢纽[r1]
- **BCR clonality** (`TRUST4`, 59,592 cells): 两态**共享 BCR 克隆**；Bgc 的克隆扩增程度高于 Bn/Bm（ASC 亦然）[r1]
- **Lineage phylogeny** (`msaConsensusSequence → buildPhylipLineage` 最大简约树, 仅取含 Bgc 细胞的 TIB 克隆): 节点以 CDR3 aa 注释、边上标注突变数、饼图标注细胞类型；树结构支持 **LZ↔DZ 迭代往返**而非单向 LZ→DZ 流，且 **SHM 沿迭代逐步累积**[r1]
- **Cross-cancer composition**: CRC 与 STAD 组成上聚为一类；CRC/ANT 富含 Bgc 与 ASC[r1]

### Homo sapiens · Pan-cancer (tumor / Bgc-containing tumors)
- **Δ composition**: 含 Bgc 的肿瘤中 Bn（[[b_cell]]）与 Bm 比例升高；PC 比例无差异[r1]

## Distinguishing

- **vs [[germinal_center_b_cell]]（c44_GCB_MKI67，CRC 图谱）**: 同一生物学实体在 Yang 2024 中被进一步拆为 LZ-like/DZ-like 两态，c44 的 `+MKI67/+PCLAF/+RRM2` 表型最接近 `c13_Bgc_DZ-like`；本页新增 LZ-like 态与 LZ↔DZ 迭代证据。两页互为上下位关系（本页 `parent: germinal_center_b_cell`），不得当作两个平行细胞类型[r1]
- **vs [[b_memory_pre_gc]]（c11_pre-GC）**: pre-GC 具 elevated Myc pathway 与 CSR-linked 基因、但无 `+AICDA/+MEF2B/+RGS13` 的完整 GC 程序，且不在 TLS 中心；本页两态为 已进入 GC 的 `BCL6+AICDA+` 细胞[r1]
- **vs [[taab_b_abc_fcrl4]] (TAAB)**: TAAB `+FCRL4/+ITGAX/+TBX21`、`CR2`-low；Bgc 为 `FCRL4-low`、`CD20+BCL6+`。二者 SHM 可重叠（**c08 的 SHM/CSR 甚至高于 c09 与 Bgc 水平**），**不可用 SHM 高低反推 Bgc 身份**[r1]
- **vs 增殖型非 B 细胞**: TLS 内 `MKI67+` 亦见于增殖 T 与增殖 ASC（[[b_plasmablast_mki67]]）；须联合 `+BCL6/+AICDA/+MS4A1` 与 `-SDC1/-MZB1/-CD3E` 判定[r1]
- **vs [[b_plasma_cell_ighg_mature]] / [[iga_plasma_cell]]**: Bgc 保留 `+MS4A1(CD20)`、`-SDC1/-JCHAIN`；成熟 PC 相反且 MHC-II-low[r1]

## Annotation Pitfalls

- **LZ/DZ 是「like」而非真实解剖分区**: scRNA-seq 无配对 TLS 空间注释（作者 caveat），c12/c13 仅由转录组相似性命名，**不得**据此声称细胞位于滤泡 LZ/DZ 的实际坐标。
- **Bgc <5% 的低丰度风险**: 低比例使 per-cancer 统计不稳；本文限定 treatment-naive 且 >50 B 细胞（部分分析需 >100 CD45+ 细胞）的样本才入分析，跨研究比较须沿用该门槛。
- **`MKI67` 不是 DZ 专属**: 增殖模块在 TLS 内跨谱系共享，DZ-like 判定须以 `BCL6/AICDA/MEF2B/RGS13` 为骨架。
- **树推断的单克隆前提**: `buildPhylipLineage` 仅对**含 Bgc 细胞的 TIB 克隆**构建，克隆数不足（<2 cells）的 clone 被排除，故迭代往返的普遍性被高估风险存在。
- **SHM 只在 10x 5′ 细胞上计算**（3′ assembly 过短），若数据集为 3′ 则 SHM 档位不可比，见 [[trust4_bcr_reconstruction]]。
- **簇编号本地化**: `c12/c13` 属 Yang 2024 的 20-subtype 编号体系，不跨论文通用。

## References

- [r1] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r2] https://pan-b.cancer-pku.cn | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_b_cell_atlas_yang2024]]。
- 上位页：[[germinal_center_b_cell]]（`CL:0000844`）；本页为 LZ-like/DZ-like 状态层拆分，`granularity: cell_state`。
- 相关特征/检测页：[[tib_bcr_isotype_switching_shm_program]]、[[trust4_bcr_reconstruction]]、[[scvelo_velocyto_cellrank_trajectory]]。
- 与 TAAB 的关系：c20_early-PC_RGS13 与 Bgc 共享 BCR 克隆，支持该 early-PC 的 GC 起源（见 [[b_plasmablast_early_mhc2_ms4a1_ltb]]）[r1]。