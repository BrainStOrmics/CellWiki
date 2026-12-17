---
id: fetal_fibroblast_s3_hand1_wnt4_dlk1_vasculature_niche
type: cell_identity
granularity: cell_state
title: Fetal S3 Stromal Progenitor (HAND1+ WNT4+ DLK1+ vasculature-niche)
aliases: [S3 fibroblast, S3 stromal progenitor, HAND1+ WNT4+ DLK1+ fibroblast, fetal primitive fibroblast S3, vasculature-niche fibroblast, C7+ CCDC80+ stromal progenitor]
cl_id: CL:0000057
parent: fibroblast
confused_with: [fibroblast_col15a1_progenitor, fibroblast_s4_ccl19_ccl21_cxcl13_lymphoid_organizer, fibroblast_s1_submucosal_structural, pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]
core_signature:
  rna:
    pos: [HAND1, WNT4, DLK1, C7, CCDC80]
    neg: [ACTA2, EPCAM, PTPRC, PECAM1]
  chromatin:
    motifs: [NR2F1]
---

# Fetal S3 Stromal Progenitor (HAND1+ WNT4+ DLK1+ vasculature-niche)

> 人胎儿肠壁**最主要、最异质**的间充质群体（Kinchen S1–S4 命名下的 **S3**）；核心门控 `HAND1+ WNT4+ DLK1+`、`+C7 +CCDC80`，**增殖富集**；ST 上紧贴**血管**、成人中聚于大血管周围 → 解读为**血管生态位（vasculature-niche）细胞**；被提出为 pericyte / myofibroblast / fibroblast 各流的**共同祖细胞**。

## Contexts

### Homo sapiens · Small intestine & Colon (fetal, 8–22 PCW)
- **RNA** (`10x 3' droplet`, full-thickness fetal gut, 24,081 间充质细胞): +HAND1[r1], +WNT4[r1], +DLK1[r1], +C7[r1], +CCDC80[r1], -ACTA2[r1], -EPCAM[r1], -PTPRC[r1], -PECAM1[r1]
- **RNA** (`10x 3' droplet`, 组成): 16 个成纤维细胞簇中体量最大、异质性最高；随孕周**占比变化**并与循环（cycling）亚群部分重叠[r1]
- **Chromatin / Program** (`TF module AUC`): motif:NR2F1[r1] — 调控未成熟 S3 的**分支点**：`S3 → S3` 维持祖态 vs `S1/2/4` 分化[r1]
- **Spatial** (`10x Visium deconvolution`): niche:perivasculature[r1] — 空间模块 **3（EC/pericyte/fibroblast）位于深层**，与本群位置一致[r1] → 见 [[fawknercorbett2021_fetal_gut_spatial_transcriptomics]]
- **Spatial** (`adult ST`): 成年肠道中该签名细胞**聚于大血管周围**，支持 vasculature-niche 解读[r1]
- **RNA** (`10x 3' droplet`, 补体): 补体成分基因（complement components）在本群富集[r1]
- **Lineage** (`Monocle + RNA velocity`): 未成熟 S3 为**分支点**，分出 S3 自身与 S1/S2/S4 分支；被提出为 pericyte / myofibroblast / fibroblast 的**上游**（计算推断）[r1]

## Distinguishing

- **vs [[fibroblast_col15a1_progenitor]]（S2 / 上皮周）**: S2 为**上皮下、隐窝周 telocyte**（`F3+ NPY+ FOXL1+`，BMP2/4/5 + WNT5A/5B + DLL1–NOTCH2）；S3 为 `HAND1+ WNT4+ DLK1+`、**血管相关**、增殖富集，不表达 S2 的隐窝周 telocyte 模块[r1]。
- **vs [[fibroblast_s4_ccl19_ccl21_cxcl13_lymphoid_organizer]]（S4）**: S4 为 `CCL19/CCL21/CXCL13+` 的**淋巴组织母细胞**，**小肠限制、12 PCW 前缺如**、且是唯一 `RANKL/TNFSF11` 来源；S3 无该趋化因子/ILC3 生态位程序[r1]。
- **vs [[pericyte_angpt2_tie1_ec_crosstalk_fetal_gut]]**: 早期循环 pericyte 祖细胞与成纤维细胞**共享特征**，本群被视为其可能的**上游/过渡来源**；但 pericyte 有 `PRRX1/THBS4/ANGPT2` 与 `WNT6+` 增殖-分化波，S3 本身 `-ACTA2`[r1]。
- **vs S1（黏膜下结构细胞）**: S1 为体细胞样 bulk submucosal 结构细胞（H&E 验证）；S3 为未成熟、增殖、血管邻接的祖细胞态[r1]。

## References

- [r1] Fawkner-Corbett, D., Antanaviciute, A., Parikh, K., Jagielowicz, M., Gerós, A. S., Gupta, T., Ashley, N., Khamis, D., Fowler, J., Morrissey, E., Cunningham, C., Johnson, P. R. V., Koohy, H., & Simmons, A. (2021). Spatiotemporal analysis of human intestinal development at single-cell resolution. Cell, 184(3), 810-826.e23. 10.1016/j.cell.2020.12.016 | year: 2021 | if: 45.5 | weight: 43

## Notes

- **命名**：`S1–S4` 沿用 **Kinchen 2018** 成人结肠间充质命名法，由本文的胎儿簇映射上去；原始簇标签为数字簇（16 个成纤维细胞簇之一部）[r1]。跨数据集合并前先核对命名体系。
- **vasc-niche 的推断层级**：`vasculature-niche` 来自 **ST 邻接 + 成人 ST 大血管周围分布**，非示踪或功能实验；属**空间关联性**结论[r1]。
- **谱系层级**：`S3 → S3` vs `S3 → S1/2/4` 分支点与 NR2F1 调控均为 **RNA velocity / Monocle + TF module AUC** 推断，**无体内谱系示踪**。
- **补体信号的解读**：补体成分富集可能反映**局部免疫监视/基质-免疫互作**，但本文未做功能验证，勿当作成熟炎症表型。
- **相关**：[[fawknercorbett2021_human_fetal_intestine_atlas]]、[[fetal_gut_moving_morphogen_gradient_rspo3_wnt2b]]（WNT2B/RSPO2 的肌成纤维细胞模块由 S3 下游流提供）。