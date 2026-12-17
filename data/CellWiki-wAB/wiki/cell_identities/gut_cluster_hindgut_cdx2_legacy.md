---
id: gut_cluster_hindgut_cdx2_legacy
type: cell_identity
granularity: cell_type
title: Hindgut Endoderm (Cdx2+; Hindgut 1 vs Hindgut 2 split; retained extra-embryonic legacy Trap1a/Rhox5 in Hindgut 1)
aliases: [Hindgut, Hindgut endoderm, Gut cluster Hindgut, Hindgut 1, Hindgut 2, Cdx2+ hindgut, Posterior gut endoderm]
cl_id: CL:0002525
parent: epithelial_cell
confused_with: [definitive_endoderm_mixl1_primitive_streak, visceral_endoderm_ttr_primitive, gut_cluster_foregut_hepatic_lung_split, intestinal_enterocyte]
core_signature:
  rna:
    pos: [Cdx2, Cdx1, Trap1a, Rhox5]
    neg: [Pyy, Nepn, Nkx2-5]
---

# Hindgut Endoderm (Cdx2+)

> E8.25–E8.5 全胚胎 7 个 gut 簇中的**后肠端**：`Cdx2+` 定义了 A–P 轴的后部区段，并**再分成 Hindgut 1 与 Hindgut 2 两个亚簇**。两亚簇的关键差异是**胚层来源与胚外遗留**：Hindgut 1 由 **`Ttr+` 内脏内胚层（VE）** 主导（cell-transition map 指派 + `Ttr::Cre-ROSA26-YFP` 后部富集验证），并**保留胚外（extra-embryonic）表达遗留**——`Trap1a`、`Rhox5`（X 连锁，亦见于 ExE endoderm / ExE ectoderm）显著更高；Hindgut 2 由 **`Mixl1+` 定型内胚层（DE）** 主导[r1]。后肠的**成熟/形态发生期**富集 **>20% 转录因子、其中 66% 为同源异形盒（homeodomain）**，呈顺序激活的**时序共线性**特征（见 [[hindgut_specification_temporal_collinearity_homeodomain]]）[r1]。

## Contexts

### Mus musculus · Whole embryo (early organogenesis, E8.25–E8.5, hindgut)
- **RNA** (`scRNA`, 10x droplet, whole-embryo atlas — focused endoderm re-analysis 5,015 cells): +Cdx2[r1], +Cdx1[r1], +Trap1a (Hindgut 1)[r1], +Rhox5 (Hindgut 1)[r1], -Pyy (foregut)[r1], -Nepn (midgut)[r1], -Nkx2-5 (pharyngeal)[r1]
- **A–P 排序**：7 个 gut 簇沿 A–P 轴排列为 pharyngeal（`Nkx2-5`）→ foregut（`Pyy`）→ midgut（`Nepn`）→ hindgut（`Cdx2`）；diffusion pseudotime（DPT）复现该排序，但 DPT 只是**转录相似度**指标，不是谱系方向证据[r1]
- **来源分配（cell-transition map，含胚外内胚层作参照）**：**Hindgut 1 与 ExE endoderm 以 VE 主导**；**Hindgut 2 以 DE 主导**（前肠/中肠亦 DE 主导）[r1]
- **体内验证**：`Ttr::Cre-ROSA26-YFP` 谱系追踪 → E8.5 胚胎 **YFP+ 细胞富集于后部（hindgut）区域**，支持 VE→后肠的贡献[r1]
- **VE→Hindgut 1 轨迹**：该轨迹捕捉到 VE 在**插入（intercalation）之前**的成熟；**插入期共有基因**为上皮重塑模块（`Pcna`, `Epcam`, `Vim`）——两臂共享，**不可**用作来源判别[r1]
- **早期 VE→Hindgut1 专属 TF**：`Hes1`, `Pou5f1`, `Sox4`[r1]
- **成熟期 TF 组成**：gut 成熟/形态发生阶段富集 **>20% TF，其中 66% homeodomain**，按 A–P 顺序激活 → 见 [[hindgut_specification_temporal_collinearity_homeodomain]][r1]
- **胚外遗留**：Hindgut 1 的 `Trap1a`/`Rhox5` 显著高于 Hindgut 2；两基因在 ExE endoderm/ectoderm 亦有检出（X 连锁基因），提示为**保留的胚外程序**而非新获得[r1]

