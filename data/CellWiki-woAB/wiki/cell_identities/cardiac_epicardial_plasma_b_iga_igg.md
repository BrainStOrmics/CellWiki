---
id: cardiac_epicardial_plasma_b_iga_igg
type: cell_identity
granularity: cell_state
title: Epicardial Plasma B Cell (IgG+ IGHG1/3/4 vs IgA+ IGHA1; CCR2/CXCR4/TNFRSF13B/TNFRSF17; BAFF–APRIL survival; CCL28–CCR10 axis)
aliases: [B_plasma, Epicardial plasma cell, Epicardium-enriched plasma cell, IgA+ plasma cell, IgG+ plasma cell, B_plasma (epicardial)]
cl_id: CL:0000786
parent: plasma_cell
confused_with: [plasma_cell, b_cell, cardiac_mesothelial_epicardial_immune_barrier, macrophage]
core_signature:
  rna:
    pos: [IGHG1, IGHG3, IGHG4, IGHA1, TNFRSF13B, TNFRSF17, CCR2, CXCR4, MZB1, JCHAIN]
    neg: [MS4A1, PAX5, CD3E]
---

# Epicardial Plasma B Cell (B_plasma)

> **心外膜（epicardium）富集**的浆细胞群：以 `MZB1/JCHAIN` 分泌机器为底，按免疫球蛋白类别 **分为 IgG+（`IGHG1`/`IGHG3`/`IGHG4`）与 IgA+（`IGHA1`）两个空间上彼此分离的定位**；生存依赖 **BAFF–APRIL 轴**（`TNFRSF13B`(TACI)、`TNFRSF17`(BCMA)），归巢依赖 `CCR2`/`CXCR4` 与 **`CCL28`→`CCR10`** 趋化轴[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — epicardium / subepicardium)
- **RNA** (`snRNA`, 整合图谱 + epicardial niche 亚聚类): +IGHG1[r1], +IGHG3[r1], +IGHG4[r1], +IGHA1[r1], +TNFRSF13B[r1], +TNFRSF17[r1], +CCR2[r1], +CXCR4[r1]
- **RNA** (`snRNA`, inherited pan-plasma-cell program): +MZB1[r1], +JCHAIN[r1], -MS4A1[r1], -PAX5[r1]（见 [[plasma_cell]]）
- **Sub-class segregation** (`snRNA` + spatial): **IgG+ 与 IgA+ 呈不同空间定位**；抗 IgA 免疫荧光（IF）在**心外膜下（subepicardial）区**确认 IgA 蛋白信号[r1]
- **Protein / RNA in situ** (`multiplex smFISH`): `TNFRSF13B+` 浆细胞与 `CD68+` 巨噬细胞（`CCL21+`）**共定位**，直接验证浆细胞在 epicardial niche 中与髓系的邻居关系[r1]
- **Niched signalling** (`CellPhoneDB`, 空间共定位状态、限定区域内):
  - 生存/成熟：`LYVE1+IGF1+` MP 的 **`TNFSF13B`(BAFF) → `TNFRSF13B`(TACI)**、**`TNFSF13`(APRIL) → `TNFRSF17`(BCMA)**[r1]
  - 招募/归巢：淋巴内皮 `EC8_ln` 的 **`CCL28` → `CCR10`**（本页以 `CCR10` 侧接收，IgA 归巢轴）[r1]
  - 趋化：[[cardiac_mesothelial_epicardial_immune_barrier]] 与 LYVE1+ MP 来源的 `CCL2 → CCR2`、`CXCL12 → CXCR4`[r1]
  - 基质：`TGFB1 → TGFβRs` 指向 FB2/3/5 与内皮（浆细胞为同 niche 的邻居而非唯一来源）[r1]
