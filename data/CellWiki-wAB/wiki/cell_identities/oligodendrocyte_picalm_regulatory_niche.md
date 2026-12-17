---
id: oligodendrocyte_picalm_regulatory_niche
type: cell_identity
granularity: cell_state
title: Oligodendrocyte (Corces 2020 scATAC niche - MAG/SOX10, SOX9/SOX10 motif; PICALM 35-kb upstream element + KCNIP3->MAL SOX6 element)
aliases:
- oligodendrocyte clusters 19-23
- Corces 2020 oligodendrocyte
- SOX9/SOX10-motif oligodendrocyte
- PICALM-element oligodendrocyte
cl_id: CL:0000128
parent: oligodendrocyte
confused_with:
- oligodendrocyte
- astrocyte
- microglia_ad_pd_risk_element_spi1
core_signature:
  chromatin:
    pos:
    - MAG
    - SOX10
    motifs:
    - SOX10
    - SOX9
---

# Oligodendrocyte (Corces 2020 scATAC niche)

> 人脑 scATAC-seq **clusters 19–23** 的成熟少突胶质染色质生态位：`MAG`/`SOX10` 可及性 + `SOX9`/`SOX10` 共享 glial motif[r1]。本页的独特价值不是重新定义少突胶质，而是**承载 AD/PD 非编码风险元件的少突胶质调控落点**（PICALM、KCNIP3→MAL）。

## Contexts

### Homo sapiens · Brain (cognitively healthy adults, postmortem)
- **Chromatin** (`10x scATAC-seq`, 70,631 cells, 39 donors, 7 regions): **oligodendrocyte clusters 19–23**；+`MAG`[r1], +`SOX10`[r1]；`motif:SOX9`[r1], `motif:SOX10`[r1]
- **Glia-shared motif**: `SOX9`/`SOX10` motif 为少突胶质与星形胶质（见 [[astrocyte]]）**共用**的 glial 程序，故 motif 层不足以区分两大 macroglia；判别须倚 `MAG`/`SOX10` 可及性与峰集特异性[r1]
- **谱系对照**: `PDGFRA` 可及性 + `ASCL1` motif 的 OPC 簇为 **8–10**（区别于本页 19–23）[r1]
- **AD GWAS 元件（本页核心）**: `PICALM` 位点 **rs1237999**，位于 PICALM **上游 35 kb** 的**少突胶质特异 peak** 内；效应等位破坏 **FOS/AP-1** motif，并在 bulk ATAC 中**降低该位点可及性**（等位不平衡）[r1]
- **3D 连接**: 该 PICALM 元件经 H3K27ac HiChIP 同时接触 `PICALM` 启动子与 **`EED`**（PRC2 组分）——同一元件挂两个靶基因[r1]（详见 [[oligodendrocyte_picalm_eed_regulatory_loop]]）
- **PD GWAS 元件**: `KCNIP3` 位点 **rs7585473** 位于 **> 250 kb 上游**的少突胶质特异 peak，破坏 **SOX6** motif，靶基因为 **`MAL`**[r1]
- **对照（神经元侧同基因位点）**: `KCNIP3` 的 **rs3755519** 落在神经元内含子 peak、连向 KCNIP3 启动子；`KCNIP3` eQTL/caQTL 在额叶皮层、海马、小脑均成立（95% credible set）[r1]
- **Heritability**: 与微胶质不同，少突胶质 peak 集**未**通过 LDSC 的 AD 遗传力显著富集——本页的证据是**元件级**（具体 peak + motif + 3D 接触），非 peak-set 层面的遗传力富集[r1]
- **Region**: 少突胶质簇非 region-specific；覆盖 7 个取材脑区（isocortex 三区、CAUD/PTMN、HIPP、SUNI）[r1]

## Distinguishing

