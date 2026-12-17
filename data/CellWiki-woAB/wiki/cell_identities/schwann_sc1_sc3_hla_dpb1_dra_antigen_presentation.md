---
id: schwann_sc1_sc3_hla_dpb1_dra_antigen_presentation
type: cell_identity
granularity: cell_state
title: Vestibular Schwannoma Schwann Cell Subgroup SC-C1/SC-C3 — HLA-DPB1+ HLA-DRA+ S100A6+ MHC-II-Expressing Antigen-Presentation-Like State (SC-C3 additionally MAPK-enriched, FOS/JUNB-high)
aliases: [SC-C1, SC-C3, Schwann SC-C1, Schwann SC-C3, SCC1, SCC3, VS Schwann antigen-presentation state, HLA-DPB1+ HLA-DRA+ S100A6+ Schwann cell, VS Schwann cell MHC-II state]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [vs_mhc2_hla_dpb1_antigen_presentation_hub, vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation, vs_mdc_clec9a_txnip_areg_dendritic, fibroblast]
core_signature:
  rna:
    pos: [HLA-DPB1, HLA-DRA, S100A6, L1CAM, NCAM1]
    lo: [GFAP, AQP4, KCNJ10, GJB1]
    neg: [MPZ, MBP]
---

# Vestibular Schwannoma Schwann Cell Subgroup SC-C1/SC-C3 — HLA-DPB1+ HLA-DRA+ S100A6+ MHC-II-Expressing Antigen-Presentation-Like State

> Two transcriptionally adjacent Schwann-cell subgroups of sporadic vestibular schwannoma that **co-opt an MHC-class-II / leukocyte-like program** (`HLA-DPB1+ HLA-DRA+ S100A6+`, GSVA enriched for *hematopoiesis*) while sitting at the **dedifferentiated, low-myelin** pole (`L1CAM/NCAM1`-high, `KCNJ10/GJB1/MBP`-low). **SC-C3** is the further-derived arm: additionally MAPK-signaling GSVA-enriched and **FOS/JUNB-highest among all six SC subgroups**.

## Contexts

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / SC-C1, SC-C3)
- **RNA** (`10x Chromium 3' v3 scRNA-seq`, 3 tumors VS1–VS3): +HLA-DPB1[r1], +HLA-DRA[r1], +S100A6[r1], +L1CAM[r1], +NCAM1[r1], lo:GFAP[r1], lo:AQP4[r1], lo:KCNJ10[r1], lo:GJB1[r1], lo:MBP[r1]（SC-C1 相对 SC-C5_Myelin 的髓鞘/钾通道程序明显低）[r1]
- **RNA** (`10x`, SC-C1 细节): lo:HLA-C[r1], +IFI27[r1]（IFI27 在 SC-C1/SC-C2/SC-C3/SC-C6 高、在 SC-C4/SC-C5 低）[r1]
- **RNA** (`10x`, SC-C3 细节): +SOX10[r1], hi:FOS[r1], hi:JUNB[r1]（FOS/JUNB 在 SC-C3 为 6 个 SC 亚群中最高）[r1]
- **Pathway** (`GSVA 1.34.0`, MSigDB): SC-C1 与 SC-C3 均**造血（hematopoiesis）富集**——即肿瘤性 Schwann 细胞共用了白细胞/MHC-II 转录程序[r1]
- **Pathway** (`GSVA`, SC-C3 特异): **MAPK signaling** 富集（SC-C1 未报）[r1]
- **Motif/TF program** (`DoRothea` 推断): SC-C3 的 FOS/JUNB（AP-1 家族）活性最高，与 MAPK→AP-1 的损伤应答轴一致[r1]
- **Cell–cell communication** (`CellPhoneDB`, p<0.05): 本状态与 [[vs_mhc2_hla_dpb1_antigen_presentation_hub]] 共享 `HLA-DPB1/HLA-DMA/DPA1/DPB1/DMB` MHC-II 配体端；权重为低–中（论文中未给出本条边的定量权重）[r1]
- **Spatial** (`IHC`, FFPE, 抗 HLA-DPB1 Abcam EPR11226): **弥漫性棕色 HLA-DPB1 阳性**，两名盲法病理医师判读[r1]

### Homo sapiens · Vestibulocochlear nerve (Vestibular schwannoma / dedifferentiation-gradient reading)
- **Pseudotime** (`Monocle-style`): SC-C1/SC-C3 位于 SC 分化轨迹的**非起点端**；轨迹**起点为 SC-C5_Myelin 与 SC-C6_FBXW7**[r1]
- **Authors' interpretation**: SC-C3 的 MAPK 程序 = **去分化/转分化（dedifferentiation / transdifferentiation）** 状态（c-Jun/p38MAPK 损伤应答轴），并被**假设**贡献于肿瘤内血管增殖[r1]

## Distinguishing

