---
id: tert_promoter_mutation_allele_specific_chromatin_accessibility
type: feature
feature_kind: motif_region
title: TERT Promoter Mutation (C228T/C250T) Allele-Specific Chromatin Accessibility — Mutant Allele Accessible Only in Cancer Cells
aliases: [TERTp C228T, TERTp C250T, TERT promoter mutation accessibility, allele-specific TERT accessibility, chr5:1,295,228 / chr5:1,295,250]
modalities: [chromatin, rna]
key_cells: [normal_epithelial_cell]
---

# TERT Promoter Mutation (C228T/C250T) Allele-Specific Chromatin Accessibility

> 把**体细胞点突变**与**染色质状态**直接耦合的唯一一类位点：TERT 启动子 C228T / C250T **只突变等位**在癌细胞中开放、正常细胞中不开放，且伴随 `TERT` 表达升高。这是「突变 → 等位特异启动子激活」在**单核染色质**层（而非甲基化或组蛋白）的直接证据。

## Composition / Mapping

- **突变型别与癌种分布**：**C228T 主要在 GBM 癌细胞**，**C250T 主要在 SKCM 癌细胞**；共 **25 个样本**携带 TERTp 突变 [r1]
- **等位特异可及性**：**突变等位在癌细胞中优先开放，在正常细胞中不可及**（同一患者/同一组织内亦如此）[r1]
- **表达一致**：等位特异开放伴随 **concordant 高 `TERT` snRNA 表达** [r1]
- **甲基化含义**：作者指出该位点突变等位可及性与 **5mC loss（突变等位去甲基化）** 一致 —— 即新生成的 `GGAA` 类似 ETS 结合位点被去甲基化并开放 [r1]

## Cross-modal Behavior

- **Chromatin (`snATAC`)**: 可在**同一细胞**上区分两个等位吗？本页主张来自**等位层 reads 计数**（等位特异 accessibility），因此必须由**患者杂合**提供信息（纯合突变患者无等位特异读数）[r1]
- **RNA (`snRNA`)**: `TERT` 表达高但**转录本量极低且 sparse**；不可用 `TERT` 表达作为分型门控（本页证据链为「等位开放」主导，`TERT` 表达为辅）[r1]
- **Protein / 其他模态**: 本队列无 TERT 蛋白层数据；不主张蛋白证据 [r1]

## Specificity & Pitfalls

- **不可用 `TERT` 表达找突变**：`TERT` 表达量低、dropout 高，且正常干细胞亦可表达；判 TERTp 突变须**基于等位层**而非表达层 [r1]
- **癌种限定**：C228T/C250T 只在 **GBM / SKCM** 被本队列捕获（25 样本），不可推广为泛癌机制；其他癌种 TERTp 突变（如 UCEC、HNSCC）在本图谱**未取得等位特异证据** [r1]
- **SNP 可用性依赖**：等位特异分析要求杂合突变 + 覆盖度足够；**低深度或纯合突变会导致假阴性**，不能读作「该样本无等位特异开放」 [r1]
- **5mC loss 是推断，不是本队列实测**：本队列未做甲基化测序；「5mC 丢失」应视为与既有文献一致的**机制性解释**，不是本页的直接证据 [r1]
- **与 CNV 解耦**：该区段不在 CNV 高拷贝区（不适用拷贝数伪影解释），但引用时仍应说明已排除拷贝数 [r1]

## References

- [r1] Terekhanova, N. V., Karpova, A., Atta, L., et al. (2023). Epigenetic regulation during cancer transitions across 11 tumour types. Nature, 623(7986), 432-441. 10.1038/s41586-023-06682-5 | year: 2023 | if: 50.5 | weight: 49

## Notes

- 队列层上下文见 [[terekhanova2023_pancancer_snatac_11_tumor_atlas]]；派生资源层见 [[terekhanova2023_pancancer_snatac_atlas_dacr_resource]]。
- 与 TP53 状态的遗传-表观互作（另一类 driver → chromatin）见 [[genetic_epigenetic_interaction_tp53_missense_wt_brca]]。
- **使用建议**：本页只作「somatic mutation 可改变自身位点染色质状态」的存在性证据；不可用于给 `TERT` 加 `+` 门控。