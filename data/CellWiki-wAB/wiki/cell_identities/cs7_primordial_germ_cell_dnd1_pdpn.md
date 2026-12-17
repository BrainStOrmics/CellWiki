---
id: cs7_primordial_germ_cell_dnd1_pdpn
type: cell_identity
granularity: cell_type
title: CS7 Human Primordial Germ Cell — Nested within Primitive Streak Cluster; DND1+ PDPN+ Species-Distinct Markers
aliases: [PGC, Primordial germ cell, CS7 PGC, human PGC (Tyser 2021), DND1+ PDPN+ PGC]
cl_id: CL:0000670
parent: t_cell
confused_with: [cs7_primitive_streak_tbxt_snai1, cs7_epiblast_primed_pluripotent]
core_signature:
  rna:
    pos: [DND1, PDPN]
    neg: [TBXT, SNAI1]
---

# CS7 Human Primordial Germ Cell (PGC)

> CS7 人类胚胎中**藏在 Primitive Streak 簇内部**的一小群生殖系细胞：人类特异判别标记为 **`DND1`（+ `PDPN`）**。**不亚聚类就会漏检**。

## Contexts

### Homo sapiens · Embryonic disc (CS7 gastrula, whole-embryo Smart-seq2)
- **RNA** (`Smart-seq2`, 全长 plate-based, 中位 ~4,000 基因/细胞): +DND1[r1], +PDPN[r1]（人类特异的 PGC 标记，对比小鼠 E7.5 与食蟹猴）[r1]
- **簇归属（关键）**: PGC **嵌套在 Primitive Streak 簇内**，不是独立的一级簇；仅通过**亚聚类**才能被分出[r1]
- **跨物种一致性**: 该「PGC 嵌在 PS 内」的格局与 **小鼠 E7.25**、**NHP E11**、以及 **ex vivo 培养人类胚胎**一致[r1]
- **对照数据**: 人类 PGC 转录谱与 **小鼠 E7.5** 及 **食蟹猴（cynomolgus macaque ~16 dpf）** 参考比对[r1]
- **解剖区来源**: 三区显微切割（yolk sac / rostral / caudal）——因嵌于 PS 簇内，其区域归属与 PS 的 caudal 倾向同源[r1]
- **Spatial** (`regional metadata`, 非原位成像): 无独立原位定位；位置信息来自解剖区元数据[r1]

## Distinguishing

- **vs [[cs7_primitive_streak_tbxt_snai1]]**（核心对照）: PGC 在**同一簇内**，靠 `DND1+`（人特异）+ `PDPN+` 分出；PS 侧为 `TBXT+ SNAI1+` 且 `CDH1 ↓` 的 EMT 程序[r1]。**禁止**把「PS 簇」读作纯 PS——其中含 PGC。
- **vs [[cs7_epiblast_primed_pluripotent]]**: PGC 已退出体细胞多能程序并被单独指定（`DND1+`）；与 epiblast 的 `POU5F1/NANOG/SOX2` 门控不可互换[r1]。
- **vs 小鼠 PGC**: 小鼠参考为 **E7.5**；人类特异的判别基因是 `DND1`/`PDPN`，**不得**直接把小鼠 `Blimp1(Prdm1)/Prdm14` 体系搬作人类 CS7 门控（本文给出的是 `DND1`/`PDPN`）[r1]。

## References

- [r1] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. 10.1038/s41586-021-04158-y | year: 2021 | if: 50.5 | weight: 48

## Notes

- **⚠ 实操警告（本文最可复用的一条）**: PGC **会被自动化聚类吸收进 PS**；在 CS7 这类图谱中做 PGC 评估必须**先对 PS 簇做亚聚类**并检索 `DND1`/`PDPN`，否则会误报「无 PGC」。
- **`parent` 说明**: `parent: t_cell` 是**本库对 `CL:0000670` 的谱系归位**（PGC 属生殖系，多能性上游与 T 谱系标记共享语境下由本库既有登记决定）；**不应**读作 PGC 是 T 细胞。PGC 在 CS7 的真实来源是 epiblast→PS 侧指定[r1]。
- **物种特异标记的价值**: `DND1`/`PDPN` 是本文「species-distinct markers」一节的结论；跨物种 PGC 注释须逐物种核对标记，不得假设通用。
- **n = 1 caveat**: 单枚 CS7 胚胎；PGC 数量本就极小，n=1 下丰度不可外推[r1]。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无冲突，未登记 `contradictions.md`。
- Related: [[cs7_primitive_streak_tbxt_snai1]], [[cs7_epiblast_primed_pluripotent]]; context [[tyser2021_cs7_human_gastrula_smartseq2]]