---
id: gut_cluster_foregut_hepatic_lung_split
type: cell_identity
granularity: cell_type
title: Foregut Endoderm Splits — pharyngeal (Nkx2-5) / foregut (Pyy) / hepatic-associated Foregut 1 (Hhex Sfrp5 Ttr) / lung-associated Foregut 2 (Ripply3 Irx1) / midgut (Nepn)
aliases: [Foregut, Foregut endoderm, Gut cluster Foregut, Foregut 1, Foregut 2, Pharyngeal endoderm, Midgut endoderm, Hepatic-associated foregut, Lung-associated foregut]
cl_id: CL:0000226
parent: epithelial_cell
confused_with: [gut_cluster_hindgut_cdx2_legacy, definitive_endoderm_mixl1_primitive_streak, visceral_endoderm_ttr_primitive, hepatocyte, airway_club_cell]
core_signature:
  rna:
    pos: [Pyy, Nkx2-5, Hhex, Sfrp5, Ripply3, Irx1, Ttr]
    neg: [Cdx2, Trap1a, Rhox5]
---

# Foregut Endoderm Splits (pharyngeal / foregut / hepatic- vs lung-associated / midgut)

> E8.25–E8.5 的 7 个 gut 簇里，**前部与中部**沿 A–P 轴分成 5 个：**咽部（`Nkx2-5+`）**、**前肠（`Pyy+`）**、**中肠（`Nepn+`）**，以及前肠内部**在器官大体形态发生之前就已分裂**的两个亚簇 —— **Foregut 1（肝相关：`Hhex`, `Sfrp5`, `Ttr`）** 与 **Foregut 2（肺相关：`Ripply3`, `Irx1`）**。这是**肝–肺器官原基最早的转录信号**，早于任何可辨的形态学肝芽/肺芽[r1]。cell-transition map 把前肠/中肠（含咽部）指派给 **`Mixl1+` DE** 主导，而非 VE[r1]。

## Contexts

### Mus musculus · Whole embryo (early organogenesis, E8.25–E8.5, foregut–midgut)
- **RNA** (`scRNA`, 10x droplet, whole-embryo atlas — focused endoderm re-analysis 5,015 cells): +Pyy (foregut)[r1], +Nkx2-5 (pharyngeal)[r1], +Nepn (midgut)[r1], +Hhex / +Sfrp5 / +Ttr (Foregut 1, hepatic-associated)[r1], +Ripply3 / +Irx1 (Foregut 2, lung-associated)[r1], -Cdx2 (区分后肠)[r1], -Trap1a / -Rhox5 (区别于 VE/Hindgut 1 的胚外遗留)[r1]
- **A–P 排序**：7 个 gut 簇沿 A–P 轴排列为 pharyngeal（`Nkx2-5`）→ foregut（`Pyy`）→ midgut（`Nepn`）→ hindgut（`Cdx2`）；**diffusion pseudotime（DPT）复现该 A–P 排序**[r1]
- **前肠亚裂（foregut split）**：Foregut 1（肝相关）与 Foregut 2（肺相关）在任何形态学肝芽/肺芽可辨**之前**即已分立 —— 提供**肝–肺器官原基的最早转录学征兆**[r1]
- **来源指派（cell-transition map，含胚外内胚层作参照）**：前肠（`Nkx2-5` 咽 / `Pyy`）、中肠（`Nepn`）**以 `Mixl1+` DE 主导**；对照侧 Hindgut 1 与 ExE endoderm 以 VE 主导[r1]
- **趋同 caveat**：gut 内胚层由 VE 与 DE **嵌合构成**并在 E7.5–E8.5 **转录趋同**，因此**来源不能由表达谱反推**；Foregut 1 的 `Ttr+` 属**趋同/保留表达**，**不得**据此判其为 VE 来源[r1]
- **插入期共享基因**：上皮重塑模块（`Pcna`, `Epcam`, `Vim`）在 VE→Hindgut 1 与 DE→gut 两臂**共有**，不可作来源判别[r1]