### Mus musculus · Whole embryo (gastrulation→organogenesis 交接, E7.5→E8.25)
- **RNA** (`scRNA`, 轨迹): *inherits Whole embryo (E8.25–E8.5, hindgut)* 的终点身份；上游为 VE（[[visceral_endoderm_ttr_primitive]]）与 DE（[[definitive_endoderm_mixl1_primitive_streak]]）两侧臂[r1]
- **趋同**：gut 内胚层由 VE 与 DE **嵌合构成**并在 E7.5–E8.5 **转录趋同**；因此来源归属**只能**由 cell-transition map / 谱系追踪给出（见 [[dual_gut_endoderm_origin_ve_de_convergence]]）[r1]

## Distinguishing

- **vs [[definitive_endoderm_mixl1_primitive_streak]]**：DE 是**上游 founder**（`Mixl1+`，APS 来源）；后肠是**终点组织**（`Cdx2+`）。并且后肠的 Hindgut 1 **以 VE 为主**——不得把整个 `Cdx2+` 后肠簇算作 DE 产出[r1]
- **vs [[visceral_endoderm_ttr_primitive]]**：VE 为 `Ttr+` 胚外内胚层；Hindgut 1 已进入胚胎 gut tube 并上调 `Cdx2`，但**保留** `Trap1a/Rhox5` 胚外遗留。`Trap1a+` 单独不能判 VE[r1]
- **vs [[gut_cluster_foregut_hepatic_lung_split]]**：前肠/中肠簇为 `Pyy+`（foregut）、`Nepn+`（midgut）、`Nkx2-5+`（pharyngeal）；后肠为 `Cdx2+` 且 `-Pyy/-Nepn`，A–P 位置相反[r1]
- **Hindgut 1 vs Hindgut 2（同簇内亚型）**：**不是**两个独立细胞类型，而是同一后肠簇的**来源分层**——Hindgut 1 = VE 主导 + 胚外遗留（`Trap1a-hi`, `Rhox5-hi`, 早期 TF `Hes1/Pou5f1/Sox4`）；Hindgut 2 = DE 主导、无该遗留。若仅用 `Cdx2+` 单门控，两亚簇不可分[r1]
- **vs [[intestinal_enterocyte]]**：E8.25–E8.5 后肠尚未出现成熟吸收细胞程序；本群是**器官发生前**的肠管内胚层，不得套用成人肠上皮 marker（`Vil1`, `Alpi`, `Fabp2`）[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(7745), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **Annotation pitfall — `Cdx2` 不是后肠专属**：`Cdx2` 亦见于 trophoblast/ExE 谱系与 caudal progenitor（见 [[mu_gastrulation_primitive_streak_early]]）；在 gut 语境下须复合 `+Cdx2` 且 `-Pyy/-Nepn` 且（若需来源）`+/-Trap1a/Rhox5` 极性
- **Annotation pitfall — 遗留基因的比例读法**：`Trap1a`/`Rhox5` 是 X 连锁基因，在 ExE endoderm 与 ExE ectoderm 均可检出；其「显著更高」是**簇间相对比较**，不是二元判据
- **Temporal collinearity 的读法**：>20% TF / 66% homeodomain 的富集是**gene-set enrichment 层**的结果；「顺序激活」来自沿 DPT 的**转录排序**，不是同一细胞的实时时序观测（见 [[hindgut_specification_temporal_collinearity_homeodomain]]）
- **Assay caveat**：胚胎整体 10x droplet 中位 ~3,436 基因/细胞，`Trap1a`/`Rhox5` 类低丰度基因 dropout 高；Ward-linkage（距离 < 1.6）合并会进一步压平 Hindgut 1/2 的边界[r1]
- Related: [[visceral_endoderm_ttr_primitive]], [[definitive_endoderm_mixl1_primitive_streak]], [[gut_cluster_foregut_hepatic_lung_split]], [[mu_gastrulation_primitive_streak_early]], [[dual_gut_endoderm_origin_ve_de_convergence]], [[hindgut_specification_temporal_collinearity_homeodomain]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]
- **Conflict status**：本批为单篇文献入库，与既有页面 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目