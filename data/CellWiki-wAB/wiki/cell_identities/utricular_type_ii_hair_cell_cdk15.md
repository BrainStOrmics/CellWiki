---
id: utricular_type_ii_hair_cell_cdk15
type: cell_identity
granularity: cell_type
title: Utricular Type II Hair Cell HC2 (Cdk15+ Thsd7b+ Kcnh7+; Extrastriolar)
aliases:
- Type II HC2 (utricle)
- utricular type II hair cell Cdk15+
- HC2 type II
- Cdk15+ Thsd7b+ hair cell
cl_id: CL:0000424
parent: avian_sensory_hair_cell
confused_with:
- utricular_type_ii_hair_cell_sox2
- utricular_type_i_hair_cell_agbl1
- cochlear_outer_hair_cell
core_signature:
  rna:
    pos:
    - CDK15
    - THSD7B
    - KCNH7
    - KCNH8
    - KCNB2
    neg:
    - SOX2
    - GPC5
    - KCNJ16
  protein:
    pos:
    - MYO7A
---

# Utricular Type II Hair Cell HC2 (Cdk15+ Thsd7b+ Kcnh7+; Extrastriolar)

> 小鼠椭圆囊纹周区（extrastriola）的 II 型毛细胞子集 **HC2**：以 `Cdk15 / Thsd7b` 为判别基因，同时**高表达一组 K⁺ 通道（Kcnh7, Kcnh8, Kcnb2 等）**，且这套通道程序**随年龄衰减**。
> 核心门控：`Cdk15+ Thsd7b+ Kcnh7+`，蛋白层 `MYO7A+`；`-Sox2/-Gpc5` 排除 II 型 HC1。
> 依据 3/12/24 月龄雄性 C57BL/6J 小鼠椭圆囊 10x snRNA-seq + 免疫荧光 + RNAscope[r1]。

## Contexts

### Mus musculus · Utricle (normal, 3 mo)
- **RNA** (`10x snRNA-seq`): +Cdk15[r1], +Thsd7b[r1]（判别基因）; **K⁺ 通道模块**: +Kcnh7[r1], +Kcnh8[r1], 及钾通道家族基因（原文写作 *Kcnhd3*，符号需映射）+Kcnb2[r1]; +Ptprq[r1]（前庭共享）; -Sox2[r1], -Gpc5[r1]（排除 II 型 HC1）, -Kcnj16[r1], -Agbl1[r1]（排除 I 型）
- **Protein** (`immunofluorescence`): MYO7A+[r1]; **MAPT⁺ 细胞共标记纹周区 MYO7A⁺/II 型形态的毛细胞，且在纹状区完全缺席** → MAPT 是本群（及纹周型 II 型）的一个蛋白层空间关联标记[r1]
- **Spatial** (`RNAscope`): extrastriolar（纹周区）部分 II 型毛细胞；**纹状区（striola）不见**[r1]
- **器官比较**: *Kcnh7* 属于**前庭高表达（utricle-high）**基因集（与 *Ptprq*、*Nrxn3* 同列于 1,266 个 utricle-high 基因）→ 与耳蜗毛细胞（[[cochlear_inner_hair_cell]]、[[cochlear_outer_hair_cell]]）区分的重要基因；此器官差异**在老化中保持稳定**[r1]

### Mus musculus · Utricle (aging, 12 / 24 mo)
- **Delta — K⁺ 通道程序衰减**: *Kcnh7, Kcnh8, Kcnb2*（及映射后的钾通道家族基因）**随年龄淡出（fade with age）** → 本群最具特征的衰老改变是"离子通道身份丢失"[r1]
- **Delta — 衰老负担的量级**: 本群的衰老 DEG 数量**未在本文中单独列为最高**；全内耳 HC 的衰老 DEG 冠军是 [[utricular_type_ii_hair_cell_sox2]]（1,116 DEG）；本群属"utricle HC 亚型"这一整体高负担集合[r1]
- **Delta — 数量**: **椭圆囊毛细胞总数无显著年龄相关丢失**（对照：耳蜗毛细胞丢失**基底→顶加重**）[r1]
- **Delta — 共享上标记**: ***Otos* 在全部六个毛细胞类型中随龄上调**（含本群）；*Apod* 仅早龄上调[r1]
- **Delta — 共享上/下调集**: 跨 ≥3 类细胞的共享下调 *Ucam, Slc26a5, Ocm, Cdh23, Atp2a3*（以耳蜗为主）；共享上调 *Tnfsf8, Ly86, Il33, Il2rb, Hspb1, Hsp1a1, H2aa, Cxcl13, Cxcr1, Cd74, Ccl5, C1qa*（炎症衰老模块）[r1]

