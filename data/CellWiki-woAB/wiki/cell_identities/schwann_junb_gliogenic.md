---
id: schwann_junb_gliogenic
type: cell_identity
granularity: cell_state
title: JUNB+ Gliogenic Schwann Cell (Microenvironment-Modulating)
aliases: [JUNB+ SC, JUNB-high Schwann cell, VS SC cluster JUNB+, Repair-like JUNB+ Schwann cell]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_pmp2_biosynthetic, schwann_vegfa_angiogenic, schwann_novhi_axonogenic]
core_signature:
  rna:
    pos: [JUNB, SOX2, S100B, PMP2, NRXN1, RELN, CADM2]
    neg: [PTPRC, COL1A1, PECAM1]
  protein:
    pos: [S100B]
    neg: [CD45, CD31]
---

# JUNB+ Gliogenic Schwann Cell (Microenvironment-Modulating)

> VS Schwann-cell sub-state marked by **JUNB** (AP-1 家族) on the pan-Schwann backbone, enriched for gliogenesis plus **myeloid-differentiation / hemopoiesis-regulation** programs and spatially coupled to macrophage presence[r1].

## Contexts

### Homo sapiens · Vestibular Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`BD Rhapsody scRNA-seq`, VS1–VS3; see [[bd_rhapsody_scrnaseq]]): +JUNB[r1], +SOX2[r1], +S100B[r1], +PMP2[r1], +NRXN1[r1], +RELN[r1], +CADM2[r1], +PRIMA1[r1], +FOXD3[r1], -PTPRC[r1], -COL1A1[r1], -PECAM1[r1]
- **Program** (`GO / GSEA`): `prog:gliogenesis`, `prog:myeloid cell differentiation`, `prog:regulation of hemopoiesis`, `prog:nervous system development`[r1]
- **Spatial** (`Visium ST` + MISTy 多视图): 空间分布与 **macrophage 丰度显著相关**；其亚型丰度可由 **macrophage 存在**预测[r1]
- **Niche**: 隶属 MISTy 四模块中的 `niche:Macrophage–PMP2+–JUNB+` 模块（与 [[schwann_pmp2_biosynthetic]] 共享 macrophage 邻域轴）[r1]
- **Spatial** (`CellChat V2`, VS_S2): 接收来自 fibroblast 的 **IGF** 边（IGF → NOVhi、VEGFA+ 之外亦覆盖 JUNB+、PMP2+）[r1]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / Antoni-B-enriched substate)
- **Spatial** (`Visium ST` 生态型): 本群富集区主要落入 [[spatial_ecotype_antoni_b_barrier_cc5]]（`prog:inflammatory regulation`、SC 35 / Fibro 33 / Macro 20）与 [[spatial_ecotype_transition_cc1]]（SC 52 / Fibro 25 / Macro 16）[r1]
- **Prior-literature anchoring**: Barrett 等在更大肿瘤队列中发现 VS-Schwann cell 呈**损伤样表型**并经 CSF1 招募髓系[r2]；本群的 `prog:myeloid cell differentiation / regulation of hemopoiesis` 与 macrophage 邻域耦联与该观察方向一致（但本队列未做配体-受体阻断验证）[r1,r2]

## Distinguishing

- **vs [[schwann_pmp2_biosynthetic]]**: 两者共享同一 macrophage 邻域模块且 GO 项部分重叠，但 PMP2+ 以 `prog:cytoplasmic translation`（logP ≈ 52）、`prog:ribonucleoprotein complex biogenesis`、`prog:RNA splicing` 为核心且分布更广泛[r1]；本群以 `prog:gliogenesis / myeloid cell differentiation` 为特征[r1]。两者**不能仅凭 PMP2 表达区分**（PMP2 在泛 Schwann 骨架中普遍检出，故被用作亲本门控基因[r1]）。
- **vs [[schwann_vegfa_angiogenic]]**: VEGFA+ 定位于肿瘤核心中央、与任何非 Schwann 区室丰度**无**空间相关[r1]；本群的判别性证据恰恰是**与 macrophage 的空间共变**[r1]。
- **vs [[schwann_novhi_axonogenic]]**: NOVhi 以 `prog:axon development / synapse organization` 为主、高表达区远离 fibroblast 主导区并与 VEGFA+ 正共定位[r1]；本群则位于 macrophage 邻近位点。
- **vs pan-[[schwann_cell]]**: 泛胶质门控相同；判别唯一依赖 `+JUNB` 与对应 GO 程序。JUNB 属 AP-1 立早基因，注释时须排除解离应激假阳性（见下）。
- **非胶质排除（免疫/血管双细胞筛查）**：沿用泛 Schwann 页的阴性门控——转录层 `-PTPRC`（蛋白层即 `-CD45`）、`-PECAM1`（蛋白层即 `-CD31`）与 `-COL1A1`[r1]；本群紧邻 macrophage，髓系双细胞是本页最主要的假阳性来源，须以 `-CD68/-CD74/-C1QA/-MS4A7` 进一步核实[r1]。

## Annotation Pitfalls

- **JUNB 是立早/应激基因**：组织解离与酶消化（本流程 37 °C 30–120 min）可诱导 `JUNB/FOS/JUN` 程序；若同批样本中 `FOS/JUN` 同步升高，应怀疑技术性 AP-1 激活而非真实亚状态[r1]。
- **GO 项非细胞身份证据**："regulation of hemopoiesis" 在非造血细胞中出现是**转录程序相似性**（而非髓系污染）的读数；须以 `-PTPRC/-CD68/-CD74/-C1QA` 明确排除 macrophage 双细胞/rna soup 污染[r1]。
- **聚类分辨率限制**：亚型划分基于 2,000 HVG / 25 PC 的 UMAP 聚类与 Wilcoxon DEG（|log₂FC|>0.5, min.pct>25%）；macrophage 邻域相关为**群组水平**的空间统计，无法归因到单细胞[r1]。
- **未做功能验证**：CSF1–CSF1R 或 JUNB 依赖的髓系招募在本研究中仅为关联[r1]，不可作为机制定论。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3
- [r2] Barrett, et al. (prior vestibular schwannoma scRNA-seq/scATAC-seq cohort; cited in [r1]) — injury-like VS Schwann cells recruit myeloid cells via CSF1. | year: na | if: na | weight: 1

## Notes

- `parent` 为 [[schwann_cell]]；`JUNB+` 为该研究提出的新命名亚状态，无独立 Cell Ontology 词条，沿用亲本 `CL:0002573`[r1]。
- 空间依赖网络全貌见 [[misty_multiview_spatial_dependency_sc_niche]]；fibroblast→SC 信号细节见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]。
- 亚型连续谱定位：PMP2+ / NOVhi（生物合成、神经发育）→ **JUNB+（修复/微环境调节）** → VEGFA+（血管生成组织者）→ PRX+（成熟髓鞘化）[r1]。