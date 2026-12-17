---
id: limb_mesenchyme_mes1_meis2_wt1_neg
type: cell_identity
granularity: cell_state
title: Mes1 — MEIS2+ WT1− Mesenchyme Immediately Distal to the Limb–Torso Junction
aliases: [Mes1, MEIS2+ WT1− mesenchyme, Mes1 mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_proximal_meis2_wt1, limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]
core_signature:
  rna:
    pos: [MEIS2, MEIS1]
    neg: [WT1, LHX2]
---

# Mes1 — MEIS2+ WT1− Mesenchyme

> 位于 **limb–torso junction 紧邻远端侧**的 LPM 衍生间充质状态；核心门控 `MEIS2+ WT1−`。
> 属早期**间充质 hub 六态**之一，是 proximal (WT1+) 与更远端状态之间的第一个 `MEIS2+` 站位[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +MEIS2[r1], +MEIS1[r1], -WT1[r1], -LHX2[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:limb_torso_junction_distal[r1] — **紧邻 [[limb_mesenchyme_proximal_meis2_wt1]] 的远端侧**[r1]
- **Temporal** (`PCW5.1 → PCW8`): 六态 hub 合计占 PCW5.1 **85%**、PCW5.4 **65%**，PCW8 近乎消失[r1]

## Distinguishing

- **vs [[limb_mesenchyme_proximal_meis2_wt1]]**: 唯一判别轴是 **`WT1`**（proximal = `WT1+`，Mes1 = `WT1−`）；两者共享 `+MEIS2`[r1]。
- **vs [[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]**: Mes2/Mes3 为 `+CITED1`[r1]。
- **vs [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]**: Mes4 转录组偏远端/过渡态；Mes1 保留近端 `MEIS1/MEIS2` 程序[r1]。
- **vs [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]**: 远端 autopod 域为 `+LHX2 +MSX1`，Mes1 为 `-LHX2`[r1]。

## Annotation Pitfalls

- **`WT1−` 是"阴性判别"而非"缺失证据"**：本状态的界定**依赖** proximal 侧（`WT1+`）簇的存在与取材覆盖 —— 一旦 limb–torso junction 未被取到（如小鼠取材剔除躯干），`WT1−` 就失去对照，Mes1 与 proximal mesenchyme **无法区分**[r1]。
- **`MEIS2` 非专属**：`MEIS2` 覆盖 proximal mesenchyme、Mes1、ISL1+Mes、Mes2/Mes3，**不可**单基因判 Mes1[r1]。
- **`MEIS2`/`MEIS1` 的 10x 3′ dropout**：3′ 端建库对部分 TF 转录本检出有限；判"阴性"前应核对簇级检出率，**不**以单细胞零计数作排除[r1]。
- **状态 vs 位置的耦合**：本状态的判别本质上是**沿 proximal–distal 轴的位置**（Visium 去卷积给出），转录组与 proximal 侧高度重叠[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **六态 hub 之一**：见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]]、[[limb_mesenchyme_proximal_meis2_wt1]]、[[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]、[[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]] 与 ISL1+Mes[r1]。
- **近端身份 TF 组合**：近端域整体 `MEIS1`、`MEIS2`、`PBX1`、`IRX3`；远端/外生长域 `WNT5A`、`GREM1`、`ETV4`、`SALL1`[r1]。
- **人–鼠**：小鼠侧未见 `Wt1`（**取材剔除躯干**所致），故小鼠 Mes1 与 proximal 状态的分离不可用同一判别轴[r1]。
- **时相窗口**：PCW5–PCW6 为主，PCW8 近乎消失；跨时相合并会混入已分化谱系[r1]。