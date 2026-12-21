---
id: cardiac_mesothelial_epicardial_immune_barrier
type: cell_identity
granularity: cell_type
title: Epicardial Mesothelial Cell (CCL2/CXCL12/SLPI/RARRES2/CXCL1/CXCL6/CXCL8/CCL-family; antimicrobial + neutrophil-recruiting immune barrier)
aliases: [Epicardial mesothelial cell, Mesothelial cell (epicardium), Epicardium mesothelium, Mesothelial, MC (epicardial)]
cl_id: CL:0002462
parent: fibroblast
confused_with: [fibroblast, cardiac_activated_fibroblast_fb4_postn, endothelial_cell, lymphatic_endothelial_cell]
core_signature:
  rna:
    pos: [CCL2, CXCL12, SLPI, RARRES2, CXCL1, CXCL6, CXCL8, MSLN]
    neg: [PECAM1, PTPRC, MYH11]
---

# Epicardial Mesothelial Cell

> 覆盖**心外膜（epicardium）**的间皮单层细胞，四个心腔（LV/RV/LA/RA）**普遍存在**[r1]。其核心身份不是基质沉积，而是**抗微生物 + 趋化免疫细胞**的屏障表型：`CCL2`、`CXCL12`、`SLPI`（分泌性白细胞蛋白酶抑制物）、`RARRES2`（chemerin）、`CXCL1`/`CXCL6`/`CXCL8` 与一组 CCL 趋化因子[r1]。作者提出其为 **抵御肺来源病原体的防御屏障**[r1]。

## Contexts

### Homo sapiens · Heart (adult, normal — epicardium, all 4 chambers)
- **RNA** (`snRNA`, 整合图谱): +CCL2[r1], +CXCL12[r1], +SLPI[r1], +RARRES2[r1], +CXCL1[r1], +CXCL6[r1], +CXCL8[r1], +CCL-family (`CCL1`–`CCL8`)[r1]
- **RNA** (`snRNA`, identity anchor): 间皮本体标记 `MSLN`[r1] 与间皮形态学（H&E 单层）共同定位——**手动 H&E 解剖注释**是本文心外膜区室判定的组成步骤[r1]
- **Spatial** (`10x Visium` + `cell2location` v0.1 → spot-by-cell → NMF niched factors): 定义 **epicardial immune niche** 与 **epicardial fibrotic niche** 两个心外膜因子；间皮单层为两因子共享的上皮边界面[r1]（见 [[cell2location_spatial_deconvolution_nmf]]）
- **Niched signalling** (`CellPhoneDB`, 空间共定位状态、限定区域内): 侧出 `CCL2 → CCR2`、`CXCL12 → CXCR4`（指向 [[cardiac_epicardial_plasma_b_iga_igg]] 与 LYVE1+IGF1+ MP）；`CXCL1/6/8` 类 ELR+ CXCL 指向中性粒细胞招募[r1]
- **Niche composition** (`epicardial immune niche`): 间皮单层 + subepicardial 纤维化带 + [[cardiac_epicardial_plasma_b_iga_igg]]（IgG+/IgA+ 分区）+ `LYVE1^hi IGF1+` 巨噬细胞（`CCL2`/`CXCL12`/`TNFSF13B`(BAFF)/`TGFB1`）+ `EC8_ln` 淋巴内皮（`CCL28` → `CCR10`、`TGFB1`）+ `EC6_vec`；**免疫细胞在 immune niche 中比 fibrotic niche 更丰富**[r1]
- **Section anatomy**: 心外膜 / 心外膜下脂肪（**RAGP**，6 张 Visium 切片 / 3 例供体）是自主神经支配的定位参照[r1]
- **Assay caveat**: 心外膜为**单层薄结构**，Visium 斑点（平均约 7 个核/spot）在其上会同时捕获 subepicardial 成纤维细胞与免疫细胞信号 —— 单点阳性不等于间皮转录本[r1]

## Distinguishing

