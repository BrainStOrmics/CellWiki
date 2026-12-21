---
id: limb_mesenchyme_transitional_irx1_msx1_digit_boundary
type: cell_identity
granularity: cell_state
title: Transitional Autopod Mesenchyme — IRX1+ MSX1+ (IRX1/IRX2), Digit/Chondrogenic Boundary-Defining
aliases: [Transitional mesenchyme, Transitional autopod mesenchyme, IRX1+ MSX1+ mesenchyme, transMes]
cl_id: null
parent: null
confused_with: [limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b, limb_mesenchyme_mes4_transitional_lhx2_irx1_neg, limb_chondrocyte_progenitor_sox9_col2a1_hi]
core_signature:
  rna:
    pos: [IRX1, IRX2, MSX1]
    neg: [RDH10]
  chromatin:
    motifs: [IRX1, IRX2]
---

# Transitional Autopod Mesenchyme — IRX1+ MSX1+

> autopod 三域之一：**`IRX1+ MSX1+`**（并有 **`IRX1/IRX2`** 活性），位于远端间充质的**近端侧**、**紧邻 autopod 软骨祖细胞**；
> 其功能定位是**划定"成指（digit-forming）"与"指间（interdigital）"领地的边界**[r1]。属**增殖性**域[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / autopod, PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +IRX1[r1], +IRX2[r1], +MSX1[r1], -RDH10[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:IRX1[r1], motif:IRX2[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:autopod_proximal_transition[r1] — **远端间充质的近端侧**，**邻接 autopod 软骨祖细胞**[r1]
- **Proliferation**: 三 autopod 域均增殖[r1]

## Distinguishing

- **vs [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]]**: 二者共享 `MSX1`；本域 `+IRX1`（远端域为 `+TFAP2B +SP9`、`-IRX1`）[r1]。
- **vs [[limb_mesenchyme_distal_rdh10_interdigital_death]]**: 本域 `-RDH10`；RDH10+ 域位于指间侧[r1]。
- **vs [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]**: **命名陷阱**：hub 早期 **Mes4** 虽被描述为"过渡态样"，但为 **`LHX2− IRX1−`**，与本域在论文中是**不同簇**（见 [[limb_mesenchyme_mes4_transitional_lhx2_irx1_neg]]）[r1]。
- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: 本域邻接但**非**凝聚软骨祖细胞；软骨祖细胞以 `SOX9/COL2A1`（与 `SOX5/6/9` 活性）定义[r1]。

## Annotation Pitfalls

- **`IRX1` 在本库中是"两用"基因**：近端域 TF 组合包含 **`IRX3`**（近端轴编码：`MEIS1/MEIS2/PBX1/IRX3`）[r1]，而本域用 **`IRX1`/`IRX2`** 作过渡域标记 —— **`IRX1` 与 `IRX3` 不可互换**，用 `IRX3+` 判本域是错位的。
- **"过渡态"三义混用**：本页的 **transitional autopod mesenchyme（`IRX1+`）**、hub 的 **Mes4（"transitional-like"、`LHX2− IRX1−`）**、以及"间充质 → 软骨"的**分化过渡**在文献语境中都被写作 transitional —— 引用时必须写明 `IRX1+ MSX1+` 门控或 Mes4 簇名。
- **`MSX1` 为三域共用**：`MSX1` 同时见于本域、远端域、RDH10+ 域（且 `MSX1`/`MSX2` 亦在远端域有活性）—— **不可**单基因判域[r1]。
- **边界是空间结论，不是转录组结论**：作者明确 autopod 三域**转录组彼此相近、空间上可分离**；"划定 digit/interdigital 边界"依赖 Visium 空间分析，非解离聚类可得[r1]。
- **`IRX1` 的跨组织使用风险**：`IRX1` 在肠道等多种组织中出现，**禁止**跨上下文直接搬运本门控。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **autopod 三域**：本页 + [[limb_mesenchyme_distal_lhx2_msx1_sp9_tfap2b]] + [[limb_mesenchyme_distal_rdh10_interdigital_death]][r1]。
- **下游衔接**：邻接 autopod 软骨祖细胞 → [[limb_chondrocyte_progenitor_sox9_col2a1_hi]] → [[limb_chondrocyte_hypertrophic_col10a1_mmp13]]；关节侧为 [[limb_interzone_gdf5_foxp2_erg]] / [[limb_articular_chondrocyte_prg4_lubricin]][r1]。
- **FGF10 语境**：`FGF10` 位于相邻远端间充质（足板近指骨处），并被排除于 IDS 与 RDH10+ 域；`FGFR2–FGF10` 像素共定位 0.89 —— 见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]][r1]。
- **NOTCH 语境**：`JAG1`/`NOTCH1` 在 PCW5.6 远端后部（SHH 诱导 JAG1、相邻细胞信号）**由多个早期间充质群体表达**（间充质而非仅上皮的 Notch）—— 见 [[limb_jag1_notch1_distal_posterior_mesenchyme_shh]]（像素共定位概率 0.75）[r1]。
- **数据基础**：125,955 scRNA-seq 细胞 / 67 簇；`PCW(days) = 0.9022 × CRL(mm) + 27.372`[r1]。