---
id: ad_pd_gwas_non_coding_variant_tier_framework
type: feature
feature_kind: program
title: AD/PD GWAS Non-Coding Variant Tiering Framework (Tier 3 → Tier 2 → Tier 1)
aliases: [Corces 2020 three-tier variant framework, AD/PD GWAS SNP tiering, 9707 SNP catalog]
modalities: [chromatin, spatial, rna]
key_cells: [microglia_ad_pd_risk_element_spi1, oligodendrocyte_picalm_regulatory_niche]
---

# AD/PD GWAS Non-Coding Variant Tiering Framework (Tier 3 → Tier 2 → Tier 1)

> 把非编码 AD/PD GWAS 变异逐级收敛到「候选因果变异 + 靶基因」的三级证据阶梯：**Tier 3** 变异落在 ATAC 峰内；**Tier 2** 该峰经 HiChIP 3D 互作和/或 co-accessibility 连到靶基因；**Tier 1** 变异被预测破坏 TF motif 和/或显示 allele-specific 可及性不平衡[r1]。

## Composition / Mapping

### 变异集
- **9,707 个 SNP 进入测试**：**3,245 个**跨 44 个 AD 位点；**6,496 个**跨 86 个 PD 位点；**1 个共享位点（34 个 SNP）**[r1]
- **准入过滤**：凡与**编码区 SNP 存在 LD** 的位点被**剔除**于下游分析之外——被保留的位点即「非编码机制」候选[r1]

### 三级阶梯（逐级附加证据，非互斥）
- **Tier 3 — 可及性**：SNP 落入某个 ATAC 峰（bulk 或 scATAC 细胞类型特异峰）。这是**必要但不充分**条件：可及性只说明该变异位于候选调控区，不说明功能方向[r1]
- **Tier 2 — 靶基因指派**：该峰经 **H3K27ac HiChIP 预测互作**（见 [[hichip_h3k27ac]]）和/或 **scATAC co-accessibility** 连到候选靶基因。两套拓扑证据**仅约 20% 重叠**，作者因此并行保留两者（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）[r1]
- **Tier 1 — 功能扰动**：满足其一即可——① **gkm-SVM 预测的 TF-motif 破坏**（GkmExplain、in silico mutagenesis、deltaSVM；每簇独立建模，见 [[gkm_svm_motif_disruption_scoring]]）；② **RASQUAL caQTL / allelic imbalance**（WASP + GATK ASEReadCounter，10% FDR 置换检验，见 [[rasqual_caqtl_allelic_imbalance]]）[r1]

### 层级与遗传力富集的衔接
- 10x scATAC 峰集按细胞类型分层后做 **LDSC 遗传力富集**：**只有 [[microglia_ad_pd_risk_element_spi1]] 达到显著 AD 富集**，任何神经元亚类均不显著[r1]
- 因此本框架的 Tier 1 命中集中在**小胶质 SPI1 轴**与**少突胶质 SOX 家族元件**，而非神经元增强子[r1]

## Cross-modal Behavior

- **bulk ↔ scATAC 的分辨率差**：89% 的 bulk 峰落在 scATAC union 内，但只有 34% 的 sc 峰见于 bulk——**Tier 3 判定若只用 bulk 峰，会系统性漏掉 >2/3 的细胞类型特异候选**（见 [[omniatac_bulk_atac_seq]]）[r1]
- **scATAC ↔ HiChIP 的分工**：co-accessibility 捕捉细胞类型特异环，HiChIP 捕捉跨区共享（bulk）环；把两者当作一致证据会高估循环可信度[r1]
- **caQTL 与 gkm-SVM 是正交轴**：前者是**样本层面等位不平衡**（定量、需要杂合子），后者是**序列-结合预测**（定性、不依赖基因型）；Tier 1 允许二者任一成立[r1]
- **报告尺度的重要限制**：整条阶梯为 **计算预测**，作者自陈未做报告基因/基因编辑验证[r1]

## Specificity & Pitfalls

- **「Tier 1」≠「已证实因果」**：Tier 1 只表示预测破坏 TF 结合或观察到 allelic imbalance；因果方向（该元件驱动哪个基因、在何种状态）仍需功能实验[r1]
- **3D 连接的方向性缺失**：HiChIP/co-accessibility 给出的是「接触」，不是「调控方向」；同一接触可对应增强子-启动子或沉默子-启动子[r1]
- **shared locus 处理**：AD/PD 共享位点（1 个位点、34 个 SNP）在两套面板中被重复计数，做富集统计时须去重[r1]
- **bulk 区域特异峰的可及性混杂**：若不做单细胞校正，区域特异峰会被最多丰度的细胞类型「冒名」（见 [[postmortem_human_brain_scatac_ad_pd_corces2020]]）[r1]
- **不适用于编码变异**：本框架只解释非编码风险；被剔除的编码区-LD 位点（如 `APOE`/`MAPT` 编码信号周边）在此框架中没有对应层级[r1]

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Montine, T. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- **配套页**：实现层见 [[scatac_seq_archr_harmony]]（峰集来源）、[[omniatac_bulk_atac_seq]]（bulk Tier 3）、[[hichip_h3k27ac]]（Tier 2 3D）、[[gkm_svm_motif_disruption_scoring]] 与 [[rasqual_caqtl_allelic_imbalance]]（Tier 1）。
- **本框架是 [[postmortem_human_brain_scatac_ad_pd_corces2020]] 的方法学主干**：该 context 页记录取材、簇层级与细胞类型 LDSC 结果，本页记录变异收敛逻辑。
- **可复用性**：阶梯本身是**平台无关**的（任何 tissue × cell-type scATAC 参考 + 3D + caQTL 均可套用），但阈值与统计（10% FDR、IDR 0.05、deltaSVM）为该论文设定，跨数据集复用前须重新校准。