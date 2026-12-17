---
id: limb_chondrocyte_hypertrophic_col10a1_mmp13
type: cell_identity
granularity: cell_state
title: Limb Hypertrophic Chondrocyte (HCC; COL10A1+ MMP13+; n=14, mid-diaphyseal tibia)
aliases: [HCC, Hypertrophic chondrocyte, HypertrophicChond, COL10A1+ chondrocyte, MMP13+ chondrocyte]
cl_id: null
parent: limb_chondrocyte_progenitor_sox9_col2a1_hi
confused_with: [limb_chondrocyte_progenitor_sox9_col2a1_hi, limb_osteoblast_runx2_satb2_bone_collar]
core_signature:
  rna:
    pos: [COL10A1, MMP13]
  chromatin:
    motifs: [RUNX2]
---

# Limb Hypertrophic Chondrocyte (HCC)

> 终末软骨状态：**`COL10A1+ MMP13+`**，**`RUNX2`-active**；位于**胫骨中段骨干（mid-diaphyseal tibial shaft）**，
> 与**骨领成骨细胞相邻**。本研究该簇**仅 14 个细胞（n=14）**[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW7–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +COL10A1[r1], +MMP13[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:RUNX2[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:mid_diaphyseal_tibia[r1] — **紧邻 bone-collar osteoblasts**（见 [[limb_osteoblast_runx2_satb2_bone_collar]]）[r1]
- **Temporal**: 终末分化表型自 **PCW7** 起显现[r1]

## Distinguishing

- **vs [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]**: 主干为 `SOX9hi COL2A1hi`（含 `IHH+` 前肥大 PHC）；**PHC 是"前肥大"、本轮以 `COL10A1`+`MMP13` 才为终末肥大**[r1]。
- **vs [[limb_osteoblast_runx2_satb2_bone_collar]]**: 两者**均 `RUNX2`-active** —— `RUNX2` **不可**作二者判别；成骨侧以 **`SATB2`**（最特异成骨标记）判别，HCC 侧以 `COL10A1`+`MMP13` 判别[r1]。二者空间上**相邻**（骨领 vs 软骨中段骨干）[r1]。
- **vs [[limb_articular_chondrocyte_prg4_lubricin]]**: 关节软骨细胞 `PRG4+` `ERG`-active，映射**关节面**，非骨干[r1]。

## Annotation Pitfalls

- **`n=14` 的统计效力极限**：本簇仅 14 个细胞 —— 其**簇级表达统计不可与大簇等量齐观**；由 n=14 得到的 "簇级阴性" 不构成可靠的排除证据，任何 HCC 特异性基因列表都应视为**低效力**结论[r1]。
- **`RUNX2` 共用导致反向误判**：`RUNX2` 活性覆盖 **perichondrium、成骨细胞、PHC 与 HCC** 四者 —— 以 `RUNX2+` 判 HCC 会把成骨细胞与骨膜细胞一并纳入；反之以 `RUNX2−` 排除 HCC 也不成立[r1]。
- **`MMP13` 的组织广谱性**：`MMP13` 在多种重塑组织（含成纤维/滑膜）中表达，**禁止**跨上下文单基因判肥大软骨。
- **`COL10A1` 的强基质基因泄漏**：`COL10A1` 为高表达分泌型基质基因，在 **Visium 低分辨率点位**上易出现邻域渗漏（原文自陈 Visium 分辨率低 + scRNA/Visium 覆盖不匹配）—— 空间归属需谨慎[r1]。
- **"hypertrophy 的 TF 增量"不是本簇专属**：肥大过程整体新增 **SP7、DLX2/3、RUNX3** 活性（相对软骨主干），但这些 TF 亦见于成骨谱系[r1]。
- **时序缺口**：本数据**无最早阶段肢样本**；HCC 在 PCW7 才出现，故轨迹上游在 PCW5–PCW6 的可分辨性受取样窗口限制[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **谱系上游**：[[limb_chondrocyte_progenitor_sox9_col2a1_hi]]（`SOX9hi COL2A1hi` → `IHH+` PHC，PHC 定位胫骨与跖骨 mid-diaphysis）[r1]。
- **空间邻域**：mid-diaphyseal **bone collar** 的 **`RUNX2+ SATB2-high` 成骨细胞**（[[limb_osteoblast_runx2_satb2_bone_collar]]）；perichondrial 细胞 `RUNX2+ THBS2+ COL2A1+`（IF 确认）沿胫/股骨全长[r1]。
- **关节形成对照**：[[limb_interzone_gdf5_foxp2_erg]]（`GDF5+ FOXP2+ ERG+`，`SOX5/6/9` 失活；`FOXP2` 为**软骨内成骨的负调控因子**）；[[limb_articular_chondrocyte_prg4_lubricin]][r1]。
- **信号语境**：`FGF10` 见于软骨祖细胞（见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]）；`FZD4` 在间充质凝聚体高表达，被提议为软骨发生起始（见 [[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]]）[r1]。
- **`parent` 说明**：按谱系挂接到 [[limb_chondrocyte_progenitor_sox9_col2a1_hi]]（`cell_identity` → `cell_identity`，合 schema 约束 4）；本页作 `cell_state`（终末状态）。