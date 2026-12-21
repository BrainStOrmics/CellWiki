---
id: unconventional_t_cell_cd8aa_pdcd1_thymic
type: cell_identity
granularity: cell_type
title: CD8αα+ Unconventional T Cell (CD8AA; ZBTB16+ PDCD1+; Thymus-Restricted, DC1/Cortico-Medullary-Junction Colocalized)
aliases: [CD8AA, CD8AA cell, CD8αα+ T cell, CD8 alpha-alpha T cell, CD8AA unconventional T cell, ZBTB16+ PDCD1+ CD8 T cell]
cl_id: CL:0000795
parent: t_cell
confused_with: [cd8_t_cell, cd8_t_trm_znf683, cd8_t_mait_klrb1, unconventional_t_cell_type1_innate_eomes_tbx21, unconventional_t_cell_type3_innate_rorc_ccr6]
core_signature:
  rna:
    pos: [CD8A, ZBTB16, PDCD1]
    lo: [CCR7, SELL]
    neg: [MS4A1, CD4]
  protein:
    pos: [CD3, CD8]
    neg: [CD19]
  chromatin:
    motifs: [ZBTB16]
---

# CD8αα+ Unconventional T Cell (CD8AA)

> 胎儿胸腺中 **`CD8αα+` 非常规 T 细胞**：**`ZBTB16 (PLZF)+ PDCD1+`**，在 4–17 pcw 窗口内**仅胸腺富集（thymus-restricted）**[r1]。与 **DC1** 及 [[unconventional_t_cell_type1_innate_eomes_tbx21]] 共定位于**皮髓质交界**（cortico-medullary junction）[r1]。**纵向观察**：儿童期回升、随后下降[r1]。机制上被推为**胸腺细胞–胸腺细胞（T–T）选择**的产物（见 [[thymocyte_thymocyte_selection_unconventional_t_origin]]）[r1]。

## Contexts

### Homo sapiens · Thymus (fetal, 4–17 pcw, normal)
- **RNA** (`10x scRNA-seq`): +CD8A[r1], +ZBTB16 (PLZF)[r1], +PDCD1[r1]；泛 T 门控 `+CD3D/+CD3E/+TRAC`、`-MS4A1`；`CD8αα` 表型即 `CD8A` 阳性而 `CD4` 阴性（对应 CD8AA 命名）[r1]
- **Organ distribution**: 在 4–17 pcw 窗口内 **CD8AA 与 ABT(entry) 同为"仅胸腺富集"**（thymus-restricted）[r1]
- **TCR pairing** (`paired αβTCR / γδTCR-seq`): 多数配对 αβTCR，一部分配对 γδTCR；γδTCR 侧多数为 `TRGV9/TRDV2`，而 **TRGV8 / TRGV10 的使用在此型与 [[unconventional_t_cell_type3_innate_rorc_ccr6]] 中尤为突出**（restricted repertoire、伴克隆扩增）[r1]
- **αβTCR repertoire**: repertoire 多样、**克隆扩增极小**；使用**更近端（proximal）的 TRAV / TRAJ 基因**（介于 DP 与常规 T 之间）→ 提示**分化来源更接近 DP 阶段**[r1]
- **Abundance Delta (longitudinal)**: 产前比例自 **7–9 pcw → 10–12 pcw 下降**；**儿童期（pediatric）回升**，随后再次**下降**[r1]
- **Spatial** (`Visium` 16 & 18 pcw 胸腺 + 外部胸腺上皮参考反卷积; scRNA 共定位): 与 **DC1** 及 type 1 innate T 共位于**皮髓质交界**，构成"type 1"髓质边缘微环境[r1]
- **Mechanism / validation** (`iPSC-derived ATO`): 无胸腺上皮细胞条件下 iPSC→T 产出**以 ZBTB16+ 非常规 T 为主**的 SP-T → 见 [[ipsoid_artificial_thymic_organoid_ato]] [r1]

## Distinguishing

