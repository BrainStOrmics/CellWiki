---
id: nk_klrc2_adaptive_mhc2
type: cell_identity
granularity: cell_state
title: Adaptive NK Cell (KLRC2/NKG2C-hi, MHC-II+)
aliases: [Adaptive NK, c8-KLRC2, NKG2C+ NK, KLRC2hi NK, CD57+NKG2C+ NK, g2-NKG2C]
cl_id: CL:0000623
parent: nk_cd56dim_cd16hi_cytotoxic
confused_with: [nk_tank_dnajb1_hsp40, nk_nr4a3_adjacent_cytotoxic, nk_cd56dim_cd16hi_cytotoxic]
core_signature:
  rna:
    pos: [KLRC2, LAG3, TIGIT, HLA-DRA, CD74, FCGR3A]
    neg: [CD3D, CD3E, TRAC]
  protein:
    pos: [CD56, CD16, NKG2C, MHC-II]
---

# Adaptive NK Cell (KLRC2/NKG2C-hi, MHC-II+)

> CD56dim CD16hi 隔室内的「适应性」NK 状态：`KLRC2`(NKG2C)hi，共表达 `LAG3` 与 `TIGIT`，并**独特地表达 MHC class II 基因**；在结直肠癌与胃癌的**外周血**中偏富集。

## Contexts

### Homo sapiens · Blood (colorectal / gastric cancer)
- **RNA** (`10x 5' scRNA-seq`, Tang 2023 pan-cancer atlas): +KLRC2[r1], +LAG3[r1], +TIGIT[r1], +HLA-DRA[r1], +CD74[r1], +FCGR3A[r1], -CD3D[r1], -CD3E[r1]
- **血液偏好**：在**结直肠癌**与**胃癌**患者外周血中富集（`Ro/e` > 1，组织偏好比）[r1]
- **MHC-II 独特性**：MHC class II 基因（`HLA-DRA`/`CD74` 等）在本亚群中**独有**地表达，为全图谱 NK 亚群中唯一[r1]
- **功能程序**：激活态，且富集「免疫效应过程正调控（positive regulation of immune effector process）」通路[r1]

### Homo sapiens · Liver (HCC) — flow 验证
- **Protein** (`FACS`): 患者来源适应性 NK 细胞的**功能基因表达更高**，且 MHC class II 蛋白**可由 flow 检出**[r1]

### Homo sapiens · Pan-cancer (multi-tissue, Tang 2023 atlas)
- **RNA** (`scRNA`): *inherits Pan-cancer (multi-tissue, Tang 2023 atlas)*
- 作为 CD56dim CD16hi 隔室的 9 个亚群之一被划分（原始标签 `c8-KLRC2`）[r1]
- **受体谱背景**：抑制性/激活性受体评分在各亚群间差异显著，本亚群处于 CD56dim CD16hi 隔室一侧（与 CD56bright CD16hi 过渡态的最低评分形成对照）[r1]

## Distinguishing

- **vs [[nk_cd56dim_cd16hi_cytotoxic]]（隔室主体）**: 判据是 `KLRC2`(NKG2C)hi + `LAG3`/`TIGIT` + **MHC-II 基因阳性**三者组合；仅凭 `FCGR3A`hi 与 KIR 家族无法区分[r1]。
- **vs [[nk_tank_dnajb1_hsp40]]**: 二者都带「抑制性受体高」的外观，但 TaNK 是 `DNAJB1`/`HSPA1A` 应激轴 + `GZMB` 低 + `PDCD1`/`CTLA4` 近阴性；本页为**激活**态并富集免疫效应正调控通路，不表达 MHC-II[r1]。
- **vs [[nk_nr4a3_adjacent_cytotoxic]]**: c7-NR4A3 富集于癌旁、`NR4A2`/`NR4A3`hi、细胞毒最高；本页偏血液且以 `KLRC2`/MHC-II 定义[r1]。
- **vs 经典 CMV 驱动的 adaptive NK**: 文献中「adaptive NK」常指 `NKG2C+` `CD57+` `FcεRIγ−` 记忆样 NK；**本文未报告 `FCER1G` 缺失或 `CD57` 蛋白层面的分型**，故跨文献命名对读时不可默认为同一严格定义[r1]。

## Annotation Pitfalls

- **「adaptive」是功能状态而非谱系**：本页 `granularity: cell_state`；`LAG3`/`TIGIT`（通常标为耗竭/抑制分子）在此与**激活**共存，不能按 T 细胞的判读逻辑读作耗竭[r1]。
- **MHC-II 阳性的读数污染风险**：`HLA-DRA`/`CD74` 在髓系/B 细胞极高表达，若未先做 `CD3-`/`NCAM1+`/`KLRF1+` 计算门控与 Scrublet（doubletScore > 0.3 剔除）过滤，本亚群极易与**双细胞**混淆（见 [[computational_cell_gating_scrna]]）[r1]。
- **富集方向的组织轴**：`Ro/e` > 1 仅在**血液**中成立（结直肠/胃癌）；不得外推为肿瘤内富集[r1]。
- **`KLRC2` 拷贝数与缺失**：`KLRC2` 存在常见的基因组缺失多态性，群体层面 `KLRC2`+ NK 比例受遗传背景影响，本文未校正该因素[r1]。
- **`TIGIT` 判读与配体侧**：本亚群 `TIGIT` 高，其配体 `NECTIN2`/`PVR` 由 LAMP3⁺ DC 表达（见 [[lamp3_dc_il15_nectin2_nk_support_axis]]），因此 `TIGIT` 阳性既可读作激活伴随，也可读作被抑制的接入点——本文未做方向判定[r1]。

## References

- [r1] Tang, F., Li, J., Qi, L., Liu, C., Wang, Y., Chen, Y., ... & Zhang, Z. (2023). A pan-cancer single-cell panorama of human natural killer cells. Cell, 186(19), 4235-4251. | year: 2023 | if: 45.5 | weight: 44

## Notes

- 本页为 `granularity: cell_state`，`parent` 指向 [[nk_cd56dim_cd16hi_cytotoxic]]。
- 参考上下文：[[pan_cancer_nk_atlas_tang2023]]；整合方法见 [[bbknn_batch_integration]]。
- **作者自陈 caveat**：MHC-II 表达由转录组发现、HCC flow 部分验证，其在抗原呈递中的**功能**含义未被实验检验；本亚群的富集结论为组织偏好比（`Ro/e`）统计，未做事后配对分层[r1]。