---
id: utricular_type_i_hair_cell_agbl1
type: cell_identity
granularity: cell_type
title: Utricular Type I Hair Cell HC1 (Agbl1+ Magt4c+; Extrastriolar, MYO7A+)
aliases:
- Type I HC1 (utricle)
- utricular type I hair cell Agbl1+
- HC1 utricle
- extrastriolar type I hair cell
- Agbl1+ Magt4c+ hair cell
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with:
- utricular_type_i_hair_cell_kcnj16
- utricular_type_ii_hair_cell_sox2
- utricular_type_ii_hair_cell_cdk15
core_signature:
  rna:
    pos:
    - AGBL1
    - MAGT4C
    neg:
    - KCNJ16
    - CDK15
  protein:
    pos:
    - MYO7A
---

# Utricular Type I Hair Cell HC1 (Agbl1+ Magt4c+; Extrastriolar, MYO7A+)

> 小鼠椭圆囊（utricle）**纹周区（extrastriola）**的 I 型毛细胞，为 Xia 2025 将经典 I/II 二分重切为**四个分子亚型**后的 **HC1**，也是四个分子亚型中**数量最多**的一群。
> 核心门控：`Agbl1+ Magt4c+`，蛋白层 `MYO7A+`；以 `-Kcnj16 / -Cdk15` 排除 HC2 与 II 型。
> 依据 3/12/24 月龄雄性 C57BL/6J 小鼠椭圆囊 10x snRNA-seq（14,398 细胞核）+ 免疫荧光 + RNAscope[r1]。

## Contexts

### Mus musculus · Utricle (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): +Agbl1[r1], +Magt4c[r1]（HC1 判别基因）; +Ptprq[r1]（泛毛细胞/前庭共享）; -Kcnj16[r1], -Kcnj6[r1]（排除 HC2）, -Cdk15[r1], -Thsd7b[r1], -Kcnh7[r1]（排除 II 型 HC2）
- **Protein** (`immunofluorescence`): MYO7A+（毛细胞身份；HC1 与 HC2 皆阳性，无法仅靠 MYO7A 区分两型）[r1]
- **Spatial** (`RNAscope` / 区域定位): **extrastriolar**（纹周区）富集；Agbl1 在**半规管壶腹（ampulla）亦为阳性 → 泛前庭（pan-vestibular）标记**，不可作为"椭圆囊专属"[r1]
- **形态/解剖语境**: 经典 I 型 = 瓶状胞体 + 杯状（calyx）传入神经末梢包裹；extrastriola 区同时含 II 型毛细胞（[[utricular_type_ii_hair_cell_sox2]]、[[utricular_type_ii_hair_cell_cdk15]]），**纹周区没有 HC2**[r1]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **RNA** (`snRNA-seq`): 属"椭圆囊 HC 亚型 + ESC + UF1 + REC1"这一**衰老 DEG 负担最大**的群体集合中的一员；HC 分子亚型层面最强的衰老负担落在 [[utricular_type_ii_hair_cell_sox2]]（1,116 个 DEG）而非 HC1[r1]
- **Delta — 转录异质性**: 24 月龄椭圆囊多数群体异质性升高，**最显著的为 HC2（Kcnj16+）与 II 型 HC1（Sox2+）**；HC1 未见被单列为异质性热点[r1]
- **Delta — 数量**: **椭圆囊毛细胞数量无显著年龄相关丢失**（与耳蜗毛细胞丢失形成对照）[r1]
- **Delta — 共享衰老下调**: *Ptprq* 之外的共享下调集（*Ucam, Slc26a5, Ocm, Cdh23, Atp2a3*）以耳蜗/OHC 语境为主；仅 ***Otos* 在全部六个毛细胞类型中随龄上调**，故 HC1 亦携带该泛 HC 衰老上标记[r1]

### Mus musculus · Ampulla (pan-vestibular contrast)
- **RNA/空间**: *Agbl1* 在壶腹亦阳性；*Kcnj16* 在壶腹丰度亦高 → **两型（Agbl1 / Kcnj16）都是泛前庭的**，不能用于区分椭圆囊 vs 壶腹，只能用于区分**纹周 vs 纹状（striola）**[r1]
- **注意**: 本研究仅测序 utricle；壶腹/球囊/半规管 cristae 无 snRNA-seq 数据，pan-vestibular 结论来自 RNAscope 空间验证而非测序[r1]

