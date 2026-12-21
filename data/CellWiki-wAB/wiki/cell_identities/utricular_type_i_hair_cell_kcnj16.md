---
id: utricular_type_i_hair_cell_kcnj16
type: cell_identity
granularity: cell_type
title: Utricular Type I Hair Cell HC2 (Kcnj16+ Kcnj6+; Striolar, Ion-Channel-Rich)
aliases: [Type I HC2 (utricle), utricular type I hair cell Kcnj16+, HC2 utricle, striolar type I hair cell, Kcnj16+ Kcnj6+ hair cell]
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with: [utricular_type_i_hair_cell_agbl1, utricular_type_ii_hair_cell_sox2, utricular_roof_epithelial_cell]
core_signature:
  rna:
    pos: [KCNJ16, KCNJ6, CHRNA10, CHRM3, KCNMA1]
    neg: [AGBL1, CDK15]
  protein:
    pos: [MYO7A]
---

# Utricular Type I Hair Cell HC2 (Kcnj16+ Kcnj6+; Striolar, Ion-Channel-Rich)

> 小鼠椭圆囊**纹状区（striola）**的 I 型毛细胞，Xia 2025 四分子亚型中的 **HC2**：以**离子通道程序密集**为特征，并富集胆碱能受体亚基。
> 核心门控：`Kcnj16+ Kcnj6+`，蛋白层 `MYO7A+`；`-Agbl1` 排除纹周型 I 型（HC1）。
> 依据 3/12/24 月龄雄性 C57BL/6J 小鼠椭圆囊 10x snRNA-seq + RNAscope[r1]。

## Contexts

### Mus musculus · Utricle (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): +Kcnj16[r1], +Kcnj6[r1]（判别基因）; **离子通道模块**: +Kcnma1[r1], +Kcnj3[r1], 及向钾通道家族基因（原文写作 *Kcnq1qt1*，符号需映射）[r1]; **胆碱能亚基**: +Chrna10[r1], +Chrm3[r1]; 前庭共享 +Ptprq[r1]; -Agbl1[r1], -Magt4c[r1]（排除 HC1）
- **Protein** (`immunofluorescence`): MYO7A+（毛细胞身份；无法区分 HC1/HC2）[r1]
- **Spatial** (`RNAscope` / 区域): **striola（纹状区，中央带）**限制；*Kcnj16* 在**壶腹亦丰度很高 → 泛前庭标记**，不是椭圆囊纹状区专属[r1]
- **解剖语境**: striola 内 I 型（HC2）与 II 型（[[utricular_type_ii_hair_cell_sox2]] 部分）并存；**extrastriola 没有 HC2**（[[utricular_type_i_hair_cell_agbl1]] 仅纹周）[r1]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **Delta — 转录异质性**: 24 月龄椭圆囊**异质性升高最显著的两个群体之一**（另一为 [[utricular_type_ii_hair_cell_sox2]]）→ 老龄 HC2 内部离散度显著增大[r1]
- **Delta — 数量**: *Kcnj16* 等泛 K⁺ 通道程序为 HC2 身份主体；**椭圆囊毛细胞总数无显著年龄相关丢失**，故 HC2 的衰老表型以**转录重构/异质性**为主，而非细胞丢失[r1]
- **Delta — 共享衰老上标记**: ***Otos* 在全部六个毛细胞类型中随龄上调**（含 HC2），是唯一全 HC 通用上标记；*Apod* 只在**早龄（early-aging）**上调[r1]
- **注意**: 本研究**未**给出 HC2 的独立高衰老 DEG 计数；高负担名额落在 II 型 HC1（1,116 DEG）[r1]

### Mus musculus · Ampulla (pan-vestibular contrast)
- **RNA/空间**: *Kcnj16* 壶腹丰度高；且 *Kcnj16* 亦见于**过渡上皮细胞 TEC**（见 [[utricular_roof_epithelial_cell]]）→ *Kcnj16* 阳性细胞在椭圆囊里**并非全是 HC2**[r1]

## Distinguishing

- **vs [[utricular_type_i_hair_cell_agbl1]]（HC1）**: HC1 = `+Agbl1 +Magt4c`、extrastriola、非异质性热点；HC2 = `+Kcnj16 +Kcnj6`、striola、24 月龄异质性显著升高[r1]。
- **vs [[utricular_type_ii_hair_cell_sox2]] / [[utricular_type_ii_hair_cell_cdk15]]（II 型）**: II 型 = `Cdk15+ Thsd7b+ Kcnh7+`；其中 Sox2 亚型还 `+Sox2 +Bmp6 +Gpc5 +Nalcn`。HC2 的胆碱能 `Chrna10/Chrm3` 与 `Kcnj16` 组合不在 II 型判别集中[r1]。
- **vs 过渡上皮 TEC（[[utricular_roof_epithelial_cell]]）**: TEC = `+Rspo2 +Kcnj16`、`Myo7a 阴性`、上皮形态；故 `Kcnj16+` 必须与 `Myo7a/Ptprq` 毛细胞门控联合才可判为 HC2[r1]。
- **vs [[utricle_hair_cell_type1_striolar]]（鸟类 striolar type I）**: 鸟类为 `SOX2 阴性`、`KCNQ5+ SYT12+ TMC2+ OCM+`；小鼠 HC2 以 `Kcnj16/Kcnj6` 为主，**跨物种同名不等于同分子身份**。

## Annotation Pitfalls

- **`Kcnj16` 双身份**：过渡上皮 TEC 亦表达 → 单基因门控不足；须结合 `Myo7a+`/`Ptprq+` 与空间定位[r1]。
- **`Kcnj16` 非 utricle 专属**（壶腹高丰度）→ 不可作为"椭圆囊"标记[r1]。
- **`Myo7a` 为蛋白门控**，非 snRNA 判别基因。
- **原文钾通道基因名需规范**：本文列出"*Kcnq1qt1*"一类未规范符号（疑为 *Kcnq1*/*Kcne1* 家族成员），建门控应以 MGI 官方符号为准。
- **异质性（variance）指标 ≠ DEG 数量**：HC2 的突出表型是"异质性升高"而非"DEG 最多"；混用两口径会误判其衰老强度[r1]。
- **纹状区基因同样见于细胞外基质/过渡区**：*Kcnj16* 之外，*Chrna10* 亦在 [[cochlear_outer_hair_cell]] 高表达（传出胆碱能受体）→ 跨器官 `Chrna10+` 不可判为前庭 HC2。
- **snRNA 核内偏倚**：离子通道转录本胞浆丰度高，核内检出被压低，故"通道基因缺失"须谨慎解读为假阴性。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **`parent` 说明**: 依 manifest 挂于 [[avian_sensory_hair_cell]]（`CL:0000424` 泛毛细胞节点）；该父级页面的证据来自鸡（Gallus gallus）上皮，与本文小鼠椭圆囊物种/平台不同，仅作本体层级借用，**不得跨物种搬用禽类 marker**（`TMEM255B`/`B3GNTL`/`KCNQ5`）判小鼠 HC2。
- **本体锚点**: `CL:0000424`（hair cell）。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]]（前庭 HC 的"连续上调"核糖体/剪接模块与耳蜗"短时程"的器官差异）· [[inner_ear_inflammaging_shared_signature]]。
- **相关上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: HC2 专属衰老 DEG 列表（本文未单列）；纹状区 calyx 传入形态与 HC2 钾通道程序的功能对应（电生理）；壶腹 cristae 的 snRNA-seq。