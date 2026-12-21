---
id: cm05_inductive_module_ltalb_tfh_niche
type: feature
feature_kind: spatial_niche
title: CM05 Inductive Module (Naive B B03 + Naive CD4T CD4T03 + Tfh CD4T04; LTA/LTB-high; Peyer's-Patch-Enriched) + CM09 Thymic Module Ageing Decline
modalities: [rna, spatial, protein]
aliases: [CM05, inductive module, LTA/LTB module, Peyer's patch module, CM09 thymic module]
key_cells: [b_cell, cd4_t_cell, cd4_tfh_il6st, cd4_treg, cd8_t_cell]
---

# CM05 Inductive Module + CM09 Thymic Ageing Decline

> **CM05 是「诱导型免疫器官」模块**：初始 B（B03）+ 初始 CD4 T（CD4T03）+ Tfh（CD4T04），以 `LTA`/`LTB`（淋巴毒素 A/B）为特征，在 **Peyer's patch** 中显著升高并由 CODEX 原位验证。**CM09 是胸腺富集模块**，随年龄下降并与初始 CD8/CD4 T 与 Treg 的耗竭并行 [r1]。

## Composition / Mapping

- **CM05 成员**：初始 B（B03）、初始 CD4 T（CD4T03）、Tfh（CD4T04，见 [[cd4_tfh_il6st]]）[r1]
- **CM05 特征信号**：`LTA`、`LTB` 高表达（淋巴毒素通路 / 三级淋巴结构样程序）[r1]
- **CM05 空间落位**：Peyer's patch 显著升高；**CODEX** 证实[1]
- **CM06 与 CM05 的年龄反相**：10 个年龄相关脾脏 subset 中 **8 个**是 CM05/CM06 成分 — **CM05 随年龄↑、CM06 随年龄↓**[r1]
- **CM09 成员与落位**：胸腺富集；CM09/CM06 共同构成免疫器官 + 血液类 CM（与 CM04/CM05 同组）[r1]
- **共享 age signature TFs**：20 个共享 TF 基因，含 `NR4A1`、`NR4A2`[r1]

## Cross-modal Behavior

- **scRNA（10x 3′，跨组织）**：CM 成员关系来自 CoVarNet 的样本级共现网络（见 [[covarnet_multicellular_module_cooccurrence]]）[r1]
- **Protein（CODEX）**：Peyer's patch 原位验证 CM05 的诱导微环境[1]
- **Spatial（Visium）**：CM 的共现/邻接按 [[spatial_colocalization_vs_aggregation_score]] 计算；淋巴富集模块的 colocalization 评分最高[r1]
- **Regulon 层**：CM05 成分 subset 内 **17 个 convergent regulon** 随年龄升高，8 个 hub TF 全为 AP-1 家族 + `KLF6` / `NFKB1`（见 [[spleen_ageing_ap1_regulon_convergence]]）[r1]

## Specificity & Pitfalls

- **年龄≠chronological age**：CM05/CM06 的脾脏年龄变化与 CM09 的胸腺退化归因于**免疫老化/胸腺退化**，不是单纯的年代年龄；跨年龄组比较须区分这两类轴[r1]
- **`NR4A1`-high CD4T03 的累积**：被归因于**耐受诱导 + 胸腺退化**的合并效应，而非初始 CD4 池的真实扩张；不要把 `NR4A1`-high 直接判为新亚群[r1]
- **CM09 下降的组成学解释**：CM09 随年龄下降与初始 CD8 T/CD4 T、Treg 的耗竭并行，是胸腺退化（输出减少）的表现；以「CM09 活性降低」推断胸腺功能需要外部的 thymic output 证据[r1]
- **CM05 ≠ 三级淋巴结构（TLS）**：CM05 是跨组织共现模块，Peyer's patch 是其最典型落位；把它直接等同于肿瘤 TLS 需要额外的 TLS 标志证据[r1]
- **8 hub TF 的 AP-1 归因**：`ATF3`/`FOS`/`FOSB`/`JUN`/`JUNB`/`JUND`/`KLF6`/`NFKB1` 构成 inflammaging 轴，属 regulon 活性推论（SCENIC 式），非蛋白/功能实验验证[r1]

## References

- [r1] Shi, Q., et al. (2025). Cross-tissue multicellular coordination and its rewiring in cancer. Nature. 10.1038/s41586-025-09053-4 | year: 2025 | if: 50.5 | weight: 50

## Notes

- 相关：[[spleen_ageing_ap1_regulon_convergence]]（17 convergent regulons / 8 AP-1 hub）、[[age_associated_b_cell_abc_expansion]]（B08 ABC）、[[covarnet_multicellular_module_cooccurrence]]（方法学）。
- 免疫器官 + 血液类 CM 分组：CM04 / **CM05** / CM06 / **CM09**。