---
id: yolk_sac_definitive_erythroid_wave
type: cell_identity
granularity: cell_type
title: Yolk-Sac Definitive Erythroid Wave (from E8.25; EMPs from YS haemogenic endothelium -> fetal liver)
aliases: [YS definitive erythroid wave, second-wave erythropoiesis, definitive erythroid wave, EMP-derived erythroid, yolk sac definitive erythropoiesis, YS definitive erythroid]
cl_id: CL:0000711
parent: erythroblast_fetal_haemoglobin_switch
confused_with: [yolk_sac_primitive_erythroid_wave, haemogenic_endothelium_kdr_spi1_itga2b, yolk_sac_early_myeloid_emp]
core_signature:
  rna:
    pos: [Hbb-b1, Gypa, Kit, Csf1r, Tal1, Cbfa2t3, Itga2b]
    neg: [Cdh5, Pecam1, Esam]
---

# Yolk-Sac Definitive Erythroid Wave (from ~E8.25)

> 小鼠卵黄囊的**第二波红细胞生成**：自 **~E8.25（TS12）** 起，由 **Kdr-high 卵黄囊 haemogenic endothelium（EC6/EC7）** 出芽的**红系-髓系祖细胞（EMPs）**产生，随后被播送至**胎肝**成为胎肝红系谱系的种子[r1]。与第一波的根本差异是**必须经内皮**：该血 emergence 直接发生在内皮簇内（EC6/EC7 表达 `Spi1`(Pu.1) 与 `Itga2b`），并被 **TAL1** 依赖（`Tal1−/−` 细胞停在 EC6/EC7 且缺 `Itga2b` 与 TAL1 靶基因 `Cbfa2t3`=Eto2）[r1]。

## Contexts

### Mus musculus · Yolk sac (E8.25–E8.5, TS12)
- **RNA** (`10x droplet whole-embryo scRNA`, 116,312 cells, 6 h 间隔九时间点): +Hbb-b1[r1], +Gypa[r1], +Kit[r1], +Csf1r[r1], +Tal1[r1], +Cbfa2t3[r1], +Itga2b[r1], -Cdh5[r1], -Pecam1[r1]
- **出现时点**: **~E8.25**（最晚的采样窗口才出现）——与第一波的 ~E7.5 形成时间层次；两波在 E8.25–E8.5 **共存**，故不可按孕龄互斥切分[r1]
- **起点**: **EC6 / EC7 haemogenic endothelium** 为第二波血的 emergence 位点（`Kdr`-high + `Spi1` + `Itga2b` + `Cbfa2t3`）→ 见 [[haemogenic_endothelium_kdr_spi1_itga2b]][r1]
- **TAL1 依赖（`Tal1−/−` 嵌合体，tdTomato⁺ Tal1−/− ESC → WT blastocyst，E8.5 分选）**: `Tal1−/−` 细胞**完全无血贡献**（primitive erythroid / megakaryocyte / myeloid 三个输出全失）；一部分 `Tal1−/−` 细胞仍映射到 **EC6/EC7**，但**缺 `Itga2b` 与 `Cbfa2t3`** → 阻断点**特异地在「haemogenic endothelium → blood」转换**，即第二波而非第一波[r1]
- **髓系共输出**: 同窗口约 ~0.1% 的 [[yolk_sac_early_myeloid_emp]]（`Ptprc`+ `Kit`+ `Csf1r`+ `Fcgr3`+；`Cx3cr1-`/`Adgre1-`/`Tmem119-`）与第二波 EMP 概念一致；E8.5 流式在所有解剖区域均检出 `CD16/32`+ `CSF1R`+ 稀有细胞 → 已离开卵黄囊迁移[r1]
- **解剖异质性直接检验**: E8.25 **YS / allantois / embryo proper** 分别解剖，**FLK1(Kdr)⁺ 流式分选 + 288 个 Smart-seq2 细胞** → `Kdr-high` 内皮簇的部分异质性由**解剖来源**解释（内皮侧读数，非红系读数）[r1]
- **下游播送**: EMP → **fetal liver**；胎肝红系谱系（人 6–17 PCW 的 early/mid/late 连续体与 Gower 1/2 → 胎儿型球蛋白切换）作为该播送的人源对应读出见 [[erythroblast_fetal_haemoglobin_switch]] 与 [[fetal_haemoglobin_gower_to_fetal_switch]]（**人**数据 [r2]；本文未对小鼠 globin 链型定量）[r1,r2]
- **巨核共输出**: 同批 ~0.1% 的 **Mk**（megakaryocyte）群为第二波的并行动脉；见 [[memp_megakaryocyte_erythroid_mast_progenitor]]（人胎肝侧的三能祖细胞概念）[r1,r2]