### Mus musculus · Whole embryo (gastrulation→organogenesis 交接, E7.5→E8.25)
- **RNA** (`scRNA`, 轨迹): *inherits Whole embryo (E8.25–E8.5, foregut–midgut)* 的终点身份；上游 founder 为 [[definitive_endoderm_mixl1_primitive_streak]]（DE，APS 来源）[r1]
- **成熟期 TF 组成**：gut 成熟/形态发生阶段富集 **>20% TF，其中 66% homeodomain**（沿 A–P 顺序激活的时序共线性特征，见 [[hindgut_specification_temporal_collinearity_homeodomain]]）[r1]

## Distinguishing

- **vs [[gut_cluster_hindgut_cdx2_legacy]]**：后肠 `Cdx2+` 且 `-Pyy/-Nepn/-Nkx2-5`；本页前部/中部簇为 `-Cdx2`。A–P 位置相反，且后肠携带 `Trap1a/Rhox5` 胚外遗留而本页不带[r1]
- **vs [[definitive_endoderm_mixl1_primitive_streak]]**：DE 是**上游 founder**（`Mixl1+`，APS 来源）；本页是**终点组织簇**（`Pyy/Nkx2-5/Nepn/Hhex/Ripply3`）。本页簇以 DE 主导，但**不得**把 DE 与 foregut 簇合并为同一类型
- **vs [[visceral_endoderm_ttr_primitive]]**：VE 为胚外 `Ttr+` 内胚层；本页 Foregut 1 虽 `Ttr+`，但已属胚胎 gut tube 并且是 `Pyy/Nkx2-5` 语境下的 A–P 区段——**`Ttr` 不可作 VE 专属门控**[r1]
- **vs [[hepatocyte]] / [[airway_club_cell]]**：Foregut 1/2 只是**肝/肺相关（hepatic-/lung-associated）**的原基转录信号，**尚非**成熟肝细胞或气道分泌细胞；不得用 `ALB`/`Sftpc` 等成熟 marker 反推[r1]
- **Foregut 1 vs Foregut 2**：同一前肠簇的**两个亚簇**、各自的组织关联不同（`Hhex/Sfrp5/Ttr` vs `Ripply3/Irx1`）。仅用 `Pyy+` 单门控无法分开二者[r1]
- **pharyngeal vs foregut**：`Nkx2-5+` 咽部位于最前；`Pyy+` 前肠居其后。`Nkx2-5` 亦见于 cardiac/中胚层侧，须限定在 gut 簇语境下使用[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Annotation pitfall — 「肝相关/肺相关」是关联信号，不是器官身份**：`Hhex/Sfrp5/Ttr` 与 `Ripply3/Irx1` 的簇间差异只支持「最早的转录征兆」；把它们直接标为 `hepatoblast` / `lung progenitor` 属**外推**，本库不作此标注
- **Annotation pitfall — `Ttr` 双读**：`Ttr` 既属 VE（胚外）也出现在 Foregut 1（趋同/保留）；因此**禁止**用 `Ttr+` 单独判 VE 来源，也**禁止**用 `Ttr−` 排除肝相关前肠
- **Annotation pitfall — `Nkx2-5` 跨谱系**：`Nkx2-5` 在 cardiac/mesoderm 侧亦表达（Tal1−/− 阻断的 EC3-mapped 细胞亦可上调 `Nkx2-5/Mef2c/Tnnt2`，见 [[haemogenic_endothelium_kdr_spi1_itga2b]]）；须限定在 gut 簇语境
- **Assay caveat**：胚胎整体 10x droplet（中位 ~3,436 基因/细胞），低丰度 TF（`Hhex`, `Ripply3`, `Irx1`）dropout 高；SNN(k=10)+Louvain 后的 **Ward-linkage（距离 < 1.6）**合并可能把 Foregut 1/2 压平为单一 foregut 簇[r1]
- **DPT 无方向性**：A–P 排序由 diffusion pseudotime 复现，但 DPT 仅表征转录相似度，**不是**谱系方向或时间先后证据
- Related: [[gut_cluster_hindgut_cdx2_legacy]], [[definitive_endoderm_mixl1_primitive_streak]], [[visceral_endoderm_ttr_primitive]], [[mu_gastrulation_primitive_streak_early]], [[dual_gut_endoderm_origin_ve_de_convergence]], [[hindgut_specification_temporal_collinearity_homeodomain]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]
- **Conflict status**：本批为单篇文献入库，与既有页面 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目