- **vs [[fibroblast]] / [[cardiac_activated_fibroblast_fb4_postn]]**: 间皮细胞高表达 `MSLN`/`SLPI`/`RARRES2` 与 ELR+ CXCL 趋化因子簇，而**不以 `COL1A1`/`POSTN`/`TNC` 基质模块定义**；反之活化 FB4 为 `POSTN+ TNC+ COL1A1+` 且无间皮 marker[r1]。心外膜下纤维化带（FB2/3/5）与间皮单层**共处一行 H&E、必须分开注释**。
- **vs [[endothelial_cell]]（`EC6_vec`）与 `EC8_ln` 淋巴内皮**: 内皮为 `PECAM1+`、间皮 `-PECAM1`；`EC8_ln` 提供 `CCL28`，间皮提供 `CCL2`/`CXCL12`，两者在 epicardial niche 中**角色互补而非同一**细胞[r1]。
- **vs [[smooth_muscle_cell]] / [[pericyte]]**: 间皮为单层衬里细胞，不表达 `MYH11`/contractile 模块[r1]。
- **心包/胸膜间皮的组织语境**: 本页限定为**心脏心外膜间皮**（本文 4 腔室采样）；跨器官（胸膜、腹膜）间皮虽共享 `MSLN`/`KRT` 类程序，但本文未做跨组织比对，禁止直接搬运 `CCL1`–`CCL8` 全谱作为泛间皮门控。
- **不可与免疫细胞混读**: 作者提出间皮为「肺来源病原体的防御屏障」，属**位置与趋化因子表达的假说**；间皮 `CCL2/CXCL12` 为**配体侧**，免疫侧受体（`CCR2`/`CXCR4`）在免疫细胞上 —— 不得把 `CCR2+` 细胞判为间皮[r1]。

## References

- [r1] Kanemaru, K., Cranley, J., Muraro, D., Miranda, A. M. A., Ho, S. Y., Wilbrey-Clark, A., ... & Teichmann, S. A. (2023). Spatially resolved multiomics of human cardiac niches. Nature, 619(7971), 801-810. 10.1038/s41586-023-06311-1 | year: 2023 | if: 50.5 | weight: 49.5

## Notes

- **粒度与本体借用**：`granularity: cell_type`、`parent: fibroblast`（间皮属中胚层间充质衍生谱系）；`cl_id: CL:0002462` 为 **mesothelial cell** 的本体术语，来源组织的限定（epicardium）不在 CL ID 内。
- **命名去除论文前缀**：本文以心外膜区室的 mesothelial 细胞参与 epicardial niche 因子构建；无独立簇编号前缀。
- **snRNA 偏置**：本图谱基因表达以核内 RNA 为主[r1]；`CCL1`–`CCL8`、`CXCL8` 类趋化因子在核内读数偏低，见 [[snrna_seq]]。`SLPI`/`RARRES2` 类分泌因子在核内仍有稳定检出。
- **「防御屏障」是假说**：作者的表述基于 (i) 间皮覆盖四个心腔的表面位置、(ii) `SLPI`（蛋白酶抑制）与 `RARRES2`（chemerin）的抗菌/免疫调节注释、(iii) ELR+ CXCL 中性粒细胞趋化表达；**本文未做病原感染模型或功能阻断**，故不得作为已验证机制引用。
- **采样 caveat**：供体为 25 例无心脏病/无心律失常移植供体（20–75 岁）；心外膜脂肪与 RAGP 仅部分切片覆盖（6 张 Visium 切片 / 3 例）[r1]。
- **免疫细胞富集方向**：epicardial niche 内**免疫细胞在 immune 侧比 fibrotic 侧更多**，因此凡引用「epicardial immune」的丰度陈述必须标注所属子生态位[r1]。
- **与心房/心室比例的关系**：间皮细胞在本文归入成纤维细胞/FB 大类计数，跨腔室的 FB 比例不可直接等同于「活化 FB」或「间皮」比例。