---
id: closest_normal_cell_cnc_dacr_baseline_assignment
type: feature
feature_kind: program
title: Closest Normal Cell (CNC) Reference Assignment per Tumour — Lineage-Matched Baseline for Cancer-vs-Normal Differential Accessibility
aliases: [CNC, Closest Normal Cell, CNC baseline, lineage-matched normal reference, cancer-vs-CNC DACR]
modalities: [chromatin, rna]
key_cells: [normal_epithelial_cell, kidney_proximal_tubule_s1_s2_s3, intestinal_stem_cell_lgr5, pancreatic_ductal_cell, melanocyte, oligodendrocyte_precursor_cell, plasma_cell]
---

# Closest Normal Cell (CNC) Reference Assignment per Tumour

> 每个癌种先指定一个**谱系匹配的最近正常细胞（CNC）**，再以此作差减基线算 DACR。CNC 不是「患者配对癌旁」，而是**跨数据集、按谱系**选出的参照群；它决定全库 **51,261 个 cancer-vs-CNC DACR** 的分母，因此 CNC 一旦选错，下游所有「癌特异开放」都只是对照组选错的伪影。

## Composition / Mapping

### CNC 逐癌种归属

| 癌种 | CNC（色谱/表位限定） | 备注 |
|---|---|---|
| BRCA non-basal | 成熟管腔细胞（`CD34+ CD49f+` 表位层） | 与 basal 分开定 CNC [r1] |
| BRCA basal | 管腔祖细胞（`CD138+ CD44-high`） | 与 non-basal **共用癌种名但不同 CNC** [r1] |
| PDAC | 胰腺导管细胞（`CD66+ CD24+`） | 「ductal-like-2」[r1] |
| CRC | 远端干细胞（`CD44+ CD31MSR1`） | 见 [[intestinal_stem_cell_lgr5]] [r1] |
| UCEC / OV | 子宫内膜上皮（`PAX8+`） | 两癌种**共享同一 CNC** → cross-tumour DACR 高度共享 [r1] |
| HNSCC / CESC | 鳞状上皮细胞（`EGFR+ MCM2+`） | 共享 CNC，故共享 `KRT6A` 启动子鳞状程序 [r1] |
| SKCM | 黑素细胞（`CD22+ CD24+ CD117+`） | — [r1] |
| ccRCC | 近端小管细胞（`CD13+ CD26+ CD63+`） | 见 [[kidney_proximal_tubule_s1_s2_s3]] [r1] |
| GBM | OPC（`NG2+`） | 见 [[oligodendrocyte_precursor_cell]] [r1] |
| MM | 多克隆浆细胞 | 见 [[plasma_cell]] [r1] |

### 以 CNC 为分母得到的派生量

- **cancer-vs-CNC DACR 合计 51,261**（22,187 increased / 29,074 decreased）→ 见 [[distal_enhancer_dominance_cancer_dacr_architecture]] [r1]
- 组织/癌细胞特异 DACR 56,001 含 tissue-specific 与 cancer-cell-specific 两类（见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]）[r1]
- CNC 亦为 **regulon 对比**（cancer-enhanced vs CNC-decreased，如 GATA6 下降）的共同基准 → [[tissue_vs_cancer_specific_tf_regulon_178_chip_validated]] [r1]

## Cross-modal Behavior

- **Chromatin (`snATAC`)**: CNC 归属靠**启动子区 DACR + marker gene score**，不是靠形态；谱系/亚型启动子 DACR 复现预期身份并**纠正错误注释**（`KRT6A` 鳞状、`PAX8` OV/UCEC、`PAX3` SKCM、`PTPRZ1` GBM、`GATA3` BRCA non-basal）[r1]
- **RNA (`snRNA`, 206 配对样本)**: 最近基因表达方向与 DACR 方向一致的约 **75%**，正相关 ρ 从 **0.25（BRCA basal）到 0.50（PDAC）**；即 CNC 定义也间接限定「乙酰化/开放 ↔ 表达」的一致率上限 [r1]
- **同核 multiome（129 样本）**: 可把 CNC 对比的 ACR–gene 链接升级为同核证据（见 [[same_cell_snmultiome_linking_enhancers_to_genes]]），但**仅覆盖部分样本** [r1]

## Specificity & Pitfalls

- **CNC ≠ 患者配对癌旁**：NAT 仅 15 个样本，覆盖不了 11 个癌种，CNC 取自外部/既往数据；因此「cancer vs normal」实际上是**跨数据集对比**，混入 chemistry 与深度差异 [r1]
- **同一癌种内 CNC 可变**：BRCA basal 与 non-basal 的 CNC 不同，合并会稀释 DACR 并让「癌特异」误判；本库引用 BRCA 结论**必须写明 basal / non-basal** [r1]
- **CNC 是「最近」而非「起源」**：CNC 是表型最接近的正常群体（如 GBM 用 OPC），不主张细胞起源；细胞起源的染色质层面论证另见 [[cancer_cell_type_of_origin_plasticity_goblet_like_crc]] [r1]
- **拷贝数会污染 cancer-vs-CNC 对比**：CNV 高的区域看起来「更开放」；须用 [[tumour_denoising_remove_scree_normalization_projection_framework]] 的去拷贝数加权（LOCO）后才可归因于调控 [r1]
- **表位层（FACS marker）与转录本层不可互替**：`CD13/CD26/CD63`、`CD66/CD24` 等为**样本层表位信息**，不能在 snATAC 的 gene score 上复现；引用时必须标注其来源层 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- **CNC 是分母、不是实体**：本页不定义新的细胞身份；每种 CNC 的类型身份归对应 `cell_identity` 页，此处只记「在该癌种里被选作参照」这一事实。
- 队列与样本层构成见 [[terekhanova2023_pancancer_snatac_11_tumor_atlas]]；DACR/regulon 派生资源见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]。
- **引用规范**：写「cancer vs CNC（`<癌种>`, Terekhanova 2023）」时须同时写明 CNC 身份与（若适用）basal/non-basal 分层。