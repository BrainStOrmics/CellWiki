---
id: yolk_sac_primitive_erythroid_wave
type: cell_identity
granularity: cell_type
title: Yolk-Sac Primitive Erythroid Wave (Haem1-2 -> BP1-2 -> Ery1-4; nucleated erythrocytes at ~E7.5; does not traverse endothelium)
aliases:
- primitive erythroid wave
- first-wave erythropoiesis
- primitive erythroblast
- Haem1
- Haem2
- BP1
- BP2
- Ery1
- Ery2
- Ery3
- Ery4
- primitive nucleated erythrocyte
- YS primitive erythroid
- cs7_erythroblast_embryonic_globin
- CS7 Primitive Erythroblast — Embryonic Globin+ Cells of the Pigmented Yolk Sac (Y-gene+ / XIST− fetal origin)
- erythroblast
- CS7 erythroblast
- erythroid cells
cl_id: CL:0002341
parent: erythroblast_fetal_haemoglobin_switch
confused_with:
- yolk_sac_definitive_erythroid_wave
- haemogenic_endothelium_kdr_spi1_itga2b
- yolk_sac_early_myeloid_emp
- cs7_hematoendothelial_progenitor_hep
core_signature:
  rna:
    pos:
    - Hbb-bh1
    - Hba-x
    - Gypa
    - Klf1
    - Tal1
    - Epor
    - Cpox
    - HBG1
    - HBG2
    - HBB
    - HBA1
    neg:
    - Pecam1
    - Cdh5
    - Kdr
    - Cd34
    - XIST
---

# Yolk-Sac Primitive Erythroid Wave (Haem1-2 → BP1-2 → Ery1-4)

> 小鼠卵黄囊的**第一波红细胞生成**：围绕 **~E7.5** 出现的有核红细胞（nucleated erythrocytes），转录轨迹为 **Haem1–2（haemangioblast/早期红系）→ BP1–2（blood progenitor）→ Ery1–4（erythroid）**。其**决定性特征是与内皮无关**：该轨迹在图的抽象（graph abstraction）上**不经过内皮簇**（EC1–8），即**造血自主（haematopoietically autonomous）**；同篇的第二波（YS definitive）则**必须**经 [[haemogenic_endothelium_kdr_spi1_itga2b]] 从内皮出芽[r1]。第一波缺乏经典成熟内皮 marker（`Cdh5`/`Pecam1`）[r1]。

## Contexts

### Mus musculus · Yolk sac (gastrulation / E7.5–E8.5, TS10–TS12)
- **RNA** (`10x droplet whole-embryo scRNA`, 116,312 cells, 9 时间点 6 h 间隔 E6.5–E8.5): +Hbb-bh1[r1], +Hba-x[r1], +Gypa[r1], +Klf1[r1], +Tal1[r1], +Epor[r1], +Cpox[r1], -Pecam1[r1], -Cdh5[r1], -Kdr[r1], -Cd34[r1]
- **轨迹分段**（本文 15,875 细胞造血/内皮聚焦再分析）: **Haem1–2 → BP1–2 → Ery1–4**，四段为**一条连续成熟轨迹上的取样点**，不是四个离散类型[r1]
- **时间窗**: 原始红系在 **~E7.5（Mid/Late-streak）** 已成形（有核红细胞）[r1]
- **不穿内皮（第一波的判别事实）**: 该轨迹在 graph abstraction 上**不遍历任何内皮簇**（EC1–8）；内皮簇为 **Kdr-high（FLK1）**、在 E8.25–E8.5 最丰富，仅一支表达造血 marker `Spi1`(Pu.1)/`Itga2b` → 那是第二波的入口[r1]
- **无经典成熟内皮 marker**: 第一波簇**不表达** `Cdh5`/`Pecam1`（与后述 [[haemogenic_endothelium_kdr_spi1_itga2b]] 相反），故不可用内皮基因型去「找」第一波的前体[r1]
- **`Tal1−/−` 嵌合体**：**完全无血（primitive erythroid / megakaryocyte / myeloid 三系贡献全失）**——TAL1（SCL）为第一波与第二波的共同必需因子；但与第二波不同，第一波不是被「卡在」内皮簇内（见下）[r1]
- **球蛋白链（时间钟臂）**: 小鼠胚胎期以 `Hbb-bh1`（βh1，Gower 1 对应物）/`Hba-x`（ζ 链）为主，随后过渡至胚胎/胎儿型；人卵黄囊 2–3 PCW 的对应基线是 `HBZ`/`HBE1` → `HBA1`/`HBG2`，分期语义见 [[fetal_haemoglobin_gower_to_fetal_switch]]（**人**数据 [r2]；本页小鼠 globin 分期本身未被本文按链型定量）[r1,r2]
- **解剖采样**: 全胚胎整体递送（whole embryo），未区分 YS/胚胎本体区室；E8.25 **YS、allantois、embryo proper 分别解剖 + FLK1⁺ 流式分选 + 288 个 Smart-seq2 细胞**表明 `Kdr-high` 内皮的异质性部分由解剖来源解释（内皮侧问题，见 [[haemogenic_endothelium_kdr_spi1_itga2b]]）[r1]

