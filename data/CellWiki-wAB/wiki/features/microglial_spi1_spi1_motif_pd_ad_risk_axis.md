---
id: microglial_spi1_spi1_motif_pd_ad_risk_axis
type: feature
feature_kind: program
title: Microglial SPI1 Motif Disruption Axis (AD/PD non-coding risk)
aliases: [microglial SPI1 axis, SPI1 motif disruption, SLC24A4 rs10130373, STAB1 rs181391313]
modalities: [chromatin, spatial]
key_cells: [microglia_ad_pd_risk_element_spi1]
---

# Microglial SPI1 Motif Disruption Axis (AD/PD non-coding risk)

> AD/PD 非编码风险在脑内最清晰的**细胞类型归位**：小胶质是唯一 LDSC 显著的 AD 遗传力富集细胞类型，其风险变异通过破坏 **SPI1（PU.1）** 这一髓系主控 motif 而非改变蛋白编码序列发挥作用[r1]。

## Composition / Mapping

### 遗传学锚点
- **LDSC 遗传力富集**：24 个宽簇逐个检验，**仅小胶质（簇 24）的峰集达到显著 AD 遗传力富集**；无任何神经元亚类显著。小胶质虽然只占细胞 <20%（稀疏），仍是唯一命中的细胞类型（见 [[microglia_ad_pd_risk_element_spi1]]）[r1]
- **SPI1 motif / footprint** 是该簇染色质状态的主控轴：小胶质峰集内富集 SPI1 motif 与 footprint，风险变异优先落在 SPI1 结合位点上[r1]

### 已解析的具体变异
- **SLC24A4 位点（AD）· rs10130373**：位于一个**小胶质特异峰**内；破坏 SPI1 结合位点（gkm-SVM 预测，见 [[gkm_svm_motif_disruption_scoring]]），并经 3D 连接指向 **RIN3** 启动子（内吞通路基因）[r1]
- **ITIH1–STAB1 位点（PD，先前为孤儿位点）· rs181391313**：位于 **STAB1 内含子的小胶质特异元件**内；破坏 **KLF4** motif——同一细胞类型内部存在**第二条 motif 轴**，非 SPI1 独占[r1]
- **BIN1 与 MS4A6A（AD）**：呈**同一小胶质范式**（小胶质特异调控元件 + motif 破坏）[r1]

### 效应层级
- 变异 → motif 破坏（Tier 1）→ 小胶质特异元件可及性 / TF 结合改变 → 3D 连接靶基因（Tier 2）→ 小胶质功能（内吞、脂质感应等）[r1]
- 全流程属 [[ad_pd_gwas_non_coding_variant_tier_framework]] 的 Tier 1–2 判定，**非功能验证**[r1]

## Cross-modal Behavior

- **scATAC ↔ bulk ATAC**：rs10130373 所在峰为**小胶质特异**峰，在 bulk 层面会被区域丰度最高的细胞类型稀释；bulk-only 分析无法把它指认为小胶质元件（见 [[omniatac_bulk_atac_seq]]）[r1]
- **motif 预测 ↔ allelic imbalance**：SPI1 破坏由 per-cluster gkm-SVM 模型给出（定性预测）；等位不平衡证据由 RASQUAL caQTL 提供（见 [[rasqual_caqtl_allelic_imbalance]]），两者为互补而非一致证据[r1]
- **HiChIP 的细胞类型盲区**：小胶质特异元件的 3D 连接在 bulk H3K27ac HiChIP 中信号弱，故 SNP→基因指派部分依赖 **scATAC co-accessibility**；两套拓扑仅 ~20% 重叠（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）[r1]

## Specificity & Pitfalls

- **SPI1 是泛髓系主控，不是小胶质专属**：`SPI1` 亦为外周巨噬/单核细胞的谱系 TF；「SPI1 motif 破坏 → 小胶质」这一归位依赖**峰本身的小胶质特异性**（Tier 3 层面），而非 motif 本身（相关门控见 [[microglia]]，本文自身的染色质状态页见 [[microglia_ad_pd_risk_element_spi1]]）[r1]
- **稀疏性陷阱**：小胶质占细胞 <20%，按细胞数加权的富集分析会抹去该信号；LDSC 在峰集层面而非细胞数层面检验，是本文能检出该信号的前提[r1]
- **第二条轴不可忽略**：把该位点群一律写成「SPI1 轴」会遗漏 STAB1/rs181391313 的 **KLF4** 机制[r1]
- **预测性质**：全部 motif 破坏均为序列模型预测，未经 EMSA/报告基因验证；作者自陈「多为预测而非功能验证」[r1]
- **健康脑参考**：本分析基于认知正常供体，富集是 **GWAS 遗传力**层面的，不是疾病状态下可及性的差异[r1]

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Montine, T. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- **配套页**：细胞身份见 [[microglia_ad_pd_risk_element_spi1]]（小胶质本体的谱系锚点为 [[microglia]]）；姊妹轴见 [[oligodendrocyte_picalm_eed_regulatory_loop]]（少突胶质 PICALM）与 [[mapt_h1_h2_haplotype_3d_regulatory_architecture]]（PD MAPT H1/H2）。
- **本页为 feature/program 而非 cell_identity**：SPI1 轴描述的是「变异 → motif → 靶基因」的机制程序，被多个位点（SLC24A4 / STAB1 / BIN1 / MS4A6A）复用，不是单一细胞类型。