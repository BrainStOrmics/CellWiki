---
id: cs7_epiblast_primed_pluripotent
type: cell_identity
granularity: cell_type
title: CS7 Human Epiblast — In Vivo Primed Pluripotent State (aligns with primed hESC, partial; naïve hESC closest to E6/E7 pre-implantation)
aliases: [CS7 epiblast, Epiblast (Tyser 2021), Carnegie Stage 7 epiblast, in vivo primed epiblast, epiblast]
cl_id: CL:0000352
parent: null
confused_with: [cs7_primitive_streak_tbxt_snai1, cs7_non_neural_ectoderm_embryonic, cs7_ectoderm_amniotic_vtcn1_gabrp]
core_signature:
  rna:       { pos: [POU5F1, NANOG, SOX2, TDGF1, FGF2, SFRP1], neg: [TBXT, SNAI1, DLX5, TFAP2A] }
---

# CS7 Human Epiblast — In Vivo Primed Pluripotent State

> 人类 **Carnegie Stage 7（16–19 dpf）** 胚胎的真实体内（in vivo）多能态：转录上更接近 **primed hESC** 而非 naïve hESC；是 CS7 图谱中**两条 RNA velocity 流（中胚层流 vs 内胚层流）的共同根**。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): 强 `POU5F1`/`NANOG`/`SOX2` 多能模块 + `TDGF1`、`FGF2`、`SFRP1`（FGF/TGF-β/Wnt 通路组件被系统比较）[r1]
- **状态锚定（primed vs naïve）**: 与 **primed hESC** 呈**部分**重叠（partial overlap），而非 naïve hESC；naïve hESC 最接近 **E6/E7 植入前**人类胚胎数据。primed-vs-naïve logFC 相关性 **r ≈ 0.63, p = 3e-107**（显著但非恒等）[r1]
- **Gastruloid 对照**: 与两批 human gastruloid 切片相关「显著但仅部分」→ 体外 gastruloid **不足以**完整复现 CS7 epiblast 态[r1]
- **跨物种锚定**: 在人类-小鼠伪时序对齐中，CS7 epiblast 映射到 **小鼠 E7.0 epiblast**（见 [[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]）[r1]
- **轨迹拓扑（velocity / diffusion）**: 由 epiblast 出发有**两条流**；**DC2 分离中胚层 vs 内胚层**（谱系选择轴），**DC1 追踪分化「年龄」**（extraembryonic mesoderm 最远、axial mesoderm 最靠近 epiblast，即 axial mesoderm 出现较晚）[r1]
- **分岔**: Epiblast → Ectoderm vs Epiblast → [[cs7_primitive_streak_tbxt_snai1]] → Nascent Mesoderm[r1]
- **解剖区来源**: 胚胎盘被显微切割为 **yolk sac / rostral / caudal** 三区并保留为单细胞元数据；epiblast 细胞跨越 rostral 与 caudal 盘（该标签是本文对前后轴的代理变量）[r1]
- **Spatial** (`regional metadata`, 非原位成像): rostral/caudal 区域标签；本文 Atlas 为解离后细胞 + 解剖区元数据，**无**原位成像验证[r1]

## Distinguishing

- **vs [[cs7_primitive_streak_tbxt_snai1]]**: PS 为 `TBXT+ SNAI1+ CDH1↓` 的 gastrulating epiblast，并持续上调 `SNAI1`；epiblast 本页 `-TBXT -SNAI1` 且保留上皮 `CDH1`（EMT 的 `CDH1 ↓` 是 PS 侧事件）[r1]。
- **vs [[cs7_non_neural_ectoderm_embryonic]] / [[cs7_ectoderm_amniotic_vtcn1_gabrp]]**: 两群 ectoderm 共享 `DLX5+ TFAP2A+ GATA3+`；epiblast 以 `POU5F1/NANOG/SOX2` 多能模块与 `-DLX5 -TFAP2A -GATA3` 区分[r1]。
- **vs naïve hESC / 植入前 epiblast**: 本页是 **primed** 型；naïve 态对应 E6/E7 植入前人类胚胎。**禁止**把本页当作 naïve 多能性的体内参照[r1]。
- **vs [[cs7_primordial_germ_cell_dnd1_pdpn]]**: PGC 在本文中**嵌套于 PS 簇内**、以 `DND1+ PDPN+` 定义；不要因为都在「epiblast 谱系」里而把 PGC 混入本页[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **DC1/DC2 分解的可复用性**: 这是一个通用轨迹范式——**一条轴 = 谱系选择（DC2, 中胚层 vs 内胚层），另一条轴 = 分化时钟（DC1）**；不要把 DC1 读成谱系身份[r1]。
- **n = 1 caveat**: 单枚核型正常男性 CS7 胚胎（1,195 个 QC 通过细胞：665 caudal disk / 340 rostral disk / 190 yolk sac）；作者明确提示泛化受限，且人类**盘状**几何与小鼠**egg cylinder** 形态差异构成混杂，需靠分期匹配的 NHP/兔/鸡比较分离[r1]。
- **`parent: null` 说明**: 本文是 CS7 图谱的发育起点；`CL:0000352`（epiblast）在多能性谱系语境下不作进一步谱系挂接，故 parent 记为 `null`。
- **基因组完整性**: 全部细胞 Y 染色体基因阳性、`XIST` 基本不可检出 → 排除母源污染；indel 计数/长度谱落在其他人胎数据集范围内[r1]。
- **Smart-seq2 的价值**: 中位 ~4,000 基因/细胞的全长数据使 isoform 定量与 indel 检测成为可能（droplet 平台无法解析）[r1]。
- **Conflict status**: 本批为单篇文献入库（n=1），与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，未在 `contradictions.md` 登记新条目。
- Related: [[cs7_primitive_streak_tbxt_snai1]], [[cs7_non_neural_ectoderm_embryonic]], [[cs7_ectoderm_amniotic_vtcn1_gabrp]], [[cs7_nascent_emergent_advanced_mesoderm_continuum]], [[cs7_primordial_germ_cell_dnd1_pdpn]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]