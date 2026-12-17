---
id: limb_mesenchyme_mes4_transitional_lhx2_irx1_neg
type: cell_identity
granularity: cell_state
title: Mes4 — Distal/Transitional-Like Mesenchyme (LHX2− IRX1−), Early Mesenchymal Hub State
aliases: [Mes4, LHX2− IRX1− mesenchyme, transitional-like mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_transitional_irx1_msx1_digit_boundary, limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_mesenchyme_mes1_meis2_wt1_neg]
core_signature:
  rna:
    neg: [LHX2, IRX1]
---

# Mes4 — Distal/Transitional-Like Mesenchyme (LHX2− IRX1−)

> 早期**间充质 hub 六态**之一：**转录组上像远端/过渡态间充质，但 `LHX2− IRX1−`** —— 即**不具备** autopod 间充质的两个正向门控[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): -LHX2[r1], -IRX1[r1]（阴性判别定义本状态）[r1]
- **Temporal** (`PCW5.1 → PCW8`): 六态 hub 合计占 PCW5.1 **85%**、PCW5.4 **65%**，PCW8 近乎消失[r1]

## Distinguishing

- **vs [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]**: 远端 autopod 间充质为 `+LHX2 +MSX1 +SP9`（`+TFAP2B`）；Mes4 为 `-LHX2` —— 这正是作者用以把 Mes4 排除出"bona fide 远端间充质"的判别轴[r1]。
- **vs [[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]**: 真正的过渡态 autopod 间充质是 `+IRX1 +MSX1`（并有 `IRX1/IRX2`）；Mes4 为 `-IRX1`[r1]。
- **vs [[limb_mesenchyme_mes1_meis2_wt1_neg]]**: Mes1 保留近端 `MEIS2` 程序；Mes4 转录组偏远端/过渡[r1]。
- **vs [[limb_mesenchyme_distal_rdh10_interdigital_death]]**: 后者 `+RDH10 +LHX2 +MSX1`[r1]。

## Annotation Pitfalls

- **"过渡态样"是转录组相似性，不是谱系归属**：Mes4 与远端/过渡态间充质的**重叠**使其在无监督聚类中易被并入远端簇；判别**只能靠 `LHX2`/`IRX1` 的双阴性**，且两者均为**阴性判别**（易受 dropout 影响，须用簇级检出率而非单细胞零计数）[r1]。
- **阴性门控的固有脆弱性**：用 `LHX2− IRX1−` 定义状态意味着**任何一处检出泄漏都会翻转判读**；建议与空间位置（Visium 去卷积）联合判定[r1]。
- **与 hub 的时间身份绑定**：Mes4 属于 PCW5–PCW6 祖细胞主导相，PCW8 后近乎消失；在晚时相数据中查 `LHX2− IRX1−` 间充质的"缺失"不构成生物学阴性结论[r1]。
- **不可与"过渡态 autopod 间充质"互换命名**：本状态 ID 与 [[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]] 分别指 **hub 早期 Mes4** 与 **autopod 过渡域（IRX1+）**，两者在论文中是**不同的簇**[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **六态 hub 之一**：见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]]、[[limb_mesenchyme_proximal_meis2_wt1]]、[[limb_mesenchyme_mes1_meis2_wt1_neg]]、[[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]] 与 ISL1+Mes[r1]。
- **`core_signature` 说明**：本状态在原文中以**阴性门控**（`LHX2− IRX1−`）定义，故 `core_signature` 仅列 `neg` 项；未外推补全正向 marker（依 schema "严禁脱离文献常识外推补全"）。
- **hub 组成**：六态 = Proximal mesenchyme（`MEIS2+ WT1+`）、Mes1（`MEIS2+ WT1−`）、ISL1+Mes（`ISL1+ MEIS2+ WT1−`，限于后肢后侧）、Mes2（`CITED1+ MEIS2+`）、Mes3（`CITED1+` + `HOXA11` 活性）、Mes4（`LHX2− IRX1−`）[r1]。
- **`HIC1`**：`HIC1` 在多个间充质状态中活跃并保留至软骨/肌腱；`HIC1+` 间充质被推定自 hypaxial somite 迁入（本状态未单独验证）[r1]。