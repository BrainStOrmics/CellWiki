---
id: limb_ids_vs_digit_cell_death_survival_module
type: feature
feature_kind: program
title: Interdigital Space vs Digit Cell-Death / Survival Module
aliases: [IDS vs digit program, interdigital cell death module, IDS program, digit survival program, PCW6.2 foot plate IDS]
modalities: [rna, spatial]
key_cells: [limb_mesenchyme_distal_rdh10_interdigital_death, limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_mesenchyme_transitional_irx1_msx1_digit_boundary]
---

# Interdigital Space vs Digit Cell-Death / Survival Module

> **PCW6.2 足板冠状切片**上的双程序对照：**指间空间（IDS）** 富集细胞死亡程序，**指（digit）** 富集存活/软骨程序[r1]。IDS 侧 = `BMP7`、`BMP2`、`ADAMTS1`、`RDH10`、`CRABP1`，并含并指（syndactyly）基因 `DLX5`、`MYCN`、`TWIST1`；digit 侧 = `CYP26B1`（维甲酸分解）、`TGFB2`（指间关节规范）、`WWP2`、`PIEZO2`、`C1QL1`（与 `COL2A1` 相关）[r1]。

## Composition / Mapping

- **IDS-enriched（细胞死亡）**：`BMP7`、`BMP2`、`ADAMTS1`、`RDH10`、`CRABP1`；并指基因 `DLX5`、`MYCN`、`TWIST1`[r1]
  - `RDH10` 的 retinaldehyde 合成由周边域 [[limb_mesenchyme_distal_rdh10_interdigital_death]] 供给[r1]
- **Digit-enriched（存活 + 软骨化）**：`CYP26B1`、`TGFB2`、`WWP2`、`PIEZO2`、`C1QL1`[r1]
  - `PIEZO2` 为 **Ca²⁺ 依赖的 NFATc1 / YAP1 / β-catenin** 促成骨程序的力学窗口；`C1QL1` 与 `COL2A1` 相关（软骨关联读数）[r1]
- **Brachydactyly（短指）基因在指侧上调**：`NOG`（type B2）、`PTH1R`（Eiken）、`COL11A2`（OSMED）、`SOX9`（Cooks）、`FGFR3`（achondroplasia）[r1]
- **大趾（great toe）特异**：`ID2`、`ZNF503`、`PLK2`、`LEMD1` 上调；`HOXD11` 下调[r1]
- **其余各指**：**未检出 DEG** —— 原文标注为**统计效力受限**（power-limited），不得读作"其余指无身份差异"[r1]

## Cross-modal Behavior

- **Spatial 层（PCW6.2 足板，冠状）**：IDS vs digit 为**空间域**对照读数；Visium 为 10 µm 多细胞像素，细胞归属经 cell2location 去卷积[r1]。
- **RNA 层（10x 3′ v2）**：`CYP26B1`、`RDH10` 等代谢酶在 3′ 建库下可检出但存在零膨胀，**阴性不得直判无表达**（见 [[scrna_10x_3p]]）[r1]。
- **与别的轴不要混用**：本页轴 = **IDS vs digit**；肢的**近–远/polarity**轴见 [[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]]、**Hox 波次**见 [[limb_hoxa11_as_antisense_flip_distal_autopod]] —— 三者是独立比较轴[r1]。

## Specificity & Pitfalls

- **时间点锁定 PCW6.2 冠状足板**：不得外推到 PCW5 / PCW7–PCW9，也不得外推到矢状切片（切片平面改变会改变 IDS 可见性）[r1]。
- **"大趾 DEG / 其余指无 DEG"是效力问题不是生物学结论**：引用时必须同时写明"power-limited"[r1]。
- **短指基因是"digit-upregulated"，不是门控**：`NOG`/`PTH1R`/`COL11A2`/`SOX9`/`FGFR3` 在缺血/畸形的孟德尔病语境中列名，不得当作 IDS/digit 的判别 marker[r1]。
- **`CRABP1` 与 `CYP26B1` 方向相反**：前者在 IDS（维甲酸**响应/供给**侧）、后者在 digit（维甲酸**分解**侧）—— 单基因判定会给出互相矛盾的域，须成对使用[r1]。
- **`C1QL1` 与 `COL2A1` 相关 ≠ 同一基因程序**：只是相关性读数，不宜作软骨身份门控[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Wang, S., Tuck, E., Williams, B. A., Roberts, K., Kleshchevnikov, A., Polanski, K., Li, T., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 635(8039), 668-678. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- 上下文页：[[human_embryonic_limb_atlas_pcw5_pcw9]]。
- 相关 cell_identity：[[limb_mesenchyme_distal_rdh10_interdigital_death]]、[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]、[[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]。
- 相关 feature：[[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]（`FGF10` 被排除于 IDS 与 `RDH10+` 远端间充质）。