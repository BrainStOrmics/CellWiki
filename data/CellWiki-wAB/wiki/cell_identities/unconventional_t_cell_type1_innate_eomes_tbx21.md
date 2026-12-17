---
id: unconventional_t_cell_type1_innate_eomes_tbx21
type: cell_identity
granularity: cell_type
title: Type 1 Innate-Like T Cell (ZBTB16/PLZF+ EOMES+ TBX21+; NKT-like; developmental-specific, cortico-medullary DC1 colocalization)
aliases: [Type 1 innate T cell, Type 1 innate-like T cell, ZBTB16+ EOMES+ TBX21+ T cell, PLZF+ NKT-like T cell, Type 1 innate T, innate-like T (type 1)]
cl_id: CL:0000794
parent: t_cell
confused_with: [unconventional_t_cell_type3_innate_rorc_ccr6, unconventional_t_cell_cd8aa_pdcd1_thymic, cd8_t_mait_klrb1, cd8_t_cell, nk_cell]
core_signature:
  rna:
    pos: [ZBTB16, EOMES, TBX21]
    lo: [CCR7, SELL]
    neg: [MS4A1]
  protein:
    pos: [CD3]
    neg: [CD19]
  chromatin:
    motifs: [ZBTB16, TBX21]
---

# Type 1 Innate-Like T Cell (ZBTB16/PLZF+ EOMES+ TBX21+)

> 胎儿胸腺中 **ZBTB16 (PLZF)+** 的非常规 T 细胞三型之一：**`EOMES+ TBX21+`**（**NKT-like**，type 1 程序）[r1]。**发育期特异** —— 出生后胸腺中可忽略；比例为 7–9 pcw → 10–12 pcw 下降[r1]。空间上与 **DC1** 及 [[unconventional_t_cell_cd8aa_pdcd1_thymic]] 共定位于**皮髓质交界**（cortico-medullary junction）[r1]。机制上被推为**胸腺细胞–胸腺细胞（T–T）选择**的产物（见 [[thymocyte_thymocyte_selection_unconventional_t_origin]]），且 **iPSC 来源的 ATO（无胸腺上皮细胞）产生的 SP-T 与此状态最相似**[r1]。

## Contexts

### Homo sapiens · Thymus (fetal, 4–17 pcw, normal)
- **RNA** (`10x scRNA-seq`): +ZBTB16 (PLZF)[r1], +EOMES[r1], +TBX21[r1]；泛 T 门控 `+CD3D/+CD3E/+TRAC`，`-MS4A1`[r1]
- **TCR pairing** (`paired αβTCR / γδTCR-seq`, 28,739 αβTCR cells / 813 γδTCR cells): **多数为配对 αβTCR**，**一部分为配对 γδTCR**[r1]；γδTCR 侧多数为 `TRGV9/TRDV2`，而 **TRGV8 / TRGV10 的使用在 CD8AA 与 type 3 innate T 中尤为突出**（restricted repertoire、伴克隆扩增）[r1]
- **αβTCR repertoire**: repertoire 多样、**克隆扩增极小**；但使用**更近端（proximal）的 TRAV / TRAJ 基因** —— 介于 **DP 与常规 T** 之间，提示其**分化来源更接近 DP 阶段、重排次数更少**[r1]
- **Abundance Delta**: **出生后胸腺中可忽略**；产前比例**从 7–9 pcw 到 10–12 pcw 下降**[r1]
- **Spatial** (`Visium` 16 & 18 pcw 胸腺 + 外部胸腺上皮参考反卷积; scRNA 共定位): 与 **DC1** 共位于**皮髓质交界**，构成一个"type 1"髓质边缘微环境（同处者还有 [[unconventional_t_cell_cd8aa_pdcd1_thymic]]）[r1]
- **Mechanism / validation** (`iPSC-derived ATO`): **无胸腺上皮细胞**条件下 iPSC→T 分化产出 SP-T，**以 ZBTB16+ 非常规 T 为主**，且**与体内 type 1 innate T 最相似** → 见 [[ipsoid_artificial_thymic_organoid_ato]] [r1]

## Distinguishing

