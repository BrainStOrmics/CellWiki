---
id: mu_gastrulation_primitive_streak_early
type: cell_identity
granularity: cell_type
title: Early Primitive Streak / Caudal Neuromesodermal Progenitor (E8.25–E8.5; bridges neuroectoderm and mesoderm)
aliases: [Primitive streak, Early primitive streak, PS, Caudal NMP, Caudal neuromesodermal progenitor, NMp (caudal), ExE ectoderm-adjacent streak]
cl_id: CL:0002321
parent: neuromesodermal_progenitor
confused_with: [neuromesodermal_progenitor, neuroepithelial_early_embryo, definitive_endoderm_mixl1_primitive_streak, early_neuroblast_nhlh]
core_signature:
  rna:
    pos: [T, Pou5f1, Cdx2, Cdx4, Nkx1-2]
    neg: [Fez1, Sox3, Pax6, Pdzph1]
---

# Early Primitive Streak / Caudal Neuromesodermal Progenitor

> 原肠胚期的**胚层分化枢纽**：全胚胎转录邻近度拓扑里，primitive streak ↔ mesoderm / endoderm 构成 germ-layer divergence hub，而 primitive streak ↔ epiblast 则是上游入口。在 **E8.25–E8.5** 的尾部（caudal）区，这一群同时桥接 **neuroectoderm** 与 **mesoderm** 两个区室——即本库既有 [[neuromesodermal_progenitor]] 的**发育窗口证据补强**（`Cdx1/Cdx4`、`T`、`Pou5f1` 的 caudal 双能 progenitor 读法）[r1]。

## Contexts

### Mus musculus · Whole embryo (gastrulation, E6.5–E7.5)
- **RNA** (`scRNA`, 10x droplet, whole-embryo atlas): +T[r1], +Pou5f1[r1], +Nkx1-2[r1], +Cdx2[r1]; -Fez1, -Sox3, -Pax6, -Pdzph1（无 neuroepithelial stem module）[r1]
- **时间学**：Epiblast 比例单调下降；**DE 与 mesoderm 自 E6.75 即出现**，说明原条在 Pre-Streak/Early-Streak（TS9）阶段已具分化输出；ectodermal 谱系与显著的胚层多样化要到 E8.0–E8.5 才出现[r1]
- **拓扑位置**：在全胚胎表达相似度图上，epiblast ↔ neuroectoderm 与 primitive streak 相邻；primitive streak ↔ mesoderm 与 endoderm 相邻——**唯一同时连着上胚层与两个胚层的中间态**[r1]

### Mus musculus · Whole embryo (early organogenesis, E8.25–E8.5, caudal)
- **RNA** (`scRNA`): *inherits Whole embryo (gastrulation, E6.5–E7.5)* + `Cdx1/Cdx4` caudal Hox code, 桥接 neural-spinal-cord progenitor 与 mesoderm 区室[r1]
- **桥接读法（two-compartment bridge）**：本群在 E8.25–E8.5 是**神经与中胚层两个区室之间的转录桥**；既有 [[neuromesodermal_progenitor]] 所据的 E7–E8 小鼠脑图谱亦在 caudal 区独立检出同一身份[r1]
- **命名基线**：本库沿用既有 id `neuromesodermal_progenitor` 作为 parent；本页承载的是**全胚胎谱系下的发育窗口（E6.5–E8.5）与拓扑枢纽证据**，不新建兄弟重复页[r1]

## Distinguishing

- **vs [[neuromesodermal_progenitor]]**：同一生物学实体。差异在**证据轴**：parent 页给出 `Cdx1/Cdx4` + caudal `Hox` + `-Fez1/-Sox3/-Pax6/-Pdzph1` 的区域判别；本页补上 **EP6.5–E8.5 的时间窗口、germ-layer divergence hub 的拓扑位置** 与「E8.25–E8.5 桥接 neuroectoderm↔mesoderm」的重新表述[r1]。**不得**因两页并行而当作两个细胞类型
- **vs [[neuroepithelial_early_embryo]]**：NEpit 带 `Fez1/Sox3/Pax6/Pdzph1` stem module；本群缺少该 module，改为 `T/Pou5f1/Nkx1-2` + caudal `Cdx`[r1]
- **vs [[definitive_endoderm_mixl1_primitive_streak]]**：DE 是 APS 的**定向下游**（`+Sox17 +Foxa2 +Mixl1`）；本页是**未定向**的 streak，`Mixl1` 可有但缺 `Sox17/Foxa2` 复合、且 `T` 高[r1]
- **vs mesoderm**：本群不可并入 mesoderm 簇——它的身份由 `Cdx`/caudal `Hox` + 保留 `Pou5f1` 定义，而非由中胚层效应基因定义[r1]
- **vs [[early_neuroblast_nhlh]]**：ENbl 为 post-mitotic `Nhlh1+ Nhlh2+`；本群是上游 mitotic progenitor，`-Nhlh1/-Nhlh2`[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Annotation pitfall — `T`/`Pou5f1` 非 NMP 专属**：`T`(Brachyury) 与 `Pou5f1`(Oct4) 在 primitive-streak 来源的多种中间态均表达；判 NMP 必须加 `Cdx1/Cdx4` + caudal `Hox`，并排除 NEpit stem module[r1]
- **Annotation pitfall — 拓扑 ≠ 谱系**：germ-layer divergence hub 的读法是**转录相似度图谱**（graph abstraction），不是谱系追踪；不能据此断言「primitive streak 是所有胚层的唯一来源」
- **Assay caveat**：全胚胎 10x droplet（中位 ~3,436 基因/细胞）对低丰度 TF（`Cdx1`, `Cdx4`, `Nkx1-2`）dropout 高；SNN(k=10)+Louvain 后经 **Ward-linkage（距离 < 1.6）**合并，一级 37 群的边界会压平 streak 与 mesoderm 的连续过渡[r1]
- **时间窗口不得混用**：本页的 caudal 桥接证据只在 **E8.25–E8.5** 成立；E6.5–E7.5 侧的证据是「epiblast ↔ streak ↔ 胚层」拓扑，不是 caudal NMP
- Related: [[neuromesodermal_progenitor]], [[neuroepithelial_early_embryo]], [[definitive_endoderm_mixl1_primitive_streak]], [[visceral_endoderm_ttr_primitive]], [[early_neuroblast_nhlh]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]
- **Conflict status**：本批为单篇文献入库；与既有 `neuromesodermal_progenitor` 页（`[r1]` La Manno 2021）在 marker 极性上**一致**（同向 `Cdx1/Cdx4` + caudal Hox，同向排除 NEpit module），无冲突，未在 `contradictions.md` 登记新条目