- **vs [[cd8_t_cell]]（常规 CD8+ T）**: 常规 CD8+ T 使用更**远端** TRAV/TRAJ、克隆扩增显著、**无 ZBTB16**、`PDCD1−`；CD8AA 以 `+ZBTB16 +PDCD1 +proximal TRAV/TRAJ +minimal clonal expansion` 区分[r1]。
- **vs [[cd8_t_trm_znf683]]（成体组织驻留记忆 CD8）**: Trm 由 `ZNF683`/`CXCR6`/`ITGAE`/`CD69` 的**驻留程序**定义，位于**外周组织**；CD8AA 是**胸腺内**、`ZBTB16+ PDCD1+`、**无 ZNF683 驻留程序** —— 二者不得互标（`CD8` 与 `PDCD1` 的共享不是身份证据）[r1]。
- **vs [[unconventional_t_cell_type1_innate_eomes_tbx21]]**: 两者**共定位于皮髓质交界 + DC1 邻近**，但 type 1 核心为 `EOMES+ TBX21+`（NKT-like），CD8AA 核心为 `CD8αα + PDCD1`[r1]。
- **vs [[unconventional_t_cell_type3_innate_rorc_ccr6]]**: type 3 走 `RORC+ CCR6+`（TH17-like）并跨内髓质；CD8AA 为胸腺限制的 `PDCD1+` 型[r1]。
- **vs [[cd8_t_mait_klrb1]]（MAIT）**: MAIT 为 `KLRB1+ CEBPD+ LTB+ IL7R+ TCF7^hi` 的 MR1 限制谱系；本型 `lo:IL7R`、`ZBTB16+ PDCD1+`[r1]。
- **vs [[nk_cell]]**: NK 为 `CD3− NCAM1+`；本型带配对 TCR 与 `+CD3D/+CD3E/+TRAC`[r1]。

## Annotation Pitfalls

- **`CD8AA` 是"CD8αα 同源二聚体"表型，不是 scRNA 可直接分辨的异构体**：`CD8A` 转录本阳性 + `CD4` 阴性在 scRNA 层只能近似该表型；**αα 同源二聚体 vs αβ 异源二聚体需蛋白层/异构体层证据**（本图谱未做）[r1]。
- **`PDCD1`(PD-1) 不是耗竭标志的独占语义**：产前胸腺内的 `PDCD1+` 出现在**未接触外周抗原**的非常规 T 上，**不得**据此判为耗竭（exhaustion）或抗原经历[r1]。
- **`ZBTB16`(PLZF) 的 3′ dropout**：TF 零膨胀高；判定须用亚群级 signature，而非单基因门槛[r1]。
- **"thymus-restricted" 是 4–17 pcw 窗口内的陈述**：不排除窗口外（尤其儿童期回升后）的外周分布；不得写成"终身胸腺限制"[r1]。
- **"儿童期回升" 是纵向观察，其机制未解**：不要在页面中给出机制归因[r1]。
- **`CD8A` 亦在常规 CD8+ T 与部分 DC 表达**：判型须带 `+ZBTB16 +PDCD1` 与 `-CD4`、并排除常规 CD8 的远端 TRAV/TRAJ 与克隆扩增[r1]。
- **空间定位依赖外部胸腺上皮参考**（作者自陈）：皮髓质交界的 Visium 定位稳健性低于内部参考结论[r1]。
- **TRGV8/TRGV10 突出的 γδ 亚群不等于独立类型**：与 αβ 主体同属一个细胞身份[r1]。

## References

- [r1] Suo, C., Dann, E., Goh, I., Jardine, L., Kleshchevnikov, V., Park, J.-E., ... & Teichmann, S. A. (2022). Mapping the developing human immune system across organs. Science, 376(6599), eabo0510. 10.1126/science.abo0510 | year: 2022 | if: 44.7 | weight: 42.7
- [r2] https://cell-ontology.github.io/ | year: na | if: na | weight: 20

## Notes

- Cell Ontology 锚点 `CL:0000795`（CD8-positive, alpha-beta T cell 类锚点借用）[r2]；lineage 父级为 [[t_cell]]。
- 主 context 页：[[suo2022_developing_human_immune_system_cross_organ_atlas]] [r1]。
- 配套 feature：[[thymocyte_thymocyte_selection_unconventional_t_origin]] [r1]；配套 assay：[[ipsoid_artificial_thymic_organoid_ato]] [r1]。
- 同族页面：[[unconventional_t_cell_type1_innate_eomes_tbx21]]、[[unconventional_t_cell_type3_innate_rorc_ccr6]]。
- 与成体 Trm（[[cd8_t_trm_znf683]]）**不得合并**：一个胸腺内产前 `ZBTB16+ PDCD1+`，一个外周组织 `ZNF683+ CXCR6+ ITGAE+`。
- 待补：`CD8αα` 同源二聚体的蛋白层确认；儿童期回升的样本级定量；小鼠对应物（同源 `CD8αα+IEL` / `PLZF+` 前体）的跨物种比较。