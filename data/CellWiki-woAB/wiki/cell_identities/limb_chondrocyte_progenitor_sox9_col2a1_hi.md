---
id: limb_chondrocyte_progenitor_sox9_col2a1_hi
type: cell_identity
granularity: cell_type
title: Limb Chondrocyte Lineage Progression — SOXlow COL2A1low PRRX1hi → SOX9hi COL2A1low → SOX9hi COL2A1hi Chondrocytes
aliases: [chondrocyte, Chond, chondrocyte progenitor, osteochondral progenitor, resting chondrocyte, proliferating chondrocyte, prehypertrophic chondrocyte, PHC, UCMA+ chondrocyte]
cl_id: null
parent: null
confused_with: [limb_chondrocyte_hypertrophic_col10a1_mmp13, limb_interzone_gdf5_foxp2_erg, limb_articular_chondrocyte_prg4_lubricin]
core_signature:
  rna:
    pos: [SOX9, COL2A1, UCMA, IHH, PRRX1]
    lo: [COL2A1]
  chromatin:
    motifs: [SOX5, SOX6, SOX9, NKX3-2, MAFF]
---

# Limb Chondrocyte Lineage Progression

> LPM 衍生 **软骨/成骨（osteochondral）** 谱系的主干：一条**连续分化进展**，从凝聚间充质到三种 `SOX9hi COL2A1hi` 软骨细胞亚态[r1]。
> 进展：mesenchymal condensate → **`SOXlow COL2A1low PRRX1hi`** 骨软骨祖细胞 → **`SOX9hi COL2A1low`** 软骨祖细胞 → **`SOX9hi COL2A1hi`** 软骨细胞（**UCMA+ 静息** / **UCMA− IHH− 增殖** / **IHH+ 前肥大 PHC**）[r1]。

## Contexts

### Homo sapiens · Embryonic Limb (normal / PCW5–PCW8)
- **RNA** (`10x 3' v2 scRNA-seq`): +SOX9[r1], +COL2A1[r1], +PRRX1[r1]（早期 `PRRX1hi SOXlow COL2A1low`）[r1], +UCMA[r1]（静息型）, +IHH[r1]（前肥大 PHC）, -COL10A1[r1]
- **Chromatin / Regulon** (`SCENIC`, TF activity): motif:SOX5[r1], motif:SOX6[r1], motif:SOX9[r1], motif:MAFF[r1], motif:NKX3-2[r1]
- **Spatial** (`10x Visium`, cell2location 去卷积): niche:condensed_mesenchyme_to_diaphysis[r1]; **PHC（IHH+ 前肥大）定位于胫骨与跖骨的 mid-diaphysis**[r1]
- **Cell cycle**: `UCMA− IHH−` **增殖型**富集 G2/M/S[r1]

## Sub-states

1. **Osteochondral progenitor** — `SOXlow COL2A1low PRRX1hi`（凝聚后的最早阶段）[r1]
2. **Chondrocyte progenitor** — `SOX9hi COL2A1low`（承诺软骨命运，尚未大量合成 II 型胶原）[r1]
3. **`SOX9hi COL2A1hi` 三态**：
   - **`UCMA+` 静息（resting）软骨细胞**[r1]
   - **`UCMA− IHH−` 增殖（proliferating）软骨细胞**（G2/M/S 富集）[r1]
   - **`IHH+` 前肥大软骨细胞（PHC）**，mid-diaphysis of tibia 与 metatarsals[r1]

## Distinguishing

- **vs [[limb_chondrocyte_hypertrophic_col10a1_mmp13]]**: 终末肥大以 **`+COL10A1 +MMP13`** 定义并为 `RUNX2`-active；本页主干**不以 `COL10A1` 为门控**（PHC 仍为前肥大）[r1]。
- **vs [[limb_interzone_gdf5_foxp2_erg]]**: interzone 为 **`GDF5+ FOXP2+ ERG+` 且 `SOX5/6/9` 失活** —— 是**关节形成**分支，与本页 `SOX5/6/9` 活性相反[r1]。
- **vs [[limb_articular_chondrocyte_prg4_lubricin]]**: 关节软骨细胞为 `PRG4+`（logFC 5.15, P=4.1e-26）、`ERG`-active，并**映射到关节面**；本页主干不以此为门控[r1]。
- **vs [[limb_osteoblast_runx2_satb2_bone_collar]]**: 成骨细胞 `RUNX2+` 且 **`SATB2`** 为最特异的成骨标记；本页为 `SOX9/COL2A1` 轴[r1]。
- **vs 过渡态 autopod 间充质**（[[limb_mesenchyme_transitional_irx1_msx1_digit_boundary]]）: 后者 `IRX1+ MSX1+`、**未凝聚**，本页为凝聚后 `SOX9+` 谱系[r1]。

