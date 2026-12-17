---
id: unconventional_t_cell_type3_innate_rorc_ccr6
type: cell_identity
granularity: cell_type
title: Type 3 Innate-Like T Cell (ZBTB16/PLZF+ RORC+ CCR6+; TH17-like; developmental-specific, spans inner medulla and cortico-medullary junction)
aliases: [Type 3 innate T cell, Type 3 innate-like T cell, ZBTB16+ RORC+ CCR6+ T cell, PLZF+ TH17-like T cell, Type 3 innate T, innate-like T (type 3)]
cl_id: CL:0000794
parent: t_cell
confused_with: [unconventional_t_cell_type1_innate_eomes_tbx21, unconventional_t_cell_cd8aa_pdcd1_thymic, cd4_t_th17_il23r, nk_cell, cd4_t_cell]
core_signature:
  rna:
    pos: [ZBTB16, RORC, CCR6]
    lo: [CCR7, SELL]
    neg: [MS4A1]
  protein:
    pos: [CD3, CCR6]
    neg: [CD19]
  chromatin:
    motifs: [ZBTB16, RORC]
---

# Type 3 Innate-Like T Cell (ZBTB16/PLZF+ RORC+ CCR6+)

> 胎儿胸腺中 **ZBTB16 (PLZF)+** 非常规 T 细胞三型之一，走 **`RORC+ CCR6+`** 的 **TH17-like (type 3)** 程序[r1]。**发育期特异**：出生后胸腺中可忽略；比例自 7–9 pcw → 10–12 pcw 下降[r1]。空间上**跨越内髓质与皮髓质交界**（与 [[unconventional_t_cell_type1_innate_eomes_tbx21]] 的"皮髓质交界 + DC1 邻近"定位不同）[r1]。机制上被推为**胸腺细胞–胸腺细胞（T–T）选择**的产物（见 [[thymocyte_thymocyte_selection_unconventional_t_origin]]）[r1]。

## Contexts

### Homo sapiens · Thymus (fetal, 4–17 pcw, normal)
- **RNA** (`10x scRNA-seq`): +ZBTB16 (PLZF)[r1], +RORC[r1], +CCR6[r1]；泛 T 门控 `+CD3D/+CD3E/+TRAC`，`-MS4A1`[r1]
- **TCR pairing** (`paired αβTCR / γδTCR-seq`): **多数配对 αβTCR**，一部分配对 γδTCR；γδTCR 侧多数为 `TRGV9/TRDV2`，而 **TRGV8 / TRGV10 的使用在此型与 [[unconventional_t_cell_cd8aa_pdcd1_thymic]] 中尤为突出**（restricted repertoire、伴克隆扩增）[r1]
- **αβTCR repertoire**: repertoire 多样、**克隆扩增极小**；使用**更近端的 TRAV / TRAJ 基因**（介于 DP 与常规 T 之间），提示**分化来源更接近 DP、重排次数更少**[r1]
- **Abundance Delta**: **出生后胸腺中可忽略**；产前比例**7–9 pcw → 10–12 pcw 下降**[r1]
- **Spatial** (`Visium` 16 & 18 pcw 胸腺, 外部胸腺上皮参考反卷积): **跨越内髓质与皮髓质交界**（而 type 1 innate T 与 CD8AA 集中皮髓质交界、常规 CD4/CD8 T 与 mTEC 共位于内髓质）[r1]
- **Mechanism / validation** (`iPSC-derived ATO`): 无胸腺上皮细胞条件下 iPSC→T 产出**以 ZBTB16+ 非常规 T 为主**的 SP-T → 见 [[ipsoid_artificial_thymic_organoid_ato]] [r1]

## Distinguishing

- **vs [[unconventional_t_cell_type1_innate_eomes_tbx21]]**: 同族（同屬 `ZBTB16+` 非常规 T）；type 1 走 `EOMES+ TBX21+`（NKT-like）、集中**皮髓质交界**；type 3 走 `RORC+ CCR6+`（TH17-like）、**跨内髓质与皮髓质交界**[r1]。
- **vs [[cd4_t_th17_il23r]]（常规 CD4+ Th17）**: 常规 Th17 是**成熟 CD4+ 常规 T**（`CD4+`、外周/组织、`IL23R+` 程序），**不是 ZBTB16+**、也不依赖 T–T 选择；本型为 `ZBTB16+` 非常规 T、**胸腺内**、产前 7–12 pcw 窗口、出生后可忽略[r1]。
- **vs [[cd4_t_cell]] / [[cd8_t_cell]]（常规 T）**: 常规 T 使用更**远端** TRAV/TRAJ、克隆扩增显著；本型以 `proximal TRAV/TRAJ + minimal clonal expansion + ZBTB16+` 区分[r1]。
- **vs [[nk_cell]] / ILC3**: NK 与 ILC 为 **`CD3−`**；本型带**配对 TCR** 与 `+CD3D/+CD3E/+TRAC`，属**适应性 TCR 携带型**（参见 context 页 ILC3 条目）[r1]。
- **vs [[unconventional_t_cell_cd8aa_pdcd1_thymic]]**: CD8AA 核心为 `CD8αα+ PDCD1+`，且**胸腺限制**；本型核心为 `RORC/CCR6`[r1]。

## Annotation Pitfalls

- **"type 3 / type 1" 是本文命名法**：不是 Cell Ontology 既有术语；凡引用须带体系限定名[r1]。
- **`RORC` 与 `CCR6` 的谱系共享**：`RORC` 亦为 ILC3 与 LTi 的核心 TF，`CCR6` 亦标记常规 Th17、部分 Treg 与 DC；**单凭 `RORC+ CCR6+` 不能判 type 3 innate T** —— 须带 `+CD3D/+CD3E/+TRAC` 与 `+ZBTB16`，并排除 `CD4+` 常规 Th17[r1]。
- **`ZBTB16`(PLZF) 的 3′ dropout**：TF 零膨胀高；须用亚群级 signature 而非单基因门槛[r1]。
- **γδTCR 亚群 ≠ 独立类型**：TRGV8/TRGV10 突出的 γδ 亚群与 αβ 主体**同属一个细胞身份**[r1]。
- **"跨内髓质与皮髓质交界" 依赖外部参考反卷积**：Visium 定位需外部胸腺上皮参考（作者自陈），空间结论稳健性低于内部参考[r1]。
- **与常规 Th17 的标签混淆**：本文没有把 type 3 innate T 记为"Th17"；"TH17-like" 只是程序类比（`RORC/CCR6`），**不得**在页面中把它写成 Th17[r1]。
- **"出生后可忽略" 的窗口限制**：依据为产前 4–17 pcw 图谱与出生后胸腺对照，**不含**儿童期纵向定量[r1]。

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Teichmann, S. A. (2022). Mapping the developing human immune system across organs. Science, 376(6599), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000794` 为宽带借用[r2]；lineage 父级为 [[t_cell]]。
- 主 context 页：[[suo2022_developing_human_immune_system_cross_organ_atlas]] [r1]。
- 配套 feature：[[thymocyte_thymocyte_selection_unconventional_t_origin]] [r1]；配套 assay：[[ipsoid_artificial_thymic_organoid_ato]] [r1]。
- 同族页面：[[unconventional_t_cell_type1_innate_eomes_tbx21]]、[[unconventional_t_cell_cd8aa_pdcd1_thymic]]。
- 待补：蛋白层验证（PLZF/RORC/CCR6 共染，且需 `CD3+` 与 `CD4−` 双重排除）；`RORC` 与 ILC3 的区分验证；儿童期胸腺的纵向定量。