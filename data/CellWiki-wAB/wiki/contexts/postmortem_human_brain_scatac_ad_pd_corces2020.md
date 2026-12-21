---
id: postmortem_human_brain_scatac_ad_pd_corces2020
type: context
title: Postmortem Cognitively Healthy Adult Human Brain (scATAC-seq reference, Corces 2020)
species: Homo sapiens
tissue: Brain
uberon_id: UBERON:0000955
aliases:
- Corces 2020 brain scATAC reference
- Corces 2020 AD/PD chromatin reference
- postmortem brain scATAC
conditions:
- cognitively_normal
- AD_GWAS_panel
- PD_GWAS_panel
---

# Postmortem Cognitively Healthy Adult Human Brain (scATAC-seq reference, Corces 2020)

> 面向 AD/PD 非编码遗传风险解读的**死后认知正常成人脑染色质可及性参考图谱**：70,631 个 10x scATAC 细胞（24 个宽簇 / 8 大类）、39 位供体、7 个巨解剖脑区、359,022 个 union peak，配 bulk Omni-ATAC、H3K27ac HiChIP 与 9,707 个 AD/PD GWAS SNP 的三级证据框架。**核心结论：AD/PD 遗传力富集落在非神经元（小胶质、少突胶质）调控元件，而非神经元增强子**[r1]。

## Spatial Compartments

### 取材架构（7 个巨解剖脑区，平均 PMI 3.9 h）
- **等皮层 isocortex (3 区)**：SMTG（BA21/22）、PARL（BA39）、MDFG（BA9）——三者可及性高度互相关，因此**在第 4 层模型中被当作生物学重复而非独立区**处理[r1]
- **纹状体 (2 区)**：CAUD（尾状核）、PTMN（壳核），前连合水平取材[r1]
- **海马**：HIPP，外侧膝状体水平[r1]
- **黑质 / 中脑**：SUNI（黑质），红核水平——**黑质多巴胺能神经元的唯一来源区**[r1]
- 全部为**宏观解剖（macrodissected）**取材；39 位供体以**认知正常**对照为主，用于解释 AD/PD 遗传变异而非疾病病理[r1]
- **3D 层仅 6 区**：PTMN 与 CAUD 在同一层面重叠，HiChIP 中**排除 PTMN**（见 [[hichip_h3k27ac]]）[r1]

### 区域-细胞类型耦合（bulk 区特异峰的主因）
- **bulk 区域特异峰 ≈ 该区丰度最高的细胞类型**——这是 bulk 层面的显式混杂，作者据此以单细胞参考校正[r1]
- **13/24 个宽簇为区域特异簇**；无性别分隔簇（检验效力不足）[r1]
- **区特异簇分布**：黑质（SUNI）独有的神经元亚型为 [[substantia_nigra_dopaminergic_neuron_scatac]]（神经元簇 7）[r1]；纹状体富集 [[striatopallidal_msn_striatonigral_reference]]；等皮层/海马的星形胶质异质性见 [[astrocyte]][r1]

## Cell Roster

### 全部 24 个宽簇 / 8 大类（scATAC，union 359,022 peaks）
- **Microglia（簇 24）**: [[microglia_ad_pd_risk_element_spi1]] —— 占细胞 <20%（稀疏），但**是 LDSC 唯一达到显著 AD 遗传力富集的脑细胞类型**[r1]
- **Astrocytes（簇 13–17）**: [[astrocyte]] —— 区域异质性最强的胶质群之一[r1]
- **Oligodendrocytes（簇 19–23）**: [[oligodendrocyte_picalm_regulatory_niche]] —— PICALM 与 KCNIP3→MAL 风险元件的宿主细胞类型[r1]
- **OPCs（簇 8–10）**: 谱系锚定 [[opc_oligodendrocyte_precursor]][r1]
- **Excitatory neurons（簇 1, 3, 4）**: [[neuron]][r1]
- **Inhibitory neurons（簇 2, 11, 12）**: [[striatopallidal_msn_striatonigral_reference]]（MSN 主导簇 2）[r1]
- **Pan-neuronal / 泛神经**: [[neuron]]（`NEFL`/`RBFOX3`/`VGF`/`GRIN1` 可及性；JUN/FOS footprint）[r1]
- **簇 18 = 推测 doublet，已剔除**[r1]