### Mus musculus · Yolk sac (E8.25–E8.5, TS12)
- **共存关系**: 在 E8.25–E8.5 **第一波（Haem→BP→Ery）与第二波（[[yolk_sac_definitive_erythroid_wave]]）同时存在于同一 YS 数据**中；第二波自 **~E8.25** 起始，第一波此时尚未消失 → 两波**在时间上重叠**，不可按孕龄互斥切分[r1]
- **同源 myeloid 出口**: 同窗口的 [[yolk_sac_early_myeloid_emp]]（`Ptprc`+ `Kit`+ `Csf1r`+ `Fcgr3`+，~0.1%）建议存在「第一波髓系输出」，与之并列而非同一簇[r1]

<!-- merged from cs7_erythroblast_embryonic_globin -->
### Homo sapiens · Yolk sac (CS7 gastrula / primitive erythropoiesis)
- **RNA** (`Smart-seq2`, full-length): **胚胎型 globin** 表达（而非胎儿型 globin）—— 即 `HBG1`/`HBG2`（胚胎/胎儿早期 γ 珠蛋白）+ `HBB` + `HBA1` 的胚胎型组合[r3]
- **Genomic integrity**: **Y-chromosome-gene-positive / XIST undetectable** —— 与整个数据集的基因组完整性控制一致（该 CS7 胚胎为核型正常男性）[r3]
- **Spatial** (`morphology`): 与**卵黄囊中可见的色素沉着细胞（pigmented cells）**一致[r3]

### Mus musculus · Embryo (E7.5)
- **Morphological equivalence**: 形态学等价于鼠 **E7.5 卵黄囊原始红细胞波**（primitive erythroid wave）[r3]

## Distinguishing

- **vs [[yolk_sac_definitive_erythroid_wave]]（本库核心对照）**: 决定性差异是**是否经内皮**。第一波轨迹 **Haem1–2 → BP1–2 → Ery1–4 不穿 EC 簇**、`-Pecam1 -Cdh5`；第二波 **必须**经 [[haemogenic_endothelium_kdr_spi1_itga2b]]（**EC6/EC7**，`Kdr`-high + `Spi1` + `Itga2b` + `Cbfa2t3`），且 `Tal1−/−` 被卡在 **EC6/EC7**（缺 `Itga2b`/`Cbfa2t3`）而非卡在第一波轨迹上[r1]
- **vs [[haemogenic_endothelium_kdr_spi1_itga2b]]**: 后者为 `Kdr`-high `Spi1`+ `Itga2b`+ 内皮簇（EC6/EC7），且**保留** `Esam`/`Sox17`；第一波为 `-Kdr -Pecam1 -Cdh5` 的红系簇。**不得**把 EC6/EC7 当作第一波的前体[r1]
- **vs [[yolk_sac_early_myeloid_emp]]**: 后者为 `Ptprc`(CD45)+ `Kit`+ `Csf1r`+ `Fcgr3`(CD16/32)+ 的髓系 EMP，`Cx3cr1-`/`Adgre1-`/`Tmem119-`；红系第一波为 `Gypa`+ `Klf1`+ `Cpox`+（且 `Ptprc` 不用于红系门控）[r1]
- **vs 成熟无核红细胞 / 网织红细胞**: 本波**有核（nucleated erythrocytes）**；「nucleated」是 E7.5–E8.5 窗口的第一波属性，**不得**把有核读成碎片或双体污染[r1]
- **vs [[erythroblast_fetal_haemoglobin_switch]]（人 6–17 PCW 胎肝红系）**: 后者是**物种不同、时期不同**的等价终末段（人胎肝 early/mid/late 母细胞，`GYPA`+ 蛋白层）；本页的小鼠胚胎分期以 **Haem/BP/Ery 编号 + 是否穿内皮**为轴。**禁止**把人的 early/mid/late 三段编号与小鼠 Ery1–4 直接换算[r1,r2]
- **`Haem1–2` 不是 haemangioblast 的证据**: 「Haem」只是本图谱簇名；本文**未**用克隆条形码或 lineage tracing 证明其为双向（内皮+血）前体；判定其为红系轨迹起点是**图连通性 + 转录邻近**层面的推断[r1]

