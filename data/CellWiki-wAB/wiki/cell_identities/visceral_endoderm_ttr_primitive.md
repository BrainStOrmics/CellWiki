---
id: visceral_endoderm_ttr_primitive
type: cell_identity
granularity: cell_type
title: Visceral Endoderm (VE; Ttr+ primitive extra-embryonic endoderm) — Hindgut 1 / ExE endoderm founder
aliases: [visceral endoderm, VE, Ttr+ visceral endoderm, primitive extra-embryonic endoderm, ExE endoderm, extra-embryonic endoderm, VE-derived gut endoderm]
cl_id: CL:0002495
parent: epithelial_cell
confused_with: [definitive_endoderm_mixl1_primitive_streak, gut_cluster_hindgut_cdx2_legacy, gut_cluster_foregut_hepatic_lung_split]
core_signature:
  rna:
    pos: [Ttr, Apoa1, Apoa2, Afp, Amn, Trap1a, Rhox5]
    neg: [Mixl1, Cdx2, Pcna, Nepn]
---

# Visceral Endoderm (VE; Ttr+ primitive extra-embryonic endoderm)

> 小鼠胚胎**肠内胚层的两个奠基者之一**（另一个是 `Mixl1`+ 的 [[definitive_endoderm_mixl1_primitive_streak]]）：`Ttr`+ 的**原始胚外内胚层**，在 E7.5–E8.5 与 `Mixl1`+ 定形内胚层**转录汇合（transcriptional convergence）**，但**谱系归属不同** —— 细胞转移图（cell-transition map，含胚外内胚层）把 **Hindgut 1 与 ExE endoderm 主要指派给 VE 来源**，其余（foregut / midgut / Hindgut 2）指派给 DE[r1]。**体内验证**：*Ttr::Cre-ROSA26-YFP* 谱系追踪显示 YFP⁺ 细胞在 E8.5 胚胎**后部（hindgut）区域富集**[r1]。VE→Hindgut 1 是**先成熟、后嵌入（intercalation）**的轨迹[r1]。

## Contexts

### Mus musculus · Extra-embryonic / gut endoderm (E7.5–E8.5, TS10–TS12)
- **RNA** (`10x droplet whole-embryo scRNA`; 内胚层聚焦再分析 5,015 细胞，含 VE / anterior primitive streak / DE / gut): +Ttr[r1], +Apoa1[r1], +Apoa2[r1], +Afp[r1], +Amn[r1], -Mixl1[r1], -Cdx2[r1]
- **双起源与汇合**: gut endoderm 为**嵌合体来源** —— `Ttr`+ VE 与 `Mixl1`+ DE；随时间的**转录汇合**使二者在 E8.25–E8.5 的 gut 簇中难以按 marker 绝对区分（见 [[dual_gut_endoderm_origin_ve_de_convergence]]）[r1]
- **转移图指派**: cell-transition map（纳入胚外内胚层）→ **Hindgut 1 + ExE endoderm = VE 来源**；pharyngeal / foregut / midgut / Hindgut 2 = DE 来源[r1]
- **体内验证（*Ttr::Cre-ROSA26-YFP*）**: YFP⁺ 细胞在 E8.5 胚胎**后部（hindgut 区）富集** —— 支持 VE 对后肠的贡献[r1]
- **VE → Hindgut 1 轨迹的三段读出**:
  - **VE 成熟段**：嵌入前的 VE 成熟（轨迹起点）[r1]
  - **嵌入期（intercalation-phase）共享基因**：**上皮重塑**基因 `Pcna`、`Epcam`、`Vim`[r1]
  - **gut 成熟/形态发生期**：**>20% 为 TF，其中 66% 为同源异形框（homeodomain）**，且**顺序激活** → 后肠规格化的**时间共线性（temporal collinearity）**特征（见 [[hindgut_specification_temporal_collinearity_homeodomain]]）[r1]
  - **VE→Hindgut 1 早期特异 TF**：`Hes1`、`Pou5f1`、`Sox4`[r1]
- **胚外转录遗产（Hindgut 1 保留）**: Hindgut 1 显著更高表达 **`Trap1a`、`Rhox5`**（X-连锁基因，亦见于 ExE endoderm/ectoderm）→ 判定为**胚外转录遗产**保留在 Hindgut 1，而非污染[r1]
- **A–P 顺序**: 扩散伪时序（DPT）复现 gut 的 A–P 排序；七个 E8.25–E8.5 gut 簇 = pharyngeal(`Nkx2-5`) / foregut(`Pyy`) / midgut(`Nepn`) / hindgut(`Cdx2`) 及其 foregut、hindgut 各自的二分（见 [[gut_cluster_hindgut_cdx2_legacy]]、[[gut_cluster_foregut_hepatic_lung_split]]）[r1]
- **`Tal1−/−` 无关**: 本群为内胚层，与本文造血侧遗传学平台无关（列此仅为划清批次边界）[r1]

