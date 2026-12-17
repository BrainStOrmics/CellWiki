---
id: distal_enhancer_dominance_cancer_dacr_architecture
type: feature
feature_kind: program
title: Distal-Enhancer Dominance of Cancer DACRs — 49.0% Intronic / 30.8% Intergenic / 8.6% Promoter (~6:1 Distal-to-Promoter); ~75% Concordant With Nearest-Gene Expression
aliases:
- distal enhancer dominance
- cancer DACR genomic architecture
- 49.0% intronic 30.8% intergenic 8.6% promoter
- 6:1 distal-to-promoter
- DACR regional distribution
modalities:
- chromatin
- rna
key_cells:
- normal_epithelial_cell
---

# Distal-Enhancer Dominance of Cancer DACRs

> 癌症的染色质差异**不发生在启动子**：癌症 DACR 中 **49.0% 内含子 / 30.8% 远端基因间 / 仅 8.6% 启动子** —— 约 **6:1 的远端:启动子比**。每样本约 126,196 个 ACR 的整体基因组分布即已如此，因此「癌特异调控改变」必须以**远端增强子**为单位来读，而不是以启动子为单位。

## Composition / Mapping

- **每样本 ACR 基因组分布**：49.0% intronic · 30.8% distal intergenic · 8.6% promoter（其余含外显子/3'UTR，**3'UTR 极少被链接，约 1.5%**）[r1]
- **cancer-vs-CNC DACR 组成**（n = 51,261）：**22,187 increased / 29,074 decreased**；其中 **53% enhancer、37% promoter** [r1]
- **远端 > 启动子的特异性**：enhancer accessibility 比 promoter accessibility **更组织/癌种特异**，且**更好地反映表达** [r1]
- **PDAC primary**：单癌种内即有 **397 个 gene-linked ACR 获得开放** [r1]
- **注释依赖**：显著链接**多数落在 EpiMap enhancer**，且多为癌种特异；仅 **25–35% 曾见于 GeneHancer** → 多数为**新**链接（见 [[cancer_specific_enhancer_gene_links_epimap_genehancer_fraction]]）[r1]
- **典型远端-only 案例**：`ASAP2`（PDAC：1 个近端 + 2 个远端增强子，**启动子不变**）；其余 `FGD1`/`EGR2`、`PIK3R3`、`RGS2`、`SLC22A5` [r1]
- **DACR 富集 hallmark**：UV-response **下调**（5/7 癌种）；**hypoxia**（ccRCC / BRCA / PDAC / UCEC）；**TNF signalling**（ccRCC / CRC / MM / PDAC）[r1]

## Cross-modal Behavior

- **Chromatin (`snATAC`) → RNA (`snRNA`, 206 样本)**: **~75% 的 DACR 与最近基因表达变化方向一致**；正相关 ρ 从 **0.25（BRCA basal）到 0.50（PDAC）** [r1]
- **同核验证的边界**：大部分 ACR–gene 链接是**相关性**推断；仅 **129 个样本**有同核 snMultiome 可提供核内直接证据（见 [[same_cell_snmultiome_linking_enhancers_to_genes]]）[r1]
- **远端 vs 启动子的表达一致性**：enhancer 的开放度**优于** promoter 的开放度预测表达 —— 因此 promoter-only 的 gene activity 类打分在癌症状态下**系统性不足**（见 [[scatac_seq]]）[r1]

## Specificity & Pitfalls

- **~25% 的 DACR 与最近基因表达方向不一致**：这是本图谱的**核心解释性 caveat**（可能是 enhancer 靶基因不是最近基因、延迟开放、或纯相关性噪声）[r1]
- **「最近基因」不是「靶基因」**：链接依赖 EpiMap / GeneHancer 注释，注释本身是**依赖项而非 ground truth**；不可把 DACR 注释写成已验证的调控因果 [r1]
- **启动子 DACR 少 ≠ 启动子不重要**：8.6% 只是**占比**；启动子 DACR 仍承担身份判别（如 `KRT6A`、`PAX8`、`GATA3`），不可用「远端占优」推断忽略启动子 [r1]
- **类别比例是计数，不是效应量**：49.0/30.8/8.6 是**区域计数占比**，未经显著性/效应量加权；不可换算成「癌变的 49% 由内含子驱动」 [r1]
- **跨癌种 pooled 比例掩盖异质性**：hypoxia / TNF 只在特定癌种富集，不可写成泛癌 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- 分母为 CNC 定义：见 [[closest_normal_cell_cnc_dacr_baseline_assignment]]；衍生资源层见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]。
- 远离启动子的「仅远端变化」例子可直接用于反驳「启动子-中心」的癌基因激活叙事（如 `ASAP2` PDAC）[r1]
- 增强子-连锁癌基因（EGFR/KRAS/ERBB2/CTNNB1/MET）见 [[single_normal_epithelial_enhancer_element_cancer_vs_cnc_gene_linkage_candidates]]