- **vs [[unconventional_t_cell_type3_innate_rorc_ccr6]]**: 两者同属 **ZBTB16(PLZF)+** 非常规 T；type 3 走 `RORC+ CCR6+`（**TH17-like**）并在**内髓质与皮髓质交界之间跨区**，type 1 走 `EOMES+ TBX21+`（**NKT-like**）并集中在皮髓质交界与 DC1 邻近[r1]。
- **vs [[unconventional_t_cell_cd8aa_pdcd1_thymic]]**: CD8AA 为 `CD8αα+ PDCD1+ ZBTB16+`、**胸腺限制**；type 1 innate T 的核心是 `EOMES/TBX21`，二者**共定位但表型轴上不同**（PDCD1 vs EOMES/TBX21）[r1]。
- **vs [[cd8_t_cell]]（常规 CD8/成熟 T）**: 常规 T 使用**更远端**的 TRAV/TRAJ、克隆扩增显著、且**无 ZBTB16**；type 1 innate T 的 `proximal TRAV/TRAJ` + `ZBTB16+` + `minimal clonal expansion` 是区分点[r1]。
- **vs [[nk_cell]]**: NK 为 `CD3− NCAM1+`；本型带 **配对 TCR**（αβ 为主，少数 γδ）与 `+CD3D/+CD3E/+TRAC`[r1]。
- **vs [[cd8_t_mait_klrb1]]（MAIT）**: MAIT 是 `KLRB1+ CEBPD+ LTB+ IL7R+ TCF7^hi` 的 MR1 限制谱系；本型为 `ZBTB16+ EOMES+ TBX21+` 且 `lo:IL7R`（本图谱未以 MAIT 命名 type 1 innate T）[r1]。
- **vs 成体 NKT**: 本型被描述为 "NKT-like"（表达 `EOMES/TBX21`），但**成体中无可比的发育期对应物**（出生后胸腺中可忽略）[r1]。

## Annotation Pitfalls

- **"type 1 / type 3" 是本文的命名法**：这是本图谱对 ZBTB16+ 非常规 T 的**三型划分**（type 1 innate / type 3 innate / CD8AA），不是 Cell Ontology 的既有术语；凡引用须写体系限定名[r1]。
- **`ZBTB16`(PLZF) 的 3′ dropout**：TF 在 10x 3′ 数据中零膨胀高；判定应使用亚群级 signature（`ZBTB16` + 该型的 program），而不是单细胞单基因门槛[r1]。
- **`EOMES`/`TBX21` 非 T 特异**：NK 与 ILC1 亦表达；须带 `+CD3D/+CD3E/+TRAC` 与配对 TCR 才能判为 T 细胞[r1]。
- **γδTCR 亚群不等于独立类型**：本型的 γδTCR 亚群（TRGV8/TRGV10 突出）与 αβTCR 主体**同属一个细胞身份**；不要把 γδ 与 αβ 拆成两型[r1]。
- **`proximal TRAV/TRAJ` 是"更近端"的分布性陈述，不是单个基因门控**；也不得据此宣称"未重排"[r1]。
- **空间定位依赖外部参考**：非常规 T 的 Visium 定位**需要外部胸腺上皮参考**进行反卷积（作者自陈），因此其空间结论的稳健性低于内部参考结论[r1]。
- **"出生后可忽略" 的取样窗口限制**：本论断基于产前 4–17 pcw 图谱与出生后胸腺对照，**不包括**儿童期纵向定量[r1]。
- **ATO 的"最相似"是转录组相似度**，不是谱系追踪；不得写成"ATO 证明 type 1 innate T 来自 ATO 样途径"[r1]。

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Teichmann, S. A. (2022). Mapping the developing human immune system across organs. Science, 376(6599), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点为 `CL:0000794`（CD8-positive, alpha-beta cytotoxic T cell 类锚点借用）[r2]；lineage 父级为 [[t_cell]]（`granularity: cell_type`，本文将其列为 127 个高质量细胞群之一）。
- 主 context 页：[[suo2022_developing_human_immune_system_cross_organ_atlas]] [r1]。
- 配套 feature：[[thymocyte_thymocyte_selection_unconventional_t_origin]]（T–T 选择模型；proximal TRAV/TRAJ + DC1 共定位 + ATO 无上皮产出 ZBTB16+ SP-T）[r1]。
- 配套 assay：[[ipsoid_artificial_thymic_organoid_ato]] [r1]。
- 同族页面：[[unconventional_t_cell_type3_innate_rorc_ccr6]]、[[unconventional_t_cell_cd8aa_pdcd1_thymic]]。
- 待补：蛋白层验证（PLZF/EOMES/TBX21 共染）；儿童期胸腺的纵向定量；TRGV8/TRGV10 亚群的功能（配体）鉴定。