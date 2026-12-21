---
id: limb_mesenchyme_proximal_meis2_wt1
type: cell_identity
granularity: cell_state
title: Limb Proximal Mesenchyme (MEIS2+ WT1+; limb–torso junction)
aliases: [ProxMes, Proximal Mesenchyme, MEIS2+ WT1+ mesenchyme, WT1+ proximal mesenchyme, Proximal limb mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_mes1_meis2_wt1_neg, limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]
core_signature:
  rna:
    pos: [WT1, MEIS2, MEIS1, GATA3, GATA5]
    neg: [LHX2]
  chromatin:
    motifs: [WT1, MEIS1, MEIS2, GATA3, GATA5]
---

# Limb Proximal Mesenchyme (MEIS2+ WT1+)

> 位于**肢–躯干连接处（limb–torso junction）**的 LPM 衍生间充质状态；核心门控 `MEIS2+ WT1+`。
> 属早期**间充质 hub 六态**之一，与 Mes1/Mes2/Mes3/Mes4/ISL1+Mes 共同构成 PCW5–PCW6 的祖细胞主导相[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +WT1[r1], +MEIS2[r1], +MEIS1[r1], +GATA3[r1], +GATA5[r1], -LHX2[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:WT1[r1], motif:MEIS1[r1], motif:MEIS2[r1], motif:GATA3[r1], motif:GATA5[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:limb_torso_junction[r1] — 定位于肢体最 proximal 端、与躯干移行处[r1]
- **Temporal** (`PCW5.1 → PCW8`): 六态 hub 合计占 PCW5.1 细胞 **85%**、PCW5.4 **65%**，至 PCW8 近乎消失[r1]

## Distinguishing

- **vs [[limb_mesenchyme_mes1_meis2_wt1_neg]]**: 两者同为 `+MEIS2`；判别轴是 **`WT1`**——Mes1 为 `WT1−` 且位置**紧邻 proximal mesenchyme 的远端侧**[r1]。
- **vs [[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]**: Mes2/Mes3 为 `+CITED1`，且 Mes3 带 `HOXA11` 活性（zeugopod 身份）[r1]。
- **vs [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]**: Mes4 虽为 `LHX2− IRX1−`，但不以 `WT1` 为门控、转录组更接近远端/过渡态[r1]。
- **vs 远端 autopod 间充质**（[[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]）: 近端域 `MEIS1/MEIS2/PBX1/IRX3` vs 远端域 `WNT5A/GREM1/ETV4/SALL1`[r1]；`LHX2` 是远端侧的判别基因[r1]。

## Annotation Pitfalls

- **`WT1` 是人特异读数，不可跨物种外推**：小鼠侧 **`Wt1` 在本数据的 proximal/distal 间充质中均缺失**——作者归因于**取材时躯干被剔除**（limb–torso junction 未被取到），而非小鼠不存在该状态[r1]。以 `Wt1−` 判定"小鼠无 proximal 间充质"是**取材缺口**误读为阴性生物学结论。
- **`WT1` 的器官谱系混淆**：`WT1` 在肾脏/性腺/间皮广泛使用，**不可**单凭 `WT1+` 判定该群身份；须复合 `+MEIS2`、`+MEIS1` 并限定为**胚胎肢（PCW5–PCW8）**上下文[r1]。
- **泛近端门控共用**：`MEIS1`/`MEIS2` 覆盖整个近端域（含 Mes1/Mes2/Mes3/ISL1+Mes），**不可**作为本状态专属门控；本状态的特异判别**只能靠 `WT1` + 位置**[r1]。
- **时相窗口窄**：PCW8 以后该状态近乎消失，跨时相合并取样会把近端间充质与已分化软骨/肌腱混池[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **六态 hub 之一**：本页与 [[limb_mesenchyme_mes1_meis2_wt1_neg]]、[[limb_mesenchyme_mes2_mes3_cited1_hoxa11_zeugopod]]、[[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]、ISL1+Mes 共读（hub 汇总见 [[limb_mesenchymal_six_state_pcw5_6_temporal_hub]]）[r1]。
- **人–鼠保守性**：细胞组成与近端（MEIS2）vs 远端（LHX2）偏置在人与鼠间高度保守；定量差异主要来自技术/取样（小鼠 `early ProxMes`/`early DistMes` 更富集）[r1]。
- **HIC1 语境**：`HIC1` 在多个间充质状态中活跃并保留至软骨细胞与肌腱；`HIC1+` 间充质被推定为自 hypaxial somite 迁入（该推定**未在本状态单独验证**）[r1]。
- **数据基础**：125,955 个 scRNA-seq 细胞、67 个簇；`PCW(days) = 0.9022 × CRL(mm) + 27.372`[r1]。
- **局限**：无更早期肢样本，且无最早阶段取样；10x 3′ 端偏置限制异构体层判别[r1]。