## Distinguishing

- **vs [[definitive_endoderm_mixl1_primitive_streak]]（核心对照）**: VE 为 **`Ttr`+ `Apoa1/Apoa2`+ `Afp`+ `Amn`+、`Mixl1`-** 的**胚外**内胚层；DE 为 **`Mixl1`+** 的**前部原条（APS）来源**内胚层。二者在 gut 阶段**转录汇合**，故**单凭 E8.25–E8.5 的 gut 簇 marker 不能反推来源**；须用转移图/DPT 或 *Ttr::Cre* 谱系追踪[r1]
- **vs [[gut_cluster_hindgut_cdx2_legacy]]（Hindgut 1）**: Hindgut 1 是**产物的一个簇**（`Cdx2`+，保留 `Trap1a`/`Rhox5` 胚外遗产）；VE 是**来源**。VE 本身 `Cdx2`-；一旦 `Cdx2` 上线即为后肠簇。**不得**把 `Cdx2`+ 当作 VE 门控，也**不得**把 `Ttr`+ 当作后肠门控（DE 来源的 foregut 亦可 `Ttr` 阳，见 Foregut 1 hepatic-associated `Hhex`/`Sfrp5`/`Ttr`）[r1]
- **vs [[gut_cluster_foregut_hepatic_lung_split]]**: foregut 的 hepatic-associated 簇（`Hhex`/`Sfrp5`/`Ttr`）为 **DE 来源**，与 VE 的 `Ttr`+ **同基因不同谱系** —— `Ttr` 不能作为 VE 专属门控[r1]
- **vs ExE endoderm**: 同一 VE 谱系下的胚外内胚层分支（与 Hindgut 1 一并被指派给 VE）；此处以 `Trap1a`/`Rhox5` 共享表达为证[r1]
- **vs [[epithelial_cell]]（`parent`）**: 泛上皮门 `EPCAM/KRT8/KRT18/CDH1`；VE 额外以 `Ttr`/`Apoa1`/`Apoa2`/`Afp`/`Amn` 锚定[r1,r2]
- **DPT 的方向性 caveat**: 扩散伪时序**无方向**；A–P 排序与 VE→Hindgut 1 的先后由 **转移图 + *Ttr::Cre* 谱系追踪**佐证，而非由 DPT 单独确立[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(490-495), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47
- [r2] The Tabula Sapiens Consortium. (2022). The Tabula Sapiens: A multiple-organ, single-cell transcriptomic atlas of humans. Science, 376(6594), eabl4896. 10.1126/science.abl4896 | year: 2022 | if: 44.7 | weight: 42.7

## Notes

- **`parent` 说明**: 挂 [[epithelial_cell]]（`CL:0000066` 上皮谱系锚）；`cl_id` 借用 `CL:0002495`（胚外内胚层类锚），**不表示** CL 有「小鼠 VE→Hindgut 1」的等价类型。
- **为何单建页**: VE 是 gut endoderm **两个奠基者之一**，同时是 ExE endoderm 的母体来源，承担「后肠来源」的谱系归属功能（有 *Ttr::Cre* 谱系追踪的体内证据），属 `cell_type` 级实体。
- **Caveat — 转移图是计算推断**: 「VE → Hindgut 1 / ExE endoderm」来自 cell-transition map + DPT；唯一**实验性**支撑是 *Ttr::Cre-ROSA26-YFP* 的**后部富集**（区域级，非单细胞级共标）。故不得写成「每个 Hindgut 1 细胞都已被证明来自 VE」。
- **Caveat — 汇合 ≠ 同一谱系**: 转录汇合使 E8.25–E8.5 gut 簇的来源归属**只能靠计算/谱系方法**；若仅按 marker 重注释，会把 VE 与 DE 来源的 gut 混为一谈。
- **Caveat — `Pcna`/`Epcam`/`Vim` 的层级**: 这三个嵌入期共享基因是**上皮重塑程序**（含一般增殖/间质基因），**不得**用作 VE 专属 marker；`Vim` 在 VE 侧出现亦提示 EMT 样重塑，非间充质污染。
- **数据深度**: 中位 ~3,436 基因/细胞（10x droplet）；内胚层聚焦再分析对稀有亚群（5,015 细胞）功效有限。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[definitive_endoderm_mixl1_primitive_streak]], [[gut_cluster_hindgut_cdx2_legacy]], [[gut_cluster_foregut_hepatic_lung_split]], [[epithelial_cell]], [[dual_gut_endoderm_origin_ve_de_convergence]], [[hindgut_specification_temporal_collinearity_homeodomain]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]