### 神经元亚聚类（N = 21,116 → 30 簇）
- 输入簇 1–7、11、12；30 个神经元亚簇，将纹状体 MSN 拆为 **striatopallidal（11–12）vs striatonigral（21）**，并解析出**黑质 TH+ DA 神经元（簇 7；SUNI 2 个样本的 403 个细胞）**[r1]

### 群体结构 Delta（跨细胞类型）
- **峰特异性**：221,062 个细胞类型特异峰（>60%）与 172,111 个**单一细胞类型专属**峰（48%）[r1]
- **scATAC 相对 bulk 的扩张**：89% 的 bulk 峰落在 scATAC union 内，但**只有 34% 的 sc 峰见于 bulk**——单细胞参考把可及性词表扩张 >2 倍（见 [[omniatac_bulk_atac_seq]]）[r1]
- **遗传力富集（LDSC）**：**没有任何神经元亚类的峰集出现显著 AD 或 PD 遗传力富集**；显著信号集中在 [[microglia_ad_pd_risk_element_spi1]] 的峰集[r1]

## Annotation Pitfalls

- **「峰在细胞类型内」≠「变异该细胞类型致病」**：Tier 3（峰内 SNP）只给出候选，功能方向须由 Tier 1/2 证据（TF 破坏、allelic imbalance、3D 连接）支持（见 [[ad_pd_gwas_non_coding_variant_tier_framework]]）[r1]
- **doublet 陷阱**：簇 18 为疑似 doublet 群，任何「新型中间态」解读在纳入前须排除多联体[r1]
- **稀疏性 ≠ 低遗传力**：小胶质细胞仅占细胞 <20%，却承载唯一显著的 AD 富集；按细胞比例过滤或加权的做法会系统性漏检[r1]
- **性别轴未解决**：供体数不足，无法做性别分层聚类，**不得**据此声称该图谱支持性别差异结论[r1]
- **编码区 SNP 混杂**：凡与编码区 SNP 存在强 LD 的 GWAS 位点**在下游分析中被剔除**；被保留的位点才代表「非编码机制」[r1]
- **bulk 3D 推断细胞类型特异环的能力弱**：HiChIP 与 co-accessibility 仅约 20% 重叠，故两者并行保留（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）[r1]
- **多为预测，非功能验证**：作者自陈其变异-元件提名以计算预测为主，未经报告基因/基因编辑验证[r1]
- **原始组织不可再分发**：主组织受限制，数据仅以处理后矩阵/峰集形式共享[r1]

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Montine, T. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- **本页定位**：Corces 2020 的**母页（master context）**，承载取材架构、宽簇/亚聚类层级与三层证据框架的索引；marker/门控细节归各 `cell_identity` 页，平台偏置归各 `assay` 页。
- **配对 assay 卡**：[[scatac_seq_archr_harmony]] / [[omniatac_bulk_atac_seq]] / [[hichip_h3k27ac]] / [[rasqual_caqtl_allelic_imbalance]] / [[gkm_svm_motif_disruption_scoring]]。
- **配对 feature 卡**：[[ad_pd_gwas_non_coding_variant_tier_framework]] / [[microglial_spi1_spi1_motif_pd_ad_risk_axis]] / [[oligodendrocyte_picalm_eed_regulatory_loop]] / [[mapt_h1_h2_haplotype_3d_regulatory_architecture]] / [[hi_chip_vs_coaccessibility_loop_discordance]]。
- **健康脑参考的边界**：本图谱为认知正常对照，**不包含** AD/PD 患者病理样本，因此所有「疾病富集」结论均为 **GWAS 遗传力**层面，而非疾病状态下的差异可及性。