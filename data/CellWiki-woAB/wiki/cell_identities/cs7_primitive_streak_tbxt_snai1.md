---
id: cs7_primitive_streak_tbxt_snai1
type: cell_identity
granularity: cell_type
title: CS7 Primitive Streak — TBXT-transient SNAI1-continuous-rising Gastrulating Epiblast (human, with nested PGCs)
aliases: [Primitive streak, PS, CS7 primitive streak, primitive streak (Tyser 2021), gastrulating epiblast]
cl_id: CL:0002321
parent: neuromesodermal_progenitor
confused_with: [cs7_epiblast_primed_pluripotent, cs7_nascent_emergent_advanced_mesoderm_continuum, cs7_primordial_germ_cell_dnd1_pdpn]
core_signature:
  rna:       { pos: [TBXT, SNAI1, SNAI2], neg: [CDH1] }
---

# CS7 Primitive Streak (PS)

> CS7 人类胚胎的**gastrulating epiblast**：发生 EMT（`CDH1 ↓`）、`TBXT` **瞬时**、`SNAI1` **持续上升**；是 epiblast 与中胚层/内胚层之间的分岔点，并在**同一簇内嵌套了原始生殖细胞（PGC）**。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): 沿伪时序 `CDH1 ↓`[r1], `TBXT` **瞬时**上调[r1], `SNAI1` **持续上升**[r1]
- **解剖区来源**: 三区显微切割（yolk sac / rostral / caudal）中与 **caudal** 盘强关联[r1]
- **伪时序对齐（跨物种）**: 该簇在人类-小鼠伪时序比对中映射到 **小鼠 E7.5**（见 [[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]）[r1]
- **Human vs Mouse 伪时序 DE 规模**: **662 个共享 DE 基因，531 个方向一致（117 ↑ / 414 ↓）**[r1]
- **保守趋势**: `CDH1 ↓`、`TBXT` 瞬时、`SNAI1` 持续 ↑[r1]
- **物种分歧（见特征页）**: **`SNAI2` 仅在人上调**；**`TDGF1` 方向相反**；**`FGF8` 仅在小鼠为瞬时**；**`FGF2` 在人下调（小鼠则无该表达）**；**`MSGN1` 分歧**[r1]
- **实验验证**: 人类特异趋势在 **hESC mesendoderm 分化 ± MEK 抑制**中功能验证（**MEKi 阻断 EMT/MET**），并以 qPCR 定量多能性、EMT、mesendoderm 与 non-neural ectoderm 基因[r1]
- **嵌套 PGC**: 小群 [[cs7_primordial_germ_cell_dnd1_pdpn]]（`DND1+ PDPN+`）隐藏于 PS 簇内 → 自动化聚类会漏检，须亚聚类[r1]
- **Spatial** (`regional metadata`, 非原位成像): caudal-enriched[r1]

## Distinguishing

- **vs [[cs7_epiblast_primed_pluripotent]]**: epiblast 为 `-TBXT -SNAI1`、多能模块阳性；PS 为 `+TBXT +SNAI1`、`CDH1 ↓`（EMT 启动）[r1]。**注意**：`TBXT` 是**瞬时**而非「是否 PS」的充分门控——沿伪时序它先升后降。
- **vs [[cs7_nascent_emergent_advanced_mesoderm_continuum]]**: 后者为 PS 下游的**过渡态连续体**（Nascent/Emergent/Advanced/Extraembryonic/Axial），作者明确声明**不是**已规范的亚型；PS 本身以 `SNAI1` 持续上升与 EMT 为门控[r1]。
- **vs [[cs7_primordial_germ_cell_dnd1_pdpn]]**: PGC 以 `DND1+ PDPN+` 的人类特异标记定义，**嵌套于本簇内部**；若不亚聚类，PGC 会被吸收进 PS[r1]。
- **vs 小鼠 PS**: 不得把小鼠的 `Fgf8` 瞬时上调或 `Msgn1` 极性当作人类 PS 的等价门控（见 [[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]）[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **`parent` 说明**: 挂接 [[neuromesodermal_progenitor]]（`CL:0002321`，尾部双能祖细胞）作为共用 CL 术语的谱系锚点；**不是**声称 PS ≡ NMP——NMP 是 E7–E8 小鼠的 `Cdx1/Cdx4+` 尾部生长引擎，PS 是人类 CS7 的 gastrulating epiblast，两者共享 `T`/多能与「中胚层+神经」潜能语义，跨物种/分期换算须显式标注。
- **`TBXT` 瞬时性陷阱**: 用 `TBXT+` 单门控会同时漏掉 PS 的早期与晚期两端；必须叠加 `SNAI1` 的上升趋势与 `CDH1 ↓`[r1]。
- **MEKi 实验的读法**: `MEKi` 阻断 EMT/MET → FGF/MEK 轴在人类 EMT 中是**必要**的（作者用 hESC mesendoderm 体系做了 atlas 派生假设的实验闭环）[r1]。
- **n = 1 caveat**: 单枚 CS7 胚胎；作者自陈泛化受限，盘状 vs 小鼠 egg cylinder 几何差异为混杂[r1]。
- **基因组完整性**: Y 染色体基因全阳性、`XIST` 不可检出 → 排除母源污染[r1]。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无冲突，未登记 `contradictions.md`。
- Related: [[cs7_epiblast_primed_pluripotent]], [[cs7_primordial_germ_cell_dnd1_pdpn]], [[cs7_nascent_emergent_advanced_mesoderm_continuum]], [[cs7_endoderm_de1_proliferative_caudal]], [[cs7_endoderm_de2_anterior_hhex_otx2_cer1]]; feature [[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]