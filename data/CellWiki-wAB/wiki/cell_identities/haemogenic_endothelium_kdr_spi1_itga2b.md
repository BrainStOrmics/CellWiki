---
id: haemogenic_endothelium_kdr_spi1_itga2b
type: cell_identity
granularity: cell_type
title: Haemogenic Endothelium (EC6/EC7; Kdr-high, Spi1/Pu.1+ Itga2b+, Cbfa2t3+; TAL1-dependent second-wave blood emergence)
aliases: [haemogenic endothelium, hemogenic endothelium, EC6, EC7, Kdr-high haemogenic endothelium, FLK1+ haemogenic endothelium, second-wave blood emergence site, YS haemogenic endothelium]
cl_id: CL:0000826
parent: endothelial_cell
confused_with: [endothelial_cell, yolk_sac_definitive_erythroid_wave, yolk_sac_primitive_erythroid_wave, yolk_sac_early_myeloid_emp]
core_signature:
  rna:
    pos: [Kdr, Spi1, Itga2b, Cbfa2t3, Esam, Sox17]
    lo: [Cdh5, Pecam1]
---

# Haemogenic Endothelium (EC6/EC7)

> **Kdr-high（FLK1）内皮簇的一个亚群**，因表达造血基因 **`Spi1`（Pu.1）** 与 **`Itga2b`（CD41）** 而被界定，是**第二波血从内皮直接出芽（second-wave blood emergence）的位点**[r1]。它保留内皮基因 **`Esam`/`Sox17`**（`Sox17` 部分下调），即处于「内皮身份未失、造血程序已上线」的过渡态[r1]。**TAL1 依赖性**是其最硬的遗传学读出：`Tal1−/−` 细胞可映射到 EC6/EC7 但**缺 `Itga2b` 与 TAL1 靶基因 `Cbfa2t3`（Eto2）**，并在 **EC3** 过度富集[r1]。

## Contexts

### Mus musculus · Yolk sac (E8.25–E8.5, TS12; Kdr-high endothelium)
- **RNA** (`10x droplet whole-embryo scRNA`, 116,312 cells, E6.5–E8.5 九时间点): +Kdr[r1], +Spi1[r1], +Itga2b[r1], +Cbfa2t3[r1], +Esam[r1], +Sox17[r1], lo:Cdh5[r1], lo:Pecam1[r1]
- **内皮簇整体（EC1–8）**: **Kdr-high（FLK1）**，在 **E8.25–E8.5 最丰富**；本文造血/内皮聚焦再分析共 15,875 细胞[r1]
- **haemogenic 子集**: EC1–8 中表达 `Spi1`(Pu.1) 与 `Itga2b` 的子集 = **EC6 / EC7**，即第二波血 emergence 的直接证据[r1]
- **`Tal1−/−` 嵌合体（tdTomato⁺ Tal1−/− ESC → WT blastocyst，E8.5 分选 tdTomato⁺/tdTomato⁻）**:
  - `Tal1−/−` 细胞**不贡献于血** —— primitive erythroid、megakaryocyte、myeloid 输出全失[r1]
  - 一部分 `Tal1−/−` 细胞仍映射到 **EC6/EC7**，但 **`Itga2b` 与 `Cbfa2t3`（Eto2，TAL1 靶基因）缺失** → 阻断点定位在 **haemogenic endothelium → blood** 转换[r1]
  - `Tal1−/−` 在 **EC3**（最早出现的内皮亚簇）**过度富集** —— 可能是第一波内皮的停滞积累或一个独立状态[r1]
  - **EC3 映射的 `Tal1−/−` 细胞特异上调 `Pcolce`、`Tdo2`、`Plagl1`** —— 这些基因在**间充质、allantois、paraxial、pharyngeal 与 intermediate mesoderm** 中亦高[r1]
  - 一亚群上调**心脏相关基因** `Nkx2-5`、`Mef2c`、`Tnnt2`（**无完整心肌程序**），同时**保留内皮基因 `Esam`、`Sox17`（部分下调）** → 判为阻断 haemogenic 前体的**中胚层可塑性（mesodermal plasticity）**，与既往 E7.5 ex vivo 结果一致[r1]
  - **tdTomato⁺ `Tal1+/+` 对照** 的造血贡献与宿主细胞相当（平台阴性对照）[r1]
- **解剖异质性（直接检验）**: E8.25 **YS / allantois / embryo proper** 分别解剖 + **FLK1⁺ 流式分选** + **288 个 Smart-seq2 细胞** → `Kdr-high` 内皮异质性**部分由解剖来源解释**[r1]
- **同窗口并行输出**: 第二波红系见 [[yolk_sac_definitive_erythroid_wave]]；~0.1% 的 [[yolk_sac_early_myeloid_emp]] 与 ~0.1% 的 Mk 为并行出口[r1]

