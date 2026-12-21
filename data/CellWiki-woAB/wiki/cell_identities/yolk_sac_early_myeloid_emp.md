---
id: yolk_sac_early_myeloid_emp
type: cell_identity
granularity: cell_type
title: Yolk-Sac Early Myeloid / EMP (Ptprc/CD45+ Kit+ Csf1r+ Fcgr3+; Cx3cr1- Adgre1- Tmem119-; ~0.1% at E7.5-E8.5, already emigrating)
aliases: [yolk sac early myeloid, YS My, My cluster, early myeloid EMP, yolk sac EMP, erythro-myeloid progenitor (YS), CD16/32+ CSF1R+ yolk sac myeloid]
cl_id: CL:0000576
parent: monocyte
confused_with: [microglia, yolk_sac_primitive_erythroid_wave, yolk_sac_definitive_erythroid_wave, haemogenic_endothelium_kdr_spi1_itga2b]
core_signature:
  rna:
    pos: [Ptprc, Kit, Csf1r, Fcgr3, Cbfa2t3, Tal1]
    neg: [Cx3cr1, Adgre1, Tmem119, Itga2b]
  protein:
    pos: [CD45, CD16/32, CSF1R]
    neg: [F4/80]
---

# Yolk-Sac Early Myeloid / EMP

> 小鼠 E7.5–E8.5 卵黄囊中**极稀有（~0.1%）**的早期髓系细胞：`Ptprc`(CD45)+ `Kit`+ `Csf1r`+ `Fcgr3`(CD16/32)+，**却为 `Cx3cr1-`/`Adgre1`(F4/80)-/`Tmem119-`** —— 即**缺少成熟小胶质细胞基因**[r1]。这一「有髓系身份、无成熟组织巨噬程序」的组合，正是把本群与 [[microglia]]（现存的成熟稳态小胶质页）区分开的判据[r1]。它们属于**第二波（YS definitive）的髓系出口**（与 [[yolk_sac_definitive_erythroid_wave]] 同源的 EMP 概念），本文 15,875 细胞造血/内皮聚焦再分析中为独立簇 `My`[r1]。

## Contexts

### Mus musculus · Yolk sac (E7.5–E8.5, TS10–TS12)
- **RNA** (`10x droplet whole-embryo scRNA`, 116,312 cells, E6.5–E8.5 九时间点): +Ptprc[r1], +Kit[r1], +Csf1r[r1], +Fcgr3[r1], +Cbfa2t3[r1], +Tal1[r1], -Cx3cr1[r1], -Adgre1[r1], -Tmem119[r1], -Itga2b[r1]
- **频率**: 与 **Mk**（megakaryocyte）并列的**稀有群体，各 ~0.1%**[r1]
- **出现的双重时间窗**: `Ptprc`+ `Kit`+ `Csf1r`+ `Fcgr3`+ 的 EMP 样细胞在 **E7.5–E8.5** 均可检出（第一波窗口的髓系输出 + 第二波窗口的 EMP）[r1]
- **流式（E8.5）**: **所有解剖区域**（YS / allantois / embryo proper 分别解剖，FLK1⁺ 分选并行）均检出罕见的 **`CD16/32`+ `CSF1R`+** 细胞 → 它们**已在离开卵黄囊迁移**[r1]
- **同源出口**: 与 ~0.1% 的 **Mk** 群同批出现；红系对应物见 [[yolk_sac_definitive_erythroid_wave]]，起源细胞见 [[haemogenic_endothelium_kdr_spi1_itga2b]][r1]
- **`Tal1−/−` 嵌合体**: 该平台下**myeloid 输出全失**（连同 primitive erythroid 与 megakaryocyte，三者一并消失）→ 本群**需要 TAL1**[r1]

### Mus musculus · Yolk sac (第一波并行的髓系输出)
- 同窗口的第一波红系（[[yolk_sac_primitive_erythroid_wave]]，Haem1–2 → BP1–2 → Ery1–4）**不经内皮**；本群在 E7.5 窗口即已出现，提示存在**与第一波红系并行、非内皮依赖的早期髓系输出**；但本文**未**对该输出做谱系追踪，二者关系应读作**时间共存**而非已证同源[r1]

## Distinguishing

