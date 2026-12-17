---
id: limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b
type: cell_identity
granularity: cell_state
title: Distal Autopod Mesenchyme — LHX2+ MSX1+ SP9+ TFAP2B+
aliases: [DistMes, Distal mesenchyme, LHX2+ mesenchyme, autopod distal mesenchyme, distal peripheral limb mesenchyme]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_distal_rdh10_interdigital_death, limb_mesenchyme_transitional_irx1_msx1_digit_boundary, limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]
core_signature:
  rna:
    pos: [TFAP2B, SP9, MSX1, LHX2]
    neg: [IRX1]
  chromatin:
    motifs: [LHX2, MSX1, MSX2, HOXA13]
---

# Distal Autopod Mesenchyme — LHX2+ MSX1+ SP9+ TFAP2B+

> **autopod 三个空间域**之一：位于**远端外周肢（distal peripheral limb）**，核心门控 `LHX2+ MSX1+ SP9+ TFAP2B+`；
> `SP9` 与 **`TFAP2B`** 相对最特异（`TFAP2B` 关联 **Char 综合征 / 轴后多指**）[r1]。属**增殖性**域[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / autopod, PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +LHX2[r1], +MSX1[r1], +SP9[r1], +TFAP2B[r1], -IRX1[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:LHX2[r1], motif:MSX1[r1], motif:MSX2[r1], motif:HOXA13[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:distal_peripheral_limb[r1] — **远端外周**；三域中与 RDH10+ 域、过渡域在空间上可分离[r1]
- **Proliferation**: 三域均为**增殖性**（G2/M/S 富集）[r1]

## Distinguishing

- **vs [[limb_mesenchyme_distal_rdh10_interdigital_death]]**: 共享 `+LHX2 +MSX1`；判别轴是 **`RDH10`**（后者 `RDH10+`，专门供**视黄醛**以驱动指间细胞死亡）[r1]。
- **vs [[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]**: 后者为 `+IRX1`（并有 `IRX1/IRX2`），位于本域**近端侧**、邻接 autopod 软骨祖细胞[r1]。
- **vs [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]**: hub 早期 Mes4 为 `-LHX2 -IRX1`，**不属** bona fide autopod 间充质[r1]。
- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: 软骨祖细胞（`+SOX9`）是下游凝聚态；本域 `LHX2+` 是未凝聚的远端间充质[r1]。

## Annotation Pitfalls

- **转录组差异"微妙"但不等于无差异**：三 autopod 域**转录组上彼此相近**，作者明确其为**空间上 distinct** 而转录组 subtly distinct —— 只做解离聚类时该域**极易与另两域混簇**，必须叠加 Visium 位置信息[r1]。
- **`TFAP2B` 是疾病相关的特异点，不是 universal 门控**：`TFAP2B` 关联 Char 综合征 / 轴后多指；但该基因也是**神经嵴/脂肪谱系**的已知基因，**禁止**单凭 `TFAP2B+` 在本库其他组织上下文中判为肢体间充质。
- **`MSX1` 共用**：`MSX1` 同时出现在本域、RDH10+ 域、过渡域 —— 三域的判别只能靠 `TFAP2B`/`SP9`/`RDH10`/`IRX1` 组合[r1]。
- **`LHX2` vs 近端**：`LHX2` 是远端侧判别基因，与近端 `MEIS1/MEIS2/PBX1/IRX3` 域互斥（见 [[limb_mesenchyme_proximal_meis2_wt1]]）[r1]。
- **Visium 分辨率限制**：原文自陈 Visium **空间分辨率低**、且 scRNA 与 Visium 的**细胞类型覆盖不匹配**；域级位置推断（cell2location 去卷积）不应当作单细胞级定位[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **autopod 三域**：本页 + [[limb_mesenchyme_distal_rdh10_interdigital_death]] + [[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]；三域均在 PCW5–PCW8 窗口内检出[r1]。
- **FGF10 关系**：`FGF10` 位于相邻远端间充质（足板、近指骨处），**被排除于 IDS 与 RDH10+ 远端间充质**，并在软骨祖细胞中表达 —— 见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]（同一像素 `FGF8+FGF10` 仅 0.05）[r1]。
- **WNT 极性背景**：`WNT5A` 在远端间充质达峰、形成 proximal–distal 梯度；`FZD10` 在 PCW6 远端外胚层、`FZD4` 在间充质凝聚体中高 —— 见 [[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]][r1]。
- **`HOXA13` 活性**：group 13 Hox 仅限 autopod，与本域位置身份一致[r1]。
- **数据基础**：125,955 scRNA-seq 细胞 / 67 簇；10x 3′ v2；`PCW(days) = 0.9022 × CRL(mm) + 27.372`[r1]。