## Distinguishing

- **vs [[utricular_type_i_hair_cell_kcnj16]]（HC2）**: HC2 = `+Kcnj16 +Kcnj6`，富集离子通道程序（*Kcnq1qt1, Kcnma1, Kcnj3, Kcnj16*）与胆碱能亚基 *Chrna10/Chrm3*，且**定位 striola**、24 月龄异质性显著升高；HC1 = `+Agbl1 +Magt4c`，定位 **extrastriola**，不在异质性热点名单内[r1]。
- **vs II 型（[[utricular_type_ii_hair_cell_sox2]] / [[utricular_type_ii_hair_cell_cdk15]]）**: II 型 = `+Cdk15 +Thsd7b +Kcnh7`，其中 HC1(II) 还 `+Sox2 +Bmp6 +Gpc5`、`+Nalcn`；HC1(I) 的 `Sox2` 表型未在本文中作为其判别特征（本文 SOX2⁺ 定位归入 II 型 HC1 的"支持细胞样中间态"）[r1]。
- **vs [[avian_sensory_hair_cell]] / 鸟类 utricle type I（[[utricle_hair_cell_type1_striolar]]）**: 鸟类 type I 为 `SOX2 阴性`、`KCNQ5+ SYT12+ TMC2+ OCM+` 且**仅限纹状区**；小鼠 HC1 为 `Agbl1+`、extrastriolar —— **同名"type I"在两物种间不构成分子等价**，不可跨物种搬用门控。
- **vs 支持细胞（[[utricle_supporting_cell]]）**: ESC = `Tectb+ Cyp26b1+`、SSC = `Isl1+`；毛细胞以 `Myo7a+`（蛋白）与 `Ptprq+` 界定，支持细胞 `Myo7a` 阴性[r1]。

## Annotation Pitfalls

- **"Type I / Type II" 只是形态学旧分类**：Xia 2025 以四个分子 HC 亚型（Agbl1 / Kcnj16 / Bmp6-Sox2 / Cdk15）取代经典二分；旧文献的 P2–6 椭圆囊 5 个 HC 亚型分类被认为反映**未成熟/发育过渡态**，不可与本文四亚型混用[r1]。
- **`Agbl1` 是泛前庭标记而非椭圆囊专属**：亦阳性于壶腹[r1]。
- **`Myo7a` 是蛋白层门控**（免疫荧光），并非 snRNA 判别基因；单核数据中禁用其转录值做阴性排除。
- **纹周/纹状空间轴必须先定**：HC1（extrastriola）与 HC2（striola）的判别**半依赖空间定位**，脱离空间注释时二者只能靠 `Agbl1` vs `Kcnj16` 基因对区分；而 *Kcnj16* 在过渡上皮（TEC）亦表达（见 [[utricular_roof_epithelial_cell]]）→ `+Kcnj16` 不能单独当 HC2 门控[r1]。
- **核内 RNA 捕获偏倚**：snRNA 对视听毛细胞胞浆/突触 mRNA 检出低，*Ptprq*、*Otof* 类可能存在假阴性。
- **原文出现若干非标准基因符号**（如 *Kcnq1qt1*、*Kcnhd3*）——建门控前须映射到官方 MGI 符号，勿照抄。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **`parent` 说明**: 依 manifest 挂于 [[avian_sensory_hair_cell]]（泛毛细胞 `CL:0000424` 节点）。注意该父级页面的**证据为鸡（Gallus gallus）听觉/前庭上皮**，与本文小鼠椭圆囊**物种与平台均不同**；跨物种"泛毛细胞"仅作 Cell Ontology 层级借用（`CL:0000424` hair cell），不得据此把禽类 marker（`TMEM255B`/`B3GNTL`）搬用于小鼠 HC1。
- **本体锚点**: `CL:0000424`（hair cell）；"type I vestibular hair cell" 的经典锚点亦为 `CL:0000424` 子树。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]] · [[inner_ear_inflammaging_shared_signature]] · [[rbm25_splicing_hair_cell_aging_axis]]。
- **相关上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: HC1 的杯状突触（calyx）超微结构与年龄关系的 TEM 定量；壶腹/cristae 的 snRNA-seq（当前无）；HC1 vs HC2 的生理学（放电动力学）对应。