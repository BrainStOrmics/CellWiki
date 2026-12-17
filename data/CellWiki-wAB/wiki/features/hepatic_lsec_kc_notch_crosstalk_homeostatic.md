---
id: hepatic_lsec_kc_notch_crosstalk_homeostatic
type: feature
feature_kind: program
title: Conserved Homeostatic LSEC–KC DLL–NOTCH Crosstalk (not tumor- or fibrosis-specific; FOLR2 is not tumor-specific)
aliases:
  - LSEC-KC NOTCH crosstalk
  - DLL-NOTCH hepatic sinusoidal crosstalk
  - homeostatic LSEC-Kupffer cell NOTCH
  - DLL4-NOTCH Kupffer cell program
modalities: [rna, spatial]
key_cells: [lssec_clec4g_lyve1, kupffer_cell_vsig4_folr2_cd5l_clec4f]
---

# LSEC–KC 的 DLL–NOTCH 稳态对话

> [[lssec_clec4g_lyve1]] 与 [[kupffer_cell_vsig4_folr2_cd5l_clec4f]] 之间的 **DLL–NOTCH** 通讯由 Differential NicheNet 预测，且明确被判定为**保守的、稳态（homeostatic）的** crosstalk —— **不是**肿瘤特异，**不是**纤维化特异[r1]。作者同时借这一结论否证了 一个常见预期：**`FOLR2` 不是肿瘤特异**（曾被认为是肿瘤相关巨噬细胞标记）[r1]。

## Composition / Mapping

- **发送端（内皮）**: [[lssec_clec4g_lyve1]] 的 **`DLL`** 家族配体（DLL4 类）[r1]
- **接收端（KC）**: [[kupffer_cell_vsig4_folr2_cd5l_clec4f]] 的 **`NOTCH`** 程序及下游靶基因[r1]
- **性质判**定**: 该轴在**稳态（未患病）肝**中即存在并被预测；与 `ALK1–BMP9/10` 轴不同的是，它**不**表现为病症特异的上调[r1]
- **阴性边界（关键）**: 本轴**不**在 HCC 中富集、**不**在 fibrosis 中富集 ⇒ 不得当作「肿瘤/纤维化微环境重塑」的证据[r1]

## Cross-modal Behavior

- **RNA（scRNA / snRNA）**: Differential NicheNet 预测；LSEC 与 KC 在 sinusoid 上解剖相邻，使该预测在空间上可成立[r1]
- **空间（Visium + MICS）**: 双端在 sinusoid/Disse 结构中共位，MICS 60-plex（鼠）/100-plex（人）提供蛋白层面定位（[[mics_macsima_cyclic_protein_imaging]]）[r1]
- **跨物种**: 与 [[alk1_bmp9_bmp10_kc_maintenance_axis]] 同样属于**保守**类（但本页的保守性陈述限于「稳态对话」，不主张 7 种全部验证）[r1]
- **不加病症**: 该轴没有「疾病上调」的方向性陈述 ⇒ 任何把 NOTCH 失调写成纤维化驱动事件的推断都必须另有来源[r1]

## Specificity & Pitfalls

- **`FOLR2` 不是肿瘤特异**：`FOLR2` 曾被提出是肿瘤特异 TAM 标记；本文的稳态 KC 与 LSEC 之间通路分析同时表明 `FOLR2` 在**正常肝 KC** 上即高表达（作为 KC 门的核心成员 `VSIG4+ FOLR2+ CD5L+ CXCL13+`）⇒ **不得**用 `FOLR2+` 把细胞判为「肿瘤相关巨噬细胞」[[kupffer_cell_vsig4_folr2_cd5l_clec4f]][r1]
- **不要写成「NOTCH 驱动纤维化/tumor」**: 本文的结论方向是**相反**的（稳态、非病症特异）。若需主张病症相关的 NOTCH 功能，须另引别的文献[r1]
- **DLL–NOTCH 与 ALK1–BMP9/10 是并行的两条轴**：一条是**稳态结构性对话**（本页），一条是 **KC 存活/发育必需的营养信号**（[[alk1_bmp9_bmp10_kc_maintenance_axis]]）。二者不可互相替代、也不可合并为「一个 stromal 轴」[r1]
- **预测层面，非功能封闭**: 与 ALK1 轴不同，本轴**没有**遗传学（Cre/flox、trap）证据，仅 Differential NicheNet 预测 ⇒ 不得写作已证实的机制[r1]
- **不要把 LSEC 当成唯一发送方**: 肝 sinusoid 中还有其他配体来源（如 hepatocyte 来源的 `CCL16`）[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]]；本页只涵盖 LSEC→KC 的 DLL–NOTCH 一支[r1]
- **稳态 ≠ 无用**: 「不是肿瘤/纤维化特异」的意思是它**常态运行**，而不是「无功能」；勿以此句缩减其功能意涵[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **方法**：Differential NicheNet（ligand–receptor–downstream target 三重预测），并在 HCC / fibrosis 对照中检查**富集方向**（结论：不富集）[r1]
- 相关细胞页：[[lssec_clec4g_lyve1]]、[[kupffer_cell_vsig4_folr2_cd5l_clec4f]]
- 相关 context：[[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]
- **`FOLR2` 的记号警告**：本库多处写作 `FOLR2+` 作为 KC 与某些 TAM 的标记；在肝内语境中 `FOLR2` 为**稳态 KC** 特征，**非**肿瘤特异[r1]