## Distinguishing

- **vs [[utricular_type_ii_hair_cell_sox2]]（II 型 HC1）**: HC1 = `+Sox2 +Gpc5 +Bmp6 +Nalcn`，被提出为支持细胞样中间态，衰老以**核糖体/剪接模块骤升（401 基因，p = 6.35e-70）**为主；HC2 = `+Cdk15 +Thsd7b +Kcnh7`，以 **K⁺ 通道程序衰减**为衰老特征[r1]。
- **vs [[utricular_type_i_hair_cell_agbl1]]（I 型 HC1）**: I 型 = `Agbl1+ Magt4c+`，杯状突触；本群 `-Agbl1`、`+Cdk15`[r1]。
- **vs [[utricular_type_i_hair_cell_kcnj16]]（I 型 HC2）**: HC2(I) = `Kcnj16+ Kcnj6+`、**striola**；本群 `-Kcnj16`、**extrastriola**、通道家族为 *Kcnh/Kcnb*（而非 *Kcnj/Kcnma1*）[r1]。
- **vs [[cochlear_outer_hair_cell]]**: OHC = `+Slc26a5`(prestin)、`+Chrna10`、`+Ocm`、`+Atp2b2`；本群 `-Slc26a5`，且 *Kcnh7* 属 **utricle-high** 基因[r1]。
- **vs [[utricle_supporting_cell]]**: 支持细胞 `Tectb+ Cyp26b1+`（ESC）/`Isl1+`（SSC）、MYO7A 阴性；本群 `Myo7a+`[r1]。

## Annotation Pitfalls

- **`Kcnh7` 是"前庭 > 耳蜗"的器官基因，不是本亚型专属**：t-NT 高但亦见于其他前庭细胞；用 *Kcnh7* 判"前庭来源"可行，判"II 型 HC2"不足 → 须与 `Cdk15/Thsd7b` 并用[r1]。
- **`MAPT+` 不是本群独有**：MAPT⁺ 细胞共标纹周 MYO7A⁺/II 型形态毛细胞且纹状区缺席；但"MAPT⁺=II 型 HC2"仍需 `Cdk15` 交叉确认，且 MAPT⁺ 可能覆盖 HC1(sox2) 的部分细胞[r1]。
- **原文钾通道基因符号未规范化**（如 *Kcnhd3*）：建门控前须映射到 MGI 官方符号（疑为 *Kcnh*/*Kcng* 家族）。
- **"淡出（fade）"为转录层观察**：无电生理验证；snRNA 核内偏倚对通道基因检出不利，须谨慎解读缺失。
- **`Myo7a` 为蛋白层门控**，非 snRNA 判别基因；单核数据中禁用其转录零值作阴性排除。
- **本群不是衰老 DEG 冠军**：把 1,116 DEG 记到本群是常见误读；该数字属 [[utricular_type_ii_hair_cell_sox2]]（II 型 HC1）[r1]。
- **纹周 II 型 ≠ 单一群体**：extrastriolar 区至少含 II 型 HC1（Sox2+）与 HC2（Cdk15+）两群，区域注释不能替代分子分群[r1]。

## References

- [r1] Xia, M., et al. (2025). Single-nucleus profiling of mouse inner ear aging uncovers cell type heterogeneity and hair cell subtype-specific age-related signatures. Cell Reports. 10.1016/j.celrep.2025.115781 | year: 2025 | if: 7.5 | weight: 7

## Notes

- **`parent` 说明**: 依 manifest 挂于 [[avian_sensory_hair_cell]]（`CL:0000424` 泛毛细胞节点）；父级页面证据为鸡（Gallus gallus）感觉上皮，物种/平台不同，仅作本体层级借用，**不得跨物种搬用禽类 marker**（`TMEM255B`/`B3GNTL`/`SOC2` 极性在小鼠此群未验证）。
- **分类史提醒**: Xia 2025 以四分子亚型取代经典 I/II 二分；旧文献 P2–6 椭圆囊 5 个 HC 亚型的分类被该文视为**未成熟/发育过渡态**，不可与本文四亚型混用[r1]。
- **本体锚点**: `CL:0000424`（hair cell）。
- **相关特征页**: [[inner_ear_hair_cell_aging_gene_modules]] · [[inner_ear_inflammaging_shared_signature]]。
- **相关上下文页**: [[mouse_inner_ear_aging_snrna_xia2025]]。
- **待补**: 本群独立的衰老 DEG 计数与模块 GO；*Kcnh7*/*Kcnb2* 随龄下降的电生理后果；壶腹 cristae 中是否存在对应亚群（本文无 cristae snRNA-seq）。