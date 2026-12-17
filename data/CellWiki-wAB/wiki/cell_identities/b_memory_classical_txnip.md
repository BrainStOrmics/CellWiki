---
id: b_memory_classical_txnip
type: cell_identity
granularity: cell_state
title: Classical TXNIP+ Memory B Cell
aliases: [c04_classical-Bm_TXNIP, c04_classical-Bm, TXNIP+ classical memory B, Classical Bm, c04]
cl_id: CL:0000787
parent: b_cell
confused_with: [taab_b_abc_fcrl4, b_memory_ifn_response, b_memory_abc_fgr, b_memory_tcl1a_transitional, b_cell]
core_signature:
  rna:
    pos: [TXNIP, CD27, TNFRSF13B, MS4A1]
    lo: [FCRL4, ITGAX, FCRL5, TBX21]
    neg: [MZB1, SDC1, MKI67]
  protein:
    pos: [CD20, CD27]
    neg: [CD138]
---

# Classical TXNIP+ Memory B Cell

> Memory B cell state that makes up the largest, `TXNIP`-high "classical" Bm compartment of the pan-cancer tumor-infiltrating B cell (TIB) atlas; it is blood/transition-enriched and serves as one of the two **inferred precursor states feeding [[taab_b_abc_fcrl4]]** (the other being [[b_memory_ifn_response]]) [r1].

## Contexts

### Homo sapiens · Pan-cancer (tumor / ANT / blood)
- **RNA** (`10x scRNA, 511,847 B cells / 649 patients / 19 cancer types`): +TXNIP[r1], +CD27[r1], +TNFRSF13B[r1], +MS4A1[r1]; **ABC signature low** — lo:FCRL4[r1], lo:ITGAX[r1], lo:FCRL5[r1], lo:TBX21[r1]; -MZB1[r1], -SDC1[r1], -MKI67[r1]
- **Compartment enrichment**: **peripheral blood–enriched** alongside c01_Bn_TCL1A, [[b_memory_abc_fgr]] and [[b_plasmablast_early_mhc2_ms4a1_ltb]]; treated as the blood/transition partner of tumor-enriched TAABs[r1]
- **Trajectory** (`STARTRAC` pTrans): pTrans 将 c04 与 [[b_memory_ifn_response]] 一同指向 [[taab_b_abc_fcrl4]]，c04 为 TAAB 的上游候选状态之一[r1]
- **Trajectory** (`velocyto → scVelo dynamical → CellRank CFLARE`): 独立于 STARTRAC 的 RNA velocity 与扩散伪时间（见 [[scvelo_velocyto_cellrank_trajectory]]）同样收敛于 **c04/c07 → c08** 方向，TAAB 为终末态；GAM driver-gene 分析显示沿该路径逐步上调 ABC 程序、costimulation、MHC-II 与炎症受体程序[r1]
- **BCR** (`TRUST4`, 59,592 raw-data cells): SHM 落在 1–5% 中高档（与其它 Bm 一致，低于部分 TAAB 克隆）；克隆扩增程度低于 Bgc/ASC[r1]
- **Protein / annotation prior**: 常规 mIHC Bm 门为 `CD20+CD27+Bcl-6-`，与 c04 归属一致；本页 `-CD138`（SDC1 低）用以排除同区的 ASC（`CD79a+CD27+CD138+`）[r1]
- **Clonal relation**: 与 [[taab_b_abc_fcrl4]] 共享部分 BCR 克隆的 ASC（[[b_plasma_cell_ighg_mature]]）呈 **IGHG1 偏倚**[r1]

## Distinguishing