- **vs [[schwann_sc5_myelin_ncmap_prx_myelinating]]**: 同一 SC 谱系的对立极。SC-C5_Myelin 为 `+KCNJ10 +GJB1 +MBP +NCMAP +PRX`、`L1CAM`-low、`L1CAM`-high 型蛋白高；本状态为 `L1CAM/NCAM1`-high、`KCNJ10/GJB1/MBP`-low[r1]。
- **vs [[schwann_sc6_fbxw7_dna_damage_repair_state]]**: SC-C6 唯一 `+FBXW7` 且唯一 GSVA 阳性的 MMR/BER/NER 与 ABC transporter；本状态在这些修复通路上为**阴性**（SC-C1/C2/C4 阴性）[r1]。
- **vs [[schwann_sc4_ccr5_ccl5_chemokine_high]]**: SC-C4 为趋化因子活性 GO 富集、`IFI27`-low、相对 `CCL5` 高；本状态 `IFI27` 阳性且不以趋化因子输出为特征[r1]。
- **vs [[vs_mhc2_hla_dpb1_antigen_presentation_hub]] / [[vs_monocyte_derived_macrophage_mdm3_gpnmb_mhc2_antigen_presentation]]**: 后者为**真白细胞**（DC / 单核来源巨噬）的 MHC-II hub 与 MHC-II-high 状态；本状态是**胶质身份的 MHC-II 借用**——`+SOX10`（SC-C3）且保留 `L1CAM/NCAM1`，须先确认非双细胞/ambient。
- **vs [[fibroblast]] / [[vs_fibroblast_sc_niche_stromal]]**: 后者 `DCN/LUM/CYP1B1/OGN`-high、`SOX10`-neg；本状态为 `SOX10+` 胶质身份[r1,r2]。

## Annotation Pitfalls

- **SC-C1 与 SC-C3 合并记账**: 论文将二者作为**同一抗原呈递/去分化轴**讨论（HLA-DPB1/HLA-DRA/S100A6 共高 + hematopoiesis GSVA）。本页按 manifest 以 `cell_state` 记一体两臂；若后续文献能给出判别基因，应拆为两个独立子页[r1]。
- **MHC-II 上皮/胶质借用 ≠ 真实 APC**: `HLA-DPB1/HLA-DRA` 在 Schwann 细胞中的检出须与 `+SOX10`、`-PTPRC`、`-CD68/-CD163` 共控，避免把髓系 ambient RNA 或双细胞读作胶质 MHC-II 表达[r1]。
- **血浆/血样污染风险**: `HLA-C` 在 SC-C1 为**低**（SC-C1 白/灰质信号主要来自 `HLA-DP/DRA` 轴），不能用 `HLA-C` 作为抗原呈递门控[r1]。
- **MAPK→血管增殖为纯假设**: 「去分化/转分化 ↔ 血管增殖」仅有 GSVA + TF 活性相关性支撑，**无任何湿台功能实验**（作者明言尚需功能性验证）[r1]。
- **n = 3 例肿瘤；无正常前庭神经 scRNA 对照**: 「正常髓鞘程序丢失」的比较基线来自既有文献（见 [[schwann_sc5_myelin_ncmap_prx_myelinating]]），非本文自采正常神经[r1]。
- **标签书写不一致**: 论文中 SC-C5 写作 `SC-C5_Myelin` / `SC-C5` / `SCC5` 混用；SC-C1/SC-C3 未报亚型别名称（见 [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]）[r1]。
- **细胞数内部不一致**: 论文不同段落给出 22,309 / 9,877 / 224,309 三种细胞数；本库统一采用 **22,309 高质量细胞**（18 cluster、6 cell type）[r1]。

## References

- [r1] Chu, Y., et al. (2022). Single-cell sequencing reveals the cell map and transcriptional network of sporadic vestibular schwannoma. Frontiers in Molecular Neuroscience. 10.3389/fnmol.2022.984529 | year: 2022 | if: 3.5 | weight: 1.5
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- **谱系锚点**: `CL:0002573`（Schwann cell）[r2]；经 `parent: schwann_cell` 挂接为本库的**前庭神经鞘瘤组织特异 `cell_state`**。
- **队列**: [[chu2022_sporadic_vestibular_schwannoma_scrna_3tumor]]（10x 3' v3，散发性前庭神经鞘瘤 3 例，无 NF2、无术前放化疗）；分析管线见 [[scrna_10x_3p_vs_qc_scdblfinder_progeny_dorothea_workflow]]。
- **MHC-II hub 的跨区室对应**: 本状态是 131-DEG 网络 hub `HLA-DPB1`（degree 10，与 `HLA-DMA/DPA1/DPB1/DMB` 共簇）在**胶质侧**的表达者（见 [[vs_mhc2_hla_dpb1_antigen_presentation_hub]]、[[vs_131_deg_cross_dataset_module_matrix_and_myeloid_complement_hubs]]）。
- **髓系伙伴状态**: [[vs_intermediate_monocyte_ccl4_ccl3_ccr2_nfkb_high]] 的最高 NF-κB 程序被作者假设与 Schwann 细胞的 p75NTR 依赖性存活耦合 —— 与本页 MAPK/去分化假说同属**未验证推论**。