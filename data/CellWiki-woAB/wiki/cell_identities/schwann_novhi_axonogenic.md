---
id: schwann_novhi_axonogenic
type: cell_identity
granularity: cell_state
title: NOVhi Schwann Cell (Axonogenesis/Synapse Organization)
aliases: [NOVhi SC, NOV-high Schwann cell, CCN3hi Schwann cell, VS SC cluster NOVhi]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_vegfa_angiogenic, schwann_prx_myelinating_mature, schwann_pmp2_biosynthetic]
core_signature:
  rna:
    pos: [NOV, SOX2, S100B, PMP2, NRXN1, RELN, CADM2]
    neg: [PTPRC, COL1A1, PECAM1]
  protein:
    pos: [S100B]
    neg: [CD45, CD31]
---

# NOVhi Schwann Cell (Axonogenesis/Synapse Organization)

> VS Schwann-cell sub-state defined by high **NOV (CCN3)** on the pan-Schwann backbone, enriched for axon development and synapse-organization programs and physically co-localized with [[schwann_vegfa_angiogenic]] in the tumor core[r1].

## Contexts

### Homo sapiens · Vestibular Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`BD Rhapsody scRNA-seq`, VS1–VS3; see [[bd_rhapsody_scrnaseq]]): hi:NOV[r1], +SOX2[r1], +S100B[r1], +PMP2[r1], +NRXN1[r1], +RELN[r1], +CADM2[r1], +PRIMA1[r1], +FOXD3[r1], -PTPRC[r1], -COL1A1[r1], -PECAM1[r1]
- **Program** (`GO / GSEA`): `prog:axon development`, `prog:axonogenesis`, `prog:synapse organization`, `prog:cell-substrate adhesion`, `prog:wound healing`[r1]
- **Spatial** (`Visium ST` + MISTy juxta, r=5 ≈ 200 µm): 与 [[schwann_vegfa_angiogenic]] **正共定位**[r1]
- **Spatial** (`MISTy` 多视图预测): 本亚型的高表达区**远离 fibroblast 主导区**，但其空间分布**可由 fibroblast 分布预测**[r1]——即 fibroblast 密度是 NOVhi 的间接/负向邻域指示器
- **Niche**: 隶属 MISTy 四模块中的 `niche:Mast–NOVhi–VEGFA+` 模块[r1]
- **Spatial** (`CellChat V2`, VS_S2): fibroblast 的 **FGF 与 IGF** 强边投射至本群（IGF 亦覆盖 JUNB+、PMP2+；FGF/IGF → NOVhi 与 VEGFA+ 为 fibroblast 中心化最强边之一）[r1]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / Antoni-A substate)
- **Spatial** (`Visium ST` 生态型): 本群高丰度区主要落入 Antoni-A 的 [[spatial_ecotype_antoni_a_axonogenic_cc3]]（`prog:axonogenesis / axon guidance / synapse assembly`）与 [[spatial_ecotype_antoni_a_angiogenic_cc2]] 交界带[r1]

## Distinguishing

- **vs [[schwann_vegfa_angiogenic]]**: 二者正共定位且同属一个 MISTy 模块，但本群以 `hi:NOV` + `prog:axon development` 为主[r1]，VEGFA+ 以 `+VEGFA` + `prog:angiogenesis` 为主且是出边最厚的血管信号源[r1]。共定位提示二者可能代表**同一肿瘤核心微环境内的互补分工**，而非同一状态（尚无克隆性证据）[r1]。
- **vs [[schwann_prx_myelinating_mature]]**: PRX+ 表达成熟髓鞘化 `+NCMAP/+MAG`，以 `prog:aerobic respiration / ATP metabolism` 为代谢特征，并由 fibroblast 密度预测、围绕 fibroblast 高表达区分布[r1]；本群的 `prog:axonogenesis / synapse organization` 更接近**发育/再生样**而非成熟髓鞘化程序。
- **vs [[schwann_pmp2_biosynthetic]]**: PMP2+ 以 `prog:cytoplasmic translation`（logP ≈ 52）为核心且空间上跟随 macrophage[r1]；本群不以翻译程序为特征，macrophage 亦非其邻域预测因子。
- **vs pan-[[schwann_cell]]**: 泛胶质门控一致；判别靠 `hi:NOV` 与发育/轴突程序，而不是 `MPZ/MBP` 等成熟髓鞘基因[r1]。
- **非胶质排除（免疫/血管双细胞筛查）**：沿用泛 Schwann 页的阴性门控——转录层 `-PTPRC`（蛋白层即 `-CD45`）、`-PECAM1`（蛋白层即 `-CD31`）与 `-COL1A1`[r1]；本群高表达区与 fibroblast 主导区互斥，但仍需排除 fibroblast 双细胞[r1]。

## Annotation Pitfalls

- **NOV 命名混淆**：`NOV` 即 `CCN3`，注释表/基因集里可能以任一符号出现；若用 CCN 家族基因集做打分需避免把 `CCN1/CYR61`、`CCN2/CTGF` 混入[r1]。
- **"远离 fibroblast" ≠ "与 fibroblast 无关"**：空间富集区远离 fibroblast 主导区，但 fibroblast 分布是该亚型分布的**最佳预测变量**（负向邻域关系），因此 fibroblast 高的样本不应被简单判为 NOVhi 低[r1]。
- **样本特异架构效应**：VS_S2 中 fibroblast 对 Schwann 的预测力增强、macrophage 共定位减弱；跨样本比较 NOVhi 邻域关系时须先核对生态型组成（见 [[spatial_ecotype_transition_cc1]]）[r1]。
- **无正常前庭神经对照**：`prog:axonogenesis` 是否代表残余正常神经鞘成分、修复样状态或肿瘤内在程序，无法在本队列内区分[r1]。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3

## Notes

- `parent` 为 [[schwann_cell]]。`NOVhi` 属该研究提出的**新命名亚状态**，尚无独立 Cell Ontology 词条，沿用亲本 `CL:0002573`[r1]。
- 与本群相关的空间依赖网络详见 [[misty_multiview_spatial_dependency_sc_niche]]；fibroblast→SC 信号的配体-受体细节见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]。
- 各亚型（NOVhi / JUNB+ / PMP2+ / VEGFA+ / PRX+）构成由生物合成与神经发育（PMP2+、NOVhi）→ 修复/微环境调节（JUNB+）→ 血管生成组织者（VEGFA+）→ 成熟髓鞘化（PRX+）的**连续谱**[r1]。