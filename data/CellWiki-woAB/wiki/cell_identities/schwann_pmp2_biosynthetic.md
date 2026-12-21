---
id: schwann_pmp2_biosynthetic
type: cell_identity
granularity: cell_state
title: PMP2+ Biosynthetic Schwann Cell (Translation-High)
aliases: [PMP2+ SC, PMP2hi Schwann cell, Biosynthetic Schwann cell, VS SC cluster PMP2+]
cl_id: CL:0002573
parent: schwann_cell
confused_with: [schwann_junb_gliogenic, schwann_prx_myelinating_mature, schwann_novhi_axonogenic]
core_signature:
  rna:
    pos: [PMP2, SOX2, S100B, NRXN1, RELN, CADM2, PRIMA1, FOXD3]
    neg: [PTPRC, COL1A1, PECAM1]
  protein:
    pos: [S100B]
    neg: [CD45, CD31]
---

# PMP2+ Biosynthetic Schwann Cell (Translation-High)

> Widespread VS Schwann-cell sub-state dominated by a **cytoplasmic-translation / ribonucleoprotein-biogenesis** program (GO `cytoplasmic translation` logP ≈ 52) on the pan-Schwann backbone, spatially coupled to macrophage presence[r1].

## Contexts

### Homo sapiens · Vestibular Nerve / Cerebellopontine Angle (Vestibular Schwannoma)
- **RNA** (`BD Rhapsody scRNA-seq`, VS1–VS3; see [[bd_rhapsody_scrnaseq]]): +PMP2[r1], +SOX2[r1], +S100B[r1], +NRXN1[r1], +RELN[r1], +CADM2[r1], +PRIMA1[r1], +FOXD3[r1], -PTPRC[r1], -COL1A1[r1], -PECAM1[r1]
- **Program** (`GO / GSEA`): `prog:cytoplasmic translation` (**logP ≈ 52**, 本研究最强富集项), `prog:ribonucleoprotein complex biogenesis`, `prog:RNA splicing`[r1]
- **Spatial** (`Visium ST`): 分布**广泛**（不局限于单一生态型）；与 **macrophage 存在**空间相关，亚型丰度可由 macrophage 预测[r1]
- **Niche**: 隶属 MISTy 四模块中的 `niche:Macrophage–PMP2+–JUNB+` 模块，与 [[schwann_junb_gliogenic]] 共享 macrophage 邻域轴[r1]
- **Spatial** (`CellChat V2`, VS_S2): 接收来自 fibroblast 的 **IGF** 边（IGF → NOVhi / VEGFA+ / JUNB+ / PMP2+）[r1]

### Homo sapiens · Vestibular Nerve (Vestibular Schwannoma / Antoni-A and Antoni-B)
- **Spatial** (`Visium ST` 生态型): 在两类病理均有分布——Antoni-A 的 [[spatial_ecotype_antoni_a_angiogenic_cc2]] / [[spatial_ecotype_antoni_a_axonogenic_cc3]] 与 Antoni-B 的 [[spatial_ecotype_antoni_b_barrier_cc5]] 中均可检出[r1]

## Distinguishing

- **vs [[schwann_junb_gliogenic]]**: 二者同属 macrophage 邻域模块，但本群核心是 `prog:cytoplasmic translation`（logP ≈ 52）+ `ribonucleoprotein complex biogenesis` + `RNA splicing`[r1]，JUNB+ 核心是 `prog:gliogenesis / myeloid cell differentiation / regulation of hemopoiesis`[r1]。
- **vs [[schwann_prx_myelinating_mature]]**: PRX+ 代表**成熟髓鞘化/代谢活跃**状态，表达 `+NCMAP/+MAG` 且以 `prog:aerobic respiration / ATP metabolism / ribose phosphate metabolism` 为特征，其分布由 fibroblast 密度预测并**环绕 fibroblast 高表达区**[r1]；本群不依赖 fibroblast 邻域而以巨噬细胞邻域为特征。
- **vs [[schwann_vegfa_angiogenic]] / [[schwann_novhi_axonogenic]]**: 后两者均在 5-spot 半径内正共定位并同属 `Mast–NOVhi–VEGFA+` 模块[r1]；本群与该模块无关。
- **vs pan-[[schwann_cell]]**: **PMP2 本身不能用于区分本群**——PMP2 是泛 Schwann 门控基因（"Schwann cell" 谱系定义 marker 之一）[r1]；判别须依赖翻译/RNP 程序打分。
- **非胶质排除（免疫/血管双细胞筛查）**：沿用泛 Schwann 页的阴性门控——转录层 `-PTPRC`（蛋白层即 `-CD45`）、`-PECAM1`（蛋白层即 `-CD31`）与 `-COL1A1`[r1]；本群分布广泛且与 macrophage 相关，须排除髓系双细胞[r1]。

## Annotation Pitfalls

- **"PMP2+ = 一个亚型" 的误读**：`PMP2` 出现在全部 5 个 VS Schwann 亚状态（及泛 Schwann 门控）中，用 `PMP2` 单独命名/富集会把本群与 JUNB+、NOVhi 混为一谈；本群标识应绑定翻译程序而非单基因[r1]。
- **核糖体基因主导 HVG 风险**：`prog:cytoplasmic translation` 高分常由 `RPL*/RPS*` 家族驱动；在 LogNormalize + 2,000 HVG 流程中需核查核糖体基因是否占据 HVG 前列，否则亚型划分可能被技术性转录活性差异主导[r1]。
- **翻译信号 vs snRNA-seq 兼容性**：若以 snRNA-seq 复核本群，胞浆核糖体 mRNA 丢失会使该程序系统性偏低（参见 [[snrna_seq]]），不可直接按本页阈值否决本群[r1]。
- **macrophage 邻域相关为群组统计**：相关在 spot/样本水平计算，不能推断单细胞直接接触或配受体细胞对；本队列亦无功能验证[r1]。

## References

- [r1] Dong, W., et al. (2025). Integrating single-cell and spatial transcriptomics reveals the cellular heterogeneity of vestibular schwannoma. npj Precision Oncology. 10.1038/s41698-025-01028-y | year: 2025 | if: 6.8 | weight: 6.3

## Notes

- `parent` 为 [[schwann_cell]]；`PMP2+` 为该研究提出的新命名亚状态，无独立 Cell Ontology 词条，沿用亲本 `CL:0002573`[r1]。
- **未匹配样本提示**：scRNA-seq（VS1–VS3）与 Visium（VS_S1、VS_S2）来自不同患者，"分布广泛"仅指两例 ST 所见[r1]。
- 亚型连续谱定位：**PMP2+** / NOVhi（生物合成、神经发育）→ JUNB+（修复/微环境调节）→ VEGFA+（血管生成组织者）→ PRX+（成熟髓鞘化）[r1]。
- 空间依赖网络全貌见 [[misty_multiview_spatial_dependency_sc_niche]]；fibroblast→SC 信号见 [[fibroblast_schwann_cellchat_psap_spp1_axis]]。