<!-- merged from cs7_erythroblast_embryonic_globin -->
- **vs [[cs7_hematoendothelial_progenitor_hep]]**: HEP 为上游造血-内祖细胞（含 MEP / EMP / Myeloid progenitors / Endo 四亚群），erythroblast 是下游终末原始红细胞簇；二者为独立簇[r3]。
- **vs 成人/胎儿红细胞**: CS7 表达的是**胚胎型** globin 而非胎儿型；以成人 globin 组合作门控会错判时相[r3]。

## Annotation Pitfalls

- **`globin+` 不是本簇专属**：珠蛋白表达在 **Ery / MP / Endo / MEP / EMP** 五群中均可检出[r3]，故 `globin+` 单独不足以判定 erythroblast；须联合终末红系形态与 `XIST−`。
- **胎儿 vs 胚胎来源判读**：`Y-gene+/XIST−` 是**基因组完整性控制**的副产物，用于排除**母体污染**，不等于「确认胎儿来源」（此处为**胚胎**来源）[r3]。
- **n=1 男性胚胎**：`XIST−` 判读依赖本胚胎为男性（XY）；女性或嵌合标本上该判据不可用[r3]。

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(490-495), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47
- [r2] Popescu, D., Botting, R. A., Stephenson, E., Green, K., Webb, S., Jardine, L., ... & Haniffa, M. (2019). Decoding human fetal liver haematopoiesis. Nature, 574(7778), 365-371. 10.1038/s41586-019-1652-y | year: 2019 | if: 50.5 | weight: 47
- [r3] Tyser, R. C. V., Mahammadov, E., Nakanoh, S., Vallier, L., Scialdone, A., & Srinivas, S. (2021). Single-cell transcriptomic characterization of a gastrulating human embryo. Nature, 600(7888), 285-289. | year: 2021 | if: 50.5 | weight: 48

## Notes

- **`parent` 说明**: 挂接 [[erythroblast_fetal_haemoglobin_switch]] 作为「红系终末分化」母线（该页为 CL:0000765 的人胎肝红系连续体）；本页是**小鼠胚胎第一波**的同源分期，跨物种对照须显式标注，禁止混用 marker。
- **为何单建页**: primitive vs YS-definitive 的**是否经内皮**差异是一个 `cell_type` 级的生物学分岔（非同一连续体上的状态），故拆为两页而非一页的 `cell_state`；连接见特征页 [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]。
- **Cluster-level provenance**: `Haem1`, `Haem2`, `BP1`, `BP2`, `Ery1`–`Ery4` 为本文簇名，已收入 `aliases`；本文一级注释统一称 **erythroid**（37 个主要群体之一）[r1]。
- **TAL1 轴**: 第一波与第二波**同受 TAL1 必需**（`Tal1−/−` 嵌合体完全无血），但只有第二波**卡在 EC6/EC7** → TAL1 的作用点是**第二波的 haemogenic-endothelial→blood 转换**（`Cbfa2t3`=Eto2 为 TAL1 靶基因）。验证平台见 [[tal1_ko_chimera_cell_autonomous_block]][r1]
- **Caveat — 未做克隆验证**: 「autonomous」「does not traverse endothelium」为图抽象层面的**拓扑结论**，非谱系追踪结论；图抽象对 dropout/稀疏聚类敏感。
- **Caveat — 数据深度**: 中位 ~3,436 基因/细胞（10x droplet）；`Epor` 等低丰度转录本在此深度下 dropout 高，不得因 `Epor−` 单独排除红系。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[yolk_sac_definitive_erythroid_wave]], [[haemogenic_endothelium_kdr_spi1_itga2b]], [[yolk_sac_early_myeloid_emp]], [[erythroblast_fetal_haemoglobin_switch]], [[memp_megakaryocyte_erythroid_mast_progenitor]], [[fetal_haemoglobin_gower_to_fetal_switch]], [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]; assay [[whole_embryo_scrna_10x_gastrulation_pijuansala]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]

<!-- merged from cs7_erythroblast_embryonic_globin -->
- 与 [[cs7_hematoendothelial_progenitor_hep]] 共同构成 CS7 的造血侧；两者**不得**合并。
- 相关 feature：[[human_hematopoiesis_heterochrony_stage_offset_vs_mouse]]（本簇同样映射到鼠 E8.5）。
- **Synonym merge audit (2026-12-16)**: Consolidated duplicate page `cs7_erythroblast_embryonic_globin` (`CS7 Primitive Erythroblast — Embryonic Globin+ Cells of the Pigmented Yolk Sac (Y-gene+ / XIST− fetal origin)`) into `yolk_sac_primitive_erythroid_wave` with lossless `[rN]` preservation.