### Mus musculus · Yolk sac (E7.5–E8.5; 第一波对照)
- **第一波不经内皮**: primitive 轨迹 **Haem1–2 → BP1–2 → Ery1–4** 在 graph abstraction 上**不遍历内皮簇**，且**不表达经典成熟内皮 marker `Cdh5`/`Pecam1`** —— 与 EC6/EC7 的 `Esam`/`Sox17` 保留正相反[r1]
- 故本页细胞**不是**第一波的前体；第一波见 [[yolk_sac_primitive_erythroid_wave]][r1]

## Distinguishing

- **vs [[endothelial_cell]]（泛内皮）**: 泛内皮以 `PECAM1/CDH5/VWF/CLDN5` 为门；本群是其中 **`Kdr`-high 且同时 `Spi1`+ `Itga2b`+** 的亚群。本文明确：内皮簇整体 Kdr-high，**仅子集**表达造血基因 → **禁止**用 `Kdr`+ 单独判 haemogenic[r1]
- **vs [[yolk_sac_definitive_erythroid_wave]]**: 本页是**起源（内皮侧）**；界定点是 `Esam`/`Sox17` 是否保留 + `Itga2b`/`Cbfa2t3` 是否上线。一旦 `Esam`/`Sox17` 丢失且进入红系基因程序，即离开本页[r1]
- **vs [[yolk_sac_primitive_erythroid_wave]]**: 第一波 `-Kdr -Pecam1 -Cdh5`、不经内皮；本群 `Kdr`-high 且保留 `Esam`/`Sox17`[r1]
- **vs [[yolk_sac_early_myeloid_emp]]**: 后者为 `Ptprc`(CD45)+ `Kit`+ `Csf1r`+ `Fcgr3`+ 的髓系 EMP（`Cx3cr1-`/`Adgre1-`/`Tmem119-`）；本群尚未获得成熟髓系/红系输出面板[r1]
- **vs 成熟动脉/静脉内皮亚型**: 本文 EC1–8 的分簇主要沿**出现时间**与**解剖来源**排列（EC3 = 最早出现；EC6/EC7 = haemogenic），**不是**动/静脉极性划分；故不得把 EC6/EC7 读作某动静脉亚型[r1]
- **`Tal1−/−` EC3 的读法两条并存**: ①「第一波内皮的停滞积累」；②「一个独立的内皮状态」。本文**未**二者择一，引用时不得单取其一[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(490-495), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47

## Notes

- **`parent` 说明**: 以 [[endothelial_cell]]（`CL:0000115` 谱系锚）为母线 —— 本群是内皮谱系内获得造血潜能的亚群，故挂 `endothelial_cell` 而非红系母线；`cl_id` 取 `CL:0000826`（haemogenic/造血内皮类锚，借用）。
- **为何单建页**: 「造血内皮」是第二波血的**唯一入口**，且有独立的遗传学读出（TAL1）与独立的 marker 面板（`Spi1`/`Itga2b`/`Cbfa2t3`），属 `cell_type` 级实体；`EC6`/`EC7` 簇名已收入 `aliases`。
- **平台**: 验证依赖于 [[tal1_ko_chimera_cell_autonomous_block]]（tdTomato⁺ Tal1−/− ESC → WT blastocyst，E8.5 分选）；主图谱平台见 [[whole_embryo_scrna_10x_gastrulation_pijuansala]]。
- **Caveat — 未做谱系追踪**: 「blood emergence」为 graph abstraction（PAGA 类图连通）+ 簇级 marker 的**拓扑结论**，本文**未**做条形码/克隆追踪；`Tal1−/−` 的阻断提供的是**遗传学必要性**而非方向性证据。
- **Caveat — 中胚层可塑性的解读**: `Nkx2-5`/`Mef2c`/`Tnnt2` 上调 + `Esam`/`Sox17` 保留被读作「中胚层可塑性」；**不得**据此把本群标注为心肌细胞，也**不得**把 `Pcolce`/`Tdo2`/`Plagl1` 当作间充质身份标记。
- **Caveat — 数据深度**: 中位 ~3,436 基因/细胞（10x droplet）；`Spi1` 等中等丰度 TF 在此深度下逐个细胞不可靠，应以簇级表达判读。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[endothelial_cell]], [[yolk_sac_definitive_erythroid_wave]], [[yolk_sac_primitive_erythroid_wave]], [[yolk_sac_early_myeloid_emp]], [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]