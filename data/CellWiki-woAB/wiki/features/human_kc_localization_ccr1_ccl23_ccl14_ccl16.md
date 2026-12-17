---
id: human_kc_localization_ccr1_ccl23_ccl14_ccl16
type: feature
feature_kind: spatial_niche
title: Human KC Localization Chemokine Axis (LSEC CCL23/CCL14 + hepatocyte CCL16 → KC CCR1; human-specific receptor, mouse uses other chemokines)
aliases:
  - CCL23-CCR1 Kupffer cell localization
  - human KC localization axis
  - CCR1 Kupffer cell zonation
  - CCL14/CCL16-CCR1 hepatic macrophage positioning
modalities: [rna, spatial]
key_cells: [kupffer_cell_vsig4_folr2_cd5l_clec4f, lssec_clec4g_lyve1, hepatocyte]
---

# 人 KC 定位 chemokine 轴（CCR1 ← CCL23/CCL14/CCL16）

> 由 **Differential NicheNet 预测**的人 [[kupffer_cell_vsig4_folr2_cd5l_clec4f]] 定位轴：**LSEC 来源的 `CCL23`、`CCL14` 与 hepatocyte 来源的 `CCL16`** 三者都通过 KC 的 **`CCR1`** 受体[r1]。**CCR1 在此语境中是人的特异性受体** —— 小鼠 KC 用其他 chemokine 完成定位[r1]。

## Composition / Mapping

- **配体端 1（内皮）**: [[lssec_clec4g_lyve1]] → **`CCL23`**、**`CCL14`**[r1]
- **配体端 2（实质）**: [[hepatocyte]] → **`CCL16`**（LEC/LSEC 相关 chemokine 之一）[r1]
- **受体端（KC）**: **`CCR1`** — 三种配体的共同受体，在 KC 上表达[r1]
- **空间极性**: 三种配体**peri-centrally 定位**（中央周围）—— 与**人** KC 的 **mid-zonal** 定位吻合[r1]
- **为何人在 mid 而小鼠在 periportal–mid**: 小鼠 KC 定位是 periportal+mid；人 KC 是 mid-zonal。本轴提供了**人类特异性**的分子解释候选（但为预测，未做基因敲除验证）[r1]

## Cross-modal Behavior

- **RNA（scRNA/snRNA）**: 由 Differential NicheNet 在**人的 sc/snRNA 数据**上预测；小鼠中**未**回收同一条轴（受体/配体组合不同）[r1]
- **空间（Visium + MICS）**: 配体的 peri-central 范围与 KC 的 mid-zonal 密度重叠，构成空间一致性的旁证[r1]
- **蛋白层**: Visium 的 100-oligo CITE 抗体面板与 MICS 100-plex 提供位置与蛋白确认（[[mics_macsima_cyclic_protein_imaging]]）；但**未**做 CCR1 蛋白阻断的定位实验[r1]
- **跨物种警示**: 轴的**守恒 ≠ 全守恒** —— [[alk1_bmp9_bmp10_kc_maintenance_axis]] 在 7 种中保守，但定位 chemokine 轴**不**保守 ⇒ 不同功能模块的跨物种守恒性需分开记账[r1]

## Specificity & Pitfalls

- **不要跨物种搬 `CCR1`**: 本轴在小鼠不可复用；小鼠 KC 的空间定位由**其他 chemokine**实现。任何「小鼠用 Ccr1」的写法都错[r1]
- **「预测」不等于「已验证」**: Differential NicheNet 给出的是**配体–受体–下游靶基因三重预测**（`Ccl`/`Ccr1` 表达 + 空间共定位 + 靶基因活性）；本文**未**做 `Ccr1-KO` 或 `Ccl` 抑制**去证实**。本库按预测登记，不得写作已证实的机制[r1]
- **勿把 zonation 当亚型**: 人在 **mid-zonal** 是**连续带的位置**，不是离散的「mid-zonal KC 亚型」；KC 仍是**单一 bona fide 群**[[kupffer_cell_vsig4_folr2_cd5l_clec4f]][r1]
- **`CCL16` 由 hepatocyte 给，不是 LSEC**: 两配送端不可混用；若只查 LSEC 配体会漏掉 CCL16 这一支[r1]
- **与 `CCR1` 的肿瘤混用陷阱**: `CCR1` 在多种髓系/肿瘤语境下有别的含义（如某些 TAM 亚群），本页的 CCR1 是**肝 sinusoid 定位轴**的一部分，非通用「TAM 招募」标记[r1]
- **与双胞体伪影的连带影响**: 若不先剔除 LSEC 双胞体，KC 上的内皮程序会被污染，Chemokine 预测会受扰[[kc2_lsec_doublet_artifact_b_cell2]][r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **方法**：Differential NicheNet（配体–受体–下游靶基因）；小鼠 vs 人两条轴**并行计算**，只在人中回收这一套组合[r1]
- **三配体一受体**：`CCL23`（LSEC）+ `CCL14`（LSEC）+ `CCL16`（hepatocyte）→ `CCR1`（KC）[r1]
- 相关：[[kupffer_cell_vsig4_folr2_cd5l_clec4f]]、[[lssec_clec4g_lyve1]]、[[hepatocyte_lsec_cozonation_scavenger_module]]（肝 zonation 轴背景）、context [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **未验证**：`Ccr1` 功能缺失实验；`Ccl23/14/16` 各自在定位中的权重[r1]
- 相关轴：[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]（LSEC–KC 的另一条、保守且稳态的对话）[r1]