- **Niche abundance**: epicardial niche 中**免疫细胞在 immune 侧比 fibrotic 侧更丰富**；B_plasma 为该免疫生态位的组成细胞[r1]
- **Spatial** (`10x Visium` + `cell2location` v0.1 → spot-by-cell → NMF): 属 epicardial immune niche niched factor 的免疫成分；Visium 斑点约 7 核/spot，故为斑块级标记（见 [[cell2location_spatial_deconvolution_nmf]]）[r1]

## Distinguishing

- **vs [[plasma_cell]]（泛浆细胞门控）**: 泛浆细胞为 `MZB1+ SDC1+ JCHAIN+ XBP1+ PRDM1+ TNFRSF17+`、`-MS4A1/-PAX5`；本页的判别轴是 **心外膜定位 + `CCR2`/`CXCR4`/`TNFRSF13B` 归巢–存活面板 + IgG/IgA 亚类分离**，而不是分泌机器本身[r1]。
- **vs [[b_cell]]**: B cell 保留 `MS4A1(CD20)+ PAX5+ CD19+`；本页 `-MS4A1/-PAX5`[r1]。
- **vs [[cardiac_mesothelial_epicardial_immune_barrier]]**: 间皮为单层衬里、`MSLN+` 且提供 `CCL2`/`CXCL12` **配体**；本页为 `PTPRC+` 抗体分泌细胞、以 `CCR2`/`CXCR4` 接收。**配体侧 vs 受体侧不可互判**。
- **IgG+ vs IgA+ 不可合并**: 两者空间定位**分离**（IgA 已在 subepicardial 由 IF 确认蛋白层），故任何「心外膜浆细胞统一高表达某 Ig」的陈述均须写明亚类[r1]。
- **vs 巨噬细胞（`CD68+`/LYVE1+）**: 两者在 smFISH 中共定位但为**不同细胞**；`CD68` 与 `TNFRSF13B` 双标是为确认邻居关系，不得据此把二者视为同一群。
- **ambient RNA 陷阱**: 浆细胞高表达 Ig 转录本，极易在其他液滴中形成 [[ambient_rna_contamination]]；本页 Ig 亚类判读必须辅以**空间/蛋白层证据**（IF anti-IgA + smFISH `TNFRSF13B`）[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49.5

## Notes

- **粒度**：`cell_state`（`parent: plasma_cell`）—— 该群的身份由**解剖定位（心外膜）+ 归巢/存活面板**给出，而非新的浆细胞谱系；`cl_id: CL:0000786` 借用自父代浆细胞本体术语。
- **命名去除论文前缀**：本文簇标签 `B_plasma` 已收入 `aliases`；跨论文通用名为 "epicardial plasma cell"。
- **`TNFRSF13B`/`TNFRSF17` 的语义**：TACI/BCMA 是 **BAFF/APRIL 依赖的生存–类别转换开关**受体，二者阳性提示该群为 **BAFF–APRIL 微环境依赖**；它**不是**恶性/克隆性指标（本文标本为无心脏病供体）。
- **核内 RNA 偏置**：Ig 重链转录本在核内仍高丰度，但 `CCR2`/`CXCR4` 类 GPCR 在 snRNA-seq 中 dropout 高，见 [[snrna_seq]]；阴性读数不可直接作排除。
- **心外膜区室 vs 器官级丰度**：B_plasma 为**心外膜富集**，其比例是 epicardial niche 内比例，**不是**全心免疫比例；且 immune niche > fibrotic niche 的丰度比较限定在两子生态位之间[r1]。
- **采样与形态学**：解剖归属依赖**手动 H&E 注释** + RAGP 区（6 Visium 切片 / 3 例供体）的心外膜下脂肪定位；供体 25 例、20–75 岁、无心律失常[r1]。
- **通讯推断性质**：`CCL28→CCR10`、`TNFSF13B→TNFRSF13B` 等为 **表达相关 + 数据库注释的 CellPhoneDB 推断**（仅限空间共定位状态、限定区域内），并非功能阻断实验[r1]。