- **vs [[taab_b_abc_fcrl4]]（决定性鉴别）**: TAAB 为 `+FCRL4/+FCRL5/+ITGAX/+TBX21`、**`CR2`-low**、`+CD80/+CD86/+FAS`、MHC-II 与抗原加工机器升高、`+CXCR3`（同时保留 `CXCR5`）、~10% `+PDCD1`，且肿瘤富集、克隆扩增并具增殖性（52.6% 的 cycling Bm 被判为 TAAB）；本页 c04 为 ABC signature-low/Low-FCRL4、blood-enriched。**判 TAAB 须见 FCRL4 蛋白/转录本阳性（mIHC `CD20+FCRL4+`）**，不可只凭 CD27+ Bm 表型[r1]
- **vs [[b_memory_ifn_response]]**: c07 以 ISG 程序高表达为核心门控；c04 不携带 ISG-high 签名。二者互为 TAAB 的**并行**上游候选，不是先后关系[r1]
- **vs [[b_memory_abc_fgr]]**: c09 虽同为 ABC signature 相关/富集于血，但其 ABC signature 为 **high 而 FCRL4-low**，且 SHM 低于 Bgc 水平、CSR 低；c04 的 ABC signature 本身即低[r1]
- **vs [[b_memory_tcl1a_transitional]]**: c10 为 TCL1A+ 的 Bn↔Bm 过渡态（近 naive 端）；c04 为已成熟 Bm（`+CD27/+TNFRSF13B`）[r1]
- **vs [[b_cell]] (Bn, c01_Bn_TCL1A)**: naive 为 `IGHD+`、SHM <1%、无 CD27；c04 为 `+CD27` 且 SHM 在 1–5% 档[r1]
- **CL 锚点**: 本页沿用 memory B cell（`CL:0000787`）[r3]；蛋白层门控（CD20/CD27/CD138）沿用本文 mIHC 与图谱注释口径[r1]

## Annotation Pitfalls

- **簇编号不跨论文搬运**：`c04_classical-Bm_TXNIP` 是 Yang 2024 的 20-subtype 编号体系；与本工作区其它文献的 `c04`（如 c04-LRRC15 成纤维细胞、c04-ANXA2 CD4 T）**无任何对应关系**，引用时必须带论文前缀。
- **`TXNIP` 不是谱系门控**：`TXNIP` 是代谢/氧化还原与营养感应相关转录本，在多种细胞类型中高表达；簇身份须靠 Bm 骨架（`+CD27/+TNFRSF13B/+MS4A1`）+ ABC signature 阴性共判[r1]
- **"classical Bm" 不等于 CD27+ 全体**：本文把 Bm 拆为 c04/c06/c07/c08/c09/c10/c11 七态，`classical-Bm` 仅指其中 TXNIP-high、ABC-low 的静息主体；不可外推为所有 CD27+ 记忆 B[r1]
- **血液 vs 肿瘤混杂**：c04 是血富集状态，单用 tumor-only 样本会系统性低估；跨区室比较须以肿瘤/ANT/血三分区一致采样为前提[r1]
- **前体方向是推断而非谱系示踪**：`c04 → c08` 出自 STARTRAC pTrans 与 RNA velocity/CellRank，**GC vs extrafollicular 起源之争未解决**（c08 的 SHM/CSR 甚至高于 c09 与 Bgc 水平），故 c04 只能记为「inferred precursor」，不得写成已证实的发育路径[r1]

## References

- [r1] Yang, Y., et al. (2024). Pan-cancer single-cell dissection reveals phenotypically distinct B cell subtypes. Cell. 10.1016/j.cell.2024.06.038 | year: 2024 | if: 45.5 | weight: 44.5
- [r2] https://pan-b.cancer-pku.cn | year: na | if: na | weight: 20
- [r3] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- 上下文页：[[pan_cancer_b_cell_atlas_yang2024]]（肿瘤/ANT/血三分区；每癌种内 ≥50 B 细胞才纳入）。
- 相关特征页：[[abc_signature_fcrl4_fcrl5_itgax_tbx21]]（ABC signature 模块与 FCRL4 语境依赖）、[[tib_bcr_isotype_switching_shm_program]]（SHM 分档与 CSR 排序）。
- 相关检测页：[[trust4_bcr_reconstruction]]（TRUST4 + IgBLAST + SHM/findThreshold 0.144）、[[scvelo_velocyto_cellrank_trajectory]]。
- CL 锚点沿用 memory B cell（`CL:0000787`）[r3]；本文未给 c04 独立 CL 号。
- Web 资源：pan-b.cancer-pku.cn（交互式查询本簇丰度与 signature 得分）[r2]。