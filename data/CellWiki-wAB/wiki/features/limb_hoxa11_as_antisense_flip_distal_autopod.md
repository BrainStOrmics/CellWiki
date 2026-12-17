---
id: limb_hoxa11_as_antisense_flip_distal_autopod
type: feature
feature_kind: motif_region
title: HOXA11-AS Antisense Flip in the Distal Limb
aliases: [HOXA11-AS antisense flip, HOXA11-AS distal autopod switch, limb Hox antisense flip, HOXA11-AS PCW5.6]
modalities: [rna, spatial]
key_cells: [limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod, limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]
---

# HOXA11-AS Antisense Flip in the Distal Limb

> 人类 **PCW5.6** 肢体的 `HOXA`/`HOXD` 格局复现**小鼠第二 Hox 波**：**HoxA 呈不对称丢失**、**HoxD 保持后侧限制**、**group 13 限 autopod**；与近端 `HOXA11`→远端 `HOXA13` 转变同步，**反义 `HOXA11-AS` 在远端肢体发生"翻转"**（sense/antisense 极性倒转），被解读为 **HOXA13/HOXD13 依赖的增强子激活**的推定位点[r1]。

## Composition / Mapping

- **观察**：在 PCW5.6 的肢体 scRNA-seq 中，`HOXA11-AS`（`HOXA11` 位点的反义 lncRNA）在**远端**细胞的表达方向相对**近端**发生**翻转**[r1]。
- **机制假设（原文为推定位，非直接增强子实验）**：翻转提示该区域存在受 **HOXA13 / HOXD13** 依赖的**增强子激活**，与 group 13（`HOXA13`/`HOXD13`）表达被限制于 **autopod** 的格局一致[r1]。
- **空间对应**：`HOXA11` 活性定义 zeugopod（中段）身份的 [[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]；远端 autopod 域为 [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]][r1]。
- **同批 Hox 轴读数**：**HoxA 不对称丢失**（不对称的 `HoxA` 簇缺失）；**HoxD 保持后侧限制**；**group 13 限于 autopod**[r1]。

## Cross-modal Behavior

- **RNA（10x 3′ v2 scRNA）**：`HOXA11-AS` 为 lncRNA，3′ 端建库可捕获但**链特异性不足** —— 反义转录本在标准 10x 3′ 定量中**不能直接由 UMI 表的方向性确定**，本页的"flip"读数是原文基于方向性/簇级模式的推断[r1]。
- **Spatial（Visium PCW5–PCW8）**：HOX 格局以**空间域**方式呈现（近端 vs 远端、后侧限制），但 Visium 为 10 µm 多细胞像素、须经 [[visium_stitcher_multisection_spatial_assembly]] 的 cell2location 去卷积[r1]。
- **跨物种**：人类 PCW5.6 的 Hox 格局与**小鼠第二 Hox 波**一致（13 例新建 C57BL/6J 肢体 + 18 已发表数据集经 MultiMAP 整合）[r1]。

## Specificity & Pitfalls

- **"flip"是极性陈述，不是表达量陈述**：不得把 flipped 读数写成 `HOXA11-AS` 上调/下调；表达量差异与极性翻转必须分账记录[r1]。
- **增强子激活为推断**：本页不含任何报告基因/ChIP/ATAC 实测报告 —— 禁止把"HOXA13/HOXD13 依赖的增强子"写作已验实事实[r1]。
- **timepoint-locked**：Hox 格局读数取自 **PCW5.6**；不得外推到 PCW7–PCW9，也不得外推到 PCW4（图谱自 PCW5 起，**无最早时相样本**）[r1]。
- **`HOXA11-AS` 不是 `HOXA11` 的替代 marker**：`HOXA11` 活性用于 zeugopod 位置身份判定；`HOXA11-AS` 的远端翻转是另一层读数[r1]。
- **与指间/指程序不要混用**：`HOXD11` 在**大趾**为 down（见 [[limb_ids_vs_digit_cell_death_survival_module]]），与这里的 HOX 波次轴不同（指间空间 vs 肢轴）[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Wang, S., Tuck, E., Williams, B. A., Roberts, K., Kleshchevnikov, A., Polanski, K., Li, T., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 635(8039), 668-678. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- 本体: 该 feature 属**基因位点的调控区（motif_region / 反义转录本）**类，不是独立细胞身份。
- 上下文页：[[human_embryonic_limb_atlas_pcw5_pcw9]]。
- 相关：[[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]（近端 `HOXA11` 活性）、[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]（autopod，含 `HOXA13` 活性）。
- 置信度提示：单篇文献、单时相点（PCW5.6）、无反义链特异性实验 —— 引用时须带"体系 + 时相 + 推断性质"三重限定。