## Annotation Pitfalls

- **`UCMA` / `IHH` 是亚态判别，不是"软骨 vs 非软骨"判别**：三态均 `SOX9hi COL2A1hi`；本页内部分层靠 `UCMA`、`IHH` 与细胞周期[r1]。
- **`IHH+` 不等于"肥大"**：`IHH` 标记的是**前肥大（prehypertrophic）**；真正的终末肥大需 `COL10A1`+`MMP13`（见 [[limb_chondrocyte_hypertrophic_col10a1_mmp13]]）[r1]。
- **肥大期 TF 程序不同**：肥大过程新增 **SP7、DLX2/3、RUNX3** 活性；`RUNX2` 在 perichondrium、成骨细胞、PHC 与 HCC 中均有活性 —— **`RUNX2` 因此不是某单一状态的专属门控**[r1]。
- **PAGA / RNA-velocity 的未决歧义（原文自陈）**：**个别样本的软骨祖细胞是"先静息"还是"直接进入增殖"，两种路径都存在**——轨迹拓扑在此处不唯一，**不可**把"静息优先"写成确定结论[r1]。
- **`COL2A1` 的 `lo`/`hi` 差异是本页内部阶段轴**：把 `COL2A1low` 当作"非软骨"会错误剔除骨软骨祖细胞与早期软骨祖细胞[r1]。
- **10x 3′ 偏置**：3′ 端建库限制异构体层判别；软骨基质基因高表达，须注意 ambient RNA 在 Visium 上的邻域渗漏（原文亦提示 scRNA 与 Visium 覆盖面不匹配、Visium 分辨率低）[r1]。

## References

- [r1] Zhang, B., He, P., Lawrence, J. E. G., Su, X., Wang, Y., ... & Teichmann, S. A. (2024). A human embryonic limb cell atlas resolved in space and time. Nature, 625, 788-798. 10.1038/s41586-023-06806-x | year: 2024 | if: 50.5 | weight: 49.5

## Notes

- **`core_signature` 说明**：`pos` 收录 `SOX9/COL2A1/UCMA/IHH/PRRX1`（均在正文 Contexts 中有支撑），`lo: COL2A1` 反映最早阶段的 `COL2A1low`；`neg` 未列（`COL10A1` 的阴性只对主干本体成立、对 PHC 边界需谨慎，故不作硬性排除写入 `core_signature`）。
- **下游**：[[limb_chondrocyte_hypertrophic_col10a1_mmp13]]（n=14，mid-diaphyseal tibia）；旁支 [[limb_osteoblast_runx2_satb2_bone_collar]]（含 perichondrial `RUNX2+ THBS2+ COL2A1+`，IF 确认，沿胫/股骨全长延伸）；关节支 [[limb_interzone_gdf5_foxp2_erg]] / [[limb_articular_chondrocyte_prg4_lubricin]][r1]。
- **信号语境**：`FGF10` 在**软骨祖细胞**中表达（并被排除于 IDS 与 RDH10+ 远端间充质）——见 [[limb_fgf8_fgf10_fgfr2_proximal_mesenchyme_loop]]；`FZD4` 在**间充质凝聚体**高表达，被提议为**软骨发生的起始**——见 [[limb_wnt5a_fzd10_fzd4_proximodistal_polarity]][r1]。
- **时间动态**：本谱系的分化表型自 **PCW7** 起显现（与 hub 祖先态 PCW5–PCW6 主导相衔接）[r1]。
- **FGF 背景**：AER 样簇 `FGF8` 微弱（仅 9 个 `FGF8+` 细胞，限 PCW5–PCW6）；`FGF8` 亦在**近端间充质**表达（人与鼠），此前仅在 urodeles 报道[r1]。