---
id: oligodendrocyte_picalm_eed_regulatory_loop
type: feature
feature_kind: motif_region
title: Oligodendrocyte-Specific PICALM Regulatory Element (rs1237999, 35 kb upstream)
aliases: [PICALM regulatory element, rs1237999, PICALM 35-kb element, PICALM oligodendrocyte enhancer]
modalities: [chromatin, spatial]
key_cells: [oligodendrocyte_picalm_regulatory_niche]
---

# Oligodendrocyte-Specific PICALM Regulatory Element (rs1237999, 35 kb upstream)

> 一个**少突胶质细胞特异**的 AD 风险调控元件，是「AD 风险作用于非神经元胶质」这一论点的**范例式证据**：`PICALM` 位点的 rs1237999 落在 `PICALM` 启动子上游 **35 kb** 的少突胶质特异峰内，破坏 FOS/AP-1 位点，并 3D 接触 `PICALM` 与 `EED` 启动子[r1]。

## Composition / Mapping

- **变异**：**rs1237999**，位于 `PICALM` 转录起始位点上游约 **35 kb**（AD GWAS 位点内）[r1]
- **细胞类型限定**：该峰为**少突胶质细胞特异的可及性元件**，宿主细胞类型见 [[oligodendrocyte_picalm_regulatory_niche]]（谱系锚点 [[oligodendrocyte]]）[r1]
- **TF motif 破坏**：效应等位破坏 **FOS / AP-1** 结合位点（per-cluster gkm-SVM 预测，见 [[gkm_svm_motif_disruption_scoring]]）[r1]
- **allelic imbalance**：效应等位**降低染色质可及性**（bulk ATAC 层面 RASQUAL allelic-imbalance 证据，见 [[rasqual_caqtl_allelic_imbalance]]）——这是本元件进入 Tier 1 的直接依据[r1]
- **3D 靶基因**：HiChIP 接触显示该元件与 **PICALM 启动子**及 **EED 启动子**（Polycomb 抑制复合物 PRC2 组分）相连（见 [[hichip_h3k27ac]]）[r1]
- **证据层级**：Tier 3（峰内）→ Tier 2（3D 靶基因）→ Tier 1（motif 破坏 + allelic imbalance），见 [[ad_pd_gwas_non_coding_variant_tier_framework]]；**整体为预测，非功能验证**[r1]

## Cross-modal Behavior

- **bulk ↔ scATAC**：allelic imbalance 在 **bulk ATAC** 中即可检出（说明该元件在样本层面有足够覆盖）；但其**细胞类型归属**必须由 scATAC 峰特异性给出——bulk 层面无法判断它属于哪类胶质[r1]
- **双重 3D 靶点（PICALM + EED）**：同一元件同时接触一个内吞通路基因与一个 Polycomb 组分，提示可能的**双向/竞争性**调控；3D 数据本身不提供调控方向[r1]
- **HiChIP 与 co-accessibility 的分歧**：少突胶质特异环在 bulk HiChIP 中偏弱，故该元件的拓扑关系同时依赖 co-accessibility；两者仅 ~20% 重叠（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）[r1]

## Specificity & Pitfalls

- **少突胶质限定 ≠ 神经元**：`PICALM` 长期被视为神经元内核吞相关基因；本文的元件是**少突胶质特异**的——不得把该位点的机制写成神经元增强子[r1]
- **`EED` 接触不等于沉默**：与 PRC2 组分启动子的接触不自动指示该元件是沉默子；不得据接触方向反推功能类别[r1]
- **AP-1 的泛用性**：FOS/AP-1 为广谱即刻早期因子，motif 破坏的**细胞类型特异性来自峰而非 motif**（同一 motif 在别处亦可结合）[r1]
- **allelic imbalance 的方向依赖基因型**：需要在杂合个体中才可测量；非杂合样本给出的阴性不构成否证[r1]
- **因 LD 剔除的风险**：若该位点与编码区 SNP 强 LD 会被排除于 Tier 下游（本文剔除规则见 [[ad_pd_gwas_non_coding_variant_tier_framework]]）；`PICALM` 位点被保留，属非编码机制[r1]

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Montine, T. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- **同细胞类型的姊妹例子**：PD 位点 `KCNIP3` rs7585473 同样落在少突胶质特异峰（距 `KCNIP3` >250 kb 上游，破坏 **SOX6** motif）并以 `MAL` 为 3D 靶基因（见 [[oligodendrocyte_picalm_regulatory_niche]]）。
- **本页与 [[microglial_spi1_spi1_motif_pd_ad_risk_axis]] 并列**：两者共同支撑「AD/PD 遗传风险在胶质而非神经元」的主结论，宿主细胞类型分别为少突胶质与小胶质。
- 本页为 feature（motif_region），不重复登记细胞类型 marker；身份门控请查 [[oligodendrocyte_picalm_regulatory_niche]]。