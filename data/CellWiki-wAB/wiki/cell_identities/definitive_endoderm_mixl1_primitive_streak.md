---
id: definitive_endoderm_mixl1_primitive_streak
type: cell_identity
granularity: cell_type
title: Definitive Endoderm (DE; Mixl1+ anterior-primitive-streak-derived) — foregut/midgut/Hindgut 2 founder
aliases: [DE, Definitive endoderm, Mixl1+ DE, Anterior primitive streak endoderm, APS-derived endoderm, Gut endoderm (DE-derived)]
cl_id: CL:0002323
parent: epithelial_cell
confused_with: [visceral_endoderm_ttr_primitive, gut_cluster_hindgut_cdx2_legacy, gut_cluster_foregut_hepatic_lung_split, mu_gastrulation_primitive_streak_early]
core_signature:
  rna:
    pos: [Mixl1, Sox17, Foxa2, Cxcr4, Eomes]
    neg: [Ttr, Trap1a, Rhox5]
---

# Definitive Endoderm (DE; Mixl1+ APS-derived)

> 原肠胚期的**第二条 gut endoderm founder**：由**前部原条（anterior primitive streak, APS）**经 EMT 迁出形成的真正胚胎内胚层，标志为 `Mixl1+`。与 `Ttr+` 的 [[visceral_endoderm_ttr_primitive]] 共同构成肠管内胚层的**嵌合双起源**，并在 E7.5–E8.5 期间与之发生**转录趋同**（见 [[dual_gut_endoderm_origin_ve_de_convergence]]）。cell-transition map 把它指派为**前肠（`Nkx2-5` 咽部 / `Pyy` 前肠）、中肠（`Nepn`）与 Hindgut 2** 的主要贡献者[r1]。

## Contexts

### Mus musculus · Whole embryo (gastrulation, E6.75–E7.5)
- **RNA** (`scRNA`, 10x droplet, whole-embryo atlas): +Mixl1[r1], +Sox17[r1], +Foxa2[r1], +Eomes[r1], +Cxcr4[r1], -Ttr[r1], -Trap1a[r1], -Rhox5[r1]
- **出现时间**：DE 与 mesoderm 一样**自 E6.75 起即可检出**，即早于形态学原肠胚中期；不能把「最早出现」等同于「中晚期原条」[r1]
- **位置**：APS 来源，自前部原条迁出并**插入（intercalate）**进上胚层下方的内胚层板；与 `Ttr+` VE 共用同一最终上皮片层[r1]
- **拓扑**：在全胚胎转录邻近度图上，primitive streak ↔ mesoderm 与 endoderm 的连接构成**胚层分化枢纽**（germ-layer divergence hub）[r1]

### Mus musculus · Whole embryo (early organogenesis, E8.25–E8.5)
- **RNA** (`scRNA`): *inherits Whole embryo (gastrulation, E6.75–E7.5)* + 汇入 7 个 A–P 排列的 gut 簇，与 VE 来源细胞**转录趋同**（来源不可由表达谱反推）[r1]
- **谱系归宿**：cell-transition map（含胚外内胚层）把**前肠（`Nkx2-5` 咽 / `Pyy`）、中肠（`Nepn`）与 Hindgut 2** 指派给 DE 主导；**Hindgut 1 与 ExE endoderm 则以 VE 为主**[r1]
- **原位/谱系验证**：`Ttr::Cre-ROSA26-YFP` 谱系追踪显示 YFP+ 细胞富集在 E8.5 胚胎**后部（hindgut）区域**——反向支持「后肠以 VE 为主、其余区段以 DE 为主」的分配[r1]
- **伪时序**：diffusion pseudotime（DPT）在该 7 簇上复现 **A–P 轴向排序**；DPT 为转录相似度指标，**不能**单独作为谱系来源证据[r1]

### Mus musculus · Whole embryo (focused endoderm re-analysis, 5,015 cells)
- **RNA** (`scRNA`, 子集重分析): 聚焦 **VE、APS、DE 与 gut** 四群的 5,015 细胞重嵌入；`Mixl1` 是 APS→DE 臂的判别基因，`Ttr` 是 VE 臂的判别基因[r1]
- **互作相基因**：VE→Hindgut 1 与 DE→gut 的**插入期共有基因**为上皮重塑模块（`Pcna`, `Epcam`, `Vim`）——属**两臂共享**，不可用作来源判别[r1]

## Distinguishing

- **vs [[visceral_endoderm_ttr_primitive]]**：VE 为 `Ttr+`、胚外来源、`-Mixl1`；DE 为 `Mixl1+`、APS 来源、`-Ttr`。**唯一可靠的判别是 origin 轴（`Mixl1` vs `Ttr`）**，而非终末 gut 表达谱——E8.25–E8.5 两臂已转录趋同[r1]
- **vs [[gut_cluster_hindgut_cdx2_legacy]]**：后肠是**终点组织**，DE 是**上游 founder**；且后肠内的 Hindgut 1 主要来自 VE，**不得**把整个 `Cdx2+` 后肠簇都算作 DE 产出[r1]
- **vs [[gut_cluster_foregut_hepatic_lung_split]]**：前肠 `Hhex/Sfrp5/Ttr+`（hepatic-associated）与 `Ripply3/Irx1+`（lung-associated）的**组织身份**不由本页承载；本页只声明 DE 是它们的主要 founder。注意 Foregut 1 的 `Ttr+` 是**保留/趋同表达**，不可据此反推其为 VE 来源[r1]
- **vs [[mu_gastrulation_primitive_streak_early]]**：APS/早期原条是 DE 的**直接上游**（`Pou5f1+ T+` 的未定向态）；DE 已获得 `Sox17/Foxa2` 内胚层定向。以 `Pou5f1/T` 单独阳性判 DE 不成立[r1]
- **vs mesoderm（同源于原条）**：两侧均自 APS/原条迁出；`Mixl1` 在两者均可表达，故 `Mixl1+` **不足以**单独判 DE，须复合 `+Sox17 +Foxa2` 且 `-T(T/Brachyury)-high`[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Annotation pitfall — 趋同导致的来源不可判**：E8.25–E8.5 的 gut 簇**同时**含 VE 与 DE 后代，单细胞表达谱无法区分；必须依赖 cell-transition map（含 ExE endoderm 作为参照态）+ `Ttr::Cre-ROSA26-YFP` 谱系追踪[r1]
- **Annotation pitfall — `Ttr` 不可作 VE 专属门控**：`Ttr` 亦出现在 Foregut 1（hepatic-associated）簇，属趋同/保留表达[r1]
- **Assay caveat**：胚胎整体 10x droplet 数据中位 ~3,436 基因/细胞，`Mixl1`（低丰度 TF）dropout 概率高；DE 簇的边界受聚类分辨率影响（Ward-linkage 距离 < 1.6 的合并会压平亚结构）[r1]
- **DE 与 VE 的二选一不是矛盾**：两者是**并存的双 founder**，任一 gut 簇的「来源」须写作百分比/主导臂，而非单一归属[r1]
- Related: [[visceral_endoderm_ttr_primitive]], [[gut_cluster_hindgut_cdx2_legacy]], [[gut_cluster_foregut_hepatic_lung_split]], [[mu_gastrulation_primitive_streak_early]], [[dual_gut_endoderm_origin_ve_de_convergence]], [[hindgut_specification_temporal_collinearity_homeodomain]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]
- **Conflict status**：本批为单篇文献入库，与既有页面 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目