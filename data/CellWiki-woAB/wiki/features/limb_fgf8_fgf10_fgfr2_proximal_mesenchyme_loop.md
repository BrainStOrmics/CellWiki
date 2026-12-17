---
id: limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop
type: feature
feature_kind: program
title: FGF8–FGF10–FGFR2 Loop (AER vs Distal Mesenchyme) and Proximal-Mesenchyme FGF8
aliases: [FGF8-FGF10-FGFR2 loop, AER FGF loop, limb FGF signaling loop, proximal mesenchyme FGF8]
modalities: [rna, spatial]
key_cells: [limb_aer_like_sp8_wnt6_fgf8, limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_chondrocyte_progenitor_sox9_col2a1_hi]
---

# FGF8–FGF10–FGFR2 Loop and Proximal-Mesenchyme FGF8

> 经典 **AER FGF8 → 远端间充质 FGF10 → FGFR2** 的肢外生环路在本图谱中的**实际读数**与经典图景有系统偏差：`FGF8` 在 AER 中**始终弱**（全图仅 9 个 `FGF8+` 细胞），`FGF10` 位于**邻接的远端间充质**（足板近指骨处，**排除于 IDS 与 `RDH10+` 远端间充质**），亦见于**凝聚中的软骨祖细胞**；而 **`FGF8` 在近端间充质中的表达**在**人与小鼠**均被检出 —— 此前仅在**有尾类（urodeles）**报道过[r1]。

## Composition / Mapping

- **AER 侧**：唯一 AER-like 上皮簇 [[limb_aer_like_sp8_wnt6_fgf8]]（`SP8+ WNT6+`），**仅 9 个 `FGF8+` 细胞**，限于 **PCW5–PCW6**，RNA-ISH 验证[r1]
- **远端间充质侧**：`FGF10` 位于**邻接 AER 的远端间充质**（PCW6.2 足板近指骨处）[r1]
  - **`FGF10` 被排除**于：**IDS** 与 **`RDH10+` 远端间充质**（[[limb_mesenchyme_distal_rdh10_interdigital_death]]）[r1]
  - **`FGF10` 亦见于凝聚中的软骨祖细胞**（[[limb_chondrocyte_progenitor_sox9_col2a1_hi]]）[r1]
- **受体**：`FGFR2` 在远端间充质/上皮界面[r1]
- **非经典位点**：`FGF8` 在**近端间充质**（人与小鼠均有）—— 修订"FGF8 仅 AER"的经典模型[r1]

## Cross-modal Behavior

- **Spatial 共定位（像素级双阳性概率）**：`FGFR2`–`FGF8` = **0.62**；`FGFR2`–`FGF10` = **0.89**；**同一像素内 `FGF8`+`FGF10` = 0.05**[r1]
  - 即：`FGFR2` 与 `FGF10` 高度共域（0.89），而 **AER 配体 `FGF8` 与间充质配体 `FGF10` 几乎不同域（0.05）** —— 支持**相邻细胞/相邻域的旁分泌**而非同一细胞自分泌
- **RNA 层**：`FGF8` 为低丰度配体，3′ 建库零膨胀重；`9 个 FGF8+ 细胞` 是**细胞池规模**读数（见 [[scrna_10x_3p]]）[r1]
- **Visium 分辨率限制**：以上概率为 **10 µm 像素级**、非单细胞共表达；域归属经 cell2location 去卷积（见 [[visium_stitcher_multisection_spatial_assembly]]）[r1]
- **跨物种**：`FGF8` 近端间充质信号在 **C57BL/6J 小鼠肢体**（13 新建 + 18 published，MultiMAP 整合）中同样检出[r1]

## Specificity & Pitfalls

- **`FGF8` 弱 ≠ AER 功能缺失**：人类 AER 的 `FGF8` 细胞学池极小（9 细胞）；禁止据此推断"人类无 FGF8 依赖的 AER 功能"[r1]
- **`FGF10` 的阴性空间信息同样重要**：IDS 与 `RDH10+` 域**无 `FGF10`** —— 这是空间域定义的判别信息，不得把"未见"当作 dropout 忽略[r1]
- **0.05 的同像素双阳性是"几乎互斥"的读数，不是零**：不得把它写作"FGF8 与 FGF10 绝不共表达"，也不得把 0.62 / 0.89 读作单细胞共表达率[r1]
- **近端间充质的 `FGF8` 是低丰度新观察**：需按"人与小鼠均见"记账，但**不得**据此重写 AER 的定义，也不得把近端 `FGF8` 当作 AER marker 的替代[r1]
- **AER-like 簇是"like"**：原文明确为 **AER-like** 上皮簇，不是经形态学确认的 AER 结构；引用时保留"like"[r1]

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Wang, S., Tuck, E., Williams, B. A., Roberts, K., Kleshchevnikov, A., Polanski, K., Li, T., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 635(8039), 668-678. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- 上下文页：[[human_embryonic_limb_atlas_pcw5_pcw9]]。
- 相关 feature：[[limb_ids_vs_digit_cell_death_survival_module]]（`FGF10` 排除于 IDS）、[[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]]（同为近–远端轴的信号读数）。
- **知识修订记录**：本页 `[r1]` 首次在**人**中报告近端间充质 `FGF8`，并指出该现象此前仅见于**有尾类**；引用"FGF8 仅 AER"的经典表述时须附此限定。