## Distinguishing

- **vs [[yolk_sac_primitive_erythroid_wave]]（核心对照）**: 第一波轨迹 **Haem1–2 → BP1–2 → Ery1–4 不穿内皮簇**、`-Pecam1 -Cdh5 -Kdr`，~E7.5 出现；第二波**必须**经 EC6/EC7（`Kdr`-high `Spi1`+ `Itga2b`+ `Cbfa2t3`+），~E8.25 起。**判据不是 globin 链型**（本文未按链型分波），而是**是否经内皮 + 出现时点 + TAL1 阻断表型**[r1]
- **vs [[haemogenic_endothelium_kdr_spi1_itga2b]]**: 后者是**内皮簇本身**（`Kdr`-high，保留 `Esam`/`Sox17`），是第二波的**起源**而非产物；界定点在 `Itga2b`/`Cbfa2t3` 是否出现 + `Esam`/`Sox17` 是否仍保留[r1]
- **vs [[yolk_sac_early_myeloid_emp]]**: 后者为髓系偏向 EMP（`Ptprc`+ `Csf1r`+ `Fcgr3`+）；两者是同一波 EMP 的**不同出口**，不可合并为一簇，也不可用同一门控互判[r1]
- **vs 胎肝红系（人）**: 物种与时期不同（小鼠 E8.25–E8.5 YS vs 人 6–17 PCW 胎肝）。人侧 `GYPA`+ 蛋白层与 early/mid/late 三段编号**不得**与本文的 EC6/EC7→EMP 框架直接换算[r1,r2]
- **`Kdr`-high ≠ 红系**: EC1–8 全部为 `Kdr`-high（FLK1），只有表达 `Spi1`/`Itga2b` 的子集是 haemogenic；**禁止**用 `Kdr`+ 单独判第二波前体[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(490-495), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47
- [r2] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47

## Notes

- **`parent` 说明**: 与 [[yolk_sac_primitive_erythroid_wave]] 同为红系终末分化母线的两个**波次**分支；`parent` 指向 [[erythroblast_fetal_haemoglobin_switch]]（人胎肝红系连续体页），跨物种/跨分期差异须显式标注。
- **为何单建页**: 「是否经内皮 + TAL1 阻断点」是 `cell_type` 级的生物学分岔，不是连续体上的状态；两波特征整合见 [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]。
- **CL 借用**: `CL:0000711` 为红系祖细胞的既有本体锚（借用），**不表示** CL 中有「小鼠 YS 第二波」的等价类型；本文一级注释中该波并入 **erythroid** 群体。
- **EMPs → 胎肝**: 「播送至胎肝」在本文为**拓扑/时间推断**（YS 侧 EMP 出现 + 胎肝为下游受体），本文**未**做移植或条形码追踪；人胎肝侧 [[fetal_liver_hsc_mpp_central_node]] 是该受体的多组学对应页。
- **Caveat — 采样窗口截断**: 窗口止于 E8.5，第二波在 E9.5+ 的成熟与胎肝定植未被本图谱覆盖；不要把「E8.5 已出现」写成「peak」。
- **Caveat — 数据深度**: 中位 ~3,436 基因/细胞；`Cbfa2t3`/`Itga2b` 等用于界定 haemogenic 内皮的基因在此深度下仅能在簇级而非单细胞级判读。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[yolk_sac_primitive_erythroid_wave]], [[haemogenic_endothelium_kdr_spi1_itga2b]], [[yolk_sac_early_myeloid_emp]], [[erythroblast_fetal_haemoglobin_switch]], [[memp_megakaryocyte_erythroid_mast_progenitor]], [[fetal_liver_hsc_mpp_central_node]]; assay [[tal1_ko_chimera_cell_autonomous_block]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]