---
id: limb_wnt5a_fzd10_fzd4_proximodistal_polarity
type: feature
feature_kind: spatial_niche
title: WNT5A Proximal–Distal Gradient with Split Receptor Usage (FZD10 ectoderm / FZD4 condensate)
aliases: [WNT5A proximodistal gradient, WNT5A-FZD10-FZD4, limb WNT5A gradient, FZD10 distal ectoderm, FZD4 condensate]
modalities: [rna, spatial]
key_cells: [limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_chondrocyte_progenitor_sox9_col2a1_hi, limb_aer_like_sp8_wnt6_fgf8]
---

# WNT5A Proximal–Distal Gradient with Split Receptor Usage

> `WNT5A` 在**远端间充质达峰**，构成近–远端**浓度梯度**；其**受体使用在空间上被拆分**：**`FZD10`** 位于**远端外胚层**（PCW6，间充质中弱），而 **`FZD4`** 在**间充质凝聚体（mesenchymal condensate）** 中高表达 —— 被提出为**软骨发生启动**的位点[r1]。

## Composition / Mapping

- **配体**：`WNT5A` —— 近–远端梯度，**远端间充质峰值**；同批的远端/外生程序亦含 `GREM1`、`ETV4`、`SALL1`（近端则为 `MEIS1`、`MEIS2`、`PBX1`、`IRX3`）[r1]
- **受体 1 — `FZD10`**：**远端外胚层**（PCW6）；在**间充质中弱**[r1]
- **受体 2 — `FZD4`**：**间充质凝聚体高**（chondrogenesis initiation 的候选点）[r1]
- **细胞对应**：远端域 [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]；凝聚/软骨祖 [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]；外胚层侧对应 AER-like 上皮簇 [[limb_aer_like_sp8_wnt6_fgf8]][r1]

## Cross-modal Behavior

- **Spatial（Visium，10 µm）**：梯度为**空间域**读数；"`FZD10` 在外胚层、`FZD4` 在凝聚体"的分割建立在**去卷积后的细胞类型归属**上（cell2location），非单细胞分辨率[r1]。
- **RNA 层（10x 3′ v2）**：`WNT5A`/`FZD10`/`FZD4` 均为低–中丰度转录本，3′ 建库零膨胀重；"间充质中 `FZD10` 弱"不得直判为该域无 `FZD10` 信号（见 [[scrna_10x_3p]]）[r1]。
- **与别的轴区别**：本页为**近–远端**轴；**前后轴**由 `HAND1`/`PAX9`/`ALX4`/`ZIC3`（前）vs `HAND2`/`SHH`/`PTCH1`/`GLI1`（后）定义 —— 两轴不可混用[r1]。

## Specificity & Pitfalls

- **"受体拆分"是空间归属陈述，不是亲和力陈述**：原文未给出配体–受体亲和力或功能实验 —— 禁止把 `FZD4`/`FZD10` 的差异写成"WNT5A 偏好结合 FZD4"[r1]。
- **"软骨发生启动子"是推断**：`FZD4` 在凝聚体高表达与该推断之间**无功能验证**；引用时须标 inference[r1]。
- **时相限定**：`FZD10` 的远端外胚层读数是 **PCW6**；不得外推到 PCW5 或 PCW7–PCW9[r1]。
- **梯度是"峰值"陈述，不是定量浓度**：本页无浓度/距离的定量拟合 —— 不得写成"指数梯度"或给出斜率[r1]。
- **`WNT5A` 不是远端身份的单一门控**：其与 `GREM1`/`ETV4`/`SALL1` 共现于远端/外生程序，单基因判定会与其它远端程序混同[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Wang, S., Tuck, E., Williams, B. A., Roberts, K., Kleshchevnikov, A., Polanski, K., Li, T., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 635(8039), 668-678. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- 上下文页：[[human_embryonic_limb_atlas_pcw5_pcw9]]。
- 相关 feature：[[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]、[[limb_jag1_notch1_distal_posterior_mesenchyme_shh]]（同为 CellPhoneDB v2.1.4 / 空间共定位的通讯读数）。
- 分类归属：本页按**空间生态位/梯度**（`spatial_niche`）建页，而非单基因 marker 页。