---
id: microglia_ad_pd_risk_element_spi1
type: cell_identity
granularity: cell_state
title: AD/PD Risk-Enriched Microglia (SPI1-footprint chromatin state; sole LDSC heritability-enriched brain cell type)
aliases:
- microglia cluster 24
- Corces 2020 microglia
- SPI1-footprint microglia
- AD heritability-enriched microglia
cl_id: CL:0000129
parent: microglia
confused_with:
- microglia
- macrophage
- astrocyte
core_signature:
  chromatin:
    pos:
    - SPI1
    - PTGS1
    - PTGS2
    - CD14
    - ITGAX
    motifs:
    - SPI1
---

# AD/PD Risk-Enriched Microglia (SPI1-footprint chromatin state)

> 人脑 scATAC-seq 中**唯一**具 AD 遗传力显著富集（LDSC）的细胞类型：Corces 2020 的 **cluster 24**，细胞数占比 < 20%，却承载微胶质特异的 AD/PD 风险调控元件（`SPI1` footprint 为核心判据）[r1]。该状态是 [[microglia]] 谱系下的**染色质可及性状态**，不是新的谱系。

## Contexts

### Homo sapiens · Brain (cognitively healthy adults, postmortem)
- **Chromatin** (`10x scATAC-seq`, 70,631 cells, 24 broad clusters, 39 donors, 7 regions): **cluster 24（Microglia）**；+IBA1（`AIF1`）[r1], +CD14[r1], +CD11C（`ITGAX`）[r1], +PTGS1[r1], +PTGS2[r1]；`motif:SPI1` 富集且可见 **SPI1 footprint**[r1]
- **Abundance**: 微胶质在 24 个 broad cluster 中占 **< 20%** 的细胞，但**是唯一通过 LDSC 达到 AD 遗传力显著富集的细胞类型**[r1]（"sparse yet heritability-enriched"）——丰度与疾病遗传力在此**解耦**
- **Region**: 微胶质簇**非**区域特异簇（13/24 broad clusters 为 region-specific，微胶质不在其中）；本状态覆盖 7 个取材脑区（SMTG/PARL/MDFG 等 cortex、CAUD/PTMN、HIPP、SUNI）[r1]
- **Regulon 锚点**: `SPI1` motif 与 footprint 是该簇的核心调控特征，同时是 [[microglial_spi1_spi1_motif_pd_ad_risk_axis]] 的落点[r1]
- **AD GWAS 元件**: AD 位点 `SLC24A4` 的 **rs10130373** 落在微胶质特异 peak 内、破坏 `SPI1` motif，并经 3D 接触连到 `RIN3` 启动子（内吞通路）[r1]
- **PD GWAS 元件**: 孤儿 PD 位点 `ITIH1–STAB1` 的 **rs181391313** 落在 `STAB1` 内含子微胶质特异元件、破坏 **KLF4** motif[r1]
- **同范式位点**: `BIN1`、`MS4A6A` 呈现同样的「微胶质特异元件 + 转录因子 motif 破坏」模式[r1]
- **3D/连锁**: HiChIP H3K27ac（6 脑区）与 scATAC co-accessibility 双路线用于 Tier-2 的 SNP→基因指派；两套连线仅约 20% 重叠（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）[r1]
- **未见**神经元层级的 AD/PD 遗传力富集：神经元亚聚类（30 个簇）的 peak 集**无一**通过遗传力富集检验——疾病信号在 glia 侧（见 [[striatopallidal_msn_striatonigral_reference]]）[r1]

## Distinguishing

