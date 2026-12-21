---
id: schwann_sc4_ccr5_ccl5_chemokine_high
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Schwann Cell Subgroup SC-C4 — Chemokine-Activity-High State (CCL5+; IFI27-low)
aliases: [SC-C4, SCC4, Schwann SC-C4, VS Schwann chemokine-high state, CCL5+ Schwann cell (VS), SC-C4 chemokine activity]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation, schwann_sc6_fbxw7_dna_damage_repair_state, vs_fibroblast_fbc1_cxcl_sender_broadest_output, vs_cd8_t_gzmk_dominant_immune_lineage]
core_signature:
  rna:
    pos: [CCL5, CCR5, FBXW7]
    lo: [IFI27]
    neg: [MPZ, MBP]
---

# Vestibular Schwannoma Schwann Cell Subgroup SC-C4 — Chemokine-Activity-High State

> A rare, chemokine-output-biased Schwann-cell state of sporadic vestibular schwannoma: the only SC subgroup whose top GO term is **chemokine activity**, with **relative `CCL5` high** (~0.5 by dot/violin) and **`IFI27`-low/lowest**. Shares the elevated relative `FBXW7`-like expression band with [[schwann_sc6_fbxw7_dna_damage_repair_state]].

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / SC-C4)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): +CCL5[r1]（相对表达 ~0.5，dot/violin 层）、+CCR5[r1]（亚群命名直接取自 `CCR5/CCL5`）、lo:IFI27[r1]（SC-C4 与 SC-C5 为 IFI27 **低**，SC-C1/2/3/6 为高）[r1]
- **RNA** (`10x`, 与 SC-C6 的共享特征): 相对 `FBXW7` 表达与 [[schwann_sc6_fbxw7_dna_damage_repair_state]] 同处高位（散点/dot 图 ~0.5）；但 SC-C6 才是**唯一** FBXW7-阳性 + DNA 修复 GSVA 阳性亚群[r1]
- **Pathway** (`GO enrichment` / `clusterProfiler`): **chemokine activity** 为 SC-C4 的富集项[r1]
- **Pathway** (`GSVA`): SC-C4 在 MMR / BER / NER / ABC transporter 通路上为**阴性**（与 SC-C1/C2 同），与 SC-C6 相反[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05): 论文未报 SC-C4 为任何高权重配体端的发送者；VS 的 CXCL/CCL 发送主力为成纤维细胞（FB-C1/FB-C2）与中间型单核细胞（见 [[vs_cxcl_chemokine_axis_fibroblast_to_immune_sender_matrix]]）[r1]
- **Pseudotime** (`Monocle-style`): 起点为 SC-C5_Myelin 与 SC-C6_FBXW7；SC-C4 不在起点[r1]

## Distinguishing

- **vs [[schwann_sc6_fbxw7_dna_damage_repair_state]]**: 二者共享相对 `FBXW7` 高位，但 SC-C6 是**唯一 GSVA 阳性的 MMR/BER/NER + ABC transporter** 亚群并位于伪时序起点；SC-C4 以 chemokine activity GO + `IFN`-低为限定，且伪时序不在起点[r1]。
- **vs [[schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation]]**: 后者为 `HLA-DPB1/HLA-DRA/S100A6`-high + hematopoiesis GSVA + **`IFI27`-positive**；SC-C4 为 `IFI27`-low、彼此在 HLA-II 轴上不共高[r1]。
- **vs [[schwann_sc5_myelin_ncmap_prx_myelinating]]**: SC-C5_Myelin 为 `+KCNJ10 +GJB1 +MBP +NCMAP +PRX` 的髓鞘状态；SC-C4 无髓鞘程序的报道[r1]。
- **vs [[vs_fibroblast_fbc1_cxcl_sender_broadest_output]]**: VS 中 CXCL/CCL 的**主发送端是成纤维细胞**（FB-C1 对 CD8 T/CD4 T/naive CD8/B/NK/mDC/单核的权重普遍高）；SC-C4 的趋化因子信号是**亚群级 GO 读数**，未进入 CellPhoneDB 的高权重发送者名单[r1]。
- **vs [[vs_cd8_t_gzmk_dominant_immune_lineage]]**: `CCL5+` 亦为 CD8 T 的经典输出；判定 SC-C4 必须共控 `+SOX10`、`-CD3D/-CD3E/-CD8A`，否则 `CCL5+` 单独没有谱系区分力[r1]。

## Annotation Pitfalls

- **`CCL5+` 不是谱系门控**: `CCL5` 由 T/NK 细胞大量表达，是本库最易发生**ambient RNA / 双细胞**混淆的基因之一；SC-C4 的身份需 `+SOX10` 胶质骨架 + `-PTPRC/-CD3E` 排除[r1]。
- **`IFI27` 是双向标记**: 论文把 `IFI27` 高读作干扰素相关（并引 lupus 类比），低读作 SC-C4/C5 特征；该基因在**不同 cluster 间为极性相反的哑变量**，不可单用做阳性门控[r1]。
- **「chemokine activity」是 GO 富集、非配体–受体证据**: 亚群级 GO 富集不能替代 CellPhoneDB 的发送者权重；本状态的趋化输出**未经受体端配对检验**[r1]。
- **解析度为补充材料级**: SC-C4 的判别基因（`CCR5/CCL5`）主要来自补充图的 dot/violin 层，未报告定量差异倍数与检出率[r1]。
- **无湿台验证**: 作者明确声明该类亚群划分（含 `FBXW7`、`NCMAP/PRX`、`PKNOX1` 等）**尚需功能实验**；本页不做因果解读[r1]。
- **n = 3 例肿瘤，无正常前庭神经 scRNA 对照**: 亚群比例不可跨患者外推（见 [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]）[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0002573`（Schwann cell）[r2]；经 `parent: schwann_cell` 挂接。
- **同簇伙伴**: [[schwann_sc6_fbxw7_dna_damage_repair_state]]（共享相对 `FBXW7` 高位）；FBXW7–SCF 降解轴另见 [[vs_schwann_fbxw7_proteasomal_degradation_dna_repair_axis]]。
- **写读精度**: 本页所有「~0.5」类数值均来自论文补充图的相对表达读数（dot/violin），**非** UMI 绝对计数。
- 队列页：[[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]；分析管线：[[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。