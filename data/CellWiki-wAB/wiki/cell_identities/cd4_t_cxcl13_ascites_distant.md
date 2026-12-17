---
id: cd4_t_cxcl13_ascites_distant
type: cell_identity
granularity: cell_state
title: CD4-c5-CXCL13 T Cell — Tumor-Retained, Ascites-Distant (CXCL13+ CD4+ T)
aliases: [CD4-c5-CXCL13, CXCL13+ CD4 T cell, CXCL13+ Tph-like CD4 T, follicular-helper-like CD4 T]
cl_id: CL:0000545
parent: cd4_t_cell
confused_with: [cd4_t_cell, cd4_treg, cd8_exhausted_t_cell]
core_signature:
  rna:
    pos: [CXCL13, CD4, CD3D, CD3E, PDCD1]
    neg: [CD8A, CD8B]
---

# CD4-c5-CXCL13 T Cell (Tumor-Retained, Ascites-Distant)

> 表达 `CXCL13` 的 CD4+ T 细胞状态：**肿瘤驻留（tumor-retained）**、**腹水远离（ascites-distant；OR=0.35）**，与 Treg 一同构成肿瘤内持续存在的 CD4 群体；在 HCC 配体–受体网络中属**受体基因数最高**的淋巴细胞簇之一（**83 个**）。

## Contexts

### Homo sapiens · Liver (HCC / tumor-retained CXCL13+ CD4)  <!-- Primary: HCC; Substate: ascites-distant -->
- **RNA** (`10x 3' scRNA + SMART-seq2`, Harmony-integrated): +CXCL13[r1], +CD4[r1], +CD3D[r1], +CD3E[r1], +PDCD1[r1], -CD8A[r1], -CD8B[r1]
- **Tissue preference** (`Ro/e`, ascites vs tumor / adjacent liver / LN / blood): **腹水远离**，肿瘤侧持续存在，**OR=0.35**[r1]
- **L–R interaction** (`ligand–receptor inference`): 表达 **83 个受体基因** —— 与 `CD8-c7-PDCD1`（Tex，83）并列**最高**的淋巴细胞受体簇；被 LAMP3+ DC（114 个配体基因，最高发送者）经 `CD274/PDCD1LG2–PDCD1`、`CCL19–CCR7`、`CCL22–CCR4` 等轴接合（见 [[lamp3_dc_pd1_tim3_immune_hub_hcc]]）[r1]
- **RNA** (`SMART-seq2` 深读): 该状态在浅层 10x 中 `CXCL13`/`PDCD1` 检出率低，须依赖整合后的跨平台注释（见 [[harmony_sc_sn_integration_cd45_hcc_zhang2019]]）[r1]

## Distinguishing

- **vs [[cd4_treg]]**: 二者在肿瘤内**共同持续**（Treg 为 `CD4-c6-FOXP3`），但本状态为 `+CXCL13`、`FOXP3−`、`IL2RA` 相对低；**禁止**把「tumor-persistent CD4」合并为同一簇[r1]。
- **vs [[cd4_t_cell]]**: 本状态是 CD4 谱系内的**功能状态**（`CXCL13+`），非独立谱系；须与 `CD4-c3-IL-7R`（central memory）、`CD4-c4-TCF7` 等并列判别[r1]。
- **vs [[cd8_exhausted_t_cell]]**: Tex（`CD8-c7-PDCD1`）同为 `CXCL13`/`PDCD1` 表达且受体基因数并列最高，但为 `CD8A+ CD8B+ CD4−`[r1]；在 10x droplet 数据中 CD4/CD8 混合簇须**整合后**方能拆分，勿单凭 `CXCL13+` 判谱系[r1]。
- **vs 腹水极淋巴细胞**: 腹水内富集的是 `CD8-c1-MKI67`（OR=4.63）等；本状态与之方向**相反**（OR=0.35）[r1]。

## References

- [r1] Zhang, Q., He, Y., Luo, N., Patel, S. J., Han, Y., Gao, R., ... & Zhang, Z. (2019). Landscape and Dynamics of Single Immune Cells in Hepatocellular Carcinoma. Cell, 179(4), 829-845.e20. 10.1016/j.cell.2019.10.003 | year: 2019 | if: 45.5 | weight: 42

## Notes

- **状态粒度**: 本页按 `cell_state` 记账；`parent: cd4_t_cell`。原文聚类标签 `CD4-c5-CXCL13` 已收入 aliases。
- **OR=0.35 的方向**: 为腹水相对肿瘤的 `Ro/e` 读出 —— 读作「**腹水远离**」而非「肿瘤富集」；引用时须保留原文的对比轴定义[r1]。
- **受体端记账**: 83 个受体基因是**簇级受体数**统计，不等于逐细胞受体共表达；配体端与受体的配对是**推断层**（L–R inference），未经蛋白层验证[r1]。
- **与 DC hub 的关系**: 本文共表达 `CXCL13` 的 CD4 与 Tex、Treg、proliferative T 同被 LAMP3+ DC 接合；TCGA LIHC（366 例）中 LAMP3+ DC signature 与 Tex（R=0.51, p<2.2e-16）与 Treg（R=0.44, p<2.2e-16）相关，与 cytotoxic T 相关性较弱（R=0.26）[r1]。
- **命名坑点**: `Tph`（外周辅助样）/ `Tfh` 样等既有命名在本文**未使用**；如需跨库对齐，须以 `+CXCL13` + `+PDCD1` + `-FOXP3` + CD4 谱系为准，并标注体系来源。