- **vs [[microglia]] (跨模态基线)**: 本页是**染色质可及性层面的状态**，判据为 `motif:SPI1` + SPI1 footprint + CD14/CD11C/PTGS1/PTGS2 可及性；[[microglia]] 页的 `P2RY12/TMEM119/CSF1R` 是 RNA 层门控。两者**不是同层级**，不可互相否证[r1]。
- **vs [[macrophage]] / 边界相关巨噬细胞 (BAM)**: 本状态未测 `CD163/LYVE1/VCAN` 的染色质对照，因此**不能**仅凭 scATAC 排除 BAM；在仅有 scATAC 的面板里，`CD14+` 亦见于髓系其他成员，需以 `SPI1` footprint + 微胶质特异 peak 组合判定[r1]。
- **vs [[astrocyte]]**: 星形胶质细胞簇（13–17）以 `GFAP`/`FGFR3` 可及性与 `SOX9`/`SOX10` motif 为特征，且其 peak 集**未见** AD/PD 遗传力富集——与本状态的 `SPI1` 轴正交[r1]。
- **vs [[oligodendrocyte_picalm_regulatory_niche]]**: 该页是**少突胶质**的 SOX-family 调控生态位（PICALM/KCNIP3 位点）；两者分别是 AD 风险的两条 glia 轴，**不可混用**为单一「glia 富集」结论[r1]。

## Annotation Pitfalls

- **稀疏 ≠ 可忽略（丰度-遗传力解耦）**: 微胶质占 < 20% 细胞、LDSC 富集仍显著最强者；以 cluster 大小排序筛选「重要细胞类型」会**漏掉**本状态[r1]。
- **Bulk 区域峰的细胞类型混淆**: bulk 区域特异 peak 主要反映该脑区**最丰富**的细胞类型而非该脑区特异的生物学；因此不能用 bulk 数据推断微胶质元件，必须依赖 scATAC 层（作者明确承认该 confound 并由单细胞参考校正）[r1]。
- **scATAC 峰 ≠ 功能验证**: 本页所有位点均为**预测**（gkm-SVM `deltaSVM`/GkmExplain motif 破坏 + RASQUAL 等位不平衡），作者自陈多数提名**未经功能实验验证**；不得写成已验证的因果变异[r1]。
- **LD 排除项**: 与编码区 SNP 处于 LD 的位点被排除在下游分析之外——因此本页的位点集合是**删减后**的集合，不是全基因组位点全表[r1]。
- **性别分层不足**: 供体数有限，性别分层聚类分析未达效能，未见性别分离簇——不得据本页得出性别差异结论[r1]。
- **双细胞簇**: cluster 18 为**推定双细胞 / 低质量簇**，已排除；微胶质注释不得吸收该簇信号[r1]。
- **Assay 偏置**: 所有峰集均来自 ArchR/Harmony 集成的 10x scATAC（见 [[scatac_seq_archr_harmony]]）；marker 的「可及性」通过 MAGIC 插补的 gene-activity score 读取，**不是** mRNA 定量[r1]。

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Greenleaf, W. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. 10.1038/s41588-020-00721-x | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000129`（microglial cell）；`parent: microglia`——本页是 [[microglia]] 下的**染色质状态**子页（LDSC 筛选出的疾病风险富集状态），而非独立谱系。
- **本页的独特贡献**: 把「AD 遗传力集中于微胶质」这一结论从**相关性**（LDSC peak-set 富集）落到**具体元件**（`SPI1`/`KLF4` motif 被风险 SNP 破坏）。
- **配套页面**: 分子层机制见 [[microglial_spi1_spi1_motif_pd_ad_risk_axis]]；参照框架见 [[postmortem_human_brain_scatac_ad_pd_corces2020]]；位点分级体系见 [[ad_pd_gwas_non_coding_variant_tier_framework]]；变异效应打分见 [[gkm_svm_motif_disruption_scoring]] 与 [[rasqual_caqtl_allelic_imbalance]]；平台见 [[scatac_seq_archr_harmony]]、[[omniatac_bulk_atac_seq]]。
- **开放问题**: 该 SPI1-footprint 状态是否对应 RNA 层面的 DAM/疾病相关微胶质（健康脑参考中无法直接对应）；健康供体参考不含 AD/PD 病理，故本页捕捉的是**遗传易感性**而非疾病驱动的激活态；微胶质 LDSC 富集的 PD 侧显著性弱于 AD 侧，需独立队列复核。