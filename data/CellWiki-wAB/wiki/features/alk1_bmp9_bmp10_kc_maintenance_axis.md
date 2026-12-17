---
id: alk1_bmp9_bmp10_kc_maintenance_axis
type: feature
feature_kind: spatial_niche
title: ALK1 (ACVRL1)–BMP9/BMP10 KC-Stromal Axis (stellate-cell GDF2/BMP10 → KC ALK1 → SMAD4; conserved in 7 species; essential for KC development and maintenance)
aliases:
  - ACVRL1-BMP9/10 axis
  - ALK1-BMP9 axis
  - GDF2-ACVRL1 Kupffer cell niche
  - BMP9/BMP10-ALK1-SMAD4 KC maintenance axis
modalities: [rna, protein, spatial]
key_cells: [kupffer_cell_vsig4_folr2_cd5l_clec4f, hepatic_stellate_cell]
---

# ALK1 (ACVRL1)–BMP9/BMP10 Kupffer Cell Niche Axis

> Guilliams 2022 的**核心机制发现**：[[kupffer_cell_vsig4_folr2_cd5l_clec4f]] 的存在不是默认状态，而是由**肝星状细胞来源的 BMP9（GDF2）/ BMP10 → KC 表面 ACVRL1（ALK1）→ SMAD4** 这一条**强制性 stromal 信号**维持[r1]。作者称之为「mac–stromal cross-talk using a signaling axis beyond classical growth factors」[r1]。

## Composition / Mapping

- **Ligand（stromal 侧）**: 星状细胞 [[hepatic_stellate_cell]] 表达 **`GDF2` (BMP9) / `BMP10`**[r1]
- **Receptor（KC 侧）**: **`ACVRL1` / ALK1**，在 KC 上表达[r1]
- **下游**: **SMAD4**（BMP/ALK1 通路经典下游）[r1]
- **空间读出**: 由 **Differential NicheNet** 在肝内**预测**（配体–受体–下游靶基因三重预测），非纯序列推断；在小鼠与人中都回收[r1]
- **符号约定**: 本轴**不是** marker 组合而是**niche 轴**；判定用「stromal `Gdf2/Bmp10` ↔ KC `Acvrl1` + SMAD4 靶基因活性」的双端配对，不是单基因[r1]

## Cross-modal Behavior

- **Conserved across 7 species**: 预测该轴在 **mouse / human / macaque / pig / hamster / chicken / zebrafish** 7 种中均可诱导保守的 KC 基因程序 —— 从哺乳到硬骨鱼都保守[r1]
- **RNA 层（小鼠遗传学）**: *Fcgr1-Cre × Acvrl1^fl/fl*（CD64+ 巨噬细胞）→ **`VSIG4+` KC 近乎完全丢失**；*Clec4f-Cre × Acvrl1^fl/fl*（已分化 KC）→ 相似表型 ⇒ ALK1 为**维持**所必需[r1]
- **BM chimera + KC 清除（*Clec4f-Dtr* + DT，肝屏蔽）**: **ALK1-KO 骨髓在第 7 天就被野生型竞争出 KC 池**，但在**单核细胞**中不被排除、在 `VSIG4−` 巨噬细胞中仅轻微劣势 ⇒ ALK1 亦为**早期 KC 发育**所必需（而非仅维持）[r1]
- **Trap 实验（蛋白层功能证据）**: **ALK1-Fc trap 阻断 KC 发育**；**TGFβRII-Fc 仅微弱影响** ⇒ 驱动者是 **BMP9/10→ALK1→SMAD4**，**不是 TGF-β**[r1]
- **蛋白/空间层**: 小鼠 60-plex 与人 100-plex **MICS**（[[mics_macsima_cyclic_protein_imaging]]）配合 Visium 提供位置证据：轴的两端在 sinusoidal/Disse 空间相邻[r1]

## Specificity & Pitfalls

- **不是 TGF-β 轴**：`TGFβRII-Fc` 只产生微弱效应，`ALK1-Fc` 才阻断 —— 请勿把本轴写进 TGF-β/BMP 泛论里当作「BMP 家族成员之一」；ALK1 是 **BMP9/10 特异性型 I 受体**[r1]
- **不是发育一次性信号**：*Clec4f-Cre*（已分化 KC 上敲）同样导致 `VSIG4+` KC 丢失 ⇒ **终身维持需求**，不可写成「早期发育所需、成年后可省」[r1]
- **KO 表型是「KC 丢失」不是「KC 变性」**：判读时用 `VSIG4+` KC 的**数量**；BM chimera 的竞争读出（第 7 天被outcompeted）只能说明**适应性/竞争劣势**，不能直接推出增殖或凋亡机制（本文未做）[r1]
- **不要跨物种搬受体名**：本轴的**守恒性**是「预测可诱导保守 KC 基因」层面的；具体到定位 chemokine，人用 CCR1 而小鼠不用 —— 轴守恒 ≠ 全部上下游守恒[[human_kc_localization_ccr1_ccl23_ccl14_ccl16]][r1]
- **与「KC2 双胞体」的连带陷阱**：若不先剔除 LSEC 双胞体，`Acvrl1` 与 BMP 通路信号会被内皮污染稀释，导致该轴在解读上被低估[[kc2_lsec_doublet_artifact_b_cell2]][r1]
- **不解释全部 KC 依赖**：本文证明 ALK1 是必需条件，但**未**证明它是唯一条件（如 CSF1R 依赖性、niche 空间容量等并行需求不在本页主张内）[r1]

## References

- [r1] Guilliams, M., Bonnardel, J., Haest, B., Vanderborght, B., Wagner, C., Remmerie, A., ... & Scott, C. L. (2022). Spatial proteogenomics reveals distinct and evolutionarily conserved hepatic macrophage niches. Cell, 185(2), 379-396. 10.1016/j.cell.2021.12.018 | year: 2022 | if: 45.5 | weight: 43.5

## Notes

- **遗传工具一览**：*Fcgr1-Cre × Acvrl1^fl/fl*（CD64+ 髓系）、*Clec4f-Cre × Acvrl1^fl/fl*（分化 KC）、*Clec4f-Dtr* + 白喉毒素（KC 清除 + 肝屏蔽）、ALK1-Fc trap、TGFβRII-Fc 对照[r1]
- **时间线**：BM chimera 第 7 天即见 ALK1-KO 在 KC 池被竞争出 ⇒ **早期 KC 发育**也依赖 ALK1[r1]
- 相关：context [[hepatic_myeloid_spatial_proteogenomics_guilliams2022]]；受体细胞 [[kupffer_cell_vsig4_folr2_cd5l_clec4f]]；配体细胞 [[hepatic_stellate_cell]]
- 相关对立面：[[hepatic_lsec_kc_notch_crosstalk_homeostatic]]（LSEC–KC 的 DLL–NOTCH 稳态对话，与 ALK1 轴并行而非替代）[r1]
- 概念：niche 不是被动的「位置」，而是**空间上被指定的 stromal 信号供给**[r1]