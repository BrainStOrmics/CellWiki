---
id: cs7_nascent_emergent_advanced_mesoderm_continuum
type: cell_identity
granularity: cell_state
title: CS7 Mesoderm Continuum — Nascent / Emergent / Advanced / Extraembryonic / Axial Mesoderm as Transitional States (NOT Specified Subtypes)
aliases: [nascent mesoderm, emergent mesoderm, advanced mesoderm, extraembryonic mesoderm, axial mesoderm, CS7 mesoderm continuum]
cl_id: null
parent: neuromesodermal_progenitor
confused_with: [cs7_primitive_streak_tbxt_snai1]
---

# CS7 Mesoderm Continuum

> CS7 胚胎的**中胚层过渡态连续谱**：Nascent · Emergent · Advanced · Extraembryonic · Axial。**作者明确声明这些不是已定型亚型（NOT specified subtypes）** —— paraxial 与 lateral-plate marker 在各态之间**重叠**，故为**连续过渡态**而非离散命运。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula / mesoderm)
- **RNA** (`Smart-seq2`, full-length): 五个中胚层状态沿连续谱排布，**paraxial / lateral-plate marker 互相重叠**[r1]
- **Trajectory** (`diffusion pseudotime`, DC1/DC2): **DC1 = 分化"年龄"轴** —— **extraembryonic mesoderm 最远**（最早出现/最分化），**axial mesoderm 最接近 epiblast**（最晚出现）；**DC2 = 中胚层 vs 内胚层**的谱系选择轴[r1]
- **RNA velocity**: Epiblast → Ectoderm 与 Epiblast → PS → Nascent Mesoderm 的**分岔**[r1]

## Distinguishing

- **vs [[cs7_primitive_streak_tbxt_snai1]]**: PS 为 `+TBXT`（transient）、`+SNAI1`（持续上升）的 gastrulating epiblast；中胚层各态为 PS 下游[r1]。
- **五态之间**: **不得**用单一 marker 对把 Nascent/Emergent/Advanced 判为 paraxial vs lateral-plate —— 作者明确指出这类判别在 CS7 不成立[r1]。区分只能沿 **DC1（分化年龄）** 的相对位置进行。

## Annotation Pitfalls

- ⚠️ **最重要的过度解读防线**：Nascent / Emergent / Advanced **不是** paraxial / lateral-plate / extraembryonic 的已定型命运。若沿用「cluster 编号 → 体节/侧板中胚层」的解读方式，会系统性误标[r1]。
- **轴向中胚层「最晚」而非「最早」**：DC1 上 axial mesoderm 距 epiblast 最近，即**出现更晚**；直觉式按「最接近 epiblast = 最早」排序会反向误读[r1]。
- **过渡态不得另建 `cell_type` 页**：本页 `granularity` 为 `cell_state`，五态应作为同一连续谱内的位置描述，不得各自独立成页。
- **n=1 胚胎 + 盘状几何**：作者指出人类胚胎为**盘状**、鼠为**卵柱**，形态差异可能贡献中胚层分区差异[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **DC1/DC2 分解是可复用的轨迹原型**：*一条轴 = 谱系选择，一条轴 = 分化时钟*。
- 相关 feature：[[human_mouse_gastrulation_emt_divergence_snai2_tdgf1_fgf8_fgf2_msgn1]]（人-鼠 EMT 分子分歧，含人中胚层特异的 `SNAI2` 上调）。