- **vs [[microglia]]（核心鉴别）**: 成熟小胶质细胞为 `Cx3cr1`+ `Adgre1`(F4/80)+ `Tmem119`+；本群为 **三者皆阴**，故**不得**仅凭 `Csf1r`+ 把 YS 早期髓系注为小胶质[r1]。注意微胶质在发育上确由 YS 卵黄囊来源的原始髓系产生——「同源」≠「同态」：本群是**成熟前的 EMP 样读出**，不是成熟小胶质
- **vs [[monocyte]]（`parent`）**: 泛单核以 `FCN1`/`S100A8`/`S100A9`/`VCAN`/`CD14` 为门；本群为**胚胎期小鼠**的 EMP，其成熟单核 marker 尚未上线，故以 `Ptprc/Kit/Csf1r/Fcgr3` 判读；`parent: monocyte` 只表示**谱系归属（单核细胞-巨噬细胞轴）**，不表示本群为成熟单核[r1,r2]
- **vs [[yolk_sac_definitive_erythroid_wave]]**: 两者是同一波 EMP 的**不同出口**（髓系 vs 红系）；本群 `Csf1r`+ `Fcgr3`+ 且 `-Itga2b`（红系/巨核侧以 `Gypa`/`Itga2b` 区分）[r1]
- **vs [[haemogenic_endothelium_kdr_spi1_itga2b]]**: 本群已脱出内皮（无 `Kdr`-high 内皮身份、`Ptprc`+）；起源则是 EC6/EC7。判据：`Ptprc`+ `Csf1r`+ 与 `Esam`/`Sox17` 的互斥[r1]
- **vs [[yolk_sac_primitive_erythroid_wave]]**: 第一波红系 `Gypa`+ `Klf1`+ `Cpox`+ 且 `Csf1r`-；本群相反[r1]
- **`Cbfa2t3`+ 的意义**: 作为 TAL1 靶基因，其存在支持本群为 TAL1 通路上游活性的产物；`Tal1−/−` 中该输出消失[r1]

## References

- [r1] Pijuan-Sala, B., Griffiths, J. A., Guibentif, C., Hiscock, T. W., Jawaid, W., Calero-Nieto, F. J., ... & Göttgens, B. (2019). A single-cell molecular map of mouse gastrulation and early organogenesis. Nature, 566(490-495), 490-495. 10.1038/s41586-019-0933-9 | year: 2019 | if: 50.5 | weight: 47
- [r2] https://www.proteinatlas.org/humanproteome/single+cell+type | year: na | if: na | weight: 20

## Notes

- **`parent` 说明**: 挂 [[monocyte]]（`CL:0000576`，单核细胞谱系锚）以表达本群属**单核-巨噬轴**；`cl_id` 借用 `CL:0000576`。**不得**据 `parent` 把本群读作成熟单核。
- **为何单建页**: 「YS 早期髓系 EMP」有独立的**时点（E7.5–E8.5）+ 频率（~0.1%）+ 阴性门控（`Cx3cr1-`/`Adgre1-`/`Tmem119-`）+ 迁移证据（E8.5 全区流式）**，且承担「与 microglia 区分」的注释枢纽功能。
- **术语系谱**: 本文原簇名为 `My`（early myeloid），描述为 **EMP-like**；本库以 `yolk_sac_early_myeloid_emp` 承载，`aliases` 收 `My`。
- **Caveat — 「already emigrating」是流式计数而非追踪**: E8.5 各解剖区域检出 `CD16/32`+ `CSF1R`+ 细胞 → 判为「已迁移出卵黄囊」。这是**分布学推断**；本文**未**做移植/条形码来证明迁移路径。
- **Caveat — 与 microglia 的谱系关系**: 本页只主张「本群**不表达**成熟小胶质 marker」；**不主张**本群为 microglia 的已证前体（缺谱系追踪）。
- **Caveat — 稀有群体的统计功效**: ~0.1% 频率，簇级 DEG 与频率估计均受**极小细胞数**限制；不得把 `Cx3cr1`/`Adgre1`/`Tmem119` 的阴性当作强证据（dropout 风险）。
- **Caveat — 数据深度**: 中位 ~3,436 基因/细胞（10x droplet）。
- **Conflict status**: 本批为单篇文献入库，与既有 `[r1]..[rK]` 无 marker 极性/富集方向冲突，故未在 `contradictions.md` 登记新条目。
- Related: [[monocyte]], [[microglia]], [[yolk_sac_definitive_erythroid_wave]], [[yolk_sac_primitive_erythroid_wave]], [[haemogenic_endothelium_kdr_spi1_itga2b]], [[two_wave_yolk_sac_haematopoiesis_primitive_definitive]]; assay [[tal1_ko_chimera_cell_autonomous_block]]; context [[mouse_gastrulation_early_organogenesis_pijuansala2019]]