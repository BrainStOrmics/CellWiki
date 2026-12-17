---
id: limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod
type: cell_identity
granularity: cell_state
title: Mes2 (CITED1+ MEIS2+, proximal–anterior) / Mes3 (CITED1+ HOXA11-active, zeugopod) Mesenchyme
aliases: [Mes2, Mes3, CITED1+ mesenchyme, CITED1+ MEIS2+ mesenchyme, zeugopod mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_mes1_meis2_wt1_neg, limb_mesenchyme_mes4_transitional_lhx2_irx1_neg, limb_mesenchyme_proximal_meis2_wt1]
core_signature:
  rna:
    pos: [CITED1, MEIS2]
    neg: [LHX2]
  chromatin:
    motifs: [HOXA11]
---

# Mes2 / Mes3 — CITED1+ Mesenchyme

> 早期**间充质 hub 六态**中的两个 `CITED1+` 状态：**Mes2** = `CITED1+ MEIS2+`、proximal–anterior；
> **Mes3** = `CITED1+` 且带 **`HOXA11` 活性**，携带 **zeugopod（桡/尺骨、胫/腓骨）位置身份**[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +CITED1[r1], +MEIS2[r1], -LHX2[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:HOXA11[r1] — **仅 Mes3** 为 `HOXA11`-activity 阳性（zeugopod 身份）[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): Mes2 = niche:proximal_anterior[r1]; Mes3 = niche:zeugopod[r1]
- **Temporal** (`PCW5.1 → PCW8`): 六态 hub 合计占 PCW5.1 **85%**、PCW5.4 **65%**，PCW8 近乎消失[r1]

## Distinguishing

- **Mes2 vs Mes3**: 判别轴是 **`HOXA11` 调控活性**（Mes3 `+`，Mes2 无）—— 即同一 `CITED1+` 谱上的**位置身份分层**，而非谱系分层[r1]。
- **vs [[limb_mesenchyme_mes1_meis2_wt1_neg]]**: Mes1 为 `CITED1−`、且更靠 proximal（`MEIS2+ WT1−`）[r1]。
- **vs [[limb_mesenchyme_proximal_meis2_wt1]]**: proximal 状态为 `WT1+`、`CITED1−`[r1]。
- **vs [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]**: Mes4 转录组偏远端/过渡态、无 `CITED1` 门控[r1]。
- **vs 远端 autopod 间充质**（[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]）: 远端为 `+LHX2 +MSX1`；且 group 13 Hox 局限于 autopod[r1]。

## Annotation Pitfalls

- **`HOXA11` 是 regulon（活性）读数，不是转录本读数**：Mes3 的 zeugopod 身份由 **SCENIC TF activity** 给出；`HOXA11` 转录本本身在 10x 3′ 数据中的簇级检出有限，**禁止**用 `HOXA11` 单基因计数阴/阳直接判 Mes2 vs Mes3[r1]。
- **`CITED1` 是共用门控**：Mes2 与 Mes3 **同用 `CITED1`**，无法互为判别；二者的分界须靠 `HOXA11` 活性与空间位置[r1]。
- **Hox 编码的时相依赖**：人 PCW5.6 的 HOX 格局与**小鼠第二 Hox 波**一致；**`HoxA` 呈不对称丢失**、`HoxD` 保留后部限制、group 13 仅限 autopod[r1]。故 Zeugopod 身份的判断必须绑定 PCW5.6 前后的时相窗口。
- **远端反义翻转不属本状态**：`HOXA11-AS` 在**远端**肢发生反义翻转（见 [[limb_hoxa11_as_antisense_flip_distal_autopod]]）[r1] —— 不可把该远端现象读作 Mes3 的标志。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **六态 hub 之一/之二**：见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]]、[[limb_mesenchyme_proximal_meis2_wt1]]、[[limb_mesenchyme_mes1_meis2_wt1_neg]]、[[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]] 与 ISL1+Mes[r1]。
- **断层（page split）提示**：Mes2 与 Mes3 共享 `CITED1+` 门控但位置身份不同（proximal–anterior vs zeugopod）；若后续文献补充更多亚状态，宜按 `cell_state` 拆为两个子页并以 `parent` 挂接本页。
- **轴编码背景**：near 端 `MEIS1/MEIS2/PBX1/IRX3`，远端 `WNT5A/GREM1/ETV4/SALL1`；前部 `HAND1/PAX9/ALX4/ZIC3`，后部 `HAND2/SHH/PTCH1/GLI1`[r1]。
- **人–鼠**：近端/远端与 limb-identity 偏置（`TBX5` 前肢；`TBX4`/`PITX1`/`ISL1` 后肢）保守，差异主要为定量/技术性[r1]。