- **vs [[oligodendrocyte]] (跨模态基线)**: 本页为**染色质可及性状态页**；基线的 `Cldn11/Mobp/Mog/Trf/Plp1/Sox10` 为 RNA 门控，本页的 `MAG`/`SOX10` 为 **gene-activity（MAGIC 插补的可及性）**，不是 mRNA 定量[r1]。
- **vs [[astrocyte]]**: 二者共享 `SOX9`/`SOX10` motif，必须靠 `MAG`（少突胶质）vs `GFAP`/`FGFR3`（星形胶质）可及性分开[r1]。
- **vs OPC（簇 8–10）**: OPC 为 `PDGFRA`+ / `ASCL1` motif；本页为成熟 `MAG`+ / `SOX10`[r1]。
- **vs [[microglia_ad_pd_risk_element_spi1]]**: 微胶质侧是 `SPI1`/`KLF4` motif 轴（且是唯一 LDSC 富集者）；本页是 `SOX6`/`FOS-AP-1` motif 轴。AD 风险由此分为**两条 glia 轴**，不可合并成一条「glia 富集」陈述[r1]。

## Annotation Pitfalls

- **`SOX9`/`SOX10` motif 不是少突胶质专属**: 星形胶质细胞同样富集该 motif——把 `motif:SOX9` 当少突胶质身份判据会系统性误判 macroglia 归属[r1]。
- **等位不平衡 ≠ 已证因果**: PICALM rs1237999 的等位不平衡与 motif 破坏均为**计算/统计预测**（gkm-SVM + RASQUAL），作者自陈未经功能验证[r1]。
- **Bulk 可及性方向不可单细胞化**: 「效应等位降低可及性」是在 **bulk Omni-ATAC** 上测得的等位不平衡（见 [[omniatac_bulk_atac_seq]]）；把该方向直接写成「少突胶质细胞活性下降」是越界——单细胞层未做等位分辨[r1]。
- **HiChIP 的细胞类型局限**: 该 PICALM 元件的 3D 接触来自 **bulk** H3K27ac HiChIP（6 脑区），而 bulk HiChIP 对**细胞类型特异**环敏感度差；HiChIP 与 scATAC co-accessibility 连线仅约 20% 重叠（见 [[hi_chip_vs_coaccessibility_loop_discordance]]）——「少突胶质特异」的标签来自 peak 特异性，不来自 3D 数据本身[r1]。
- **Bulk 区域峰的丰度混淆**: bulk 区域特异 peak 主要反映该脑区最丰富的细胞类型；少突胶质本身是脑内高丰度群体，须警惕把丰度差读成调控活性差（作者明确承认并校正该 confound）[r1]。
- **LD 排除项**: 与编码区 SNP 处于 LD 的位点被排除在下游分析之外，本页位点集是**删减后**的集合[r1]。
- **双细胞簇**: cluster 18（推定双细胞 / 低质量）已排除；不得把混杂峰归入少突胶质[r1]。

## References

- [r1] Corces, M. R., Shcherbina, A., Kundu, S., Gloudemans, M. J., Frésard, L., Granja, J. M., ... & Greenleaf, W. J. (2020). Single-cell epigenomic analyses implicate candidate causal variants at inherited risk loci for Alzheimer's and Parkinson's diseases. Nature Genetics, 52(11), 1158-1168. 10.1038/s41588-020-00721-x | year: 2020 | if: 31.7 | weight: 28.7

## Notes

- Canonical Cell Ontology anchor: `CL:0000128`（oligodendrocyte）；`parent: oligodendrocyte`——本页是 [[oligodendrocyte]] 谱系下的**染色质生态位**子页，不主张新的细胞类型。
- **配套页面**: [[oligodendrocyte_picalm_eed_regulatory_loop]]（PICALM 元件分子机制）；[[ad_pd_gwas_non_coding_variant_tier_framework]]（Tier 3/2/1 分级）；[[rasqual_caqtl_allelic_imbalance]]、[[gkm_svm_motif_disruption_scoring]]（Tier-1 证据工具）；[[hichip_h3k27ac]]、[[scatac_seq_archr_harmony]]（平台）。
- **参照框架**: [[postmortem_human_brain_scatac_ad_pd_corces2020]]。
- **开放问题**: 本页的 AD 风险元件为**预测**、未经功能验证；少突胶质 peak 集未通过 LDSC 遗传力富集，元件级证据与 peak-set 级证据在此**分离**——是否意味着少数位点的效应被全局不显著稀释，需位点级（而非 peak-set 级）遗传力建模回答。